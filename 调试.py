#计算数列求和
n = int(input("请输入数列的项数: "))
sum = 0
for i in range(1, n+1):
    sum += i
print("数列的和为: ", sum)  