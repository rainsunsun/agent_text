import streamlit as st
import requests

st.title("剧本杀剧本生成器")

theme = st.text_input("输入主题", "神秘古宅谋杀")
difficulty = st.selectbox("难度", ["easy", "medium", "hard"])

if st.button("生成剧本"):
    response = requests.post("http://localhost:8000/generate_script", json={"theme": theme, "difficulty": difficulty})
    if response.status_code == 200:
        data = response.json()
        st.write("**主题:**", data["theme"])
        st.write("**背景:**", data["background"])
        st.write("**角色:**", "\n".join(data["characters"]))
        st.write("**线索:**", "\n".join(data["clues"]))
        st.write("**剧情转折:**", "\n".join(data["plot_twists"]))
        st.write("**玩家互动:**", "\n".join(data["player_interactions"]))
        st.write("**结局:**", data["ending"])
    else:
        st.error("生成失败")