import random
import time

params = ['17', '17%20Pro', '17%20Pro%20Max']
headers = {'User-Agent': ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) '
                          'AppleWebKit/537.36 (KHTML, like Gecko) '
                          'Chrome/148.0.0.0 Safari/537.36'),
           'Cookie': '_cfuvid=6LM3A0Bag25xdlOAWJ_HjtXLvBjItZmlzNAlVtA47VQ-1779528072835-0.0.1.1-604800000'}
def scrape_jarir(session):
    products = {}
    for i, param in enumerate(params, start=1):
        url = (f'https://www.jarir.com/api/catalogv2/product/store/sa-en/category_ids/1008/model/iPhone%20{param}'
               '/aggregation/true/size/96/from/0/sort-priority/asc')
        r = session.get(url, headers=headers)
        time.sleep(random.uniform(2, 5))
        data = r.json()
        products = {}
        for hit in data['data']['hits']['hits']:
            source = hit['_source']
            items = source['configurable_children'] or [source]
            for item in items:
                if item['family_code'] != 'FPALOS':
                    continue
                child = 'parent_url_key' in item
                base = 'https://www.jarir.com/sa-en/'
                parent_key = item.get('parent_url_key')
                item_key = item.get('url_key')
                jarir_sku = item['sku']
                sku = item['item_number'][3:]
                products[sku] = {'price': item['final_price'],
                                 'available': bool(item.get('check_availability_status') if child else item.get('is_stock_available')),
                                 'link': f'{base}{parent_key}.html?childSku={jarir_sku}' if child else f'{base}{item_key}.html'}
        print(f'Got {i}/3 Jarir.')
    return products