from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common import NoSuchElementException, ElementNotInteractableException, StaleElementReferenceException
from urllib3.exceptions import ProtocolError
import os
import time

date = '17/03/2026'
#date = '26/03/2026' # just for testing
times_to_ignore = ['', '09:15', '10:00', '10:15', '13:15', '12:30', '14:15', '16:30']

def get_time():
    return time.strftime("%a %H:%M:%S", time.localtime())

def run_driver(driver):
    while True:
        try:
            driver.get("https://tickets.sagradafamilia.org/en/1-individual/4375-sagrada-familia")
            driver.implicitly_wait(60)
            pre = driver.find_element(By.XPATH, f"//div[@data-date-id='{date}']")
            time.sleep(0.5)
            element = driver.find_element(By.XPATH, f"//div[@data-date-id='{date}']/div")
            class_ = element.get_attribute('class')
            assert 'disabled' not in class_
            if 'no-availability' in class_:
                pass # do nothing
            else:
                # print('class is', class_)
                element.click()
                times = driver.find_elements(By.CLASS_NAME, 'date')
                print(get_time(), f"found {len(times)} time{'s' if len(times) != 1 else ''}: {[t.text for t in times]}")
                for t in times:
                    if t.text in times_to_ignore:
                        print(get_time(), 'ignoring tickets at', t.text)
                    else:
                        print(t.text)
                        print(get_time(), 'buy a ticket right nowwwwww!!!!!!!!!')
                        os.system('say buy a ticket right nowwwww')
            time.sleep(30)
        except AssertionError:
            pass
        except StaleElementReferenceException:
            pass

def main():
    try:
        print(get_time(), 'starting up')
        driver = webdriver.Chrome()
        run_driver(driver)
    except NoSuchElementException:
        print(get_time(), 'no such element - restarting driver')
        driver.quit()
        main()
    except ProtocolError:
        print(get_time(), 'something networky happened')
        os.system('say something networky happened')
        driver.quit()

if __name__ == '__main__':
    main()
