# Мирошниченко Таня, 49-я когорта - Финальный проект, Инженер по тестированию расширенный

import datetime
import sender_stand_request
import data


def test_new_order_and_get_order_track():
    request_body = data.order_body.copy()
    tomorrow_date = (datetime.datetime.now() + datetime.timedelta(days=1)).strftime("%Y-%m-%d")
    request_body["deliveryDate"] = tomorrow_date
    
    response = sender_stand_request.post_new_order(request_body)
  
    order_track = response.json()["track"]
    
    get_response = sender_stand_request.get_order_track(order_track)
    
    assert get_response.status_code == 200

    
