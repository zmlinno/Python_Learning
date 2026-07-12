




def calculate_average(*scores: float) -> float:
    if not scores:
        return 0

    return sum(scores)/len(scores)
#len()是python的内置函数，表示获取一个对象中元素的数量，也就是长度
# sum(10,20,30) = 10+20+30 = 60 , len - 3 代表3个数字 所以 60/3 = 20


#关于默认参数
def great(name,message = "你好"):
    print(f"{message},{name}")

great("Tom")
great("Jack","晚上好")
great("laoli")


#关于 nonlocal 用于来修改外层函数的变量
def outter():
    count = 0

    def inner():
        nonlocal count
        count += 1
        print(count)

    inner()
    inner()

outter()

#在Python中 函数也是对象，比如说
def Name(name):
    print(f"你好",{name})

new_function = Name
print(new_function("老六"))

#也可以作为参数传递 - 高阶函数
def add(a,b):
    return a+b

def calculate(function,a,b):
    return function(a,b)

result = calculate(add,10,20)
print(result)