#!/usr/local/bin/python3
from SmiteLab import SmiteLab

DEV_ID = "3732"
AUTH_KEY = "01D63DA71C424238BFB34FA9A36C543C"

smite_lab = SmiteLab(DEV_ID, AUTH_KEY)
smite_lab.connect_to_svc()
items = smite_lab.smite_api.get_items()
print(items)
