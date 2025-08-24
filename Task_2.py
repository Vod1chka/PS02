# Задание 2: Параметры запроса

# Используйте API, который позволяет фильтрацию данных через URL-параметры (например, https://jsonplaceholder.typicode.com/posts).
# Отправьте GET-запрос с параметром userId, равным 1.
# Распечатайте полученные записи.

import requests

params = {
    'q' : 'userId:1'
}
response = requests.get('https://api.github.com/search/repositories', params=params)
print(response.status_code)
print(f"Количество репозиториев пользователя с id 1: {response.json()['total_count']}")
