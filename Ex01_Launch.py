from selenium import webdriver
from selenium.webdriver.edge.service import Service 
import time

# 1. Setup Driver Path (Neenga save panna idam)
# NOTE: Path-la 'r' podanum munnadi
driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe" 

# 2. Connect Driver to Service
service_obj = Service(driver_path)

# 3. Start Edge Browser 
driver = webdriver.Edge(service=service_obj)

# 4. Open Google
driver.get("https://www.google.com")
#driver.maximize_window()

print("Page Title:", driver.title)

time.sleep(5)
driver.quit()