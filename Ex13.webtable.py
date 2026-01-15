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

driver.get("https://rahulshettyacademy.com/AutomationPractice/")

time.sleep(2)
# JavaScript Executor (Scroll panradhuku)
driver.execute_script("window.scrollBy(0, 500)")

# Step 1: Table la irukura 'Price' column values-a mattum edukkurom
# (Inga xpath mukkiyam: tr means row, td[3] means 3rd column which is Price)
prices = driver.find_elements(By.XPATH, "//table[@name='courses']//tr/td[3]")

total = 0

# Step 2: Loop panni add panrom
for price in prices:
    print(price.text) # Just print panni paaru
    total = total + int(price.text) # Text-a number-a maathi add panrom

print("Calculated Total:", total)

'''
# Step 3: Site la avanga kuduthuruka Total-a edukkurom
# (Avanga 'Total Amount Collected: 296' nu text vachurpanga)
actual_text = driver.find_element(By.CLASS_NAME, "totalAmount").text
expected_total = int(actual_text.split(": ")[1]) # "296" a mattum தனiya edukrom

# Step 4: Validate
if total == expected_total:
    print("Super! Calculation Match Aachu.")
else:
    print("Mismatch! Namma Total:", total, "Avanga Total:", expected_total)
'''
driver.quit()