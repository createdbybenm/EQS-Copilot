from app.driver import switch_to_edit_tab

selectors = {
    "none": "",
    "H1": '[aria-label="Heading 1"]',
    "H2": '[aria-label="Heading 2"]',
    "H3": '[aria-label="Heading 3"]'
}

def toggle_heading(driver, heading):
    if switch_to_edit_tab(driver):
        selector = selectors[heading]
        driver.execute_script("""
            temp_btn = document.querySelector(arguments[0]);
            temp_btn.click();
            temp_btn = null;
        """, selector)
        print(f"✅{heading} clicked.")

def toggle_heading_mode(driver, mode):
    if switch_to_edit_tab(driver):
        selector = selectors[mode]
        driver.execute_script("""
            const iframe = document.querySelector('.tox-edit-area__iframe');
            const iframeDoc = iframe.contentDocument;
            window.btn = document.querySelector(arguments[0]);
            window.listener = iframeDoc.body.addEventListener('click', (event) => {
                if(window.btn != null)
                    window.btn.click();
            });
        """, selector)
        print(f"✅Mouse listener set for {mode}")
