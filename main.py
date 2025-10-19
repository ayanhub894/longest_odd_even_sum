def longest_odd_even_subarray(arr): 
    max_length = 0 
    current_length = 1 
    for i in range(1, len(arr)): 
        if (arr[i] % 2) != (arr[i - 1] % 2): 
            current_length += 1 
        else: 
            max_length = max(max_length, current_length) 
            current_length =1 
    max_length = max(max_length, current_length)

    return max_length 

array = [5, 10, 20, 6, 3, 8,7,11] 
result = longest_odd_even_subarray(array) 
print("Length of the longest odd-even subarray is:", result)