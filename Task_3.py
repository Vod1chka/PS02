# Задание 3: Отправка данных

# Используйте API, которое принимает POST-запросы для создания новых данных (например, https://jsonplaceholder.typicode.com/posts).
# Создайте словарь с данными для отправки (например, {'title': 'foo', 'body': 'bar', 'userId': 1}).
# Отправьте POST-запрос с этими данными.
# Распечатайте статус-код и содержимое ответа.
# В поле для ответа загрузи скриншоты сделанных заданий или ссылку на Git.

import requests

data = {
    'title': 'Тестовый post запрос',
    'body': 'Тестовый контент post запроса',
    'userId': 2
}

url = 'https://jsonplaceholder.typicode.com/posts'
response = requests.post (url, data=data)
print(response.status_code)
print(f"Ответ: {response.json()}")
