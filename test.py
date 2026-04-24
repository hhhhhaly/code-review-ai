from reviewer import review_code

# 第一次调用
print("第一次调用：")
result1 = review_code("def add(a,b): return a+b")
print(result1)
print("-" * 50)

# 第二次调用（相同代码）
print("第二次调用（相同代码）：")
result2 = review_code("def add(a,b): return a+b")
print(result2)