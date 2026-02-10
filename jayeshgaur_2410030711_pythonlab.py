#program 1

# print("Hello World")
# print("Welcome to Python Programming!")

#program 2

# print("Name:Jayesh Gaur")
# print("Email:jayesh.gaur.cs28@gmail.com")
# print("Phone:+91-8130446964")
# print("Address:noida, India")

#program 3

# radius = 4
# circumference = 2 * 3.14 * radius
# print(circumference)

# program 4

# radius = 9
# area = 3.14 * radius ** 2
# print(area)

#program 5

# base = 5
# height = 8
# area = 0.5 * base * height
# print(area)

#program 6

# principal = 10000
# rate = 10
# time = 4
# interest = (principal * rate * time) / 100
# total_amount = principal + interest
# print("intrest:",interest)
# print("total amount:",total_amount)

#program 7

# celsius = float(input("Enter temperature in Celsius: "))
# fahrenheit = (celsius * 9/5) + 32
# print("farhenheit:" ,fahrenheit,"F")

#program 8

# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
# num3 = float(input("Enter third number: "))
# average = (num1 + num2 + num3) / 3
# print("Average:",average)

#program 9

# length = float(input("Enter length of rectangle: "))
# width = float(input("Enter width of rectangle: "))
# area = length * width
# perimeter = 2 * (length + width)
# print("Area:",area)
# print("Perimeter:",perimeter)

# program 10

# birth_year = int(input("Enter your birth year: "))
# current_year = 2026  
# age_years = current_year - birth_year
# age_days = age_years * 365  
# print("Your age:",age_years," years")
# print("Your age in days: ",age_days)

#program 11

# integer = [1,2,3,4,5,6,8,0,7]
# n=len(integer)
# for i in range (n//2):
#     temp=integer[i]
#     integer[i]=integer[n-i-1]
#     integer[n-i-1]=temp
# print("reversed array:" ,integer)

#program 12

# max=integer[0]
# min=integer[0]
# for num in integer:
#     if num < min:
#         min=num
#     if num > max:
#         max=num
# print("minimum value:",min)
# print("maximum value:",max)

#program 13:

# arr=[1,2,3,4,5]
# pos1=0
# pos5=0
# for i in range(len(arr)):
#      if arr[i] ==1:
#          pos1=i
#      if arr[i] ==5:
#          pos5=i
# value5 = arr[pos5]
# arr.pop(pos5)
# arr.insert(pos1,value5)           
# print(arr)

#program 14:

# sum=[2,3,-8,7,-1,2,3]
# def max_subarray_sum(sum):

#     max_so_far=sum[0]
#     current_max=sum[0]

#     for i in range(1,len(sum)):
#        current_max = max(sum[i],current_max +sum[i])

#        max_so_far = max(max_so_far,current_max)
#     return max_so_far
# sum=[2,3,-8,7,-1,2,3]
# result=max_subarray_sum(sum)
# print("maximum sum:",result)

#program 15

# nums=[3,2,4]
# target=6
# def twosum(nums,target):
#     n=len(nums)
#     for i in range(n):
#         for j in range(i+1,n):
#          if nums[i]+nums[j]==target:
#             return[i,j]
#     return[]
# print(f"Result:{twosum([3,2,4],6)}")

#program 16

# arr= [1, 3, 5, 8, 9, 2, 6, 7, 6, 8, 9]
# max_reach=arr[0]
# steps_left=arr[0]
# jumps=1
# n=len(arr)
# for i in range(1,n-1):
#     max_reach=max(max_reach,i+arr[i]) 
#     steps_left -= 1
#     if steps_left==0:
#         jumps+=1
# print("jumps required:",jumps) 

#program 17

# def leaders(arr):
#     n=len(arr)
#     leaders = []
#     max_from_right = arr[n-1]
#     leaders.append(max_from_right)

#     for i in range(n-2,-1,-1):
#         if arr[i] >= max_from_right:
#             max_from_right = arr[i]
#             leaders.append(max_from_right)
#     leaders.reverse()
#     return leaders
# arr = [16, 17, 4, 3, 5, 2]
# print(leaders(arr))

#program 18:calculate the factorial of a given number

# def factorial(n):
#     factors = []
#     fact = 1
#     for i in range (1,n+1):
#         fact *= i
#         factors.append(fact)
#     return factors


# num= 8
# print("factorial array is:",factorial(num))

#program 19:given a number x and an array of integers find the smallest subarray with sum greater than the given value.if such a subarray does not exist return 0

# arr = [1,10,5]
# x=11
# def smallest_subarray(arr,x):
#     n=len(arr)
#     current_sum=0
#     left=0
#     min_length=n+1
#     for right in range(n):
#         current_sum += arr[right]

#         while current_sum > x:
#             min_length = min(min_length,right - left + 1)
#             current_sum -= arr[left]
#             left += 1
#     if min_length == n + 1:
#         return 0
#     return min_length

# print(smallest_subarray(arr, x))

# program 20:given cetain number of packets of chocolate distribute in 5 students
#condition 1:only one packet each student
#condition 2:difference between max number of chocolates given to a student and min number of chocolates given to student is minimum and return that minimum possible difference
arr=[3,4,1,9,56,7,9,12]
students=5
arr.sort()
n=len(arr)
min_diff=arr[students-1]-arr[0]
for i in range(n - students + 1):
    diff = arr[students+i- 1] - arr[i]
    if diff < min_diff:
        min_diff = diff
print("Minimum possible difference:", min_diff)




