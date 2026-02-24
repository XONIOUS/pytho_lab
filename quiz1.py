#Q1
# print("the sum of 1 to 5:",1+2+3+4+5)
#Q2-1
# n = 1
# s = 0

# while n <= 100:
#     s = s + n
#     n = n + 2

# print(s)
#Q2-2
# num = int(input("Enter a positive integer: "))

# if num % 2 == 0:
#     print("Even number")
# else:
#     print("Odd number")
#Q3
# print('*' * 10)
# print('# ' * 10)
#Q4
# name = "David Doe"
# address = "1600 Wilshire Blvd, Los Angeles, CA 90017"

# print(name)
# print(address)
#Q5
# x=1
# y=0
# print(x and y)
# print(x or y)
# print(not x)
# print(not y)  

#Q6
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# if a < b:
#     print(a, b)
# else:
#     print(b, a)

#Q7
# adult = int(input("Are you an adult? (1 if you are an adult, 0 if you are minor): "))
# married = int(input("Are you married? (1 if you are married, 0 if you are single): "))

# if adult == 1 and married == 1:
#     print("You are an adult who is married.")
# elif adult == 1 and married == 0:
#     print("You are an adult who is single.")
# elif adult == 0 and married == 1:
#     print("You are a minor who is married.")
# else:
#     print("You are a minor who is single.")

#Q8

# for num in range(2, 13):
#     for i in range(2, num):
#         if num % i == 0:
#             print(num, "Composite")
#             break
#     else:
#         print(num, "Prime")

#Q9

# for num in range(100, 1000):
#     a = num // 100
#     b = (num // 10) % 10
#     c = num % 10
    
#     if num == a**3 + b**3 + c**3:
#         print(num)

#Q10

# l1 = ["i like", "i love"]
# l2 = ["pancake.", "kiwi juice.", "esspresso."]

# for i in l1:
#     for j in l2:
#         print(i, j)
#Q11
# person = {"Name": "David Doe", "Age": 25,"Weight":82,"job":"Data Scientist"}

# print("person:", person)

#Q12
# lst = [5,6,3,9,2,12,3,8,7]

# for i in range(len(lst)-1):
#     if lst[i] > lst[i+1]:
#         lst[i], lst[i+1] = lst[i+1], lst[i]

# print('lst:', lst)

#Q13
# a = [[1, 2], [3, 4], [5, 6]]
# b = []

# for row in a:
#     for item in row:
#         b.append(item)

# print(b)

#Q14
# maria = {'korean': 90, 'english': 85, 'math': 92, 'science': 90}

# avg = sum(maria.values()) / len(maria)

# print(avg)


#Q15
# import copy

# school = {"student1": {"name": "kim"}}
# school2 = copy.deepcopy(school)

# print(school is school2)
# School = {'kim':{'age':16,'hei':170,'grade':3}, 'lee':{'age':17,'hei':165,'grade':2}, 'park':{'age':15,'hei':160,'grade':1}}

# print(School)

#Q16

# scores = (
#     ("Hyun", 88, 95, 90),
#     ("Min", 70, 85, 80),
#     ("Jae", 90, 88, 92),
#     ("Soo", 85, 91, 87)
# )

# names, english, math, science = zip(*scores)

# avg = sum(math) / len(math)

# print(avg)



