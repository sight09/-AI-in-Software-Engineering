def ai_suggested_sort(lst, key='score'):
    return sorted(lst, key=lambda d: d.get(key, 0))

def manual_sort_bubble(lst, key='score'):
    arr = lst[:]
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j].get(key, 0) > arr[j+1].get(key, 0):
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
