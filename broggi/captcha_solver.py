# Captcha solving integration for Scrapy (PerimeterX px-captcha example)
#
# 1. Register at 2Captcha, Anti-Captcha, or similar and get an API key.
# 2. Install requests: pip install requests
# 3. Use the solve_px_captcha function in your spider when a captcha is detected.

import requests
import time

API_KEY = 'ef95db9fde42f4fb7156a734912774e3'  # Set your key here

# Example for PerimeterX px-captcha (update sitekey and url as needed)
def solve_px_captcha(sitekey, url):
    # 1. Submit captcha
    resp = requests.post('http://2captcha.com/in.php', data={
        'key': API_KEY,
        'method': 'pxcaptcha',
        'sitekey': sitekey,
        'pageurl': url,
        'json': 1
    })
    request_id = resp.json().get('request')
    if not request_id:
        raise Exception('2Captcha error: ' + str(resp.json()))
    # 2. Poll for result
    for _ in range(20):
        time.sleep(5)
        r = requests.get('http://2captcha.com/res.php', params={
            'key': API_KEY,
            'action': 'get',
            'id': request_id,
            'json': 1
        })
        if r.json().get('status') == 1:
            return r.json()['request']
    raise Exception('Captcha not solved in time')
