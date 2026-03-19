import scrapy


class EttcbotiqueSpider(scrapy.Spider):
    name = "ettcbotique"
    allowed_domains = ["www.ettcboutique.com"]
    start_urls = [
        "https://www.ettcboutique.com/search?options%5Bprefix%5D=last&page=1&q=Broggi+&type=product"
    ]

    def parse(self, response):
        # Select all product blocks
        for product in response.css('div.col-6.col-sm-6.col-md-4.col-lg-3 product-item'):
            # Extract product page URL (relative)
            rel_url = product.css('a[data-js-product-image]::attr(href)').get()
            product_url = response.urljoin(rel_url) if rel_url else None
            # Extract name/title
            name = product.css('div.product-collection__title h4 a::text').get()
            # Extract price
            price = product.css('span.price span::text').get()
            # Extract availability
            availability = product.css('div.product-collection__availability p span::text').get()
            # Extract product type
            product_type = product.css('div.product-collection__type span::text').get()
            # Extract description (may be hidden)
            description = product.css('div.product-collection__description p::text').get()
            # Extract color/variant
            color = product.css('div.product-options__value[data-value]::attr(data-value)').get()
            # Extract SKU/code (may be hidden)
            sku = product.css('div.product-collection__sku p span::text').get()

            # Go to product page for image and more details
            if product_url:
                yield response.follow(
                    product_url,
                    callback=self.parse_product,
                    meta={
                        'name': name,
                        'product_url': product_url,
                        'price': price,
                        'availability': availability,
                        'product_type': product_type,
                        'description': description,
                        'color': color,
                        'sku': sku,
                    }
                )

        # Pagination: look for next page link (if any)
        # The next page link is an <a> with class 'pagination__item pagination__item--next' or just 'pagination__item' with text 'Next' or the next page number
        pagination = response.css('div.pagination-wrapper ul.pagination__list')
        next_page = None
        # Try to find the <a> after the current page <span>
        current_page = pagination.css('span.pagination__item--current.current')
        if current_page:
            # Find the next sibling <li> and its <a>
            next_li = current_page.xpath('./parent::li/following-sibling::li[1]')
            next_page = next_li.css('a.pagination__item::attr(href)').get()
        # Fallback: look for any <a> with class 'pagination__item--next'
        if not next_page:
            next_page = pagination.css('a.pagination__item--next::attr(href)').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_product(self, response):
        # Get meta fields from previous step
        item = {
            'name': response.meta.get('name'),
            'product_url': response.meta.get('product_url'),
            'price': response.meta.get('price'),
            'availability': response.meta.get('availability'),
            'product_type': response.meta.get('product_type'),
            'description': response.meta.get('description'),
            'color': response.meta.get('color'),
            'sku': response.meta.get('sku'),
        }
        # Extract main image URL from product page
        image_url = response.css('product-gallery .product-gallery__main img.rimage__img::attr(data-srcset), product-gallery .product-gallery__main img.rimage__img::attr(srcset)').get()
        if not image_url:
            # Fallback: try src
            image_url = response.css('product-gallery .product-gallery__main img.rimage__img::attr(src)').get()
        item['image_url'] = image_url
        yield item
