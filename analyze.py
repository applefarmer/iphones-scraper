def get_price_diff(products):
    price_diff = []
    for sku, product in products.items():
        e = product.get('extra') is not None
        j = product.get('jarir') is not None
        e_avail = product['extra']['available'] if e else False
        j_avail = product['jarir']['available'] if j else False
        e_price = product['extra']['price'] if e else None
        j_price = product['jarir']['price'] if j else None
        if (e and j) and (e_avail and j_avail) and (e_price != j_price):
            price_diff.append({'sku': sku,
                               'title': product['spec']['title'],
                               'storage': product['spec']['storage'],
                               'color': product['spec']['color'],
                               'ram': product['spec']['ram'],
                               'screen_size_inch': product['spec']['screen_size_inch'],
                               'price_extra': product['extra']['price'],
                               'price_jarir': product['jarir']['price'],
                               'link_extra': product['extra']['link'],
                               'link_jarir': product['jarir']['link']})
    if price_diff:
        print('Got price advantages.')
    return price_diff
def get_changes(prev, curr):
    changes = []
    skus = set(prev.keys()) | set(curr.keys())
    for sku in skus:
        status = []
        prev_product = prev.get(sku)
        curr_product = curr.get(sku)
        if (not prev_product) and curr_product:
            status.append('added')
        if prev_product and (not curr_product):
            status.append('removed')
        prev_e = prev.get(sku, {}).get('extra')
        curr_e = curr.get(sku, {}).get('extra')
        prev_j = prev.get(sku, {}).get('jarir')
        curr_j = curr.get(sku, {}).get('jarir')
        if (not prev_e) and curr_e:
            status.append('added extra')
        if prev_e and (not curr_e):
            status.append('removed extra')
        if (not prev_j) and curr_j:
            status.append('added jarir')
        if prev_j and (not curr_j):
            status.append('removed jarir')
        prev_avail_e = (prev.get(sku, {}).get('extra') or {}).get('available')
        curr_avail_e = (curr.get(sku, {}).get('extra') or {}).get('available')
        prev_avail_j = (prev.get(sku, {}).get('jarir') or {}).get('available')
        curr_avail_j = (curr.get(sku, {}).get('jarir') or {}).get('available')
        if (not prev_avail_e) and curr_avail_e:
            status.append('became available extra')
        if prev_avail_e and (not curr_avail_e):
            status.append('became unavailable extra')
        if (not prev_avail_j) and curr_avail_j:
            status.append('became available jarir')
        if prev_avail_j and (not curr_avail_j):
            status.append('became unavailable jarir')
        prev_price_e = (prev.get(sku, {}).get('extra') or {}).get('price')
        curr_price_e = (curr.get(sku, {}).get('extra') or {}).get('price')
        prev_price_j = (prev.get(sku, {}).get('jarir') or {}).get('price')
        curr_price_j = (curr.get(sku, {}).get('jarir') or {}).get('price')
        if prev_price_e and curr_price_e and (prev_price_e != curr_price_e):
            status.append(f'price changed from {prev_price_e} to {curr_price_e} extra')
        if prev_price_j and curr_price_j and (prev_price_j != curr_price_j):
            status.append(f'price changed from {prev_price_j} to {curr_price_j} jarir')
        if status:
            product = curr.get(sku) or prev.get(sku)
            changes.append({'sku': sku,
                            'title': product['spec']['title'],
                            'storage': product['spec']['storage'],
                            'color': product['spec']['color'],
                            'ram': product['spec']['ram'],
                            'screen_size_inch': product['spec']['screen_size_inch'],
                            'status': status})
    if changes:
        print('Got latest changes.')
    return changes