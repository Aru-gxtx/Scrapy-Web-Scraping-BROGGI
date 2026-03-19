# Scrapy settings for broggi project
#
# For simplicity, this file contains only settings considered important or
# commonly used. You can find more settings consulting the documentation:
#
#     https://docs.scrapy.org/en/latest/topics/settings.html
#     https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#     https://docs.scrapy.org/en/latest/topics/spider-middleware.html

BOT_NAME = "broggi"

SPIDER_MODULES = ["broggi.spiders"]
NEWSPIDER_MODULE = "broggi.spiders"

ADDONS = {}


# Crawl responsibly by identifying yourself (and your website) on the user-agent

# List of user agents for rotation
USER_AGENTS_LIST = [
	"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
	"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
	"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
	"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0",
	"Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
]


# Custom downloader middleware for rotating user agents and custom selenium
DOWNLOADER_MIDDLEWARES = {
	'scrapy.downloadermiddlewares.useragent.UserAgentMiddleware': None,
	'broggi.middlewares.RotateUserAgentMiddleware': 400,
	'broggi.middlewares_selenium.CustomSeleniumMiddleware': 800,
}

# Scrapy-Selenium settings
SELENIUM_DRIVER_NAME = 'chrome'
SELENIUM_DRIVER_EXECUTABLE_PATH = r'C:\Users\admin\Documents\GitHub\Scrapy Web Scraping BROGGI\broggi\chromedriver-win64\chromedriver-win64\chromedriver.exe'
SELENIUM_DRIVER_ARGUMENTS = ['--headless', '--no-sandbox', '--disable-gpu', '--window-size=1920,1080']

import shutil
if not shutil.which(SELENIUM_DRIVER_EXECUTABLE_PATH):
	print('WARNING: chromedriver not found in PATH. Download it from https://chromedriver.chromium.org/downloads and place it in your PATH or specify the full path in SELENIUM_DRIVER_EXECUTABLE_PATH.')

# Disable obeying robots.txt (if you have permission)
ROBOTSTXT_OBEY = False

# Enable cookies (helps with some anti-bot measures)
COOKIES_ENABLED = True

# Increase download delay and randomize between 5 and 10 seconds
import random
DOWNLOAD_DELAY = random.uniform(5, 10)
RANDOMIZE_DOWNLOAD_DELAY = True

# Enable AutoThrottle to dynamically adjust crawling speed
AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 5
AUTOTHROTTLE_MAX_DELAY = 30
AUTOTHROTTLE_TARGET_CONCURRENCY = 0.5
AUTOTHROTTLE_DEBUG = False

# Obey robots.txt rules
ROBOTSTXT_OBEY = False

# Concurrency and throttling settings
#CONCURRENT_REQUESTS = 16
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

# Disable cookies (enabled by default)
#COOKIES_ENABLED = False

# Disable Telnet Console (enabled by default)
#TELNETCONSOLE_ENABLED = False

# Override the default request headers:

# More browser-like default headers
DEFAULT_REQUEST_HEADERS = {
	"Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
	"Accept-Language": "en-US,en;q=0.9",
	"Accept-Encoding": "gzip, deflate, br",
	"Connection": "keep-alive",
	"Upgrade-Insecure-Requests": "1",
	"Sec-Fetch-Dest": "document",
	"Sec-Fetch-Mode": "navigate",
	"Sec-Fetch-Site": "none",
	"Sec-Fetch-User": "?1",
	"Pragma": "no-cache",
	"Cache-Control": "no-cache",
}

# Enable or disable spider middlewares
# See https://docs.scrapy.org/en/latest/topics/spider-middleware.html
#SPIDER_MIDDLEWARES = {
#    "broggi.middlewares.BroggiSpiderMiddleware": 543,
#}

# Enable or disable downloader middlewares
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html

# Proxy support (optional):

# === Proxy configuration ===
# To use a single proxy for all requests:
# PROXY = 'http://user:pass@proxyhost:port'
# To rotate proxies from a list:
# PROXY_LIST = [
#     'http://user:pass@proxy1:port',
#     'http://user:pass@proxy2:port',
# ]
# Only set one of PROXY or PROXY_LIST. If both are set, PROXY_LIST takes precedence.

# Example:
# PROXY = 'http://127.0.0.1:8888'
# PROXY_LIST = ['http://127.0.0.1:8888', 'http://127.0.0.1:8889']

# Example for residential proxy provider (Bright Data, Smartproxy, etc):
# PROXY = 'http://username:password@gw.smartproxy.com:10000'
# PROXY_LIST = [
#     'http://username:password@gw.smartproxy.com:10000',
#     'http://username:password@gw.smartproxy.com:10001',
# ]
#
# For Bright Data (Luminati):
# PROXY = 'http://username-zone-residential:password@zproxy.lum-superproxy.io:22225'

# Set your credentials as provided by your proxy provider.

# Enable ProxyMiddleware
DOWNLOADER_MIDDLEWARES.update({
	'broggi.middlewares.ProxyMiddleware': 410,
})

# === Manual session/cookie transfer ===
# To use manual cookies, set the COOKIES attribute in your spider and pass via meta['selenium_cookies'] (already implemented in perigold.py)

# Enable or disable extensions
# See https://docs.scrapy.org/en/latest/topics/extensions.html
#EXTENSIONS = {
#    "scrapy.extensions.telnet.TelnetConsole": None,
#}

# Configure item pipelines
# See https://docs.scrapy.org/en/latest/topics/item-pipeline.html
#ITEM_PIPELINES = {
#    "broggi.pipelines.BroggiPipeline": 300,
#}

# Enable and configure the AutoThrottle extension (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/autothrottle.html
#AUTOTHROTTLE_ENABLED = True
# The initial download delay
#AUTOTHROTTLE_START_DELAY = 5
# The maximum download delay to be set in case of high latencies
#AUTOTHROTTLE_MAX_DELAY = 60
# The average number of requests Scrapy should be sending in parallel to
# each remote server
#AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# Enable showing throttling stats for every response received:
#AUTOTHROTTLE_DEBUG = False

# Enable and configure HTTP caching (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html#httpcache-middleware-settings
#HTTPCACHE_ENABLED = True
#HTTPCACHE_EXPIRATION_SECS = 0
#HTTPCACHE_DIR = "httpcache"
#HTTPCACHE_IGNORE_HTTP_CODES = []
#HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

# Set settings whose default value is deprecated to a future-proof value
FEED_EXPORT_ENCODING = "utf-8"
