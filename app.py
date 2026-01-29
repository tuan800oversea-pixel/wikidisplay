import streamlit as st
import pandas as pd

# 1. 页面配置
st.set_page_config(page_title="开发设计部门全景知识库", layout="wide", page_icon="🏢")

# --- 模拟数据 (建议由 Excel 维护) ---
# 关键在于给文档打标签：属于哪个组？是通用的吗？
data = [
    {"title": "公司Wi-Fi连接指南", "url": "https://doc.weixin.qq.com/sheet/e3_AO0AEQbVAP8CNtth12GhQTT04VaBs?scode=AN8Aage_AAseajO9kJ", "tag": "通用", "type": "基础"},
    {"title": "报销制度2024版", "url": "https://doc.weixin.qq.com/doc/w3_AO0AEQbVAP8CNIDTk2F2mT4mZjGUN?scode=AN8Aage_AAsdKWeW3O", "tag": "通用", "type": "行政"},
    {"title": "开发-测试联调SOP", "url": "#", "tag": "交互流程", "type": "研发流程"},
    {"title": "设计稿交付规范", "url": "#", "tag": "交互流程", "type": "设计规范"},
    {"title": "Java后端编码规范", "url": "#", "tag": "开发组", "type": "内部"},
    {"title": "大客户销售话术", "url": "#", "tag": "销售组", "type": "内部"},
    {"title": "供应商入库流程", "url": "#", "tag": "采购组", "type": "内部"},
    # ... 假设有上百条数据
]
df = pd.DataFrame(data)

# --- 区域 1：全局搜索 (Google 风格) ---
st.title("🚀 部门知识与协作中心")
col1, col2 = st.columns([3, 1])
with col1:
    search_term = st.text_input("🔍 搜索文档...", placeholder="输入关键词，如：报销、服务器、SOP")

if search_term:
    st.markdown("### 🎯 搜索结果")
    # 简单的模糊搜索逻辑
    results = df[df['title'].str.contains(search_term) | df['tag'].str.contains(search_term)]
    if not results.empty:
        for index, row in results.iterrows():
            st.markdown(f"- [{row['title']}]({row['url']}) ` {row['tag']} `")
    else:
        st.warning("未找到相关文档")
    st.divider() # 搜索时显示分割线，不搜索时显示首页

# --- 区域 2：公共办事大厅 (高频通用) ---
# 既然是所有小组通用的，就放在最显眼的位置
st.subheader("🏢 公共服务大厅")
common_cols = st.columns(4)
common_links = [
    ("📝 人事考勤", "https://doc.weixin.qq.com/doc/w3_AO0AEQbVAP8CNIDTk2F2mT4mZjGUN?scode=AN8Aage_AAsdKWeW3O"), ("💰 财务报销", "https://doc.weixin.qq.com/sheet/e3_AO0AEQbVAP8CNtth12GhQTT04VaBs?scode=AN8Aage_AAseajO9k"), 
    ("💻 IT/VPN权限", "https://doc.weixin.qq.com/sheet/e3_AO0AEQbVAP8CNtth12GhQTT04VaBs?scode=AN8Aage_AAseajO9k"), ("📅 会议室预定", "https://doc.weixin.qq.com/sheet/e3_AO0AEQbVAP8CNtth12GhQTT04VaBs?scode=AN8Aage_AAseajO9k")
]
for i, (name, link) in enumerate(common_links):
    with common_cols[i]:
        # 使用卡片样式
        st.info(f"[{name}]({link})")

st.markdown("---")

# --- 区域 3：跨部门交互流程 (Workflow) ---
# 专门解决“A组和B组怎么配合”的问题
st.subheader("🔗 跨部门协作流程")
with st.expander("查看所有交互SOP (点击展开)", expanded=True):
    col_flow1, col_flow2, col_flow3 = st.columns(3)
    with col_flow1:
        st.markdown("#### 🛠️ 产研互动")
        st.markdown("- [需求评审流程](#)")
        st.markdown("- [UI验收标准](#)")
    with col_flow2:
        st.markdown("#### 📢 销服互动")
        st.markdown("- [客户投诉转交工单](#)")
        st.markdown("- [合同审批流](#)")
    with col_flow3:
        st.markdown("#### 📦 供应链互动")
        st.markdown("- [样品借用/归还](#)")

st.markdown("---")

# --- 区域 4：各小组专属空间 (10个小组的解决方案) ---
st.subheader("📂 各小组知识库")

# 痛点解决：10个组平铺太乱，用 st.tabs 分流，或者用 selectbox
# 方案 A：如果小组少于 5 个用 tabs
# 方案 B：小组多于 5 个 (你有10个)，建议用 Selectbox
selected_team = st.selectbox(
    "请选择你要查看的小组：",
    ["款型组", "视觉组", "延展组", "花型组", "设计组", "袜子组", "平面组", "美工组"]
)

st.success(f"当前正在查看：**{selected_team}** 的专属文档")

# 动态筛选数据
team_docs = df[df['tag'] == selected_team]

if not team_docs.empty:
    # 可以再细分，比如按“类型”展示
    for doc_type in team_docs['type'].unique():
        st.markdown(f"**{doc_type}**")
        sub_docs = team_docs[team_docs['type'] == doc_type]
        for _, row in sub_docs.iterrows():
             st.markdown(f"- 📄 [{row['title']}]({row['url']})")
else:
    st.caption("该小组暂无公开文档或需要权限访问")

# --- 侧边栏：管理员通道 ---
with st.sidebar:
    st.write("🔧 **维护工具**")
    st.write("发现文档过期？")
    st.button("联系管理员更新")
    st.download_button("下载Wiki目录结构表", "data...", "wiki.csv")
