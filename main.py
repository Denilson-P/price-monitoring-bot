from pathlib import Path
import logging

import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC 
from selenium.webdriver.support.ui import WebDriverWait

from bot.scrarper import get_products
from services.comparator import compare_prices
from services.notifier import send_telegram

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

BASE_URL = "https://lista.mercadolivre.com.br/celular"
TOTAL_PRODUCTS = 50
OUTPUT_DIR = Path("data")
OUTPUT_FILE = OUTPUT_DIR / "df.csv"
Path("logs").mkdir(exist_ok=True)

def wait_cards(driver, timeout=15):
    WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".poly-component__title"))
    )

def scrape():

    driver = webdriver.Chrome()

    try:
        driver.get(BASE_URL)
        wait_cards(driver)

        results = []
        seen_links = set()

        while len(results) < TOTAL_PRODUCTS:
            products = get_products(driver)

            for product in products:
                link = product.get("link")
                if link and link in seen_links:
                    continue

                if link:
                    seen_links.add(link)

                results.append(product)

                if len(results) >= TOTAL_PRODUCTS:
                    break
            
            if len(results) >= TOTAL_PRODUCTS:
                break

        df = pd.DataFrame(results[:TOTAL_PRODUCTS])
        df["key"] = df["title"].str.lower().str[:50]
        df["price_float"] = (
            df["price"]
            .str.replace(".", "", regex=False)
            .str.replace(",", ".", regex=False)
            .astype(float)

        )

        df_comparison = compare_prices(df, OUTPUT_FILE)

        if isinstance(df_comparison, str):
            print(df_comparison)
        else:
            df_drops = df_comparison[df_comparison["status"] == "down"]
            send_telegram(df_drops)

        OUTPUT_DIR.mkdir(exist_ok=True)

        if OUTPUT_FILE.exists():
            df_old = pd.read_csv(OUTPUT_FILE)
            df_final = pd.concat([df_old, df], ignore_index=True)
        else:
            df_final = df

        df_final.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

    finally:
        driver.quit()
        
if __name__ == "__main__":
    scrape()