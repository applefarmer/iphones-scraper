import requests
from scraper_extra import scrape_extra
from scraper_jarir import scrape_jarir
from merge import load_specs, merge
from datetime import datetime
from storage import save_snapshot, load_snapshot, get_history
from analyze import get_price_diff, get_changes
from report import ensure_paths, save_to_csv, sendmail


def main():
    with requests.session() as session:
        extra = scrape_extra(session)
        jarir = scrape_jarir(session)
    specs = load_specs('skus.csv')
    products = merge(specs, extra, jarir)
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    save_snapshot(products, timestamp)
    price_diff = get_price_diff(products)
    history = get_history()
    changes = []
    if len(history) >= 2:
        prev = load_snapshot(history[-2])
        curr = load_snapshot(history[-1])
        changes = get_changes(prev, curr)
    paths = ensure_paths(timestamp)
    save_to_csv(price_diff, changes, paths[0], paths[1])
    sendmail(paths[0], paths[1])
if __name__ == '__main__':
    main()