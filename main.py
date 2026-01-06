def longest_consecutive_ones(n):
    max_len = 0
    current_len = 0
    
    while n:
        if n & 1:
            current_len += 1
            max_len = max(max_len, current_len)
        else:
            current_len = 0
        n >>= 1
    
    return max_len


# Test
print(longest_consecutive_ones(7))    # 111 -> 3
print(longest_consecutive_ones(12))   # 1100 -> 2
print(longest_consecutive_ones(1023)) # 1111111111 -> 10