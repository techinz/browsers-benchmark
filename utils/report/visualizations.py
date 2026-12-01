import copy
import os
import warnings
from typing import Dict, List, Any

import matplotlib
import matplotlib.path as _mpath
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.patches import Patch, Rectangle

from config.report import report_settings
from .data_processor import summarize_detection

_mpath.Path.__deepcopy__ = lambda self, memo=None: copy.copy(self)
matplotlib.use('Agg')
warnings.filterwarnings("ignore", category=FutureWarning, module="seaborn")


def generate_bypass_dashboard_image(df: pd.DataFrame, output_dir: str) -> str:
    """
    Generate a dashboard of bypass benchmark results

    :param df: DataFrame containing bypass benchmark results
    :param output_dir: Directory to save the generated image
    """

    plt.figure(figsize=report_settings.visualization.figure_size_large)
    plt.suptitle("Browser Engine Benchmark Results", fontsize=24, y=0.99)

    if df.empty:
        plt.text(0.5, 0.5, "No bypass data available",
                 ha='center', va='center', fontsize=16)
        image_path = os.path.join(output_dir, report_settings.filenames.bypass_dashboard)
        plt.savefig(image_path, dpi=report_settings.visualization.dpi)
        plt.close('all')
        return image_path

    # calculate engines sorted by bypass rate for ordering
    engines = df.groupby("engine")["bypass"].mean().sort_values(ascending=False).index.tolist()
    colors = plt.cm.get_cmap('viridis')(np.linspace(0, 1, len(engines)))
    engine_colors = {engine: color for engine, color in zip(engines, colors)}

    # create subplots
    _create_bypass_rate_subplot(df, engine_colors)
    _create_protection_heatmap_subplot(df, engines)
    _create_resource_usage_subplot(df)
    _create_load_time_subplot(df)

    # layout adjustments
    plt.tight_layout(rect=(0, 0, 1.0, 0.96))

    # add note
    _add_dashboard_note()

    image_path = os.path.join(output_dir, report_settings.filenames.bypass_dashboard)
    plt.savefig(image_path, dpi=report_settings.visualization.dpi, bbox_inches="tight")
    plt.close('all')

    return image_path


def generate_recaptcha_score_image(df: pd.DataFrame, output_dir: str) -> str:
    """
    Generate image for Recaptcha scores

    :param df: DataFrame containing recaptcha scores
    :param output_dir: Directory to save the generated image
    """

    width, height = report_settings.visualization.figure_size_medium
    engine_count = df["engine"].nunique() if "engine" in df.columns else 0
    # one row per engine, so the figure grows with the number of engines
    plt.figure(figsize=(width, max(height, 0.25 * engine_count + 2)))
    plt.title("Recaptcha Scores by Browser", fontsize=16)

    recaptcha_df = df.dropna(subset=["recaptcha_score"]) if "recaptcha_score" in df.columns else df.iloc[0:0]

    if recaptcha_df.empty:
        plt.text(0.5, 0.5, "No reCAPTCHA data available",
                 ha='center', va='center', fontsize=16)
        image_path = os.path.join(output_dir, report_settings.filenames.recaptcha_scores)
        plt.savefig(image_path, dpi=report_settings.visualization.dpi)
        plt.close('all')
        return image_path

    _create_recaptcha_plot(recaptcha_df)
    _add_recaptcha_note()

    image_path = os.path.join(output_dir, report_settings.filenames.recaptcha_scores)
    plt.tight_layout(rect=(0, 0.1, 1.0, 1.0))
    plt.savefig(image_path, dpi=report_settings.visualization.dpi, bbox_inches="tight")
    plt.close('all')

    return image_path


