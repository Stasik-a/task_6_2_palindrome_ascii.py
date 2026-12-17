text = input("Введіть рядок: ")

normalized = ""

for char in text:
    code = ord(char)

    # Перетворення великої латинської літери на малу
    if 65 <= code <= 90:
        char = chr(code + 32)
        code = ord(char)

    # Залишаємо лише латинські літери та цифри
    if 97 <= code <= 122 or 48 <= code <= 57:
        normalized += char

left = 0
right = len(normalized) - 1
is_palindrome = True

while left < right:
    if normalized[left] != normalized[right]:
        is_palindrome = False
        break

    left += 1
    right -= 1

if is_palindrome:
    print("Рядок є паліндромом.")
else:
    print("Рядок не є паліндромом.")