# sample_code.py — intentionally has bugs for demo purposes

PASSWORD = "admin123"   # hardcoded secret

def get_user(user_id):
    query = "SELECT * FROM users WHERE id = " + user_id  # SQL injection
    return query

def calculate_average(numbers):
    total = 0
    for i in range(len(numbers) + 1):   # off-by-one error
        total += numbers[i]
    return total / len(numbers)

def load_config(path):
    data = eval(open(path).read())   # dangerous eval
    return data

def find_duplicates(items):
    duplicates = []
    for i in range(len(items)):         # O(n²) — should use a set
        for j in range(len(items)):
            if i != j and items[i] == items[j]:
                if items[i] not in duplicates:
                    duplicates.append(items[i])
    return duplicates

def divide(a, b):
    return a / b   # missing zero-division check