def generate_detection_image(df: pd.DataFrame, output_dir: str) -> str:
    """
    Generate a verdict grid of the bot detection tests (engines x test sites)

    :param df: DataFrame containing bot detection test verdicts
    :param output_dir: Directory to save the generated image
    """

    image_path = os.path.join(output_dir, report_settings.filenames.detection_tests)

    if df.empty:
        plt.figure(figsize=report_settings.visualization.figure_size_medium)
        plt.text(0.5, 0.5, "No bot detection data available",
                 ha='center', va='center', fontsize=16)
        plt.savefig(image_path, dpi=report_settings.visualization.dpi)
        plt.close('all')
        return image_path

    summary = summarize_detection(df)
    engines = summary.index.tolist()
    targets = list(dict.fromkeys(df["target"]))
    cells = df.set_index(["engine", "target"])
    colors = report_settings.colors.verdict

    _, ax = plt.subplots(figsize=(2.1 * len(targets) + 4, 0.5 * len(engines) + 2.5))

    for i, engine in enumerate(engines):
        for j, target in enumerate(targets):
            if (engine, target) not in cells.index:
                continue
            cell = cells.loc[(engine, target)]
            verdict = cell["verdict"] or "error"
            label = cell["summary"] if cell["verdict"] else "error"
            ax.add_patch(Rectangle((j, i), 1, 1, facecolor=colors[verdict], edgecolor="white", linewidth=2))
            ax.text(j + 0.5, i + 0.5, label, ha="center", va="center", fontsize=8,
                    color="white" if verdict in ("human", "bot") else "black")

    ax.set_xlim(0, len(targets))
    ax.set_ylim(len(engines), 0)
    ax.xaxis.tick_top()
    ax.set_xticks([j + 0.5 for j in range(len(targets))])
    ax.set_xticklabels(targets, rotation=30, ha="left", fontsize=10)
    ax.set_yticks([i + 0.5 for i in range(len(engines))])
    ax.set_yticklabels([f"{engine}  (risk {summary.at[engine, 'risk']:.0f}, "
                        f"{summary.at[engine, 'detected']}/{summary.at[engine, 'total']})"
                        for engine in engines], fontsize=10)
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.set_title("Bot Detection Tests (average risk 0-100, detected by N of M finished tests)", fontsize=16, pad=40)
    ax.legend(
        handles=[Patch(color=colors["human"], label="Looks human"),
                 Patch(color=colors["suspicious"], label="Suspicious"),
                 Patch(color=colors["bot"], label="Detected as bot"),
                 Patch(color=colors["error"], label="Didn't finish")],
        loc="upper center", bbox_to_anchor=(0.5, 0), ncol=4, frameon=False
    )

    plt.tight_layout()
    plt.savefig(image_path, dpi=report_settings.visualization.dpi, bbox_inches="tight")
    plt.close('all')

    return image_path


def _create_bypass_rate_subplot(df: pd.DataFrame, engine_colors: Dict[str, Any]) -> None:
    """
    Create the bypass rate subplot (top left)

    :param df: DataFrame containing bypass benchmark results
    :param engine_colors: Dictionary mapping engines to their colors
    """

    plt.subplot(2, 2, 1)
    bypass_by_engine = df.groupby("engine")["bypass"].mean().reset_index()
    bypass_by_engine.loc[:, "bypass_percent"] = bypass_by_engine["bypass"] * 100
    bypass_by_engine = bypass_by_engine.sort_values("bypass_percent", ascending=False)

    # horizontal bars, so every engine gets a readable label
    bars = plt.barh(bypass_by_engine["engine"], bypass_by_engine["bypass_percent"],
                    color=[engine_colors[e] for e in bypass_by_engine["engine"]])

    # value labels on bars
    for bar in bars:
        width = bar.get_width()
        plt.text(width + 1, bar.get_y() + bar.get_height() / 2, f'{width:.0f}%', va='center', fontsize=8)

    plt.title("Bypass Rate by Browser", fontsize=16)
    plt.xlabel("Bypass Rate (%)", fontsize=12)
    plt.xlim(0, max(1, max(bypass_by_engine["bypass_percent"])) * 1.12)
    ax = plt.gca()
    ax.invert_yaxis()
    ax.margins(y=0.01)
    ax.tick_params(axis='y', labelsize=8)
    plt.grid(axis="x", **report_settings.colors.grid_style)


