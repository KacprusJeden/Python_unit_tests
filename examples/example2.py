def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


database = {
    1: 'Alice',
    2: 'Bob',
    3: 'Charles'
}

def get_user_id(user_id):
    return database.get(user_id)