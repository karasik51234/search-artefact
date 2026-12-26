text = input("Введите сообщение: ")
length_text = len(text)
print(f"Количество символов в строке: {length_text}")
print(f"Второй символ в строке: {text[1]}")
print(f"Последний символ в строке: {text[-1]}")
print(f"Первые три символа: {text[0:3]}")
print(f"Последние три символа: {text[-3:]}")

color_name = int(input("Выберете цвет для покраски (1. красный 2. синий 3. зеленый): "))
color_start = int(input("Введите индекс начала покраски текста: "))
color_end = int(input("Введите индекс окончания покраски текста: "))
if color_name == 1:
    colorized_text = f"{text[:color_start]}\u001b[31m{text[color_start:color_end]}\u001b[0m{text[color_end:]}"
elif color_name == 2:
    colorized_text = f"{text[:color_start]}\u001b[34m{text[color_start:color_end]}\u001b[0m{text[color_end:]}"
elif color_name == 3:
    colorized_text = f"{text[:color_start]}\u001b[32m{text[color_start:color_end]}\u001b[0m{text[color_end:]}"
print(colorized_text)

old_char = input("Введите символ, который вы хотите заменить: ")
new_char = input("Введите символ, на который вы хотите заменить символ: ")
modified_text = text.replace(old_char, new_char)
print(modified_text)

even_chars = modified_text[1::2]
odd_chars = modified_text[0::2]
print(f"Четные буквы: {even_chars}")
print(f"Нечетные буквы: {odd_chars}")

reversed_text = modified_text[::-1]
print(f"Инверсия: {reversed_text}")

middle_text = length_text // 2
swapped_text = modified_text[middle_text:] + modified_text[:middle_text]
print(f"Смена мест первой и второй части текста: {swapped_text}")

