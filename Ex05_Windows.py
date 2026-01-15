from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import time

edge_options = Options()
edge_options.add_experimental_option('excludeSwitches', ['enable-logging'])
edge_options.add_argument("--log-level=3")

driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe"
service_obj = Service(driver_path)
driver = webdriver.Edge(service=service_obj, options=edge_options)

print("🚀 Opening Practice Site (Parent Window)...")
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

# Open New Tab
driver.find_element(By.ID, "opentab").click()
print("✅ Clicked 'Open Tab'")

# GET WINDOW HANDLES
windows = driver.window_handles 

# SWITCH TO CHILD
driver.switch_to.window(windows[1])
print("🔀 Switched to Child Window!")
time.sleep(3)

# VERIFY (Using Title & URL)
print("Child Page Title:", driver.title)
print("Child Page URL:", driver.current_url) # Idhu dhaan change

if "qaclickacademy" in driver.current_url:
    print("✅ Verification Success: We are in the new tab!")
time.sleep(3)

# SWITCH BACK TO PARENT
driver.switch_to.window(windows[0])
print("🔙 Back to Parent Window!")
print("Parent Page Title:", driver.title)
time.sleep(3)

# SWITCH TO CHILD
driver.switch_to.window(windows[1])
print("🔀 Switched to Child Window!")

time.sleep(3)
driver.quit()
print("🎉 Exercise 5 Completed!")