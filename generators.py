from faker import Faker


faker = Faker('ru_RU')

def generate_user_body():
    return {
        "email": f"{faker.user_name()}@yandex.ru",
        "password": faker.password(),
        "name": faker.user_name()
    }

def generate_random_email_password():
    return {
        "email": f"{faker.user_name()}@yandex.ru",
        "password": faker.password()
    }
