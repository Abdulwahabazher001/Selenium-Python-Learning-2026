from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import time

# --- SILENT MODE SETUP ---
edge_options = Options()
edge_options.add_experimental_option('excludeSwitches', ['enable-logging'])
edge_options.add_argument("--log-level=3")

# 1. Setup Driver
driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe"
service_obj = Service(driver_path)
driver = webdriver.Edge(service=service_obj, options=edge_options)

# 2. Open Site
print("🚀 Opening Practice Site...")
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

'''
# --- SCENARIO 1: SIMPLE ALERT (Only OK button) ---
name = "Azher"
# 1. Type Name in the box
driver.find_element(By.ID, "name").send_keys(name)
# 2. Click 'Alert' Button
driver.find_element(By.ID, "alertbtn").click()

time.sleep(3)
# 3. SWITCH TO ALERT (Mukkiyamaana Step)
alert = driver.switch_to.alert

# 4. Grab Text & Click OK
print("Alert says:", alert.text)
alert.accept()  # accept() na OK kudukradhu
print("✅ Simple Alert Handled (OK Clicked)")
time.sleep(3)

# --- SCENARIO 2: CONFIRM ALERT (OK & Cancel buttons) ---
# 1. Type Name again
driver.find_element(By.ID, "name").send_keys(name)
# 2. Click 'Confirm' Button
driver.find_element(By.ID, "confirmbtn").click()
time.sleep(3)
# 3. Switch
alert = driver.switch_to.alert

# 4. Click Cancel (Dismiss)
print("Confirm Alert says:", alert.text)
alert.dismiss() # dismiss() na Cancel kudukradhu
time.sleep(3)
print("✅ Confirm Alert Handled (Cancel Clicked)")

# Wait & Close
time.sleep(3)
driver.quit()
print("🎉 Exercise 4 Finished!")'''

driver.find_element(By.ID,"name").send_keys("AZHER")
time.sleep(2)
driver.find_element(By.ID, "alertbtn").click()
time.sleep(2)

alert = driver.switch_to.alert
alert.accept()

print("Alert accept paniyachu machi")

#dismiss panlama

driver.find_element(By.ID,"name").send_keys("AZHER")
time.sleep(2)
driver.find_element(By.ID, "confirmbtn").click()

alert.dismiss()
print("Alert dismiss paniyachu machi")

