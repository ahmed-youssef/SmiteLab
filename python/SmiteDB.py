import pickle
import json


class Entry:
    def to_dict(self):
        return self.__dict__


class God(Entry):
    def __init__(self, god):
        self.is_god = True
        self.id = god['id']
        self.name = god['Name']
        self.role = god['Roles']
        self.type = god['Type']
        self.speed = god['Speed']
        # TODO: Use correct values
        if "Melee" in self.type:
            self.range = 12
        else:
            self.range = 55

        self.attack_speed = god['AttackSpeed']
        self.attack_speed_pl = god['AttackSpeedPerLevel']
        if self.name != 'Gilgamesh':
          for item in god['basicAttack']['itemDescription']['menuitems']:
              if item['description'] == "Damage:":
                  basic_attack = item['value'].split('/Lvl')[0].split(" + ")
                  self.attack_dmg = float(basic_attack[0])
                  self.attack_dmg_pl = float(basic_attack[1])
              elif item['description'] == "Progression:":
                  self.attack_progression = item['value']
        else:
            self.attack_dmg = 0
            self.attack_dmg_pl = 0
        self.health = god['Health']
        self.health_pl = god['HealthPerLevel']
        self.hp5 = god['HealthPerFive']
        self.hp5_pl = god['HP5PerLevel']
        self.mana = god['Mana']
        self.mana_pl = god['ManaPerLevel']
        self.mp5 = god['ManaPerFive']
        self.mp5_pl = god['MP5PerLevel']
        self.phys_prot = god['PhysicalProtection']
        self.phys_prot_pl = god['PhysicalProtectionPerLevel']
        self.magic_prot = god['MagicProtection']
        self.magic_prot_pl = god['MagicProtectionPerLevel']

        if self.is_magical():
            self.power = god['MagicalPower']
            self.power_pl = god['MagicalPowerPerLevel']
            self.is_phys = False
        elif self.is_physical():
            self.power = god['PhysicalPower']
            self.power_pl = god['PhysicalPowerPerLevel']
            self.is_phys = True
        else:
            assert False, "Invalid Role: "+self.role

        self.ability = {}
        for i in range(1, 6):
            self.ability[i] = god['Ability_%d'%i]['Description']['itemDescription']
            self.ability[i]['name'] = god['Ability_%d'%i]['Summary']
            self.ability[i]['img'] = god['Ability_%d'%i]['URL']
            for item in self.ability[i]['menuitems']:
                if item['description'] == "Damage:":
                    self.ability[i]['menuitems'].remove(item)
        self.ability1_img = god['godAbility1_URL']
        self.ability2_img = god['godAbility2_URL']
        self.ability3_img = god['godAbility3_URL']
        self.ability4_img = god['godAbility4_URL']
        self.passive_img = god['godAbility5_URL']
        self.card_img = god['godCard_URL']
        self.icon_img = god['godIcon_URL']

    def is_physical(self):
        return self.role in ["Warrior", "Hunter", "Assassin"]

    def is_magical(self):
        return self.role in ["Mage", "Guardian"]


class Item(Entry):
    def __init__(self, item):
        self.is_god = False
        self.id = item['ItemId']
        self.name = item['DeviceName']
        self.tier = item['ItemTier']
        self.price = item['Price']
        self.icon_img = item['itemIcon_URL']
        self.is_starter = item['StartingItem']
        self.restricted_roles = item['RestrictedRoles']
        self.root_id = item['RootItemId']
        self.child_id = item['ChildItemId']
        self.info = item['ShortDesc']
        self.stats = item['ItemDescription']['Menuitems']
        self.passive = item['ItemDescription']['SecondaryDescription']
        self.is_phys = self.is_physical()
        self.is_magical = self.is_magical()

    def is_physical(self):
        for stat in self.stats:
            if stat["Description"] == "Physical Power":
                return True;
        for stat in self.stats:
            if stat["Description"] == "Magical Power":
                return False;
        return True;

    def is_magical(self):
        for stat in self.stats:
            if stat["Description"] == "Magical Power":
                return True;
        for stat in self.stats:
            if stat["Description"] == "Physical Power":
                return False;
        return True;


class SmiteDB:
    def __init__(self, constructor, db_path):
        self.constructor = constructor
        self.db_path = db_path

    def get_all(self):
        return self.db.values()

    def get(self, entry_id):
        try:
            return self.db[entry_id]
        except:
            return None

    def get_json(self):
        return json.dumps([entry.to_dict() for entry in self.get_all()])

    def save(self, entries_json):
        self.db = {}
        for entry_json in entries_json:
            if self._is_valid(entry_json):
                entry = self.constructor(entry_json)
                self.db[entry.id] = entry
        self._pre_dump()
        with open(self.db_path, 'wb') as db_file:
            pickle.dump(self.db, db_file, protocol=pickle.HIGHEST_PROTOCOL)

    def load(self):
        try:
            with open(self.db_path, 'rb') as db_file:
                self.db = pickle.load(db_file)
            return True
        except OSError:
            print("No DB file found in " + self.db_path)
            return False

    def _is_valid(self, entry_json):
        return True

    def _pre_dump(self):
        pass


class GodDB(SmiteDB):
    def __init__(self):
        super().__init__(God, 'gods.pickle')


class ItemDB(SmiteDB):
    def __init__(self):
        super().__init__(Item, 'items.pickle')

    def _is_valid(self, item_json):
        return (item_json['ActiveFlag'] == 'y') and (item_json['Type'] == "Item") and (item_json['ItemTier'] < 4)

    def _pre_dump(self):
        for item in self.get_all():
            item.total_price = self.get_total_price(item.id)

    def get_total_price(self, item_id):
        item = self.get(item_id)
        if item is None:
            print("Item ID %d not found"%item_id)
            return 0
        cost = item.price
        if item.child_id != 0:
            cost += self.get_total_price(item.child_id)
        return cost
