def multiply_list(nums: list[int], m: int = 2) -> list[int]: #2 по умолчанию типизация
    res = []
    for num in nums:
        res.append(num * m)
    return res

s: str = input("Введите список чисел через пробел: ")
lst: list[int] = [] #внутри числа
tmp: str = "" #Временные числа
for char in s:
    if char.isdigit():#Если число то в тмп
        tmp += char
    elif char == " ":
        if tmp != "":
            lst.append(int(tmp))
            tmp = "" #Чистим
if tmp != "":
    lst.append(int(tmp))
m_in: str = input("Введите множитель (по умолчанию 2): ")
m: int = 2
if m_in.isdigit():
    m = int(m_in)
print(f"Результат (функция): {multiply_list(lst, m)}")
multiply_lambda = lambda x, y: list(map(lambda i: i * y, x))
print(f"Результат (лямбда-функция): {multiply_lambda(lst, m)}")