from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from contextlib import closing
import time


def task_1():
    print("\nЗавдання 1: Збір посилань")

    with closing(webdriver.Chrome()) as driver:
        print("Відкриваємо тестовий сайт")
        driver.get("https://the-internet.herokuapp.com/")
        driver.implicitly_wait(3)

        print("Шукаємо всі посилання")
        elements = driver.find_elements(by=By.TAG_NAME, value="a")

        print("Виводимо результати:")
        for element in elements:
            name = element.text
            link = element.get_attribute("href")
            if name:
                print(f"{name} - {link}")

    print("Завдання 1 виконано.")


def task_2():
    print("\n--- Завдання 2: Drag-and-Drop ---")

    with closing(webdriver.Chrome()) as driver:
        print("Відкриваємо тестовий сайт drag_and_drop")
        driver.get("https://the-internet.herokuapp.com/drag_and_drop")
        driver.implicitly_wait(3)

        print("Знаходимо елемент A та елемент B ")
        source_element = driver.find_element(by=By.ID, value="column-a")
        target_element = driver.find_element(by=By.ID, value="column-b")

        time.sleep(2)

        print("Виконуємо дію Drag-and-Drop")
        actions = ActionChains(driver)

        actions.drag_and_drop(source_element, target_element).perform()

        time.sleep(3)

    print("Завдання 2 виконано. З'єднання закрито.")

if __name__ == "__main__":
    task_1()
    task_2()