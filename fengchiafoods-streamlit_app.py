import streamlit as st
import random
import time

# UI 樣式：讓按鈕變大、變黃、圓角 (符合單手操作)
st.markdown("""
    <style>
    div.stButton > button {
        background-color: #FFB300;
        color: black;
        width: 100%;
        border-radius: 20px;
        height: 4em;
        font-weight: bold;
        font-size: 20px;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🍜 逢甲晚餐救援")
st.write("適合單手操作、預算篩選")

# 1. 預算篩選
budget = st.selectbox("💰 你的預算範圍？", ["50元以下", "100元左右", "200元以上"])

# 2. 隨機抽籤功能
if st.button("🎲 點我隨機抽籤"):
    with st.spinner('正在分析逢甲美食...'):
        time.sleep(1.5) # 模擬抽籤動畫
    
    # 餐廳資料庫
    options = {
        "50元以下": ["明石章魚燒", "生乳甜甜圈", "大腸包小腸"],
        "100元左右": ["九湯屋拉麵", "慶三號吐司", "激旨燒鳥"],
        "200元以上": ["朴大哥韓式炸雞", "LOWCA 勞咖", "刁民酸菜魚"]
    }
    result = random.choice(options[budget])
    
    st.balloons() # 噴氣球特效
    st.success(f"🎊 建議吃：{result}")
    st.link_button(f"📍 帶我去 {result}", f"https://www.google.com/maps/search/{result}+逢甲")

st.divider()
st.caption("提示：別忘了出示學生證詢問優惠喔！")
