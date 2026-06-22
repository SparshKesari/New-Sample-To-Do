import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="47ba5e26-8948-4425-b0f1-2069360640fc",
    name="Web || sparshktestmuai || TC-271",
    tc_id="TC-271",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"__cp_final": "true"},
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
    async with testmu.step('Navigate to https://anmolg-lt.github.io/New-Sample-To-Do/', instruction_id='a4ec039d-2326-4ee8-b893-2d112bb92443'):
        await page.goto("https://anmolg-lt.github.io/New-Sample-To-Do/")
    
    async with testmu.step('Typing "Read book" into the task input', instruction_id='1b1e7b8a-f3ef-4137-810b-3815fca3db0b'):
        element_0 = page.locator("internal:role=textbox[name=\"What needs to be done?\"i]")
        
        await element_0.click()
        await element_0.fill("Read book")
    
    async with testmu.step("Clicking Add to create the 'Read book' task", instruction_id='bb8bdd7f-059e-405e-b1fb-ea7f12b7e0a0'):
        _loc_1 = page.locator("internal:role=button[name=\"Add\"i]")
        
        await _loc_1.click()
    
    async with testmu.step("Clicking Delete to remove the 'Read book' task", instruction_id='4fcde6f2-fdf0-4cb9-80ca-59d5af9635e9'):
        _loc_2 = page.locator("internal:role=button[name=\"Delete\"i]")
        
        await _loc_2.click()
    
    async with testmu.step('Waiting briefly after deleting the task', instruction_id='5dd7d56f-e1e2-4eb0-8b5f-fac7cdf3535e'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: an empty-task state message is visible (e.g., “No items yet — add one above.”) | HINTS: in the main "All tasks" panel below the input fields Always answer true/false, nothing else.', instruction_id='86694e01-507f-4f0e-a72b-557ea7f76845'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: an empty-task state message is visible (e.g., \u201cNo items yet \u2014 add one above.\u201d) | HINTS: in the main \"All tasks\" panel below the input fields Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='3d9e715f-fee4-4249-9b60-16d8bbf859b5'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': "Add a task 'Read book'.\nClick the delete button for 'Read book'.\nDo not browse elsewhere."})


if __name__ == "__main__":
    testmu.run(test)