def _create_protection_heatmap_subplot(df: pd.DataFrame, engines: List[str]) -> None:
    """
    Create the protection type heatmap subplot (top right)

    :param df: DataFrame containing bypass benchmark results
    :param engines: List of engine names to order the heatmap
    """

    plt.subplot(2, 2, 2)

    df = df.copy()
    if "protection_type" not in df.columns:
        df.loc[:, "protection_type"] = df["target"]

    # ensure bypass column is a number
    df.loc[:, "bypass"] = pd.to_numeric(df["bypass"], errors="coerce").fillna(0)

    heatmap_data = pd.pivot_table(
        df, values="bypass",
        index="engine", columns="protection_type",
        aggfunc="mean",
        fill_value=0
    )

    if not heatmap_data.empty:
        heatmap_data = heatmap_data.reindex(engines)
        heatmap_data = heatmap_data.astype(float)

    # targets tested in several sessions show how many of them passed
    annotations = heatmap_data.map(lambda value: f"{value:.2f}")
    if "attempts" in df.columns:
        for _, row in df.iterrows():
            finished = [a for a in row["attempts"] if a is not None] if isinstance(row["attempts"], list) else []
            if len(finished) > 1:
                annotations.loc[row["engine"], row["protection_type"]] = f"{sum(finished)}/{len(finished)}"

    sns.heatmap(heatmap_data, annot=annotations, cmap="RdYlGn", vmin=0, vmax=1,
                fmt="", linewidths=0.5, cbar_kws={"shrink": 0.8},
                xticklabels=True, yticklabels=True)  # label every row, seaborn skips some when there are many
    plt.gca().tick_params(axis="y", labelsize=8)
    plt.title("Bypass Rate by Protection Type", fontsize=16)
    plt.tight_layout()


def _create_resource_usage_subplot(df: pd.DataFrame) -> None:
    """
    Create the resource usage subplot (bottom left)

    :param df: DataFrame containing bypass benchmark results
    """

    plt.subplot(2, 2, 3)

    # prepare data
    resource_data = df.groupby("engine")[["avg_memory_mb", "avg_cpu_percent"]].mean().reset_index()
    resource_data = resource_data.sort_values("avg_memory_mb")

    # grouped horizontal bars for memory and CPU
    y = np.arange(len(resource_data))
    height = 0.4

    # normalize values to make them comparable on same scale
    max_memory = max(0.1, resource_data["avg_memory_mb"].max())
    max_cpu = max(0.1, resource_data["avg_cpu_percent"].max())
    resource_data.loc[:, "memory_normalized"] = resource_data["avg_memory_mb"] / max_memory * 100
    resource_data.loc[:, "cpu_normalized"] = resource_data["avg_cpu_percent"] / max_cpu * 100

    bar1 = plt.barh(y - height / 2, resource_data["memory_normalized"], height,
                    label="Memory", alpha=0.7, color="steelblue")
    bar2 = plt.barh(y + height / 2, resource_data["cpu_normalized"], height,
                    label="CPU", alpha=0.7, color="firebrick")

    # annotations
    for i, bars in enumerate(zip(bar1, bar2)):
        for j, bar in enumerate(bars):
            label = (f'{resource_data.iloc[i]["avg_memory_mb"]:.0f} MB' if j == 0
                     else f'{resource_data.iloc[i]["avg_cpu_percent"]:.1f}%')
            plt.text(bar.get_width() + 1, bar.get_y() + bar.get_height() / 2, label, va='center', fontsize=6)

    plt.title("Resource Usage (Normalized)", fontsize=16)
    plt.xlabel("Usage (% of maximum)", fontsize=12)
    ax = plt.gca()
    ax.set_yticks(y)
    ax.set_yticklabels(resource_data["engine"].tolist(), fontsize=8)
    ax.invert_yaxis()
    ax.margins(y=0.01)
    plt.legend(loc="upper right")  # the lightest engines are on top, so their bars leave room for it
    plt.grid(axis="x", **report_settings.colors.grid_style)
    plt.xlim(0, 115)


