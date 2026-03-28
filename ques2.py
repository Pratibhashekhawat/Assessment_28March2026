from time import sleep


from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

o=ChromeOptions()
#holding the screen
o.add_experimental_option("detach", True)
driver=Chrome(options=o)
#opening the url
driver.get("https://www.myntra.com")
#maximixing the window
driver.maximize_window()
driver.implicitly_wait(10)
ele=driver.find_element(By.XPATH,"(//a[@class='desktop-main'])[6]")
actions = ActionChains(driver)
#hovering over the genz section
actions.move_to_element(ele).perform()
sleep(2)
driver.find_element(By.LINK_TEXT,"Jackets Under ₹899").click()
#for brand
driver.find_element(By.XPATH,"(//div[@class='common-checkboxIndicator'])[12]").click()
sleep(2)
#for colour
driver.find_element(By.XPATH,"(//div[@class='common-checkboxIndicator'])[21]").click()
sleep(2)
#for selecting the product
driver.find_element(By.XPATH,"(//div[@class='product-imageSliderContainer'])").click()
#switch to new window
driver.switch_to.window(driver.window_handles[1])

#for size
driver.find_element(By.XPATH,"(//button[@class='size-buttons-size-button size-buttons-size-button-default'])").click()
#for add to bag
driver.find_element(By.XPATH,"//span[@class='myntraweb-sprite pdp-whiteBag sprites-whiteBag pdp-flex pdp-center']").click()
driver.quit()

