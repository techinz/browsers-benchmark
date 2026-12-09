from engines.base import BrowserEngine
from utils.targets.check_bypass.page_state import wait_for_bypass


async def check_shape_bypass(engine: BrowserEngine) -> bool:
    """
    Check if the Shape / F5 bypass is successful (Nordstrom; blocked visitors are sent to siteclosed.nordstrom.com)

    :param engine: BrowserEngine instance
    """

    return await wait_for_bypass(
        engine,
        success_selector='input[type="search"]'
    )
