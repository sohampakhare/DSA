
def Bubble_Sort(arr):
    n=len(arr)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


def Binary_Search(arr,key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            low = mid + 1

        else:
            high = mid - 1

    return -1


n = int(input("Enter number of elements: "))

arr = []

print("Enter array elements:")
for i in range(n):
    arr.append(int(input()))

Bubble_Sort(arr)

print("Sorted array:",arr)

key = int(input("Enter element to search: "))

result = Binary_Search(arr,key)

if result == -1:
    print("Element not found")
else:
    print("Element found at position:",result + 1)
