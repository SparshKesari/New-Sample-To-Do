import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="e3b0881c-c2c4-4271-8b69-6d9940ca8892",
    name="Web || sparshktestmuai || TC-293",
    tc_id="TC-293",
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
    async with testmu.step('Navigate to https://anmolg-lt.github.io/New-Sample-To-Do/', instruction_id='9d9bf3ee-d203-4663-b13d-5d655ba899eb'):
        await page.goto("https://anmolg-lt.github.io/New-Sample-To-Do/")
    
    async with testmu.step('Typing the new task text', instruction_id='e24b885b-ad9e-4411-804e-00eca0e75e08'):
        element_0 = page.locator("internal:role=textbox[name=\"What needs to be done?\"i]")
        
        await element_0.click()
        await element_0.fill("Expired undo task")
    
    async with testmu.step('Clicking Add to create the task', instruction_id='29bbbb35-737e-45c5-9965-d2085a496799'):
        _loc_1 = page.locator("internal:role=button[name=\"Add\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Deleting the task "Expired undo task"', instruction_id='4599aff2-8425-49d2-9702-5aee7898d09a'):
        _loc_2 = page.locator("internal:role=button[name=\"Delete\"i]")
        
        await _loc_2.click()
    
    async with testmu.step('Pausing briefly after deletion', instruction_id='0d8e296e-d1da-4b2d-aba1-2810dccfff2d'):
        await page.wait_for_timeout(100)
    
    async with testmu.step('Waiting 6 seconds without using Undo', instruction_id='8eaa4c1a-acd0-471f-ad39-fabdda81af91'):
        await page.wait_for_timeout(6000)
    
    async with testmu.step('PRIMARY: the empty-state message “No items yet — add one above.” is visible in the tasks list area | HINTS: below the “All tasks” heading Always answer true/false, nothing else.', instruction_id='d87214b6-fc3f-4beb-9b4e-84364f9d99a1'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the empty-state message \u201cNo items yet \u2014 add one above.\u201d is visible in the tasks list area | HINTS: below the \u201cAll tasks\u201d heading Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='96ad1145-cf33-4ed4-8258-3436208caa95'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': "Add a task 'Expired undo task'.\nDelete it.\nWait 6 seconds without clicking undo.\nDo not browse elsewhere."})


if __name__ == "__main__":
    testmu.run(test)