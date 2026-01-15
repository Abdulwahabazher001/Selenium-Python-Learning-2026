import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import Select # Dropdown ku

# --- LEVEL 1: SETUP & CONFIG ---
edge_options = Options()
edge_options.add_argument("--log-level=3")
edge_options.add_experimental_option('excludeSwitches', ['enable-logging'])

driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe"
service_obj = Service(driver_path)
driver = webdriver.Edge(service=service_obj, options=edge_options)
driver.maximize_window()

# LEVEL 4: IMPLICIT WAIT (Global Safety)
driver.implicitly_wait(5)
try:
    # ======================================================
    # LEVEL 2 & 3: LOCATORS & INPUTS (Login Flow)
    # ======================================================
    '''
    print("--- STEP 1: Login Flow (Inputs) ---")
    driver.get("https://the-internet.herokuapp.com/login")

    # Finding Elements using ID (Level 2) and Sending Keys (Level 3)
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.NAME, "password").send_keys("SuperSecretPassword!")
    
    # Clicking Login using CSS Selector (Level 2)
    driver.find_element(By.CSS_SELECTOR, "button.radius").click()
    print("Login credentials entered and clicked...")

    # ======================================================
    # LEVEL 4: SYNC SPECIALIST (Explicit Wait)
    # ======================================================
    print("--- STEP 2: Verifying Login (Explicit Wait) ---")
    
    # Wait until the 'success' message is visible
    wait = WebDriverWait(driver, 10)
    success_msg = wait.until(EC.visibility_of_element_located((By.ID, "flash")))
    
    print(f"Login Success! Message: {success_msg.text.strip()}")
    time.sleep(2)
'''
    # ======================================================
    # LEVEL 3: INTERACTION NINJA (Dropdowns)
    # ======================================================
    print("\n--- STEP 3: Dropdown Handling ---")
    driver.get("https://the-internet.herokuapp.com/dropdown")

    dropdown_ele = driver.find_element(By.TAG_NAME, "select")
    select_obj = Select(dropdown_ele)
    
    # Selecting by Visible Text
    select_obj.select_by_visible_text("Option 1")
    print("Dropdown 'Option 1' selected.")
    time.sleep(2)

    print("\n--- dropdown handling with values")
    driver.get("https://the-internet.herokuapp.com/dropdown")

    dd = driver.find_element(By.CSS_SELECTOR, "select#dropdown")
    select_obj = Select(dd)
    select_obj.select_by_value("2")
    time.sleep(2)
    print("Dropdown 'Option 2' selected.")

    print("\n -- Dropdown index testing")
    driver.get("https://the-internet.herokuapp.com/dropdown")
    index = driver.find_element(By.ID, "dropdown")
    select_ind = Select(index)
    select_ind.select_by_index(0)
    time.sleep(2)
    print("Dropdown 'Option 1' selected.")





    # ======================================================
    # LEVEL 3: CHECKBOXES (Tick & Untick)
    # ======================================================
    print("\n--- STEP 4: Checkbox Handling ---")
    driver.get("https://the-internet.herokuapp.com/checkboxes")

    # Checkbox 1-a kandu pidikirom (XPath)
    checkbox1 = driver.find_element(By.XPATH, "(//input[@type='checkbox'])[2]")

    # Logic: Already tick aagi iruka? Illana Tick pannu.
    if not checkbox1.is_selected():
        checkbox1.click()
        print("Checkbox 2 was empty, now TICKED.")
    else:
        print("Checkbox 2 is already ticked.")

    time.sleep(2)

except Exception as e:
    print(f"Error Machi: {e}")

finally:
    print("\nAll Levels 1-4 Demonstrated Successfully!")
    time.sleep(3)
    driver.quit()