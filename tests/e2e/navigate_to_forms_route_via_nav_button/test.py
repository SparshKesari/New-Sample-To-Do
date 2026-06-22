import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="148634ea-8892-4a87-99e7-b67beba3ae13",
    name="Web || sparshktestmuai || TC-283",
    tc_id="TC-283",
    network=os.getenv("NETWORK", "false").lower() == "true",
    global_variables=[{"id": 0, "name": "email", "value": "clara.hutchinson.eaa1590d@example.com", "session_value": "clara.hutchinson.eaa1590d@example.com", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "name", "value": "Clara Hutchinson", "session_value": "Clara Hutchinson", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}, {"id": 0, "name": "url", "value": "https://example.com/clara-hutchinson", "session_value": "https://example.com/clara-hutchinson", "is_persist": False, "environment_id": 0, "environment_name": "No Env"}],
    default_action_timeout_ms=10000,
    default_navigation_timeout_ms=30000,
    kane_run_v4=True,
)

async def _resolve_ranked_locator(page, locators, description=""):
    """Return the first locator in *locators* that matches at least one element.

    Mirrors Selenium's ranked-selector iteration: tries each locator in the
    order supplied and stops at the first match, preserving selector rank
    priority rather than DOM order (which .or_().first would use).

    When no locator resolves:
      - description provided (V3 path): returns ``testmu.locator(page,
        description=description)`` — a VisionLocator that triggers the heal
        cascade when its action method is awaited.
      - description omitted (V4 path): raises ``TimeoutError``.
    """
    for _loc in locators:
        if await _loc.count() > 0:
            return _loc
    if description:
        import testmu
        return testmu.locator(page, description=description)
    raise TimeoutError("ranked locator resolution exhausted — no selector matched")


@testmu.test
async def test(page: Page):
    async with testmu.step('Navigate to https://anmolg-lt.github.io/New-Sample-To-Do/', instruction_id='60f8f6ae-2baf-4619-9e70-b95ce1008ae8'):
        await page.goto("https://anmolg-lt.github.io/New-Sample-To-Do/")
    
    async with testmu.step('Clicking the Forms button in the top nav', instruction_id='088d550b-63c6-46ab-a6ac-ad03b34ecaea'):
        _loc_1 = page.locator("internal:role=button[name=\"Forms\"i]")
        
        await _loc_1.click()


if __name__ == "__main__":
    testmu.run(test)