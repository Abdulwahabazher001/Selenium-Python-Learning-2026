from selenium.webdriver.common.by import By

class GooglePage:
    
    # 1. Constructor: Driver-a test kitta irundhu vangikukum
    def __init__(self, driver):
        self.driver = driver

    # 2. Locators (Inga dhaan elements-a define panrom)
    # Google Search Box (TextArea)
    search_box = (By.NAME, "q") 

    # 3. Actions (Adha vachu enna pannanum?)
    def get_search_box(self):
        # * kuri potta, adhu tuple-a pirichu edukkum
        return self.driver.find_element(*GooglePage.search_box)
    
    def do_search(self, text):
        self.get_search_box().send_keys(text)