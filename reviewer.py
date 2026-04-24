import hashlib
import requests
from cachetools import TTLCache
from prompts import CODE_REVIEW_PROMPT

cache = TTLCache(maxsize=100, ttl=300)


def get_cache_key(code: str) -> str:
    """根据代码内容生成缓存key"""
    return hashlib.md5(code.encode()).hexdigest()


def review_code(code: str) -> str:
    """审查代码，返回审查结果"""

    # 1. 查缓存
    cache_key = get_cache_key(code)
    if cache_key in cache:
        print("命中缓存，直接返回")
        return cache[cache_key]

    # 2. 调用 DeepSeek API
    prompt = CODE_REVIEW_PROMPT.format(code=code)

    response = requests.post(
        "https://api.deepseek.com/chat/completions",
        headers={
            "Authorization": "Bearer sk-d1f85a61f8f845149eb4c0e6897bb817",  # 你的 Key
            "Content-Type": "application/json"
        },
        json={
            "model": "deepseek-chat",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.3,
            "max_tokens": 2000
        }
    )

    result = response.json()
    review_content = result["choices"][0]["message"]["content"]

    # 3. 存入缓存
    cache[cache_key] = review_content

    return review_content


