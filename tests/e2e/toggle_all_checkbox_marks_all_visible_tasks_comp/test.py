import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="70afcee6-2be3-4f7b-8848-7d6a8f886982",
    name="Web || sparshktestmuai || TC-274",
    tc_id="TC-274",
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
    async with testmu.step('Navigate to https://anmolg-lt.github.io/New-Sample-To-Do/', instruction_id='d5556074-7885-445a-980e-5ad50426f5ae'):
        await page.goto("https://anmolg-lt.github.io/New-Sample-To-Do/")
    
    async with testmu.step('Typing Task A into the new task field', instruction_id='0e401ddc-4b76-4e4b-9543-9ab40a7a7a8d'):
        element_0 = page.locator("internal:role=textbox[name=\"What needs to be done?\"i]")
        
        await element_0.click()
        await element_0.fill("Task A")
    
    async with testmu.step('Clicking Add to add Task A', instruction_id='281113b9-808b-4fff-9a8c-7e34cfdb5a85'):
        _loc_1 = page.locator("internal:role=button[name=\"Add\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Typing Task B into the new task field', instruction_id='cbefea43-e57b-4446-958e-63899b16ee74'):
        element_1 = page.locator("internal:role=textbox[name=\"What needs to be done?\"i]")
        
        await element_1.click()
        await element_1.fill("Task B")
    
    async with testmu.step('Clicking Add to add Task B to the list', instruction_id='21077b3b-a61c-4487-9e32-f756446ddf3f'):
        _loc_2 = page.locator("internal:role=button[name=\"Add\"i]")
        
        await _loc_2.click()
    
    async with testmu.step('Typing Task C into the task input', instruction_id='74c93e61-e00c-45c3-8f4c-429de8150dec'):
        element_2 = page.locator("internal:role=textbox[name=\"What needs to be done?\"i]")
        
        await element_2.click()
        await element_2.fill("Task C")
    
    async with testmu.step('Clicking Add to add Task C', instruction_id='80486011-99dd-4c19-ac5c-3385a7e94bbd'):
        _loc_3 = page.locator("internal:role=button[name=\"Add\"i]")
        
        await _loc_3.click()
    
    async with testmu.step('Clicking the toggle-all checkbox', instruction_id='3db05f7c-57ad-4777-8205-64fc3137ea30'):
        _loc_4 = page.locator("internal:role=checkbox[name=\"Toggle all visible tasks\"i]")
        
        await _loc_4.click()
    
    async with testmu.step('PRIMARY: the “Mark all as active” toggle-all checkbox is checked | HINTS: above the task list in the All tasks panel Always answer true/false, nothing else.', instruction_id='9ab1ac0c-9392-4678-8ffe-ffdc1889c4fb'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: the \u201cMark all as active\u201d toggle-all checkbox is checked | HINTS: above the task list in the All tasks panel Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='5dcf73f0-b6f6-4fe6-bfb8-171596ebe25d'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': "Add task 'Task A'.\nAdd task 'Task B'.\nAdd task 'Task C'.\nClick the toggle-all checkbox in the list header.\nDo not browse elsewhere."})


if __name__ == "__main__":
    testmu.run(test)