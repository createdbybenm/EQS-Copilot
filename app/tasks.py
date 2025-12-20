from app.driver import switch_to_edit_tab
from app.state import anchor_index
from app.utils import load_injections

# selectors = {
#     "none": "",
#     "H1": '[aria-label="Heading 1"]',
#     "H2": '[aria-label="Heading 2"]',
#     "H3": '[aria-label="Heading 3"]',
#     "Anchor": '[aria-label="Anchor"]',
# }

def toggle_heading(driver, level):
    if switch_to_edit_tab(driver):
        driver.execute_script("""
            window.EditorAutomation.setMode(null);
            window.EditorAutomation.actions.setHeading(arguments[0]);
        """, level)
        print(f"✅Heading level {level} clicked.")

def toggle_heading_mode(driver, level):
    if switch_to_edit_tab(driver):
        driver.execute_script("""
            window.EditorAutomation.setMode(arguments[0], arguments[1]);
        """, "heading", level)
        print(f"✅Mouse listener set for heading level {level}")

def add_anchor(driver):
    driver.execute_script("""
        window.EditorAutomation.setMode(null);
        window.EditorAutomation.actions.insertAnchor();
    """)

def toggle_anchor_mode(driver):
    if switch_to_edit_tab(driver):
        driver.execute_script("""
            window.EditorAutomation.setMode("anchor");
        """)
        print(f"✅Anchor mode activated.")