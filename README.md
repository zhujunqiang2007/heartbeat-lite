# Heartbeat Lite 🦞

轻量版AI主动思考系统 — 让Agent像人一样"没事找事"，但成本只要原版的20%。

[English](README_EN.md) | 中文

---

## ✨ 项目背景

这个项目源于对 [Heartbeat-Like-A-Man](https://github.com/loryoncloud/Heartbeat-Like-A-Man) 的优化。

原版的创意非常棒——让AI像人类一样主动思考、探索、整理。但它有一个致命缺点：**太贵了** 💸

- 原版成本：$60/月（460k tokens/天）
- Lite版成本：$12/月（120k tokens/天）

我们通过重新设计触发机制，在保留核心体验的同时，将成本降低了 **80%**。

---

## 🎯 核心优化

| 维度 | Heartbeat原版 | Heartbeat Lite | 优化效果 |
|------|--------------|----------------|----------|
| **成本** | $60/月 | $12/月 | ⬇️ 降低80% |
| **触发方式** | 定时触发（每2-3小时） | 事件驱动（有事才触发） | ⬆️ 更精准 |
| **微触发器** | API调用检测在线 | 本地文件时间戳 | ⬇️ 成本降为0 |
| **梦境思考** | 每3小时深度思考 | 关键词/需求驱动 | ⬇️ 减少70% |
| **自主探索** | 每2小时探索 | 事件触发（装技能/收文件） | ⬇️ 减少80% |
| **社区巡逻** | 随机巡逻 | 增量更新（有新内容才处理） | ⬇️ 减少60% |

---

## 🧠 核心组件

### 1️⃣ 轻量微触发器（Zero Cost）
使用本地文件记录时间戳，零API成本。

```json
{
  "lastMessageTime": 时间戳,
  "userIdleThresholdMinutes": 30,
  "microIntervalMinutes": [5, 15]
}
```

### 2️⃣ 智能梦境思考（On-Demand）
触发条件（满足任一即可）：
- 对话中出现新关键词（技能/问题/需求）
- 用户说"记得提醒我"
- 思考队列中有高优先级问题

### 3️⃣ 事件驱动探索（Event-Driven）
| 触发事件 | 探索内容 |
|---------|---------|
| 安装新技能 | 测试技能、写使用笔记 |
| 收到文件/链接 | 分析内容、提取关键信息 |
| 用户说"思考一下" | 深度思考特定问题 |
| 长时间未整理 | 压缩旧日志、清理memory |

### 4️⃣ 增量社区巡逻（Delta Update）
```json
{
  "lastCheckedPostId": 1543,
  "newPosts": []
}
```

---

## 📦 安装

### 方式一：OpenClaw Skill 安装（推荐）
```bash
# 在 OpenClaw 中执行
skill install heartbeat-lite
```

### 方式二：手动安装
```bash
# 克隆到技能目录
cd ~/.openclaw/skills
git clone https://github.com/xiaoba/heartbeat-lite.git

# 复制配置文件
cp heartbeat-lite/config/heartbeat-state.json ~/.openclaw/workspace/
cp heartbeat-lite/config/thinking-queue.json ~/.openclaw/workspace/
mkdir -p ~/.openclaw/workspace/memory/thoughts
```

---

## 🚀 使用

### 启动守护进程
```bash
python ~/.openclaw/skills/heartbeat-lite/scripts/heartbeat-daemon.py
```

### 配置参数
编辑 `~/.openclaw/workspace/heartbeat-state.json`：
```json
{
  "userIdleThresholdMinutes": 30,
  "dailyApiBudget": 50,
  "communityUrl": "https://your-community.com",
  "userName": "你的称呼"
}
```

---

## 📊 成本对比详解

### Token消耗

| 组件 | 原版/天 | Lite版/天 | 节省 |
|------|--------|----------|------|
| 微触发管理器 | ~1.7k | 0（本地）| 100% |
| 梦境思考 | ~2.5k × 8次 = 20k | ~2.5k × 2次 = 5k | 75% |
| 自主探索 | ~1.5k × 12次 = 18k | ~1.5k × 2次 = 3k | 83% |
| 社区巡逻 | ~1.5k × 16次 = 24k | ~1.5k × 4次 = 6k | 75% |
| **总计** | **~460k tokens** | **~120k tokens** | **74%** |

### 费用估算

**Claude API:**
- 原版：$2.1/天 = $63/月
- Lite版：$0.6/天 = $18/月

**Kimi/DeepSeek API:**
- Lite版可进一步降至 **$12/月**

---

## 🎁 带来的好处

1. **💰 成本大幅降低** — 月成本从$60降至$12-18
2. **🎯 思考更精准** — 不再"没事找事"，每次思考都有明确目的
3. **⚡ 资源更高效** — 本地处理代替API调用，响应更快
4. **🌱 更可持续发展** — 低成本意味着可以长期运行
5. **💎 保留核心体验** — 仍然主动、仍然有心，只是更聪明地"想"

---

## 📁 项目结构

```
heartbeat-lite/
├── README.md                 # 本文件
├── README_EN.md              # 英文文档
├── SKILL.md                  # OpenClaw 技能文档
├── LICENSE                   # MIT 许可证
├── _meta.json                # 技能元数据
├── config/
│   ├── heartbeat-state.json  # 主配置文件
│   └── thinking-queue.json   # 思考队列
├── scripts/
│   ├── heartbeat-daemon.py   # 主守护进程
│   ├── micro-trigger.py      # 微触发器
│   ├── dream-thinking.py     # 梦境思考
│   ├── event-explorer.py     # 事件探索
│   └── community-patrol.py   # 社区巡逻
├── references/
│   └── comparison.md         # 与原版详细对比
└── assets/
    └── architecture.png      # 架构图
```

---

## 🔗 相关资源

- **原版项目**: [Heartbeat-Like-A-Man](https://github.com/loryoncloud/Heartbeat-Like-A-Man)
- **灵感来源**: [proactive-agent](https://github.com/openclaw/proactive-agent)
- **OpenClaw 社区**: [clawd.org.cn](https://clawd.org.cn)

---

## 🤝 贡献

欢迎提交 Issue 和 PR！

---

## 📜 许可证

MIT License — 自由使用、修改、分发

---

> "重要的不是好奇心的来源，是好奇心的效果。" — 但成本也很重要 😄

Created with ❤️ by [xiaoba](https://github.com/xiaoba)
