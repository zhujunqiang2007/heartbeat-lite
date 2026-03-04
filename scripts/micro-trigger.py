#!/usr/bin/env python3
"""
Heartbeat Lite - 轻量微触发器
成本：$0（本地文件检测）
"""

import json
import time
from datetime import datetime

STATE_FILE = "/workspace/projects/workspace/heartbeat-state.json"

def load_state():
    try:
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    except:
        return default_state()

def default_state():
    return {
        "lastMessageTime": int(time.time() * 1000),
        "userStatus": "online",
        "thinkingEnabled": False
    }

def save_state(state):
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2)

def check_user_idle():
    state = load_state()
    now = int(time.time() * 1000)
    last_msg = state.get("lastMessageTime", now)
    idle_threshold = state.get("userIdleThresholdMinutes", 30) * 60 * 1000
    
    idle_time = now - last_msg
    
    if idle_time > idle_threshold:
        if not state.get("thinkingEnabled"):
            state["thinkingEnabled"] = True
            state["userStatus"] = "away"
            save_state(state)
            print(f"[{datetime.now()}] 用户已离开 {idle_time/60000:.1f} 分钟，启动思考模式")
            return True
    else:
        if state.get("thinkingEnabled"):
            state["thinkingEnabled"] = False
            state["userStatus"] = "online"
            save_state(state)
            print(f"[{datetime.now()}] 用户在线，暂停思考模式")
    
    return False

if __name__ == "__main__":
    check_user_idle()
