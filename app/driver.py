from app.utils import load_config, load_injections
from app.config import DEFAULT_DRIVER_PATH, DEFAULT_BRAVE_PATH, DEFAULT_BRAVE_OPTIONS_PATH
from selenium import webdriver
# # from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

config = load_config()

# # driver_path = config.get("chrome_driver_path", DEFAULT_DRIVER_PATH)
brave_path = config.get("brave_path", DEFAULT_BRAVE_PATH)
profile_path = config.get("brave_options_path", DEFAULT_BRAVE_OPTIONS_PATH)

# service = Service(driver_path)

def get_driver():
    options = Options()
    options.binary_location = brave_path
    options.add_argument(profile_path)
    options.add_argument("--profile-directory=Default")
    driver = webdriver.Chrome(options=options)
    return driver

def switch_to_edit_tab(driver):
    if not driver:
        print("ERROR: Driver not initialized.")
        return False

    if "edit-html" not in driver.current_url:
        for tab in driver.window_handles:
            driver.switch_to.window(tab)
            if "edit-html" in driver.current_url:
                print("✅Switched to edit page")
                WebDriverWait(driver, 10).until(
                    lambda d: d.execute_script("return window.tinymce && tinymce.activeEditor !== null;")
                )
                driver.execute_script(load_injections())
                driver.execute_script("""
                        window.EditorAutomation.init();
                    """)
                return True
        print("ERROR: No edit page open.")
        return False
    return True
