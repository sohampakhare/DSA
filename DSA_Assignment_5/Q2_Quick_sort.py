
def Quick_Sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    left =[x for x in arr[1:] if x <= pivot]
    right =[x for x in arr[1:] if x > pivot]

    return Quick_Sort(left) + [pivot] + Quick_Sort(right)


n =int(input("Enter number of elements: "))

arr = []

print("Enter array elements:")
for i in range(n):
    arr.append(int(input()))

sorted_arr =Quick_Sort(arr)

print("Sorted array:",sorted_arr)
