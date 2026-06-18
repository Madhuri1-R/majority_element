def majority_element(arr):
    count = 0
    candidate = None
    for x in arr:
        if count == 0:
           candidate = x
        if x == candidate:
            count += 1
        else:
            count -= 1
    if arr.count(candidate)>len(arr)//2:
        return candidate
    return "No majority element"  
n = int(input("Enter the number of elements:"))
arr = []
for i in range(n):
    num = int(input("Enter element value:"))
    arr.append(num)
result = majority_element(arr)  
print("Majority element is:",result)        