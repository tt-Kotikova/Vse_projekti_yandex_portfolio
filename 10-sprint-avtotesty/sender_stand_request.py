import configuration
import requests
import data



def post_new_user(body):
    url = f"{configuration.BASE_URL}{configuration.USER_PATH}"
    return requests.post(url, json=body, headers=data.HEADERS)



def post_main_kits(name, token):
    new_headers = data.HEADERS.copy()
    new_headers["Authorization"] = f"Bearer {token}"
    new_body = data.KIT_DATA.copy()
    new_body["name"] = name
    url = f"{configuration.BASE_URL}{configuration.KITS_PATH}"
    return requests.post(url, json=new_body, headers=new_headers)
