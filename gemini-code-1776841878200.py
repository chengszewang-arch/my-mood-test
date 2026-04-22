import streamlit as st
from openai import OpenAI

# 讀取 Secret 中的 API Key
try:
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
except:
    st.error("請在 Streamlit Cloud 的 Advanced Settings 中設定 OPENAI_API_KEY")

st.title("🎨 本週心情：視覺化分析與建議")

questions = [
    "這星期我感到充滿活力，能應付日常生活中的各種挑戰。",
    "這星期我對平日感興趣的事情仍然保持熱情。",
    "當遇到突發狀況時，我能保持平靜並理智地解決問題。",
    "這星期我的睡眠質素良好，醒來時感到神清氣爽。",
    "我覺得自己這星期與身邊的人保持著和諧的關係。",
    "我對未來一週的計劃感到期待，而不是焦慮。",
    "這星期我能專注於當下的工作或學習，很少感到分心。",
    "整體而言，我對這星期的生活狀態感到滿意。"
]

scores = []
with st.form("mood_form"):
    for i, q in enumerate(questions):
        score = st.select_slider(f"{i+1}. {q}", options=[1, 2, 3, 4, 5], value=3)
        scores.append(score)
    submitted = st.form_submit_button("生成我的心情圖畫與分析")

if submitted:
    total_score = sum(scores)
    # 邏輯判斷 (與之前相同...)
    if total_score <= 16:
        status, desc, advice, pmt = "陽光普照", "狀態非常好！", "保持節奏。", "Bright sunlit meadow, oil painting."
    elif total_score <= 24:
        status, desc, advice, pmt = "微風細雨", "心情平穩。", "給自己一點留白。", "Calm forest, watercolor."
    elif total_score <= 32:
        status, desc, advice, pmt = "烏雲籠罩", "壓力正在累積。", "減少社交，優先休息。", "City street at twilight, moody."
    else:
        status, desc, advice, pmt = "暴雨將至", "心理壓力巨大。", "尋求傾訴，不要硬撐。", "Stormy ocean, intense emotion."

    st.subheader(f"分析結果：{status}")
    st.info(desc)
    st.success(advice)

    with st.spinner("AI 正在繪圖..."):
        response = client.images.generate(model="dall-e-3", prompt=pmt, n=1)
        st.image(response.data[0].url)