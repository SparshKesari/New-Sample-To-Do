import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="0da80e7d-ded3-4dcd-a169-1bfe13eb02d4",
    name="Web || sparshktestmuai || TC-273",
    tc_id="TC-273",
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
    async with testmu.step('Navigate to https://anmolg-lt.github.io/New-Sample-To-Do/', instruction_id='aede524b-ec9f-4bdb-b24e-f82566326397'):
        await page.goto("https://anmolg-lt.github.io/New-Sample-To-Do/")
    
    async with testmu.step('Typing the new task name into the task input', instruction_id='bc379681-f2e7-4e43-9830-82d0c14e93aa'):
        element_0 = page.locator("internal:role=textbox[name=\"What needs to be done?\"i]")
        
        await element_0.click()
        await element_0.fill("Walk the dog")
    
    async with testmu.step("Clicking Add to create the 'Walk the dog' task", instruction_id='1685adff-4efe-42af-ac5c-8ef831c490b1'):
        _loc_1 = page.locator("internal:role=button[name=\"Add\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Clicking the checkbox next to "Walk the dog"', instruction_id='5085e5dc-cdd2-4bcb-b5db-6f8a74ec4025'):
        _loc_2 = page.locator("internal:role=checkbox[name=\"Mark \\\"Walk the dog\\\" complete\"i]")
        
        await _loc_2.click()
    
    async with testmu.step('Waiting briefly after checking the task', instruction_id='731a2db0-70db-4ba8-b28a-cbef71994f6c'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: the task "Walk the dog" shows a checked/completed checkbox | HINTS: in the All tasks list row for "Walk the dog" Always answer true/false, nothing else.', instruction_id='b027e100-639b-4df9-90e1-df451a253ce6'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the task \"Walk the dog\" shows a checked/completed checkbox | HINTS: in the All tasks list row for \"Walk the dog\" Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='395f57ad-000c-4fa9-bcf4-971ce8013d28'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': "Add a task 'Walk the dog'.\nClick the checkbox next to 'Walk the dog'.\nDo not browse elsewhere."})


if __name__ == "__main__":
    testmu.run(test)