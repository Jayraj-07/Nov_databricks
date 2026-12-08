
'''
def reverse_string(text):
    result = ""
    for letter in text:
        result = letter + result
    return result

def is_palindrome(text):
    text=text.lower()
    reversed_text = reverse_string(text)
    return text == reversed_text

print(is_palindrome("Madam"))
print(is_palindrome("Hello, World!"))
print(is_palindrome(""))

'''

def get_top_two(numbers):
    max_number = numbers[0]
    for number in numbers:
        if number>max_number:
            max_number=number

    return max_number

def get_second_max(numbers):
    list_a=[]
    max_number = get_top_two(numbers)
    for number in numbers:
        if number<max_number:
            list_a.append(number)
    second_max = get_top_two(list_a)
    return (max_number, second_max)



print(get_second_max([40, 10, 90, 70]))    # (90, 70)
print(get_second_max([5, 1]))              # (5, 1)
print(get_second_max([3, 8, 8, 2]))        # (8, 3)   ← tricky: duplicate 8
print(get_second_max([-5, -2, -9]))