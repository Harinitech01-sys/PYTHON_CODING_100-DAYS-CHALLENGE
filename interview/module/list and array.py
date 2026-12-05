#1)Problem: Remove Duplicates from a Sorted Array
#2)Question 2 – Move Zeroes
#3)count all pair




#1)Problem: Remove Duplicates from a Sorted Array
#arr=list(map(int,input().split()))

# duplicate=[]

# for num in arr:
#     if num not in duplicate:
#         duplicate.append(num)
    
# print(duplicate)

#using pointer approach
# slow=0

# for i in range(1,len(arr)):
#     if arr[i]!=arr[slow]:
#         slow+=1
#         arr[slow]=arr[i]
# print(arr[:slow+1])


#Question 2 – Move Zeroes

arr=list(map(int,input().split()))
# zero=[]
# result=[]
# for num in arr:
#     if num==0:
#         zero.append(num)
#     else:
#         result.append(num)
    
# print(result+zero)
        
arr = list(map(int, input().split()))

slow = 0

for fast in range(len(arr)):
    if arr[fast] != 0:
        arr[slow], arr[fast] = arr[fast], arr[slow]
        slow += 1

print(arr)

#count all pair
arr = list(map(int, input().split()))
target = int(input())

count = 0

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] + arr[j] == target:
            count += 1

print(count)

#second largest number
arr = list(map(int, input().split()))

largest = float('-inf')
second_largest = float('-inf')

for num in arr:
    if num > largest:
        second_largest = largest
        largest = num

    elif num > second_largest and num != largest:
        second_largest = num

if second_largest == float('-inf'):
    print("No second largest element")
else:
    print(second_largest)