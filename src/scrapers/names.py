from faker import Faker

fake = Faker()

def generate_name():
    return fake.name()
