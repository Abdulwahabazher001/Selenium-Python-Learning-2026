from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
import time

# --- SILENT MODE SETUP ---
edge_options = Options()
edge_options.add_experimental_option('excludeSwitches', ['enable-logging'])
edge_options.add_argument("--log-level=3")

driver_path = r"C:\Users\612898934\OneDrive - BT Plc\Documents\Drivers\msedgedriver.exe"
service_obj = Service(driver_path)
driver = webdriver.Edge(service=service_obj, options=edge_options)

print("🚀 Opening Site...")
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

# --- WINDOW SIZE FIX ---
# Full screen-ku bathila, window mode (Width: 1000, Height: 800)
# Ippo ungaluku pinadi terminal output-um theriyum.
driver.set_window_size(1000, 800)

# 3. Scroll Down to find the Frame
# (Javascript use panni keela scroll panrom)
driver.execute_script("window.scrollBy(0, 1000)")
print("📜 Scrolled down to Frame area")

# --- STEP 4: SWITCH TO FRAME ---
# Frame oda ID: "courses-iframe"
driver.switch_to.frame("courses-iframe")
print("🔀 Switched INSIDE the Frame!")

# --- STEP 5: WORK INSIDE FRAME ---
# Ippo namma focus frame kulla iruku. Anga irukra "Mentorship" link-a click panrom.
mentorship_link = driver.find_element(By.LINK_TEXT, "Mentorship")
mentorship_link.click()
print("✅ Clicked 'Mentorship' link inside the frame")
time.sleep(2)
# --- STEP 6: SWITCH BACK TO MAIN PAGE ---
# Frame vela mudinjadhum, veliya varanum. Illana main page elements work aagadhu.
driver.switch_to.default_content()
print("🔙 Came back to Main Page (Outside Frame)")

# Wait & Close
time.sleep(5)
driver.quit()
print("🎉 Exercise 6 Finished Successfully!")