from SmiteApi import SmiteApi
from SmiteDB import GodDB, ItemDB


class ItemBuilder:
    def __init__(self, DEV_ID, AUTH_KEY):
        self.smite_api = SmiteApi(DEV_ID, AUTH_KEY)
        self.god_db = None
        self.item_db = None
        self.patch_version = 0

    def connect_to_svc(self):
        print(self.smite_api.ping())
        self.smite_api.create_session()
        print(self.smite_api.test_session())
        print(self.smite_api.get_data_used())
        
    def update_dbs(self):
        self.patch_version = self.smite_api.get_patch_version()
        gods_json = self.smite_api.get_gods()
        self.god_db = GodDB(gods_json)
        items_json = self.smite_api.get_items()
        self.item_db = ItemDB(items_json)
    
    def is_update_available(self):
        latest_patch = self.smite_api.get_patch_version()
        return (latest_patch > self.patch_version)
        
