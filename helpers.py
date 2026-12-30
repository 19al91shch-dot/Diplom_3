
import random
import string


def generate_random_email():
    """Генерирует случайный email."""
    random_string = ''.join(
        random.choices(string.ascii_lowercase + string.digits, k=10)
    )
    return f"test_{random_string}@yandex.kz"


def generate_random_password():
    """Генерирует случайный пароль."""
    return ''.join(
        random.choices(
            string.ascii_letters + string.digits,
            k=12
        )
    )


def generate_random_name():
    """Генерирует случайное имя."""
    names = ["Алексей", "Мария", "Иван", "Анна", "Дмитрий"]
    return random.choice(names)
