from datetime import datetime
import logging
from selenium.webdriver.common.by import By


def get_products(driver):
    products = []

    cards = driver.find_elements(By.CSS_SELECTOR, ".poly-card")

    for card in cards:
        try:
            link_element = card.find_element(By.CSS_SELECTOR, "a.poly-component__title")

            title = link_element.text
            link = link_element.get_attribute("href")

            if "mercadolivre.com.br" in link and "click1" in link:
                if "item_id%3A" in link:
                    link = link.split("item_id%3A")[1].split("#")[0]
                    link = f"https://produto.mercadolivre.com.br/{link[:3]}-{link[3:]}"

            price_whole = card.find_element(By.CSS_SELECTOR, ".andes-money-amount__fraction").text

            try:
                cents = card.find_element(By.CSS_SELECTOR, ".andes-money-amount__cents").text
                price = f"{price_whole},{cents}"
            except:
                price = (price_whole)

            date = datetime.now().strftime("%d/%m/%Y %H:%M")

            try:
                store = card.find_element(By.CSS_SELECTOR, ".poly-component__seller").text
            except:
                store = "N/A"

            products.append({
                "title": title,
                "price": price,
                "link": link,
                "date": date,
                "store": store
            })

        except Exception as e:
            logging.error(f"Erro ao pegar produto: {e}")

    return products