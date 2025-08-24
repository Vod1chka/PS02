# Задание 1: Получение данных

# Импортируйте библиотеку requests.
# Отправьте GET-запрос к открытому API (например, https://api.github.com) с параметром для поиска репозиториев с кодом html.
# Распечатайте статус-код ответа.
# Распечатайте содержимое ответа в формате JSON.

import requests
import pprint

response = requests.get('https://api.github.com')
print(response.status_code)
pprint.pprint (response.json())
