# 计算器项目

def add(a, b):
    """加法"""
    return a + b

def subtract(a, b):
    """减法"""
    return a - b

def main():
    print('欢迎使用计算器')
    print(f'1 + 2 = {add(1, 2)}')
    print(f'5 - 3 = {subtract(5, 3)}')

if __name__ == '__main__':
    main()
