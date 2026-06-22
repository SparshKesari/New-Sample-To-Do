import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="f263e101-4550-45d9-bf50-9a1a8009befb",
    name="Web || sparshktestmuai || TC-286",
    tc_id="TC-286",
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
    async with testmu.step('Navigate to https://anmolg-lt.github.io/New-Sample-To-Do/', instruction_id='1f5d34f2-faf4-4b1f-a5d6-13fbb171ebc1'):
        await page.goto("https://anmolg-lt.github.io/New-Sample-To-Do/")
    
    async with testmu.step('Clicking Forms in the navigation', instruction_id='0eb2ae7d-4e02-465b-b934-3e6dabb16a27'):
        _loc_1 = page.locator("internal:role=button[name=\"Forms\"i]")
        
        await _loc_1.click()
    
    async with testmu.step('Clicking + New form', instruction_id='b2702289-f0f8-423a-913d-74c6dde255cc'):
        _loc_2 = page.locator("internal:role=button[name=\"+ New form\"i]")
        
        await _loc_2.click()
    
    async with testmu.step('Typing the name into the Name field', instruction_id='19548dea-14e8-4ccc-a593-14d6928b5378'):
        element_0 = page.locator("internal:role=textbox[name=\"Name\"i]")
        variable_value_1 = var('{{global.name}}')
        
        await element_0.click()
        await element_0.fill(variable_value_1)
    
    async with testmu.step('Clicking Save form', instruction_id='8e6da3a7-e318-4168-a48d-22850e98f49b'):
        _loc_3 = page.locator("internal:role=button[name=\"Save form\"i]")
        
        await _loc_3.click()
    
    async with testmu.step('Waiting briefly on the saved form details view', instruction_id='e8bf34f0-f8a6-477b-9bcb-16e7ffd2ccbe'):
        await page.wait_for_timeout(500)
    
    async with testmu.step('PRIMARY: a saved form details card is visible with an "Edit" button | HINTS: center panel Always answer true/false, nothing else.', instruction_id='a704f741-4911-43cb-b2c8-376dd3fca21f'):
        set_var('__cp_final', await testmu.vision_query(page, "PRIMARY: a saved form details card is visible with an \"Edit\" button | HINTS: center panel Always answer true/false, nothing else.", ""))
    
    async with testmu.step('Assertion check', instruction_id='00c32861-544a-4b45-a428-a1b9f4697afa'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'Final verification — confirm the objective is fully achieved', 'passed': True, 'operator': 'equals', 'transforms': [], 'expected': 'true', 'extracted_value': '{{__cp_final}}', 'store_key': '__cp_final', 'variable_refs': {'{{__cp_final}}': 'true'}}], 'sub_checks': [{'description': 'Final verification — confirm the objective is fully achieved', 'store_key': '__cp_final', 'expected_value': 'true', 'extracted_value': '{{__cp_final}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': "Click 'Forms' in the nav.\nClick '+ New form'.\nFill in the Name field with '{{global.name}}'.\nLeave Age, City, and Email empty.\nClick 'Save form'.\nDo not browse elsewhere."})


if __name__ == "__main__":
    testmu.run(test)