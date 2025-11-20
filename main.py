example_arr = [1, 4, 3, 2, 6]

def find_missing(arr):
    N = len(arr) + 1
    
    expected_sum = (N * (N + 1)) // 2 
    
    actual_sum = sum(arr)
    
    missing_number = expected_sum - actual_sum
    return missing_number

missing_sum = find_missing(example_arr)

print("Array:", example_arr)
print("Missing number:", missing_sum)