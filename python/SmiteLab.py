from SmiteApi import SmiteApi
from SmiteDB import GodDB, ItemDB
import json


class SmiteLab:
    def __init__(self, dev_id, auth_key):
        self.smite_api = SmiteApi(dev_id, auth_key)
        self.god_db = None
        self.item_db = None
        self.patch_version = 0

    def connect_to_svc(self):
        print(self.smite_api.ping())
        self.smite_api.create_session()
        print(self.smite_api.test_session())
        print(self.smite_api.get_data_used())

    def update_db(self):
        self.connect_to_svc()
        self.patch_version = self.smite_api.get_patch_version()
        gods_json = self.smite_api.get_gods()
        self.god_db = GodDB(gods_json)
        items_json = self.smite_api.get_items()
        self.item_db = ItemDB(items_json)
        with open('../json/gods.json', 'w') as f:
          json.dump(gods_json, f)
        with open('../json/items.json', 'w') as f:
          json.dump(items_json, f)

    def init_db(self):
        try:
          with open('../json/gods.json') as f:
            gods_json = json.load(f)
            self.god_db = GodDB(gods_json)
          with open('../json/items.json') as f:
            items_json = json.load(f)
            self.item_db = ItemDB(items_json)
        except OSError:
            print("No JSON files found")
            self.update_db()

    def is_update_available(self):
        latest_patch = self.smite_api.get_patch_version()
        return (latest_patch > self.patch_version)
