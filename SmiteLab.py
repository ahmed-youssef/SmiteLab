from SmiteApi import SmiteApi
from SmiteDB import GodDB, ItemDB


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
        
    def update_dbs(self):
        self.patch_version = self.smite_api.get_patch_version()
        gods_json = self.smite_api.get_gods()
        self.god_db = GodDB(gods_json)
        items_json = self.smite_api.get_items()
        self.item_db = ItemDB(items_json)
    
    def is_update_available(self):
        latest_patch = self.smite_api.get_patch_version()
        return (latest_patch > self.patch_version)
        
    def get_god(self, god_id):
        god = self.god_db.get(god_id)
        if god == None:
            return "Invalid God ID: %d"%god_id
        return god.toJSON()

    def get_all_gods(self):
        gods = self.god_db.get_all()
        gods_json = []
        for god in gods:
            gods_json.append(god.toJSON())
        return str(gods_json)

