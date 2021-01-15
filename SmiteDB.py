import json

class God:
    def __init__(self, god):
        self.id = god['id']
        self.name = god['Name']
        self.role = god['Roles']
        self.speed = god['Speed']

        self.attack_speed = god['AttackSpeed']
        self.attack_speed_pl = god['AttackSpeedPerLevel']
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
        elif self.is_physical():
            self.power = god['PhysicalPower']
            self.power_pl = god['PhysicalPowerPerLevel']
        else:
            assert False, "Invalid Role: "+self.role

        self.ability1_img = god['godAbility1_URL']
        self.ability2_img = god['godAbility2_URL']
        self.ability3_img = god['godAbility3_URL']
        self.ability4_img = god['godAbility4_URL']
        self.passive_img = god['godAbility5_URL']
        self.card_img = god['godCard_URL']
        self.icon_img = god['godIcon_URL']
        #TODO: Abilities and basic attack
#        self. = god['basicAttack']['itemDescription']['menuitems']
    
    def toJSON(self):
        return str(json.dumps(self.__dict__))

    def is_physical(self):
        return self.role in ["Warrior", "Hunter", "Assassin"]

    def is_magical(self):
        return self.role in ["Mage", "Guardian"]


class Item:
    def __init__(self, item):
        self.id = item['ItemId']
        self.name = item['DeviceName']
        self.tier = item['ItemTier']
        self.price = item['Price']
        self.img = item['itemIcon_URL']
        self.is_starter = item['StartingItem']
        self.restricted_roles = item['RestrictedRoles']
        self.root_id = item['RootItemId']
        self.child_id = item['ChildItemId']
        #TODO: Item Stats
#        self. = item['ItemDescription']['Menuitems']
#        self.passive = item['SecondaryDescription']


class GodDB:
    def __init__(self, gods_json):
        self.db = {}
        for god_json in gods_json:
            god = God(god_json)
            self.db[god.id] = god

    def get(self, god_id):
        try:
            return self.db[god_id]
        except:
            return None

    def get_all(self):
        return self.db.values()


class ItemDB:
    def __init__(self, items_json):
        self.item_db = {}
        for item_json in items_json:
            if self._is_valid(item_json):
                item = Item(item_json)
                self.item_db[item.id] = item

    def _is_valid(self, item):
        return (item['ActiveFlag'] == 'y') and (item['Type'] == "Item")

    def get_item(self, item_id):
        return self.item_db[item_id]

    def get_item_by_name(self, item_name):
        for item in self.item_db.values():
            if item.name == item_name:
                return item
        return None

    def get_total_price(self, item_id):
        item = self.get_item(item_id)
        cost = item.price
        if item.tier > 1:
            cost += self.item_db[item.root_id].price
        if item.tier == 3:
            cost += self.item_db[item.child_id].price
        return cost
    
       
