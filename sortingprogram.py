#sorting the number
def sorting():
    n = int(input("Enter number of elements:"))
    arr = []
    for i in  range(n):
        arr.append(int(input("Enter element:")))

    #bubble sort logic
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j] , arr[j + 1] = arr[j + 1] , arr[j]

    return arr

def sort(num):
    #sort method in python mainly works on lists
   # changes the original  list
    n = num
    n.sort()
    c = sorted(n)
    return n
    #sorted method
    #works on  any  iterable(list , tuple , set , string)
    #return a new sorted list

print("sorted numbers:", sorting())
nums= [1,2,5,7,3,5]
print(sort(nums))