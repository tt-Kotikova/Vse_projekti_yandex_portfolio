import configuration
import requests
import data


def post_new_order(body):
    url = f"{configuration.URL_SERVICE}{configuration.MAIN_ORDER_PATH}"
    return requests.post(url, json=body, headers=data.headers)

def get_order_track(track):
    url = f"{configuration.URL_SERVICE}{configuration.MAIN_TRACK_PATH}"
    params = {"t":track}
    return requests.get(url, params=params, headers=data.headers)

    
