










arr = [2, 5, 7, 1, 3, 4]
low = 0
high = len(arr) - 1
mid = len(arr) // 2
temp = []
while low <= mid:
    if arr[low] <= arr[high]:
        temp.append(arr[low])
        low+=1
    else:
        temp.append(arr[high])
        high-=1

print(temp)


a = [1]
b = [1]
c = []
a_pointer = 0
b_pointer = 0

while a_pointer < len(a) and b_pointer < len(b):
    if a[a_pointer] <= b[b_pointer]:
        c.append(a[a_pointer])
        a_pointer +=1
    else:
        c.append(b[b_pointer])
        b_pointer+=1
if a_pointer == len(a):
    while b_pointer < len(b):
        c.append(b[b_pointer])
        b_pointer+=1
elif b_pointer == len(b):
    while a_pointer < len(a):
        c.append(a[a_pointer])
        a_pointer+=1

print(c)