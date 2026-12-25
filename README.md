# 天气与景点建议智能体

这是一个从零搭建的 Python 多轮工具调用智能体示例。它使用大语言模型生成 JSON 任务单，调用天气查询和景点搜索工具，再把真实工具结果反馈给模型，直到模型输出最终回答。

## 项目结构

- `main.py`：智能体主循环、模型调用、工具注册、JSON 解析和异常处理
- `weather_test.py`：通过 `wttr.in` 查询天气的工具
- `.env.example`：环境变量示例，不包含真实密钥
- `requirements.txt`：Python 依赖

## 安装

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
```

## 配置环境变量

复制 `.env.example` 为 `.env`，填入你自己的模型 API 信息和 Tavily API Key。不要把 `.env` 提交到 GitHub。

PowerShell 示例：

```powershell
$env:LLM_API_KEY="你的模型密钥"
$env:LLM_BASE_URL="你的模型服务地址"
$env:LLM_MODEL="你的模型名称"
$env:TAVILY_API_KEY="你的Tavily密钥"
```

## 运行

```bash
python main.py
```

## 学到的内容

- 用 `requests` 调用兼容 OpenAI Chat Completions 格式的 API
- 用 JSON 约束模型输出工具名和参数
- 用 `messages` 保存多轮上下文
- 用工具注册表执行 `get_weather` 和 `search_attractions`
- 用异常处理、参数校验和最大步骤限制提高稳定性

本项目用于学习和作品展示。真实密钥、IDE 配置、虚拟环境和运行日志不应上传到公开仓库。
