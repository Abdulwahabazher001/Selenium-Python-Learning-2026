from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options  # <--- 1. இதை புதுசா சேரு

import time

# --- LOGS மறைக்க இந்த செட்டிங்ஸ் போடு ---
edge_options = Options()
edge_options.add_argument("--log-level=3")  # 3னா வெறும் Fatal Error மட்டும் காட்டு
edge_options.add_experimental_option('excludeSwitches', ['enable-logging']) # தேவையில்லாத லாக்ஸ் வேணாம்
# ----------------------------------------

driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe"
service_obj = Service(driver_path)

# இங்க options=edge_options உள்ள சேர்க்கணும் 👇
driver = webdriver.Edge(service=service_obj, options=edge_options)

driver.get("file:///C:/Users/612898934/OneDrive%20-%20BT%20Plc/Documents/PJ%20Nayan/Modern/Beautify%20pc.html")
driver.maximize_window()

print("page title:", driver.title)

time.sleep(3)

# -----------------------------------------------------------
# 3. ஆட்டோமேஷன் லாஜிக் (Automation Logic)
# -----------------------------------------------------------

try:

    driver.find_element(By.CLASS_NAME, "toggle-client").click()
    print("Launched client view")

except Exception as e:
    print("unable to toggle client voew")

time.sleep(3)

try:
    driver.find_element(By.CLASS_NAME, "kutty-box").click()
    print("Launched roll out plan")

except Exception as e:
    print("unable to launch roll out modal")

    
time.sleep(3)