
def move_numbers(nums : list[int] ) -> list:
    zero = []
    positive = []
    negative = []
    for num in nums:
        if num == 0:
            zero.append(num)
        elif num > 0:
            positive.append(num)
        else:
            negative.append(num)
    nums.clear()
    nums = zero + positive + negative
    return nums
    


nums = [8, -8, 0, 5, -2, 6, -3, 7]
print(move_numbers(nums))