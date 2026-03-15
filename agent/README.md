# LangGraph 剧本杀剧本生成Agent

使用LangGraph生成剧本杀剧本的AI agent。

## 功能
- 生成背景故事
- 创建角色（姓名、身份、秘密）
- 提供线索
- 生成剧情转折
- 设计玩家互动场景
- 根据难度调整内容
- 编写结局

## 难度级别
- easy: 简化线索
- medium: 标准
- hard: 额外线索和复杂性

## 环境配置
- 创建 `.env` 文件，设置 `OPENAI_API_KEY`

## 运行
- 后端：`python backend.py` (FastAPI on port 8000)
- 前端：`streamlit run frontend.py` (web UI)

## 提示词
- 使用 PromptTemplate 管理提示词，见代码中的节点函数

## 示例输出
主题: 神秘古宅谋杀
背景: ...
角色: [...]
线索: [...]
结局: ...