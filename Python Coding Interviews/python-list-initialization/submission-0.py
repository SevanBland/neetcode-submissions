from typing import List


def create_list_with_value(size: int, index: int, value: int) -> List[int]:
    nums = [0] * size
    nums[index] = value
    return nums

# do not modify below this line
print(create_list_with_value(5, 3, 7))
print(create_list_with_value(1, 0, 5))
print(create_list_with_value(10, 9, 9))
print(create_list_with_value(10, 9, 0))
