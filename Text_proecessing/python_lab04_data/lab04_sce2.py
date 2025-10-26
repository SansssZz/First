import math
import matplotlib.pyplot as plt
#from pylab import *
def sum_list(lst):
    sum = 0
    for i in range(len(lst)):
        sum += lst[i]
    print(sum)
    return sum
sum_list([3,4,5])
def square_list(lst):
    for i in range(len(lst)):
        lst[i] = lst[i] ** 2
    print(lst)
    return lst
square_list([3,4,5])
def fatorial_list(lst):
    for i in range(len(lst)):
        lst[i] = math.factorial(lst[i])
    print(lst)
    return lst
fatorial_list([3,4,5])
plt.plot([1, 2, 3], [4, 5, 6])
plt.show()

Xs=[]
Ys=[]
for i in range(21):
    Xs.append(i)
    Ys.append(i*i+20)

plt.plot(Xs,Ys)
plt.xlabel("x")                        # x轴标签
plt.ylabel("f(x)")                     # y轴标签
plt.grid(True)                         # 添加网格线
plt.show()                             # 显示图像