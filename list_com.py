# # List Example

# lst = [1, 2, 3, 4, 5]
# new_lst = []
# for num in lst:
#     new_lst.append(num*2)
# print(new_lst)

# List Comprehension Example
# new_lst = [expression for member in iterableob]

lst = [1, 2, 3, 4, 5]
new_lst = [num*2 for num in lst]
print(new_lst)

even_lst = []
for i in range(1,21):
    if i % 2 == 0:
        even_lst.append(i)
print(even_lst)

# new_lst = [expression for member in iterableobj if condition]
even_lst = [i - 1 for i in range(1,21) if i%2==0]
print(even_lst)

names = ['kyaw', 'aung', 'swe', 'mya']
emails_1 = [f"Hello {name} welcome to python class" for name in names]
emails_2 = [f"Hello {name} welcome to python class" for name in names if name.startswith('a')]
emails_3 = ["Hello " + name + " welcome to python class" for name in names]
print(emails_1)
print(emails_2)
print(emails_3)