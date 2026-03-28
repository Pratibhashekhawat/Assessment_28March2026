from time import sleep
from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

o=ChromeOptions()
o.add_experimental_option("detach", True)
driver=Chrome(options=o)
#opening the url
driver.get("https://www.shoppersstack.com/")
#maximizing the window
driver.maximize_window()
driver.implicitly_wait(100)

#locating the iphone
driver.find_element(By.XPATH,"//img[@alt='iphone']").click()
ele= driver.find_element(By.ID,"Check Delivery")
actions = ActionChains(driver)
#scolling till pin code
actions.scroll_to_element(ele).perform()
#entering the pin code
ele.send_keys("302012")
#explicit wait till the check button is visible
wait=WebDriverWait(driver, 10)
wait.until(EC.element_to_be_clickable((By.XPATH,"//button[.='Check']"))).click()

driver.quit()









