# End-to-end UI tests

Automated end-to-end tests for this app's UI. Each test was generated from the live application and verified against it in a real browser before being committed, so every test exercises a behavior that genuinely works.

## Tests
- `add_a_new_to_do_task_happy_path/` — Add a new to-do task (happy path)
- `toggle_a_task_from_active_to_completed/` — Toggle a task from active to completed
- `delete_a_task_and_verify_undo_toast_appears/` — Delete a task and verify undo toast appears
- `toggle_all_checkbox_marks_all_visible_tasks_comp/` — Toggle-all checkbox marks all visible tasks completed
- `navigate_to_forms_route_via_nav_button/` — Navigate to Forms route via nav button
- `submit_new_form_entry_with_only_required_name_fi/` — Submit new form entry with only required Name field
- `undo_toast_auto_dismisses_after_5_seconds_withou/` — Undo toast auto-dismisses after 5 seconds without restoring item

## How to run
Each test lives in its own folder with a `requirements.txt`.

**Run a test:**
```bash
cd tests/e2e/<test-name>
pip install -r requirements.txt
playwright install chromium
python test.py
```
