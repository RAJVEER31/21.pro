def array_length_recursive(arr):
    if arr == []:
        return 0
    else:
        return 1 + array_length_recursive(arr[1:])
    
print("enter array elements separated by space:")
user_input = input()
array = user_input.split()
length = array_length_recursive(array)
print("Length of the array is:", length)
