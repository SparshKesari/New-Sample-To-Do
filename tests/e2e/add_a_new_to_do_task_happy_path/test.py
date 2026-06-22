import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="ed848b08-9abe-4317-ab45-510ac2da822d",
    name="Web || sparshktestmuai || TC-272",
    tc_id="TC-272",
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
    async with testmu.step('Navigate to https://anmolg-lt.github.io/New-Sample-To-Do/', instruction_id='5a3d7462-e824-4e85-b286-88c2a9e877f3'):
        await page.goto("https://anmolg-lt.github.io/New-Sample-To-Do/")
    
    async with testmu.step('Typing "Buy groceries" into the task input', instruction_id='6700567e-797b-46ee-a841-b1e8ba8e1381'):
        element_0 = page.locator("internal:role=textbox[name=\"What needs to be done?\"i]")
        
        await element_0.click()
        await element_0.fill("Buy groceries")
    
    async with testmu.step('Pausing briefly before submitting the new task', instruction_id='522f87a5-1d57-4551-8067-8e2cf298d813'):
        await page.wait_for_timeout(1000)
    
    async with testmu.step('Clicking the Add button to submit the new task', instruction_id='6d2d2e54-9904-425e-9753-6ceed056a841'):
        _loc_1 = page.locator("internal:role=button[name=\"Add\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Waiting briefly after adding the task', instruction_id='9e222a8f-cb1e-4c70-9241-8b9f6e49c491'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: a to-do list item labeled "Buy groceries" is visible | HINTS: under the "All tasks" list Always answer true/false, nothing else.', instruction_id='0359ae27-9458-470a-a5fb-b40a605b2e79'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a to-do list item labeled \"Buy groceries\" is visible | HINTS: under the \"All tasks\" list Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='1a1e2afd-54fd-492b-a0e3-402a09e22ac2'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': "In the task input field type 'Buy groceries', then submit the form by pressing Enter or clicking the add button.\nDo not browse elsewhere."})


if __name__ == "__main__":
    testmu.run(test)