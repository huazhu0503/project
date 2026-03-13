# 冒泡排序代码
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

if __name__ == "__main__":
    arr = input("请输入用冒号分隔的数字: ").split(':')
    arr = [int(x) for x in arr]
    bubble_sort(arr)
    print("排序后的结果为:", ':'.join(str(x) for x in arr))