def biggest_sum(numbers : list[int]) -> int:
    numbers_sum = [numbers[i] + numbers[i+1] for i in range(len(numbers)-1)]
    return max(numbers_sum)

assert biggest_sum([1, 5, 3, 9]) == 12
assert biggest_sum([1, 9, 3, 2]) == 12
assert biggest_sum([10, 9, 3, 2]) == 19




