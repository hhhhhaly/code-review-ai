from fastapi import FastAPI,Form
from reviewer import review_code
import uuid
from concurrent.futures import ThreadPoolExecutor
app = FastAPI(title="AI Code Reviewer")
tasks = {}
executor = ThreadPoolExecutor(max_workers=4)
@app.get("/")
def root():
    return {"message":"AI Code Reviewer已启动","usage":"POST/review并传入code参数"}
@app.post("/review")
def review(code:str=Form(...)):
    result=review_code(code)
    return {"code":code,"review":result}
@app.post("/review-async")
def review_async(code: str = Form(...)):
    """异步审查：立即返回任务ID，后台慢慢处理"""
    task_id = str(uuid.uuid4())
    tasks[task_id] = {"status": "pending"}

    def run():
        try:
            result = review_code(code)
            tasks[task_id] = {"status": "completed", "result": result}
        except Exception as e:
            tasks[task_id] = {"status": "failed", "error": str(e)}

    executor.submit(run)
    return {"task_id": task_id, "status": "pending", "message": "任务已提交，稍后通过 GET /result/{task_id} 查询结果"}


@app.get("/result/{task_id}")
def get_result(task_id: str):
    """查询异步任务结果"""
    if task_id not in tasks:
        return {"error": "任务不存在"}
    return tasks[task_id]


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)