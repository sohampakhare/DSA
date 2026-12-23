
def Merge_Sort(arr):
    slice_count=0
    
    if len(arr) > 1:
        mid=len(arr) // 2

        left =arr[:mid]
        right =arr[mid:]

        Merge_Sort(left)
        Merge_Sort(right)

        i = j = k = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] =left[i]
                i +=1
            else:
                arr[k] =right[j]
                j += 1
            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


arr = [28, 17, 44, 5, 10, 81, 11]

Merge_Sort(arr)

print("Sorted array:", arr)
