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

# Step 1: Page la irukura ELLA checkboxes-ayum pudikuradhu (Plural 'elements' mukkiyam)
potti = driver.find_elements(By.XPATH, "(//input[@type='checkbox'])")

print("Total Checkboxes:", len(potti)) # Evlo iruku nu count panrom
count = len(potti)
j=0

while j < count:
        potti[j].click()
        time.sleep(1)
        j = j+1
print("Ellam pottium Click aachu using while loop!")

# Step 2: For Loop use panni onnu onna click panrom
for porul in potti:
    porul.click()  # Ovvoru box-ayum click pannum
    time.sleep(1) # Unaku kannula theriya wait panren

print("Ellame Click aachu using for loop!")



radio = driver.find_elements(By.XPATH, "//input[@name='radioButton']")
count = len(radio) # Total evlo iruku? (Eg: 3)
i = 0 # Start from 0

while i < count:
    radio[i].click() # List la irundhu 'i' avathu item-a edu
    time.sleep(1)
    i = i + 1 # Adutha number ku po

print("ellam radio pottium clicked")

# Ore line-la ella radio button-ayum click panrom
[button.click() for button in radio]


driver.quit()