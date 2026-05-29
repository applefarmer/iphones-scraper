import os
import json

history_dir = os.path.join('data', 'history')
latest_file = os.path.join('data', 'latest.json')
def save_snapshot(products, timestamp):
    os.makedirs(history_dir, exist_ok=True)
    history_file = os.path.join(history_dir, f'{timestamp}.json')
    snapshot = {'timestamp': timestamp, 'products': products}
    with open(latest_file, 'w') as f:
        json.dump(snapshot, f, indent=2)
    with open(history_file, 'w') as f:
        json.dump(snapshot, f, indent=2)
    print('Saved snapshots.')
    return history_file
def load_snapshot(path):
    if os.path.exists(path):
        with open(path, 'r') as f:
            return json.load(f)['products']
    return None
def get_history():
    if os.path.exists(history_dir):
        return [os.path.join(history_dir, file) for file in sorted(os.listdir(history_dir))]
    return []