full_name = "Jessa Mae Candol"

# Build unsorted array: exclude spaces/symbols and discard duplicate letters
unsorted_array = []
for char in full_name.upper():
    if char.isalpha() and char not in unsorted_array:
        unsorted_array.append(char)


def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


sorted_array = quick_sort(unsorted_array)

print("─" * 44)
print("  ASSESSMENT 3.7 · SORTING ALGORITHMS")
print("─" * 44)
print(f"  Unsorted Array : {unsorted_array}")
print(f"  Sorted Array   : {sorted_array}")
print("─" * 44)
