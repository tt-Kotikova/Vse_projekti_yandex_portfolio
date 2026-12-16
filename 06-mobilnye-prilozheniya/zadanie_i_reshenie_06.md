# Тестирование мобильных приложений

## Задание

**Задание 1. Тест-кейсы**
К затронутым рефакторингом требованиям написать тест-кейсы. Для блока «Настройки» (город, язык, тёмная тема) применить попарное тестирование и составить таблицу комбинаций. Для требования «Маршрут и выбранные станции сохраняются в истории после того, как пользователь построил маршрут» применить таблицу принятия решений и спроектировать тесты на её основе.

**Задание 2. Чек-лист**
Написать регрессионный чек-лист с учётом мобильной специфики: определить функциональность Яндекс.Метро, взаимодействующую с устройством, зафиксировать мобильные проверки, учесть проверки для любого мобильного приложения (например, обновление).

**Задание 3. Тестирование**
Протестировать мобильное приложение по тест-кейсам и чек-листу на эмуляторе Honor 8 (Android 9.0 Pie, 1080×1920, 5.5"). Завести баг-репорты.

**Задание 4. Отчёт о тестировании**
Оформить отчёт: окружение, версия приложения, покрытие требований тест-кейсами, техники тест-дизайна, регрессионный чек-лист, статистика, список багов по приоритетам, вывод о готовности к релизу.

## Решение

Задание 1

Написала тест-кейсы на затронутые требования: 

настройки - https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=0#gid=0 

кнопка «Детали маршрута» - https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=885200679#gid=885200679 

история маршрута - https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=355229322#gid=355229322 

выбор станции на карте - https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=1678320225#gid=1678320225 

построение маршрута - https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=1823802588#gid=1823802588

лонг-тап - https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=348307308#gid=348307308

временной интервал - https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=690822124#gid=690822124 

ориентация экрана - https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=1160202355#gid=1160202355

интернет-соединение - https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=563302654#gid=563302654


Для блока «Настройки» применила попарное тестирование — https://docs.google.com/spreadsheets/d/10Ur2gLGVHioze-S82jpRsuwSVZRJ534aAVcGn344alM/edit?gid=0#gid=0 

Для истории маршрута составила таблицу принятия решений — https://docs.google.com/spreadsheets/d/1iA-f_aKCHEtpVKr-kxUB2ilS1xCZIIuy_LxUVmmWxMc/edit?gid=0#gid=0

Задание 2

Написала регрессионный чек-лист с мобильной спецификой (сети, геолокация, авиарежим, звонок, ориентация, энергосбережение, обновление) — https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=1824320220#gid=1824320220 

Задание 3

Провела тестирование на эмуляторе Honor 8 (Android 9.0 Pie, 1080×1920, 5.5") по 91 тест-кейсу и 91 проверке чек-листа:
Из 91 тест-кейса успешно прошло 52, не прошло 28, заблокировано 9 тестов, не поддерживается на тестируемом устройстве 2.
Из 91 проверок чек-листа успешно прошло 78, не прошло 4, заблокировано 7, не поддерживается на тестируемом устройстве 2.
Общее количество тестов 182
Общее количество успешных тестов 130
Общее количество неуспешных тестов 32
Общее количество заблокированных тестов 16
Общее количество не поддерживаемых тестов 4

Завела баг-репорты по приоритетам:

Желательный (тривиальный) - https://docs.google.com/spreadsheets/d/1EJS-dbAAwzH4fWp7J-wcz5A7szwBds7euumbRtfp1uc/edit?gid=1186534874#gid=1186534874 

Стандартный (незначительный) - https://docs.google.com/spreadsheets/d/1EJS-dbAAwzH4fWp7J-wcz5A7szwBds7euumbRtfp1uc/edit?gid=1204768293#gid=1204768293 

Задание 4

7. Оформила отчёт: https://docs.google.com/document/d/1ACPVfRqYZX_Xwe-ilPHaUWqLQ7T7nhy0G2fiFDiL7O8/edit?tab=t.k6bdp9tufj14 
8. Составила список серых зон — https://docs.google.com/spreadsheets/d/1zezU0MGqtVWVL15pIwSzGJM13vZJSkm6IYl5472U0A4/edit?gid=1740548862#gid=1740548862

## Инструменты
Google Таблицы, Android Studio (эмулятор Honor 8), Google Документы, draw.io.

## Навыки
Тест-кейсы, чек-листы, попарное тестирование, таблица принятия решений, КЭ и ГЗ, баг-репорты, отчёт о тестировании, мобильное тестирование, регрессия.
