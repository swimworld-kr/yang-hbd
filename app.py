import streamlit as st
import streamlit.components.v1 as components

# 1. 페이지 설정
st.set_page_config(page_title="양지원 생일 파티 초대장", page_icon="🥂", layout="centered")

# 커스텀 스타일 (CSS)
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 10px; }
    .reportview-container .main .block-container { padding-top: 2rem; }
    h1 { color: #FF4B4B; text-align: center; }
    .info-box { background-color: #ffffff; padding: 20px; border-radius: 15px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); margin-bottom: 20px; }
    </style>
    """, unsafe_allow_html=True)

# 2. 헤더 섹션
st.balloons()
st.markdown("<h1>🎂 HAPPY BIRTHDAY PARTY 🥂</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center;'>양지원의 생일파티에 초대합니다</h3>", unsafe_allow_html=True)

st.divider()

# 3. 타임테이블 & 주류 현황
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🕒 Time Table")
    st.write("• **20:00 ~ 21:00**: Greeting time")
    st.write("• **21:00 ~ 24:00**: Ice breaking game & event")
    st.write("• **24:00**: Birthday cake cutting")
    st.write("• **24:30 ~ 07:00**: Free drinking time")

with col2:
    st.markdown("### 🍾 Alcohol Inventory")
    st.error("• 소주 60병 / 맥주 40병")
    st.error("• 양주 및 고량주 30병")
    st.info("💡 안주는 케이터링 업체에서 준비 완료! **건강한 간**을 반드시 지참하세요.")

st.divider()

# 4. 상세 정보 (장소, 복장, 회비)
st.markdown("### 📍 Information")
info_html = """
<div class="info-box">
    <p><b>🏢 장소:</b> 모드라운지 역삼점 (역삼역 3번출구 도보 3분)</p>
    <p><b>🗺️ 주소:</b> 서울 강남구 테헤란로22길 11 모닝타워 지하1층</p>
    <p><b>⏰ 시간:</b> 03/07(토) 20:00 ~ 03/08(일) 07:00 (밤샘 권장)</p>
    <p><b>👗 드레스코드:</b> <span style="color:white; background-color:gray; padding:2px 5px;">🤍 White</span> or <span style="color:black; border:1px solid #ccc; padding:2px 5px;">🖤 Black</span> or <span style="color:red; padding:2px 5px;">❤️ Red</span> (추리닝, 크록스 금지!)</p>
    <p><b>💵 참석비:</b> 40,000원 (대관, 술, 케이터링 일체 포함)</p>
</div>
"""
st.markdown(info_html, unsafe_allow_html=True)

# 5. 파티 금지 수칙 (Warning Section)
st.markdown("### 🚫 파티 7계명 (필독)")
with st.expander("⚠️ 아래 사항 위반 시 즉각 퇴장 조치됩니다", expanded=True):
    st.markdown("""
    1. **절도 금지**
    2. **마약류 소지 및 복용 금지**
    3. **성추행 금지**
    4. **~~형님 아세요? 금지** (인맥 자랑 금지)
    5. **흉기 소지 금지**
    6. **시비 및 폭행 금지** (동성 간 눈 3초 이상 금지 / 이성은 무제한 가능 😉)
    7. **정치 얘기 금지**
    """)

st.divider()

# 6. RSVP (도망가는 버튼 구현)
st.markdown("### 💌 참석 여부를 선택해 주세요")

rsvp_js = """
<div id="container" style="height: 300px; position: relative; border: 2px solid #ff4b4b; border-radius: 15px; background: white; overflow: hidden;">
    <div style="padding: 20px; text-align: center;">
        <h4 style="color: #31333F;">함께 하시겠습니까?</h4>
        <p style="font-size: 0.8rem; color: #666;">거절은 거절한다.</p>
    </div>
    
    <button onclick="parent.window.alert('현명한 선택입니다! 역삼에서 뵙죠. 🔥')" 
        style="position: absolute; left: 20%; top: 150px; background-color: #ff4b4b; color: white; border: none; padding: 15px 30px; border-radius: 8px; cursor: pointer; font-size: 16px; font-weight: bold; width: 140px;">
        참석 확정
    </button>

    <button id="no-button" 
        style="position: absolute; left: 55%; top: 150px; background-color: #f0f2f6; color: #31333F; border: 1px solid #ccc; padding: 15px 30px; border-radius: 8px; cursor: pointer; font-size: 16px; transition: all 0.15s ease; width: 140px; white-space: nowrap;">
        아쉽지만 다음에
    </button>
</div>

<script>
    const noButton = document.getElementById('no-button');
    const container = document.getElementById('container');

    noButton.addEventListener('mouseover', () => {
        const containerWidth = container.clientWidth;
        const containerHeight = container.clientHeight;
        
        const btnWidth = noButton.clientWidth;
        const btnHeight = noButton.clientHeight;

        // 버튼이 컨테이너 구석에 박히지 않도록 안전 마진 확보
        const margin = 20;
        const newLeft = Math.random() * (containerWidth - btnWidth - margin * 2) + margin;
        const newTop = Math.random() * (containerHeight - btnHeight - margin * 2) + margin;

        noButton.style.left = newLeft + 'px';
        noButton.style.top = newTop + 'px';
    });
    
    // 혹시라도 터치하거나 클릭했을 때 (모바일 대비)
    noButton.addEventListener('click', (e) => {
        e.preventDefault();
        alert('포기가 빠르시군요? 하지만 안 됩니다.');
    });
</script>
"""

components.html(rsvp_js, height=350)

st.caption("주의: 이 초대장을 본 이상 '아쉽지만 다음에'는 존재하지 않습니다.")