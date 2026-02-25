import streamlit as st

# 标题
st.title("PHQ-9 抑郁自评量表（网页版）")
st.subheader("过去两周内，你有多少时间被以下问题困扰？")
st.write("0=完全没有  1=几天  2=一半以上时间  3=几乎每天")

# 9道题
questions = [
    "1. 做事时提不起劲或没有兴趣",
    "2. 感到心情低落、沮丧或绝望",
    "3. 入睡困难、睡不安稳或睡眠过多",
    "4. 感到疲倦或没有精力",
    "5. 食欲不振或吃太多",
    "6. 觉得自己很失败、或让自己、家人失望",
    "7. 对事物专注有困难",
    "8. 动作/说话缓慢或烦躁坐立不安",
    "9. 有想伤害自己或自杀的念头"
]

# 储存分数
total = 0

# 循环生成题目
st.write("---")
for i, q in enumerate(questions):
    ans = st.radio(q, [0,1,2,3], key=i)
    total += ans

# 显示结果
st.write("---")
st.subheader(f"你的总分：{total}")

# 结果判断
if total >= 20:
    st.error("重度抑郁症状 → 建议尽快寻求专业心理帮助")
elif total >= 15:
    st.error("中重度抑郁症状 → 建议寻求心理咨询")
elif total >= 10:
    st.warning("中度抑郁症状 → 建议关注情绪")
elif total >= 5:
    st.info("轻度抑郁症状 → 注意调节")
else:
    st.success("无明显抑郁症状 → 状态良好")
