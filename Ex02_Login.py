from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options  # Pudhu Import (Options)
import time

# --- SILENT MODE SETUP ---
edge_options = Options()
# 1. DevTools satham vara kudadhu
edge_options.add_experimental_option('excludeSwitches', ['enable-logging'])
# 2. Browser internal error vara kudadhu (Only Fatal errors)
edge_options.add_argument("--log-level=3")

# --- DRIVER SETUP ---
driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe"
service_obj = Service(driver_path)
# Inga options-a pass panrom
driver = webdriver.Edge(service=service_obj, options=edge_options)

# --- TEST START ---
print("------------------------------------------------")
print("🚀 Test Started: Browser Opening...")
driver.get("http://10.50.126.233:61023/ORSimulator/#/")
driver.maximize_window()

# Login Process
driver.find_element(By.ID, "mat-input-0").send_keys("abdulwahab.azher@bt.com")
driver.find_element(By.ID, "mat-input-1").send_keys("CARENSEV@0110")
driver.find_element(By.XPATH, "//span[text()='Login']").click()

# --- CHANGE IS HERE ---
print("⏳ Waiting for page to load...")
time.sleep(5)  # 2 seconds pathala, so 5 seconds kudukrom

# Debugging: Unmai theriya idhai print panrom
actual_url = driver.current_url
print("🔍 Driver paakura URL:", actual_url)

if "ORSimulator" in actual_url:
    print("✅ Machi! Login Success!")
else:
    print("❌ Login Failed! URL innum maarala.")
    
driver.quit()