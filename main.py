from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# open cookie website on chrome
chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_option)
driver.get("https://orteil.dashnet.org/experiments/cookie/")
cookie = driver.find_element(By.ID, "cookie")

# click cookie and buy items for 5 minutes
current_time = time.time()
time_out = 300 + current_time # 5 minutes

while current_time < time_out:
    cookie.click()
    current_time = time.time()
    if current_time % 5 < 0.1:  # every 5 seconds
        try:
            # get all items that are not grayed out and buy the most expensive one
            items = driver.find_elements(By.CSS_SELECTOR, "#store div")
            affordable_items = [item for item in items if item.get_attribute("class") != "grayed"]
            if affordable_items:
                affordable_items[-1].click()    # buy the most expensive affordable item
        except Exception as e:
            print(f"Error while buying items: {e}")

# after 5 minutes, get cookies per second
cps = driver.find_element(By.ID, "cps").text
print(cps)
driver.quit()