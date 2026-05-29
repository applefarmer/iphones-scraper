import csv

def load_specs(filename):
    specs = {}
    with open(filename, 'r') as f:
        for sku, title, storage, ram, color, screen_size_inch in csv.reader(f, skipinitialspace=True):
            specs[sku] = {'title': title,
                          'storage': storage,
                          'ram': ram,
                          'color': color,
                          'screen_size_inch': float(screen_size_inch)}
    return specs
def merge(specs, extra, jarir):
    products = {}
    for sku, spec in specs.items():
        if extra.get(sku) is None and jarir.get(sku) is None:
            continue
        products[sku] = {'spec': spec, 'extra': extra.get(sku), 'jarir': jarir.get(sku)}
    print('Merged Extra and Jarir.')
    return products