
import scrapy
from scrapy_selenium import SeleniumRequest
import os
import json


class WayfairSpider(scrapy.Spider):
    name = "wayfair"
    allowed_domains = ["www.wayfair.com"]
    start_urls = ["https://www.wayfair.com/brand/bnd/broggi-b75399.html"]

    # Optional: load cookies for session transfer
    COOKIES = None
    cookies_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'secrets', 'wayfair_scrapy_cookies.json')
    if os.path.exists(cookies_path):
        with open(cookies_path, 'r', encoding='utf-8') as f:
            COOKIES = json.load(f)

    def start_requests(self):
        for url in self.start_urls:
            yield SeleniumRequest(
                url=url,
                callback=self.parse,
                wait_time=8,
                cookies=self.COOKIES,
                meta={
                    'selenium': True,
                    'selenium_wait': 8,
                    'selenium_cookies': self.COOKIES,
                }
            )

    def parse(self, response):
        # Find all product links on the brand page (after JS rendering)
        product_links = response.css('div[data-hb-id="Grid.Item"] a._1yxeg5wb_714::attr(href)').getall()
        product_links += response.css('a[data-enzyme-id="BrowseProductCardWrapper-component"]::attr(href)').getall()
        product_links = list(set(product_links))
        for url in product_links:
            if url and not url.startswith('http'):
                url = response.urljoin(url)
            yield SeleniumRequest(
                url=url,
                callback=self.parse_product,
                wait_time=8,
                cookies=self.COOKIES,
                meta={
                    'selenium': True,
                    'selenium_wait': 8,
                    'selenium_cookies': self.COOKIES,
                }
            )

    def parse_product(self, response):
        # Name
        name = response.css('h1::text, h2::text').get()
        if not name:
            name = response.xpath('//h1/text() | //h2/text()').get()

        # Brand
        brand = response.css('p._1vgix4w0_714::text').get()
        if not brand:
            brand = response.xpath('//p[contains(text(), "Broggi")]/text()').get()

        # Price and per-item price
        price = response.css('div.SFPrice span::text').re_first(r'\$[\d,.]+')
        per_item_price = response.css('div.SFPrice span span::text').re_first(r'\$[\d,.]+')

        # Description
        description = response.css('div.BrowseProductCard-prodCopy p::text').get()
        if not description:
            description = response.xpath('//div[contains(@class, "prodCopy")]//p/text()').get()

        # Main image (try multiple selectors)
        image = response.css('img.pl-FluidImage-image::attr(src)').get()
        if not image:
            image = response.css('img[data-hb-id="FluidImage"]::attr(src)').get()
        if not image:
            image = response.xpath('//img[contains(@alt, "Broggi") or contains(@src, "Broggi")]/@src').get()

        # SKU
        sku = response.css('span[data-test-id^="breadcrumbs-crumb-"]::text').re_first(r'SKU: (.+)')
        if not sku:
            sku = response.xpath('//span[contains(text(), "SKU:")]/text()').re_first(r'SKU: (.+)')

        # Reviews and rating
        reviews = response.css('div[data-hb-id="ReviewStars"] ._1xxktfua_714::text').re_first(r'\d+')
        rating = response.css('div[data-hb-id="ReviewStars"] span[aria-hidden="true"]::text').get()

        yield {
            'name': name,
            'brand': brand,
            'price': price,
            'per_item_price': per_item_price,
            'description': description,
            'image': image,
            'sku': sku,
            'reviews': reviews,
            'rating': rating,
            'url': response.url
        }
