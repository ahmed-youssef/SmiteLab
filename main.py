#!/usr/bin/python3

from ItemBuilder import ItemBuilder


DEV_ID = "3732"
AUTH_KEY = "01D63DA71C424238BFB34FA9A36C543C"

item_builder = ItemBuilder(DEV_ID, AUTH_KEY)
item_builder.connect_to_svc()
item_builder.update_dbs()

#Webersver:
#1) Listen for god and item requests
#2) Check for updates to gods and items.

