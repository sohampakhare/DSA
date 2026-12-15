arr=[10,18,29,38,45,55,68,75,84,96,99]
key=75
low=0
high=len(arr)-1
mid=low+high//2

while(low<=high):
    mid=(low+high)//2
    if arr[mid]==key:
        print("element present in array")
        break
    elif key>arr[mid]:
        low=mid+1
    else:
        high=mid-1
else:
    print("element not present in arr")