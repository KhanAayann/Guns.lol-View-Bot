import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def get_proxies():
    """Fetches an up-to-date proxy list from the ProxyScrape API."""
    print("\n[+] Fetching new proxy list...")
    
    # API URL: Gets only HTTP proxies with fast response times
    url = "https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=5000&country=all&ssl=all&anonymity=all"
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            proxies = response.text.splitlines()
            print(f"[!] {len(proxies)} potential proxies received.")
            return proxies
    except Exception as e:
        print(f"[X] Error while fetching proxy list: {e}")
    
    return []

def view_bot(username, proxy):
    """Visits the target profile using the given proxy."""
    target_url = f"https://guns.lol/{username}"
    
    options = webdriver.ChromeOptions()
    
    # Standardize proxy format (some may miss http://)
    if not proxy.startswith("http"):
        proxy_address = f"http://{proxy}"
    else:
        proxy_address = proxy

    options.add_argument(f'--proxy-server={proxy_address}')
    
    # --- Stability & Performance Settings ---
    options.add_argument("--headless=new")  # Runs in background (no window)
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--log-level=3")  # Reduce console noise
    options.add_argument('--blink-settings=imagesEnabled=false')  # Disable images (saves bandwidth)

    driver = None
    try:
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
        
        driver.set_page_load_timeout(15)  # Avoid hanging on slow proxies
        
        print(f"[*] Trying: {proxy}")
        driver.get(target_url)
        
        # Wait for page load and view to count
        time.sleep(8)
        
        print(f"[✓] {username} visited successfully.")
    
    except Exception:
        # Most free proxies won’t work, so errors are hidden
        print(f"[X] Failed: {proxy}")
    
    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    print("========================================")
    print("   GUNS.LOL ADVANCED VIEW BOT v1.0")
    print("========================================")
    
    target_user = input("Enter target username: ").strip()
    
    if not target_user:
        print("Invalid username. Exiting program.")
    else:
        while True:
            proxy_list = get_proxies()
            
            if not proxy_list:
                print("List is empty, retrying in 30 seconds...")
                time.sleep(30)
                continue

            start_time = time.time()
            
            for p in proxy_list:
                # Refresh proxy list after 5 minutes (300 seconds)
                if time.time() - start_time > 300:
                    print("\n[!] 5 minutes passed. Refreshing list...")
                    break
                
                view_bot(target_user, p)
                
                # Small delay to reduce system load and detection risk
                time.sleep(1)