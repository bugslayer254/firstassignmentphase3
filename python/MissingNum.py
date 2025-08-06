	
#Given a list containing n distinct numbers from 0 to n, find the missing number.
I#nput: [3, 0, 1]
#Output: 2

def find_missing_number(nums):
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum