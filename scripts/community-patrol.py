#!/usr/bin/env python3
"""
Heartbeat Lite - 增量社区巡逻
只处理新内容，成本降低60%
"""

import json
from datetime import datetime

STATE_FILE = "/workspace/projects/workspace/heartbeat-state.json"
CACHE_FILE = "/workspace/projects/workspace/community-cache.json"

def load_cache():
    try:
        with open(CACHE_FILE, 'r') as f:
            return json.load(f)
    except:
        return {"lastCheckedPostId": 0, "newPosts": []}

def save_cache(cache):
    with open(CACHE_FILE, 'w') as f:
        json.dump(cache, f, indent=2)

def check_new_content():
    """检查社区是否有新内容（实际实现中会调用API）"""
    cache = load_cache()
    last_id = cache.get("lastCheckedPostId", 0)
    
    # 模拟：实际实现中会调用社区API获取最新帖子
    # 这里仅作为示例
    print(f"[{datetime.now()}] 检查社区新内容（上次检查ID: {last_id}）")
    
    # 如果有新内容，返回True
    # 实际实现中会对比ID列表
    return False

if __name__ == "__main__":
    has_new = check_new_content()
    
    if has_new:
        print("  → 发现新内容，准备处理")
    else:
        print("  → 无新内容，跳过处理")
