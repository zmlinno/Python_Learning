
#关于lambda匿名函数
#这是普通函数
def square(number):
    return number * number


#匿名函数
square = lambda: number * number
print(square(5))



#类型注解
def add(a:int,b:int) ->int:
    return a+b
#希望a是整数int类型



def calculate_average(*scores: float) -> float:
    if not scores:
        return 0

    return sum(scores)/len(scores)
#len()是python的内置函数，表示获取一个对象中元素的数量，也就是长度
# sum(10,20,30) = 10+20+30 = 60 , len - 3 代表3个数字 所以 60/3 = 20