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
driver.get("https://www.google.com")

# Edhachum thappa "assert" panni paaru (Interview la Fail aana epdi handle pannuvanu kepanga)
expected_title = "Yahoo" 
actual_title = driver.title

# Idhu Fail aagum, aana idhu dhan "Validation"
if actual_title == expected_title:
    print("Test Pass")
else:
    print("Test Fail: Google open aachu aana namma Yahoo edhirpathom")