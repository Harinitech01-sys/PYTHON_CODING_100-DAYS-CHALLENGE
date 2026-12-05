#1)two sum
#2)Problem: First Non-Repeating Character
#Q3) — First Repeating Element

#1)two sum
#using brute force approach o(n^2)
# arr=list(map(int,input().split()))
# target=int(input())

# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
#         if arr[i]+arr[j]==target:
#             print(i,j)
     
#using hash fn    o(n)   
# arr = list(map(int, input().split()))
# target = int(input())

# seen = {}

# for i in range(len(arr)):
#     needed = target - arr[i]

#     if needed in seen:
#         print([seen[needed], i])
#         break

#     seen[arr[i]] = i
    
#Problem: First Non-Repeating Character
# s=input()

# freq={}

# for ch in s:
#     freq[ch]=freq.get(ch,0)+1
    
# for ch in s:
#     if freq[ch]==1:
#         print(ch)
#         break
# else:
#     print("-1")

#Q7/10 — First Repeating Element
# arr = list(map(int, input().split()))

# seen = set()

# for num in arr:
#     if num in seen:
#         print(num)
#         break
#     seen.add(num)
# else:
#     print(-1)