from SmiteApi import SmiteApi
from SmiteDB import GodDB, ItemDB
import pickle


class SmiteLab:
    def __init__(self, dev_id, auth_key):
        self.smite_api = SmiteApi(dev_id, auth_key)
        self.god_db = GodDB()
        self.item_db = ItemDB()
        self.patch_version = 0
        self.version_path = 'patch_version.pickle'

    def connect_to_svc(self):
        print(self.smite_api.ping())
        self.smite_api.create_session()
        print(self.smite_api.test_session())
        print(self.smite_api.get_data_used())

    def update(self):
        self.connect_to_svc()
        self.god_db.save(self.smite_api.get_gods())
        self.item_db.save(self.smite_api.get_items())
        self.patch_version = self.smite_api.get_patch_version()
        with open(self.version_path, 'wb') as f:
            pickle.dump(self.patch_version, f, protocol=pickle.HIGHEST_PROTOCOL)

    def init(self):
        if(self.god_db.load() and self.item_db.load()):
            with open(self.version_path, 'rb') as f:
                self.patch_version = pickle.load(f)
            print("Successfully Loaded from disk")
        else:
            print("Updating from Smite Servers")
            self.update()

    def is_update_available(self):
        latest_patch = self.smite_api.get_patch_version()
        return (latest_patch > self.patch_version)

    def get_all_json(self):
        return self.god_db.get_json() + "; var items = " + self.item_db.get_json()
