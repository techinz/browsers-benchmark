import asyncio

from engines.base import BrowserEngine
from utils.targets.check_bypass.page_state import wait_for_bypass

# posts rendered with the page itself, everything after them comes from the feed API
SERVER_RENDERED_POSTS = 3


async def check_reddit_bypass(engine: BrowserEngine, scrolls: int = 6, interval_s: float = 3) -> bool:
    """
    Check if the Reddit bypass is successful

    Besides the block and captcha pages, Reddit often serves the page but rejects its feed API: the first posts
    show up and nothing more loads on scroll. So the feed has to load more posts too.

    :param engine: BrowserEngine instance
    :param scrolls: Maximum number of scrolls to the bottom of the feed
    :param interval_s: Time to wait for new posts after each scroll
    """

    page_loaded = await wait_for_bypass(
        engine,
        success_selector='shreddit-app',
        block_selector='a[href^="https://support.reddithelp.com/hc/en-us/requests/new?ticket_form_id="]'
    )
    if not page_loaded:
        return False

    for _ in range(scrolls):
        await engine.execute_js("window.scrollTo(0, document.body.scrollHeight); return true;")
        await asyncio.sleep(interval_s)
        posts = await engine.execute_js("return document.querySelectorAll('shreddit-post').length;")
        if isinstance(posts, (int, float)) and posts > SERVER_RENDERED_POSTS:
            return True
    return False
