def check_letters(text):
    results = []
    for line in text.split('\n'):
        if 'м' in line:
            m_type = 'русская'
        else:
            m_type = 'английская'

        if 'х' in line:
            x_type = 'русская'
        elif 'x' in line:
            x_type = 'английская'
        else:
            x_type = 'отсутствует'

        results.append({
            'строка': line,
            'буква м': m_type,
            'буква х': x_type
        })
    return results

# Пример использования
text = """
винт м4 х12 4762
"""

results = check_letters(text)
for res in results:
    print(f"Строка: {res['строка']}")
    print(f"Буква 'м': {res['буква м']}")
    print(f"Буква 'х': {res['буква х']}")
    print()
