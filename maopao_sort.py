def bubble_sort(nums):
    """
    冒泡排序：从小到大排序列表中的数字。
    :param nums: 列表，例如 [5, 3, 8, 1]
    :return: 排序后的同一个列表引用
    """
    n = len(nums)
    for i in range(n - 1):
        swapped = False
        for j in range(0, n - 1 - i):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True
        if not swapped:
            break
    return nums


if __name__ == "__main__":
    # 固定示例（你指定的测试数据）
    data = [13, 7, 24, 8, 63, 22]
    print("原始列表:", data)
    bubble_sort(data)
    print("排序后列表:", data)
    # 使用冒泡排序算法对预设数据data进行排序并输出结果

    # 控制台输入示例
    s = input("请输入要排序的数字（用空格分隔）：")
    nums = [int(x) for x in s.split()] if s.strip() else []
    bubble_sort(nums)
    print("排序结果:", nums)
    # 定义一个测试列表，包含若干待排序的数字
    test_list = [13, 7, 24, 8, 63, 22]
    # 调用 bubble_sort 函数对 test_list 列表进行排序
    bubble_sort(test_list)
    # 输出排序后的 test_list 列表
    print("排序结果:", test_list)
