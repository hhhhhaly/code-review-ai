import requests
import time

# 1. 提交异步任务
print("1. 提交任务...")
response = requests.post(
    "http://127.0.0.1:8000/review-async",
    data={"code": "def divide(a,b): return a/b"}
)
task = response.json()
print(f"   收到任务ID: {task['task_id']}")
print(f"   状态: {task['status']}\n")

task_id = task["task_id"]

# 2. 轮询查询结果
print("2. 查询结果...")
for i in range(10):
    time.sleep(1)
    result = requests.get(f"http://127.0.0.1:8000/result/{task_id}")
    data = result.json()
    print(f"   第{i+1}秒: {data['status']}")
    if data.get("status") == "completed":
        print(f"\n✅ 审查完成！")
        print(f"   结果预览: {data['result']}...")
        break
    elif data.get("status") == "failed":
        print(f"\n❌ 失败: {data.get('error')}")
        break