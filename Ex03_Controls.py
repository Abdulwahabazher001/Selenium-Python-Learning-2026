from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options  # Pudhu Import (Options)
from selenium.webdriver.support.ui import Select # MUKKIYAM: Dropdown ku idhu thevai
import time

# --- SILENT MODE SETUP ---
edge_options = Options()
# 1. DevTools satham vara kudadhu
edge_options.add_experimental_option('excludeSwitches', ['enable-logging'])
# 2. Browser internal error vara kudadhu (Only Fatal errors)
edge_options.add_argument("--log-level=3")

# 1. Setup Driver
driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe"
service_obj = Service(driver_path)
driver = webdriver.Edge(service=service_obj, options=edge_options)

# 2. Open Rahul Shetty Practice Site (Idhu nalla practice site)
print("🚀 Opening Practice Site...")
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

# --- STEP 1: RADIO BUTTON ---
# (Andha round button-a click panrom)
# Inspect panni paatha value="radio2" nu irukum.
radio_btn = driver.find_element(By.XPATH, "(//input[@name='radioButton'])[3]")
radio_btn.click()
print("✅ Radio Button 3 Selected")

time.sleep(4)

# --- STEP 2: STATIC DROPDOWN ---
# (Dropdown-a handle panna 'Select' class use pannanum)
# 1. Modhalla dropdown box-a kandupidi
dropdown_element = driver.find_element(By.ID, "dropdown-class-example")

# 2. Adha Select class kulla podu
sel = Select(dropdown_element)

# 3. Text vechu select pannu (Option 2 nu irukara option-a select pannu)
sel.select_by_visible_text("Option2")
print("✅ Dropdown Option 2 Selected")

time.sleep(4)
# --- STEP 3: CHECKBOX ---
# (Tick box-a click panrom)
checkbox = driver.find_element(By.ID, "checkBoxOption1")
checkbox.click()
# Checkbox tick aayiducha nu check panna:
if checkbox.is_selected():
    print("✅ Checkbox 1 is Ticked Successfully!")

# Wait & Close
time.sleep(4)
driver.quit()
print("🎉 Test Completed!")