class Circle:
    def __init__(self):
        self.radius = 0

    def area(self):
        PI = 3.14
        return PI * self.radius * self.radius

num1 = int(input("請輸入一個數字:"))
print("您輸入第一個數字為:", num1)

C = Circle()
C.radius = num1

print(f"Circle Area = {C.area()}")

##########################################################

class Trapezoid:
    def __init__(self):
        self.top = 0     # 上底屬性
        self.bottom = 0  # 下底屬性
        self.height = 0  # 高屬性

    def area(self):
        return (self.top + self.bottom) * self.height / 2

# 依序輸入上底、下底、高，並印出確認訊息
top_num = int(input("請輸入上底的數字:\n"))
print(f"你輸入上底的數字為:{top_num}")

bottom_num = int(input("請輸入下底的數字:\n"))
print(f"你輸入下底的數字為:{bottom_num}")

height_num = int(input("請輸入高的數字:\n"))
print(f"你輸入高的數字為:{height_num}")

# 建立 Trapezoid 物件並設定屬性
T = Trapezoid()
T.top = top_num
T.bottom = bottom_num
T.height = height_num

# 呼叫 area() 方法計算並輸出結果
print(f"Trapezoid area={T.area()}")