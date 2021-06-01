import datetime
import hashlib
import requests
from enum import Enum

# Definitions
SVC_URL = "https://api.smitegame.com/smiteapi.svc/"


class LanguageCodes(Enum):
    English = 1
    German = 2
    French = 3
    Chinese = 5
    Spanish = 7
    Spanish_SA = 9
    Portuguese = 10
    Russian = 11
    Polish = 12


# Class
class SmiteApi:

    # Private Methods
    def __init__(self, dev_id, auth_key):
        self.dev_id = dev_id
        self.auth_key = auth_key
        self.session_id = None

    def _get_signature(self, api, timestamp):
        signature_str = self.dev_id + api + self.auth_key + timestamp
        signature_hash = hashlib.md5(signature_str.encode('utf-8'))
        return signature_hash.hexdigest()

    def _get_url_prefix(self, api, add_session_id=True):
        timestamp = datetime.datetime.utcnow().strftime("%Y%m%d%H%M%S")
        signature = self._get_signature(api, timestamp)
        url = SVC_URL + api + "json/" + self.dev_id + "/" + signature + "/"
        if add_session_id:
            url += self.session_id + "/"
        url += timestamp
        return url

    # Smite Debug APIs
    def ping(self):
        url = SVC_URL + "ping" + "json"
        return requests.get(url).json()

    def test_session(self):
        url = self._get_url_prefix("testsession")
        return requests.get(url).json()

    def get_data_used(self):
        url = self._get_url_prefix("getdataused")
        return requests.get(url).json()

    # Smite Main APIs
    def create_session(self):
        url = self._get_url_prefix("createsession", add_session_id=False)
        response = requests.get(url).json()
        assert response['ret_msg'] == 'Approved', 'Create session failed: '+response['ret_msg']
        self.session_id = response['session_id']

    def get_gods(self, language=LanguageCodes.English.value):
        url = self._get_url_prefix("getgods") + "/" + str(language)
        return requests.get(url).json()

    def get_items(self, language=LanguageCodes.English.value):
        url = self._get_url_prefix("getitems") + "/" + str(language)
        return requests.get(url).json()

    def get_server_status(self):
        url = self._get_url_prefix("gethirezserverstatus")
        return requests.get(url).json()

    def get_patch_info(self):
        url = self._get_url_prefix("getpatchinfo")
        return requests.get(url).json()

    def get_patch_version(self):
        patch_info = self.get_patch_info()
        return float(patch_info['version_string'])