def _create_load_time_subplot(df: pd.DataFrame) -> None:
    """
    Create the load time subplot (bottom right)

    :param df: DataFrame containing bypass benchmark results
    """

    plt.subplot(2, 2, 4)

    if "load_time_ms" not in df.columns and "load_time" in df.columns:
        df = df.copy()
        df["load_time_ms"] = df["load_time"] * 1000
    elif "load_time_ms" not in df.columns:
        df = df.copy()
        df["load_time_ms"] = 0

    # average page load time by engine
    load_time_by_engine = df.groupby("engine")["load_time_ms"].mean().reset_index()
    load_time_by_engine = load_time_by_engine.sort_values("load_time_ms")

    bar_plot = sns.barplot(y="engine", x="load_time_ms", hue="engine",
                           data=load_time_by_engine, palette="viridis", legend=False)

    plt.title("Average Page Load Time by Browser", fontsize=16)
    plt.ylabel("")
    plt.xlabel("Load Time (ms)", fontsize=12)
    plt.gca().tick_params(axis='y', labelsize=8)
    plt.gca().margins(y=0.01)
    plt.xlim(0, max(1, load_time_by_engine["load_time_ms"].max()) * 1.12)
    plt.grid(axis="x", linestyle="--", alpha=0.7)

    # value labels on bars
    offset = load_time_by_engine["load_time_ms"].max() * 0.01
    for i, v in enumerate(load_time_by_engine["load_time_ms"]):
        bar_plot.text(v + offset, i, f"{v:.0f} ms", va="center", fontsize=8)


def _create_recaptcha_plot(recaptcha_df: pd.DataFrame) -> None:
    """
    Create the reCAPTCHA scores plot

    :param recaptcha_df: DataFrame containing reCAPTCHA scores
    """

    recaptcha_data = recaptcha_df.groupby("engine")["recaptcha_score"].mean().reset_index()
    recaptcha_data = recaptcha_data.sort_values("recaptcha_score", ascending=False)

    sns.barplot(y="engine", x="recaptcha_score", hue="engine",
                data=recaptcha_data, palette="viridis", legend=False)
    plt.gca().tick_params(axis='y', labelsize=9)
    plt.gca().margins(y=0.01)
    plt.ylabel("")
    plt.xlabel("Recaptcha Score (0-1)", fontsize=12)
    plt.xlim(0, 1.1)

    # reference lines for good scores
    plt.axvline(x=report_settings.thresholds.highlight_good_score, color='green', linestyle='--',
                alpha=0.5, label="Good Score (0.8+)")
    plt.axvline(x=report_settings.thresholds.highlight_bad_score, color='red', linestyle='--',
                alpha=0.5, label="Bad Score (0.2-)")

    plt.legend(loc="upper left", bbox_to_anchor=(1.01, 1), fontsize=9)  # outside, the bars fill the plot
    plt.grid(axis="x", **report_settings.colors.grid_style)

    # value annotations
    for i, v in enumerate(recaptcha_data["recaptcha_score"]):
        plt.text(v + 0.01, i, f'{v:.2f}', va='center', fontsize=8)


def _add_dashboard_note() -> None:
    """Add explanatory note to dashboard"""

    ax = plt.axes((0.40, 0.01, 0.2, 0.02), frameon=False)
    ax.text(0.5, 0.5, 'Lower values are better for resource usage and load time',
            ha='center', va='center', fontsize=10, style='italic')
    ax.set_xticks([])
    ax.set_yticks([])


def _add_recaptcha_note() -> None:
    """Explanatory note for reCAPTCHA plot"""

    plt.figtext(0.5, 0.01,
                "The Score shows if Google considers you as HUMAN or BOT: 1.0 - human, 0.0 - bot\n"
                "With score < 0.3 you'll get a slow reCAPTCHA 2, it would be hard to solve it.\n"
                "with score >= 0.7 it will be much easier.",
                ha='center', fontsize=10, style='italic')
