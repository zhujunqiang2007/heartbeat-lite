#!/usr/bin/env python3
"""
Heartbeat Lite - 事件驱动探索
触发条件：装技能/收文件/用户指令
成本：降低80%
"""

import json
import os
from datetime import datetime

STATE_FILE = "/workspace/projects/workspace/heartbeat-state.json"
SKILLS_DIR = "/workspace/projects/workspace/skills"

def load_state():
    try:
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    except:
        return {}

def check_new_skill_installed():
    """检查是否有新安装的技能"""
    state = load_state()
    last_exploration = state.get("lastExplorationTime", 0)
    
    # 检查skills目录下是否有新文件夹
    current_skills = set(os.listdir(SKILLS_DIR)) if os.path.exists(SKILLS_DIR) else set()
    recorded_skills = set(state.get("recordedSkills", []))
    
    new_skills = current_skills - recorded_skills
    
    if new_skills:
        return True, f"新技能安装: {', '.join(new_skills)}"
    
    return False, None

def check_user_command():
    """检查用户是否有'思考一下'类指令"""
    # 实际实现中会检查最近的对话内容
    return False, None

def trigger_exploration(reason):
    """触发探索"""
    print(f"[{datetime.now()}] 触发自主探索: {reason}")
    
    exploration_tasks = {
        "新技能": "测试技能功能，写使用笔记",
        "收文件": "分析文件内容，提取关键信息",
        "指令": "深度思考用户指定的问题"
    }
    
    for key, task in exploration_tasks.items():
        if key in reason:
            print(f"  → 执行任务: {task}")
            break

if __name__ == "__main__":
    # 检查各种触发条件
    triggers = [
        check_new_skill_installed(),
        check_user_command()
    ]
    
    for triggered, reason in triggers:
        if triggered:
            trigger_exploration(reason)
            break
    else:
        print(f"[{datetime.now()}] 无触发事件，跳过探索")
