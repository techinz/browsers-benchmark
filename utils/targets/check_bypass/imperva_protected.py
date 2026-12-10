from engines.base import BrowserEngine
from utils.targets.check_bypass.page_state import wait_for_bypass


async def check_imperva_bypass(engine: BrowserEngine) -> bool:
    """
    Check if the Imperva bypass is successful (IAA)

    :param engine: BrowserEngine instance
    """

    return await wait_for_bypass(
        engine,
        success_selector='input#suggestions',  # vehicle search field in the header
        block_selector='iframe[src*="_Incapsula_Resource"]'
    )
