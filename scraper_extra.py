url = ('https://search.unbxd.io/21705619e273429e5767eea44ccb1ad5/ss-unbxd-auk-extra-saudi-en-prod11541714990488/'
       'search?stats=price&selectedfacet=true&facet.multiselect=true&page=1&rows=96'
       '&bfrule=inStockCities%3A%22SA-riyadh%22+OR+sellingOutFastCities%3A%22SA-riyadh%22+OR+restockableCities%3ASA-riyadh'
       '&boost=if%28eq%28query%28%24bfrule%29%2Cfalse%29%2C0%2C1%29&q=Iphone+17&filter=type%3APRODUCT&version=V2'
       '&uid=uid-1777630404733-90318')
def scrape_extra(session):
    r = session.get(url)
    data = r.json()['response']['products']
    products = {}
    for item in data:
        sku = item['modelNumber'].replace('/', '')
        products[sku] = {'price': item['price'],
                         'available': 'SA-riyadh_inStock' in item['inStock'],
                         'link': item['productUrl']}
    print('Got Extra.')
    return products