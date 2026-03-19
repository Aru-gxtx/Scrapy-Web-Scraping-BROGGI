
import scrapy
from scrapy_selenium import SeleniumRequest


class PerigoldSpider(scrapy.Spider):
    # Paste your cookies here (as a Python list of dicts)
    COOKIES = [
        {"domain": ".perigold.com", "name": "fallbackFontCookie", "value": "true", "path": "/"},
        {"domain": ".perigold.com", "name": "pluginHashCookie", "value": "true", "path": "/"},
        {"domain": "www.perigold.com", "name": "FVSID", "value": "49-779f547f-71c0-48a6-8cae-0e2a354c3861", "path": "/brand/bnd"},
        {"domain": ".perigold.com", "name": "CSNUtId", "value": "c1237bce-54f0-4681-8de0-86397a7074d4", "path": "/"},
        {"domain": ".perigold.com", "name": "vid", "value": "c1237bce-54f0-4681-8de0-86397a7074d4", "path": "/"},
        {"domain": ".perigold.com", "name": "WFDC", "value": "DSM", "path": "/"},
        {"domain": ".perigold.com", "name": "languageHashCookie", "value": "true", "path": "/"},
        {"domain": ".perigold.com", "name": "_uetvid", "value": "2e9f5650233a11f191562f5e041e8201", "path": "/"},
        {"domain": ".perigold.com", "name": "ExCSNUtId", "value": "c1237bce-54f0-4681-8de0-86397a7074d4", "path": "/"},
        {"domain": "www.perigold.com", "name": "bdmsessid", "value": "0b04dd0a-c111-1850-8830-e80398f0e631", "path": "/"},
        {"domain": ".perigold.com", "name": "i18nPrefs", "value": "lang%3Den-US-x-pg", "path": "/"},
        {"domain": ".perigold.com", "name": "_ga_1FPVXH256H", "value": "GS2.2.s1773886808$o1$g0$t1773886808$j60$l0$h0", "path": "/"},
        {"domain": ".perigold.com", "name": "postalCode", "value": "67346", "path": "/"},
        {"domain": ".perigold.com", "name": "CSNPersist", "value": "page_of_visit%3D9", "path": "/"},
        {"domain": ".perigold.com", "name": "webGlCookie", "value": "true", "path": "/"},
        {"domain": ".perigold.com", "name": "forterToken", "value": "bb0cc8fcf08f40b0bcdacc50cd38fb54_1773887388887_5459_UDS9_25ck", "path": "/"},
        {"domain": ".perigold.com", "name": "_ga", "value": "GA1.2.556228924.1773886803", "path": "/"},
        {"domain": ".perigold.com", "name": "_ga_9ZQCXK0VET", "value": "GS2.1.s1773889549$o2$g1$t1773889638$j45$l0$h0", "path": "/"},
        {"domain": ".perigold.com", "name": "_ga_TGMW3RFB7B", "value": "GS2.2.s1773886807$o1$g0$t1773886816$j51$l0$h0", "path": "/"},
        {"domain": ".perigold.com", "name": "_gcl_au", "value": "1.1.1306098227.1773886822", "path": "/"},
        {"domain": ".perigold.com", "name": "_gid", "value": "GA1.2.1272629864.1773886803", "path": "/"},
        {"domain": ".perigold.com", "name": "_uetsid", "value": "2e9eefd0233a11f183f02d5e1ebb9b6f", "path": "/"},
        {"domain": ".perigold.com", "name": "AppInterstitial", "value": "visit_date_1%3D2026-03-18", "path": "/"},
        {"domain": "www.perigold.com", "name": "bdmlastvisit", "value": "2026-03-19T02:29:50.696Z", "path": "/"},
        {"domain": ".perigold.com", "name": "canary", "value": "0", "path": "/"},
        {"domain": ".perigold.com", "name": "CSN_CSRF", "value": "f6fee00acc13377c280ae121ce6855b0239eba5a407c21e41de5d504ad043c91", "path": "/"},
        {"domain": ".perigold.com", "name": "fontHashCookie", "value": "true", "path": "/"},
        {"domain": "www.perigold.com", "name": "g_state", "value": "{\"i_l\":1,\"i_ll\":1773886815477,\"i_b\":\"3IXi93D8bpE5F9ADzgxPpqPg1RHP6+6KTOSpBtsHNyk\",\"i_e\":{\"enable_itp_optimization\":13},\"i_p\":1773894263131}", "path": "/"},
        {"domain": ".perigold.com", "name": "hideGoogleYolo", "value": "true", "path": "/"},
        {"domain": ".perigold.com", "name": "pdp-views-count", "value": "1", "path": "/"},
        {"domain": ".perigold.com", "name": "serverUAInfo", "value": "%7B%22browser%22%3A%22Google%20Chrome%22%2C%22browserVersion%22%3A144%2C%22OS%22%3A%22Windows%22%2C%22OSVersion%22%3A%22%22%2C%22isMobile%22%3Afalse%2C%22isTablet%22%3Afalse%2C%22isTouch%22%3Afalse%7D", "path": "/"},
        {"domain": ".perigold.com", "name": "SFSID", "value": "0975910ba460d016013da9936a08115a", "path": "/"},
        {"domain": ".perigold.com", "name": "standardFontCookie", "value": "true", "path": "/"},
        {"domain": ".perigold.com", "name": "TopNavCSSCachedByBrowser", "value": "true", "path": "/"},
    ]
    name = "perigold"
    allowed_domains = ["www.perigold.com"]

    start_urls = ["https://www.perigold.com/brand/bnd/broggi-b75399.html"]

    def start_requests(self):
        for url in self.start_urls:
            yield scrapy.Request(
                url=url,
                callback=self.parse,
                meta={
                    'selenium': True,
                    'selenium_wait': 8,
                    'selenium_cookies': self.COOKIES,
                }
            )

    def parse(self, response):
        # Use Selenium to render JS and extract product links
        product_links = set()
        product_links.update(response.css('div[data-hb-id="Grid.Item"] a._1yxeg5wb_714::attr(href)').getall())
        product_links.update(response.css('a[data-enzyme-id="BrowseProductCardWrapper-component"]::attr(href)').getall())
        product_links.update(response.xpath('//a[contains(@href, "/pdp/")]/@href').getall())

        for url in product_links:
            if url and not url.startswith('http'):
                url = response.urljoin(url)
            yield scrapy.Request(
                url=url,
                callback=self.parse_product,
                meta={
                    'selenium': True,
                    'selenium_wait': 8,
                    'selenium_cookies': self.COOKIES,
                }
            )

        if not product_links:
            self.logger.warning('No product links found on %s', response.url)

    def parse_product(self, response):
        # Try multiple selectors for each field
        name = response.css('h1::text, h2::text').get()
        if not name:
            name = response.xpath('//h1/text() | //h2/text()').get()

        brand = response.css('p._1vgix4w0_714::text').get()
        if not brand:
            brand = response.xpath('//p[contains(text(), "Broggi")]/text()').get()

        price = response.css('div.SFPrice span::text').re_first(r'\$[\d,.]+')
        if not price:
            price = response.xpath('//span[contains(text(), "$")]/text()').re_first(r'\$[\d,.]+')

        description = response.css('div.BrowseProductCard-prodCopy p::text').get()
        if not description:
            description = response.xpath('//div[contains(@class, "prodCopy")]//p/text()').get()

        # Try to get main image from multiple selectors
        image = response.css('img[data-hb-id="FluidImage"]::attr(src)').get()
        if not image:
            image = response.css('img.pl-FluidImage-image::attr(src)').get()
        if not image:
            image = response.xpath('//img[contains(@src, "Metropolitan")]/@src').get()

        sku = response.css('span[data-test-id^="breadcrumbs-crumb-"]::text').re_first(r'SKU: (.+)')
        if not sku:
            sku = response.xpath('//span[contains(text(), "SKU:")]/text()').re_first(r'SKU: (.+)')

        yield {
            'name': name,
            'brand': brand,
            'price': price,
            'description': description,
            'image': image,
            'sku': sku,
            'url': response.url
        }
