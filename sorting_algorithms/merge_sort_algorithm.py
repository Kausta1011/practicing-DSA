#Combined arr for the actual merge in MErge Sort
def merge(arr, low, mid, high):
    temp = []
    left = low
    right = mid+1
    while left <= mid and right <=high:
        if arr[left] <= arr[right]:
            temp.append(arr[left])
            left+=1
        else:
            temp.append(arr[right])
            right+=1

    while left <= mid:
        temp.append(arr[left])
        left+=1
    while right <= high:
        temp.append(arr[right])
        right+=1

    for i in range(len(temp)):
        arr[low+i] = temp[i]
    return arr


def mergeSort(arr, low, high):
    if low >= high:
        return
    mid = (low + high) // 2
    mergeSort(arr,low,mid)
    mergeSort(arr,mid+1,high)
    merge(arr,low,mid,high)



arr = [7, 2, 5, 4, 1, 3]
mergeSort(arr, 0, len(arr) - 1)
print(arr)   # expect [1, 2, 3, 4, 5, 7]













# #Separate halves for understanding
# a = [1]
# b = [1]
# c = []
# a_pointer = 0
# b_pointer = 0

# while a_pointer < len(a) and b_pointer < len(b):
#     if a[a_pointer] <= b[b_pointer]:
#         c.append(a[a_pointer])
#         a_pointer +=1
#     else:
#         c.append(b[b_pointer])
#         b_pointer+=1

# while b_pointer < len(b):
#     c.append(b[b_pointer])
#     b_pointer+=1

# while a_pointer < len(a):
#     c.append(a[a_pointer])
#     a_pointer+=1

# print(c)
