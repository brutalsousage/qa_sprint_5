import random

def generate_credentials():
    names = ['ivan', 'alexey', 'roman', 'innokentiy', 'dmitry', 'mikhail', 'sergey', 'denis', 'andrey', 'arseniy', 'nikita', 'pavel', 'valery', 'vitaliy', 'fedor']
    surnames = ['ivanov', 'petrov', 'sidorov', 'smirnov', 'kuznetsov', 'popov', 'vasilev', 'pavlov', 'semenov', 'volkov', 'savelev', 'vojakov', 'griboedov', 'asadov']
    
    random_name = random.choice(names)
    random_surname = random.choice(surnames)
    name = f"{random_name}_{random_surname}"
    
    cohort = "32"
    digits = str(random.randint(100, 999))
    
    domains = ['gmail.com', 'yandex.ru', 'mail.ru', 'outlook.com', 'yahoo.com', 'hotmail.com', 'rambler.ru', 'vk.com']
    domain = random.choice(domains)
    
    email = f"{name}_{cohort}_{digits}@{domain}"
    password_length = random.randint(6, 16)
    password = ""
    
    symbols = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    
    for i in range(password_length):
        random_symbol = random.choice(symbols)
        password = password + random_symbol
    
    print(f"Generated name: {name}")
    print(f"Generated email: {email}")
    print(f"Generated password: {password}")
    
    return email, password, name 

