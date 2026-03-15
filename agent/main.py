"""
剧本杀剧本生成Agent - 基于 LangGraph 的智能生成系统
1. 理解主题需求
2. 生成背景故事
3. 创建角色和线索
4. 编写完整剧本
"""

import asyncio
from typing import TypedDict, Annotated
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 定义状态结构
class ScriptState(TypedDict):
    messages: Annotated[list, add_messages]
    theme: str
    background: str
    characters: list
    clues: list
    plot_twists: list
    player_interactions: list
    ending: str
    difficulty: str
    step: str  # 当前步骤

# 初始化模型
llm = ChatOpenAI(
    model=os.getenv("LLM_MODEL_ID", "gpt-4o-mini"),
    api_key=os.getenv("LLM_API_KEY", os.getenv("OPENAI_API_KEY")),
    base_url=os.getenv("LLM_BASE_URL", "https://api.openai.com/v1"),
    temperature=0.8
)

# 记忆存储
memory = InMemorySaver()

def understand_theme_node(state: ScriptState) -> ScriptState:
    """步骤1：理解主题并初始化"""
    
    # 获取用户消息中的主题
    user_message = ""
    for msg in reversed(state["messages"]):
        if isinstance(msg, HumanMessage):
            user_message = msg.content
            break
    
    state["theme"] = user_message or state.get("theme", "神秘古宅谋杀")
    state["step"] = "理解主题"
    return state

def background_node(state: ScriptState) -> ScriptState:
    """步骤2：生成背景故事"""
    
    prompt = f"为主题'{state['theme']}'生成一个剧本杀背景故事。描述场景、时间、主要事件。"
    response = llm.invoke([SystemMessage(content="你是剧本杀专家"), HumanMessage(content=prompt)])
    state["background"] = response.content
    state["step"] = "生成背景"
    return state

def characters_node(state: ScriptState) -> ScriptState:
    """步骤3：生成角色"""
    
    prompt = f"基于背景'{state['background']}'，生成5个角色，每个角色包括姓名、身份、秘密。"
    response = llm.invoke([SystemMessage(content="你是角色设计师"), HumanMessage(content=prompt)])
    state["characters"] = response.content.split("\n")[:5]
    state["step"] = "生成角色"
    return state

def clues_node(state: ScriptState) -> ScriptState:
    """步骤4：生成线索"""
    
    prompt = f"基于背景'{state['background']}'和角色{state['characters']}，生成10个线索。"
    response = llm.invoke([SystemMessage(content="你是线索专家"), HumanMessage(content=prompt)])
    state["clues"] = response.content.split("\n")[:10]
    state["step"] = "生成线索"
    return state

def plot_twists_node(state: ScriptState) -> ScriptState:
    """步骤5：生成剧情转折"""
    
    prompt = f"基于背景'{state['background']}'和角色{state['characters']}，生成3个剧情转折点。"
    response = llm.invoke([SystemMessage(content="你是剧情大师"), HumanMessage(content=prompt)])
    state["plot_twists"] = response.content.split("\n")[:3]
    state["step"] = "生成转折"
    return state

def player_interactions_node(state: ScriptState) -> ScriptState:
    """步骤6：生成玩家互动"""
    
    prompt = f"为剧本生成5个玩家互动场景，基于线索{state['clues']}。"
    response = llm.invoke([SystemMessage(content="你是互动设计师"), HumanMessage(content=prompt)])
    state["player_interactions"] = response.content.split("\n")[:5]
    state["step"] = "生成互动"
    return state

def adjust_difficulty_node(state: ScriptState) -> ScriptState:
    """步骤7：调整难度"""
    
    difficulty = state.get("difficulty", "medium")
    if difficulty == "easy":
        state["clues"] = state["clues"][:5]
    elif difficulty == "hard":
        # 简化，实际可添加更多
        pass
    state["step"] = "调整难度"
    return state

def ending_node(state: ScriptState) -> ScriptState:
    """步骤8：生成结局"""
    
    prompt = f"基于背景、角色、线索和转折，生成一个结局。"
    response = llm.invoke([SystemMessage(content="你是结局专家"), HumanMessage(content=prompt)])
    state["ending"] = response.content
    state["step"] = "生成结局"
    return state

# 创建图
graph = StateGraph(ScriptState)
graph.add_node("understand_theme", understand_theme_node)
graph.add_node("background", background_node)
graph.add_node("characters", characters_node)
graph.add_node("clues", clues_node)
graph.add_node("plot_twists", plot_twists_node)
graph.add_node("player_interactions", player_interactions_node)
graph.add_node("adjust_difficulty", adjust_difficulty_node)
graph.add_node("ending", ending_node)

graph.set_entry_point("understand_theme")
graph.add_edge("understand_theme", "background")
graph.add_edge("background", "characters")
graph.add_edge("characters", "clues")
graph.add_edge("clues", "plot_twists")
graph.add_edge("plot_twists", "player_interactions")
graph.add_edge("player_interactions", "adjust_difficulty")
graph.add_edge("adjust_difficulty", "ending")
graph.add_edge("ending", END)

# 编译图
app = graph.compile(checkpointer=memory)

# 运行示例
if __name__ == "__main__":
    # 初始状态
    initial_state = {
        "messages": [HumanMessage(content="神秘古宅谋杀")],
        "theme": "",
        "background": "",
        "characters": [],
        "clues": [],
        "plot_twists": [],
        "player_interactions": [],
        "ending": "",
        "difficulty": "medium",
        "step": ""
    }
    
    # 运行图
    result = app.invoke(initial_state, {"configurable": {"thread_id": "script_gen"}})
    
    print("当前步骤:", result["step"])
    print("主题:", result["theme"])
    print("背景:", result["background"])
    print("角色:", result["characters"])
    print("线索:", result["clues"])
    print("剧情转折:", result["plot_twists"])
    print("玩家互动:", result["player_interactions"])
    print("结局:", result["ending"])