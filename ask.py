import streamlit as st
import pandas as pd
from datetime import datetime
import os

# 页面配置
st.set_page_config(
    page_title="网络短视频对大学生价值观影响调查问卷",
    page_icon="📱",
    layout="centered"
)

# 数据存储路径
DATA_FILE = "short_video_survey.csv"

# 初始化数据文件
def init_data_file():
    if not os.path.exists(DATA_FILE):
        columns = [
            "填写时间", "性别", "年级", "专业",
            "问题1", "问题2", "问题3", "问题4", "问题5", "问题6",
            "问题7", "问题8", "问题9", "问题10", "问题11", "问题12",
            "问题13", "问题14", "问题15", "问题16", "问题17", "问题18"
        ]
        pd.DataFrame(columns=columns).to_csv(DATA_FILE, index=False, encoding="utf-8-sig")

# 保存问卷数据
def save_survey(data):
    df = pd.DataFrame([data])
    df.to_csv(DATA_FILE, mode="a", header=False, index=False, encoding="utf-8-sig")
    st.success("🎉 问卷提交成功！感谢您的真实反馈，数据仅用于学术研究～")

# 主问卷页面
def main():
    init_data_file()
    
    # 标题与说明
    st.title("📱 网络短视频对当代大学生价值观影响调查问卷")
    st.markdown("""
    您好！为研究网络短视频对大学生价值观的影响，我们开展本次匿名调查。
    问卷共18题，预计耗时5分钟，答案无对错之分，请根据实际情况填写。
    所有数据严格保密，仅用于《马克思主义基本原理》课程实践报告分析，感谢您的支持！
    """)
    st.divider()
    
    # 一、基础信息（3题）
    st.subheader("一、基础信息")
    col1, col2, col3 = st.columns(3)
    with col1:
        gender = st.radio("1. 性别", ["男", "女", "其他"], index=None, key="g1")
    with col2:
        grade = st.selectbox("2. 年级", ["大一", "大二", "大三", "大四", "研究生"], index=None, key="g2")
    with col3:
        major = st.text_input("3. 专业（如：石油工程、计算机科学与技术）", key="g3")
    
    # 二、短视频使用行为（4题）
    st.subheader("二、短视频使用行为")
    q4 = st.radio("4. 您平均每天刷短视频的时长？", 
                 ["1小时以内", "1-2小时", "2-3小时", "3小时以上"], 
                 index=None, key="q4")
    q5 = st.multiselect("5. 您主要观看的短视频类型（可多选）？", 
                       ["娱乐搞笑", "知识科普", "生活日常", "时政热点", "美妆穿搭", 
                        "游戏竞技", "职场技能", "其他"], 
                       key="q5")
    q6 = st.radio("6. 您刷短视频的主要场景？", 
                 ["碎片化时间（课间/通勤）", "休闲放松时段", "学习间隙", "睡前", "随时随地"], 
                 index=None, key="q6")
    q7 = st.radio("7. 您是否会主动搜索特定主题的短视频（如学习、技能类）？", 
                 ["从不", "偶尔", "经常", "几乎每次"], 
                 index=None, key="q7")
    
    # 三、价值观影响维度（8题）
    st.subheader("三、价值观影响认知")
    q8 = st.radio("8. 短视频对您的消费观念影响程度？", 
                 ["无影响", "轻微影响", "中等影响", "显著影响"], 
                 index=None, key="q8")
    q9 = st.radio("9. 您是否因短视频推荐产生过非理性消费？", 
                 ["从未", "1-2次", "3-5次", "5次以上"], 
                 index=None, key="q9")
    q10 = st.radio("10. 短视频对您的职业规划/就业认知影响？", 
                  ["无影响", "轻微影响", "中等影响", "显著影响"], 
                  index=None, key="q10")
    q11 = st.radio("11. 您对短视频中呈现的“理想生活”“成功捷径”等内容的态度？", 
                  ["完全不认同", "不太认同", "中立", "比较认同", "完全认同"], 
                  index=None, key="q11")
    q12 = st.radio("12. 短视频是否影响过您的人际交往方式（如沟通话术、社交圈）？", 
                  ["无影响", "轻微影响", "中等影响", "显著影响"], 
                  index=None, key="q12")
    q13 = st.radio("13. 您认为短视频对大学生价值观的整体影响偏向？", 
                  ["负面影响为主", "利弊均衡", "正面影响为主", "无法判断"], 
                  index=None, key="q13")
    q14 = st.radio("14. 面对短视频中的热点事件/争议话题，您的态度是？", 
                  ["盲目跟风站队", "理性分析后表达观点", "仅围观不表态", "主动查证真相"], 
                  index=None, key="q14")
    q15 = st.radio("15. 短视频是否增强了您对社会热点、国家政策的关注？", 
                  ["显著减弱", "略有减弱", "无变化", "略有增强", "显著增强"], 
                  index=None, key="q15")
    
    # 四、深度思考与建议（3题）
    st.subheader("四、深度思考与建议")
    q16 = st.multiselect("16. 您认为短视频对大学生价值观的主要负面影响（可多选）？", 
                       ["诱导消费", "传播焦虑", "扭曲认知", "浪费时间", "降低专注力", 
                        "价值观功利化", "无明显负面影响", "其他"], 
                       key="q16")
    q17 = st.radio("17. 您是否会主动筛选短视频内容，规避不良影响？", 
                  ["从不", "偶尔", "经常", "一直如此"], 
                  index=None, key="q17")
    q18 = st.text_area("18. 对于引导大学生理性使用短视频、树立正确价值观，您有哪些建议？", 
                      key="q18")
    
    # 提交验证与数据保存
    st.divider()
    submit_btn = st.button("提交问卷", type="primary", key="submit")
    
    if submit_btn:
        # 验证必填项
        required = [gender, grade, major, q4, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15, q17]
        if None in required:
            st.error("❌ 请完成所有单选题和基础信息的填写！")
            return
        if not q5:
            st.error("❌ 第5题请至少选择一项短视频类型！")
            return
        
        # 整理数据
        survey_data = {
            "填写时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "性别": gender,
            "年级": grade,
            "专业": major,
            "问题1": gender,
            "问题2": grade,
            "问题3": major,
            "问题4": q4,
            "问题5": "、".join(q5),
            "问题6": q6,
            "问题7": q7,
            "问题8": q8,
            "问题9": q9,
            "问题10": q10,
            "问题11": q11,
            "问题12": q12,
            "问题13": q13,
            "问题14": q14,
            "问题15": q15,
            "问题16": "、".join(q16) if q16 else "无",
            "问题17": q17,
            "问题18": q18
        }
        
        # 保存数据
        save_survey(survey_data)

# 管理员数据查看页面
def admin_view():
    st.title("📊 问卷数据管理后台")
    password = st.text_input("请输入管理员密码", type="password", key="admin_pwd")
    
    if password == "marx2024":  # 可自定义密码
        st.success("登录成功！")
        
        # 读取数据
        df = pd.read_csv(DATA_FILE, encoding="utf-8-sig")
        st.subheader(f"数据概览（共 {len(df)-1} 份有效问卷）")  # 排除表头
        
        # 显示最新数据
        st.dataframe(df.tail(10))
        
        # 数据导出
        csv = df.to_csv(index=False, encoding="utf-8-sig")
        st.download_button(
            label="导出全部数据（CSV）",
            data=csv,
            file_name=f"短视频价值观调查数据_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )
    elif password != "":
        st.error("密码错误！")

# 侧边栏导航
st.sidebar.title("导航菜单")
page = st.sidebar.radio("选择功能", ["填写问卷", "管理员数据查看"])

if page == "填写问卷":
    main()
else:
    admin_view()