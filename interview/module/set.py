#Intersection of Two Arrays

arr1 = [1, 2, 2, 3, 4]
arr2 = [2, 3, 5, 6]
result=[]

for i in arr1:
    if i in arr2 and i not in result:
        result.append(i)
print(result)