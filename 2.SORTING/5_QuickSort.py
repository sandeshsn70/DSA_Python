def partition(nums, low, high):
    pivot = nums[low]
    i, j = low, high

    while i < j:
        while i <= high - 1 and nums[i] <= pivot:
            i += 1
        while j >= low + 1 and nums[j] > pivot:
            j -= 1

        if i < j:
            nums[i], nums[j] = nums[j], nums[i]

    nums[low], nums[j] = nums[j], nums[low]
    return j

def QuickSort(nums, low, high):
    if low < high:
        p_ind = partition(nums, low, high)
        QuickSort(nums, low, p_ind - 1)
        QuickSort(nums, p_ind + 1, high)


nums = [3, 2, 1, 5, 6, 7, 8, 9, 15]
QuickSort(nums, 0, len(nums) - 1)
print(nums)
