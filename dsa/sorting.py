# Bubble Sort with key (Remove key for normal arrays): O(n^2)
def bubble_sort(elements, key):

    for i in range(len(elements) - 1):
        swapped = False
        for j in range(len(elements) - 1):
            print(elements[j][key], elements[j + 1][key])
            if elements[j][key] > elements[j + 1][key]:

                elements[j], elements[j + 1] = elements[j + 1], elements[j]
                swapped = True
        if not swapped:
            break
    return elements

# --------------------------Quick Sort: AC O(nlogn), WC O(n^2)---------------------

def partition_elements(arr, start_index, end_index):
    pivot_index = start_index
    pivot_element = arr[pivot_index]
    while start_index < end_index:
        while start_index < len(arr) and arr[start_index] <= pivot_element:
            start_index += 1
        while arr[end_index] > pivot_element:
            end_index -= 1
        if start_index < end_index:
            arr[end_index], arr[start_index] = arr[start_index], arr[end_index]
    arr[pivot_index], arr[end_index] = arr[end_index], arr[pivot_index]
    return end_index

def quick_sort(arr, start_index, end_index):
    if start_index < end_index:
        pi = partition_elements(arr, start_index, end_index)
        quick_sort(arr, start_index, pi -1)
        quick_sort(arr, pi + 1, end_index)
    return arr
# ------------INSERTION SORT---------------------
def insertion_sort(arr):
    for i in range(1, len(arr)):
         anchor = arr[i]
         j = i-1
         while j >=0 and anchor < arr[j]:
             arr[j+1] = arr[j]
             j -= 1
         arr[j+1] = anchor




# -----------MERGE SORT O(nlogn)
def merge_two_sorted_arrays(arr1, arr2, arr, key):
    i = j = 0
    while i < len(arr1) and j < len(arr2):
        print(i, j, i+j)
        if arr1[i] <= arr2[j]:
            arr[i+j] = arr1[i]
            i += 1
        else:
            arr[i+j] = (arr2[j])
            j += 1
        print(arr)
    while i < len(arr1):
        arr[i+j] = (arr1[i])
        i = i + 1
    while j < len(arr2):
        arr[i+j] = (arr2[j])
        j= j + 1

def merge_sort(arr1):
    if len(arr1) <= 1:
        return arr1
    mid = len(arr1)//2
    left = arr1[:mid]
    right = arr1[mid:]
    merge_sort(left)
    merge_sort(right)
    merge_two_sorted_arrays(left, right, arr1)


def merge_two_sorted_arrays_with_key(arr1, arr2, arr, key, descending = False):
    i = j = 0
    while i < len(arr1) and j < len(arr2):
        print(i, j, arr1[i][key], arr2[j][key])
        if not descending:
            if arr1[i][key] <= arr2[j][key]:
                arr[i+j] = arr1[i]
                i += 1
            else:
                arr[i+j] = (arr2[j])
                j += 1
        else:
            if arr1[i][key] >= arr2[j][key]:
                arr[i + j] = arr1[i]
                i += 1
            else:
                arr[i + j] = (arr2[j])
                j += 1
    while i < len(arr1):
        arr[i+j] = (arr1[i])
        i = i + 1
    while j < len(arr2):
        arr[i+j] = (arr2[j])
        j= j + 1
    print(arr)
def merge_sort_with_key(arr1, key, descending=False):
    if len(arr1) <= 1:
        return arr1
    mid = len(arr1)//2
    left = arr1[:mid]
    right = arr1[mid:]
    merge_sort_with_key(left, key, descending)
    merge_sort_with_key(right, key, descending)
    merge_two_sorted_arrays_with_key(left, right, arr1, key, descending)

# --------Shell sort--------

def shell_sort(arr):
    size = len(arr)
    gap = size//2

    while gap > 0:
        for i in range(gap,size):
            anchor = arr[i]
            j = i
            while j>=gap and arr[j-gap]>anchor:
                arr[j] = arr[j-gap]
                j -= gap
            arr[j] = anchor
        gap = gap // 2
# def

# Elements for quick sort
elements = [
        { 'name': 'mona',   'transaction_amount': 1000, 'device': 'iphone-10'},
        { 'name': 'dhaval', 'transaction_amount': 400,  'device': 'google pixel'},
        { 'name': 'kathy',  'transaction_amount': 200,  'device': 'vivo'},
        { 'name': 'aamir',  'transaction_amount': 800,  'device': 'iphone-8'},
    ]

elements2 = [11, 9, 29, 7, 2, 15, 28]
# bubble_sort(elements, 'transaction_amount')
# quick_sort(elements2, 0, len(elements2) - 1)
a = [3, 10, 29, 38]
b = [4, 7, 15, 28, 45]
# print(merge_two_sorted_arrays(a, b))

# merge_sort_with_key(elements, 'name', True)
# print(elements)
print( insertion_sort(elements2) )
print( elements2 )
# print(elements2)

