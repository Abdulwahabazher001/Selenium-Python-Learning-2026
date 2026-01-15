from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time

driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe"

service_obj = Service(driver_path)
driver = webdriver.Edge(service=service_obj)

driver.get("http://10.50.126.240:61012/blazetesthub/#/")


driver.maximize_window()

print("page title:",driver.title)

time.sleep(3)

driver.find_element (By.ID,"mat-input-0").send_keys("abdulwahab.azher@bt.com")
print("Entered your email address")

driver.find_element (By.ID, "mat-input-1").send_keys("CARENSEV@0110")
print("Entered your password")

driver.find_element(By.XPATH, "//span[text()='Login']").click()
print("Clicked login button")

time.sleep(4)

#windows = driver.window_handles

#driver.switch_to.window(windows[0])

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
print("automation url launched")

driver.find_element(By.XPATH, "(//input[@name='radioButton'])[1]").click()
print("clicked radio button")


time.sleep(4)