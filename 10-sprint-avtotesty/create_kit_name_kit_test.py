import sender_stand_request 
import data



def get_user_token():
    res = sender_stand_request.post_new_user(data.USER_DATA)
    json_data = res.json()
    return json_data["authToken"]



def positive_assert_get_status_code_201(name):
    res = sender_stand_request.post_main_kits(name, get_user_token())
    json_data = res.json()
    assert res.status_code == 201
    assert json_data["name"] == name



def negative_assert_get_status_code_400(body):
    res = sender_stand_request.post_main_kits(body, get_user_token())
    assert res.status_code == 400


# Тест 1. Успешное создание пользователя и личного набора, допустимое количество символов (1)
#  Код ответа — 201
# В ответе поле name совпадает с полем name в запросе 
# Параметр name состоит из 1 символа
def test_create_kit_1_letter_in_name_get_success_response():
    positive_assert_get_status_code_201("а")

# Тест 2. Успешное создание пользователя и личного набора, допустимое количество символов (511)
#  Код ответа — 201
# В ответе поле name совпадает с полем name в запросе 
# Параметр name состоит из 511 символов
def test_create_kit_511_letter_in_name_get_success_response():
    positive_assert_get_status_code_201("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabC")

# Тест 3. Ошибка, количество символов меньше допустимого (0)
#  Код ответа — 400
# В ответе поле name совпадает с полем name в запросе
# Параметр name состоит из 0 символов
def test_create_kit_0_letter_in_name_get_error_response():
    negative_assert_get_status_code_400("")

# Тест 4. Ошибка, количество символов больше допустимого (512)
#  Код ответа — 400
# В ответе поле name совпадает с полем name в запросе
# Параметр name состоит из 512 символов
def test_create_kit_512_letter_in_name_get_error_response():
    negative_assert_get_status_code_400("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcD")

# Тест 5. Успешное создание пользователя и личного набора, разрешены английские буквы: (QWErty)
#  Код ответа — 201
# В ответе поле name совпадает с полем name в запросе 
# Параметр name состоит из символов QWErty
def test_create_kit_english_letters_in_name_get_success_response():
    positive_assert_get_status_code_201("QWErty")

# Тест 6. Успешное создание пользователя и личного набора, разрешены русские буквы: (Мария)
#  Код ответа — 201
# В ответе поле name совпадает с полем name в запросе 
# Параметр name состоит из символов Мария
def test_create_kit_russian_letters_in_name_get_success_response():
    positive_assert_get_status_code_201("Мария")

# Тест 7. Успешное создание пользователя и личного набора, разрешены спецсимволы: ("№%@")
#  Код ответа — 201
# В ответе поле name совпадает с полем name в запросе 
# Параметр name состоит из символов "№%@"
def test_create_kit_special_symbol_in_name_get_success_response():
    positive_assert_get_status_code_201("№%@")

# Тест 8. Успешное создание пользователя и личного набора, разрешены пробелы: (" Человек и КО ")
#  Код ответа — 201
# В ответе поле name совпадает с полем name в запросе 
# Параметр name состоит из символов " Человек и КО "
def test_create_kit_spaces_in_name_get_success_response():
    positive_assert_get_status_code_201(" Человек и КО ")                                     

# Тест 9. Успешное создание пользователя и личного набора, разрешены цифры: ("123")
#  Код ответа — 201
# В ответе поле name совпадает с полем name в запросе 
# Параметр name состоит из символов "123"
def test_create_kit_numbers_in_name_get_success_response():
    positive_assert_get_status_code_201("123")

# Тест 10. Ошибка, параметр не передан в запросе
#  Код ответа — 400
# В ответе поле name совпадает с полем name в запросе
# Параметр name не передан
def test_create_kit_no_name_get_error_response():
    new_body = data.KIT_DATA.copy()
    new_body.pop("name")
    negative_assert_get_status_code_400(new_body)

# Тест 11. Ошибка, передан другой тип параметра (число)
#  Код ответа — 400
# В ответе поле name совпадает с полем name в запросе
# Параметр name состоит из чисел
def test_create_kit_number_in_name_get_error_response():
    negative_assert_get_status_code_400(123)
