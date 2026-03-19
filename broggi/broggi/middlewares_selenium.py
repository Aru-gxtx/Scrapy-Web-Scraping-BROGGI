from scrapy.http import HtmlResponse
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from scrapy import signals
import time

class CustomSeleniumMiddleware:
    def __init__(self, driver_path, headless=False):
        import random
        chrome_options = Options()
        # Remove headless for anti-bot evasion
        # if headless:
        #     chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-gpu')
        # Randomize window size for each session
        w = random.randint(1200, 1920)
        h = random.randint(800, 1200)
        chrome_options.add_argument(f'--window-size={w},{h}')
        # Anti-bot: disable automation flags
        chrome_options.add_experimental_option('excludeSwitches', ['enable-automation'])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        # Service
        service = Service(driver_path)
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        # Anti-bot: set navigator.webdriver to false
        try:
            self.driver.execute_cdp_cmd('Page.addScriptToEvaluateOnNewDocument', {
                'source': 'Object.defineProperty(navigator, "webdriver", {get: () => undefined})'
            })
        except Exception:
            pass

    @classmethod
    def from_crawler(cls, crawler):
        driver_path = crawler.settings.get('SELENIUM_DRIVER_EXECUTABLE_PATH')
        headless = True
        mw = cls(driver_path, headless)
        crawler.signals.connect(mw.spider_closed, signal=signals.spider_closed)
        return mw

    def process_request(self, request, spider):
        if not request.meta.get('selenium', False):
            return None

        # Set browser-like headers
        for k, v in [
            ("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.7680.80 Safari/537.36"),
            ("Accept-Language", "en-US,en;q=0.9"),
            ("Accept-Encoding", "gzip, deflate, br"),
            ("Connection", "keep-alive"),
            ("Upgrade-Insecure-Requests", "1"),
        ]:
            try:
                self.driver.execute_cdp_cmd('Network.setExtraHTTPHeaders', {"headers": {k: v}})
            except Exception:
                pass

        # Set cookies if provided in meta
        cookies = request.meta.get('selenium_cookies', [])
        if cookies:
            self.driver.get("https://www.perigold.com")
            for cookie in cookies:
                # Remove unsupported fields for Selenium
                cookie = {k: v for k, v in cookie.items() if k in {"name", "value", "domain", "path", "secure", "httpOnly", "expiry"}}
                if "expirationDate" in cookie:
                    cookie["expiry"] = int(cookie.pop("expirationDate"))
                try:
                    self.driver.add_cookie(cookie)
                except Exception:
                    pass

        self.driver.get(request.url)
        time.sleep(request.meta.get('selenium_wait', 6))  # Increased wait time
        body = self.driver.page_source
        return HtmlResponse(self.driver.current_url, body=body, encoding='utf-8', request=request)

    def spider_closed(self):
        self.driver.quit()
