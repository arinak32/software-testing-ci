"""JSON-схема пользователя — та же, что в тестах Postman.

Схема описывает, какие поля обязательны и какого они типа.
Проверка выполняется библиотекой jsonschema.
"""

USER_SCHEMA = {
    "type": "object",
    "required": ["id", "name", "username", "email", "address", "phone", "website", "company"],
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "username": {"type": "string"},
        "email": {"type": "string"},
        "address": {
            "type": "object",
            "required": ["street", "suite", "city", "zipcode", "geo"],
            "properties": {
                "geo": {"type": "object", "required": ["lat", "lng"]},
            },
        },
        "phone": {"type": "string"},
        "website": {"type": "string"},
        "company": {"type": "object", "required": ["name", "catchPhrase", "bs"]},
    },
}
