from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import urllib.parse
import time
from tabulate import tabulate
import re

def search_olx(query,headless = True, max_results=20):
    chrome_options = Options()
    if headless : 
        chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    try:
        encoded_query = urllib.parse.quote(query)
        url = f"https://www.olx.in/items/q-{encoded_query}?isSearchCall=true"
        driver.get(url)
        time.sleep(3)
        
        try:
            wait = WebDriverWait(driver, 10)
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-aut-id='itemTitle'], .item, [class*='listing']")))
        except TimeoutException:
            pass
        
        last_height = driver.execute_script("return document.body.scrollHeight")
        for i in range(3):
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height
        
        listings = []
        
        try:
            title_elements = driver.find_elements(By.CSS_SELECTOR, "[data-aut-id='itemTitle']")
            for title_elem in title_elements:
                try:
                    title = title_elem.text.strip()
                    if not title:
                        continue
                    
                    parent = title_elem
                    price = 'N/A'
                    description = 'N/A'
                    
                    for _ in range(5):
                        try:
                            parent = parent.find_element(By.XPATH, "..")
                            try:
                                price_elem = parent.find_element(By.CSS_SELECTOR, "[data-aut-id='itemPrice']")
                                price = price_elem.text.strip()
                            except NoSuchElementException:
                                pass
                            try:
                                desc_elem = parent.find_element(By.CSS_SELECTOR, "[data-aut-id='itemDetails']")
                                description = desc_elem.text.strip()
                            except NoSuchElementException:
                                pass
                            if price != 'N/A' or description != 'N/A':
                                break
                        except NoSuchElementException:
                            break
                    
                    listings.append({
                        'Title': title,
                        'Price': price,
                        'Description': description
                    })
                except:
                    continue
        except:
            pass
        
        if not listings:
            selectors = ["[class*='item']", "[class*='listing']", "[class*='card']", "[class*='product']"]
            for selector in selectors:
                try:
                    elements = driver.find_elements(By.CSS_SELECTOR, selector)
                    for elem in elements[:10]:
                        try:
                            title = None
                            price = 'N/A'
                            
                            title_selectors = ['h1', 'h2', 'h3', 'h4', '[data-aut-id*="title"]', '[class*="title"]']
                            for ts in title_selectors:
                                try:
                                    title_elem = elem.find_element(By.CSS_SELECTOR, ts)
                                    title = title_elem.text.strip()
                                    if title and len(title) > 5:
                                        break
                                except NoSuchElementException:
                                    continue
                            
                            if not title:
                                title = elem.text.strip()
                                if title and len(title) > 5:
                                    title = title[:100]
                            
                            text = elem.text
                            price_pattern = re.compile(r'₹[\d,]+')
                            match = price_pattern.search(text)
                            if match:
                                price = match.group()
                            
                            if title and len(title) > 5:
                                listings.append({
                                    'Title': title,
                                    'Price': price,
                                    'Description': 'N/A'
                                })
                        except:
                            continue
                    if listings:
                        break
                except:
                    continue
        
        if len(listings) > max_results:
            listings = listings[:max_results]
        
        df = pd.DataFrame(listings)
        
        if not df.empty:
            print(f"\nFound {len(df)} listings:")
            df_display = df.copy()
            df_display['Title'] = df_display['Title'].str[:50] + '...'
            df_display['Description'] = df_display['Description'].str[:30] + '...'
            print(tabulate(df_display, headers='keys', tablefmt='grid', showindex=False))
            filename = f"olx_{query.replace(' ', '_')}_results.csv"
            df.to_csv(filename, index=False, encoding='utf-8')
            print(f"Results saved to: {filename}")
        else:
            print(f"No results found")
        
        return df
    
    except Exception as e:
        print(f"Error: {e}")
        return pd.DataFrame()
    
    finally:
        driver.quit()

if __name__ == "__main__":
    query = "car-cover"
    if query:
        search_olx(query)