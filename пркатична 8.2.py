
numbers = input("Введіть цілі числа через пробіл: ")
num_list = numbers.split()
result = ''
for num in num_list:
    result += 'x=' + num + ' '

print("Результат:", result.strip())
