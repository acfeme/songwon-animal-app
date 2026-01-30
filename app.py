import random
import time
import streamlit as st

# -----------------------------
# 0) 기본 설정
# -----------------------------
st.set_page_config(
    page_title="이송원 선생님이 만든 동물 몸무게 퍼즐(1단계)",
    page_icon="🐾",
    layout="centered",
)

# -----------------------------
# 1) 스타일(조금 더 예쁘게)
# -----------------------------
st.markdown(
    """
    <style>
    .badge {
        display:inline-block;
        padding:6px 10px;
        border-radius:10px;
        background:#FFF3CD;
        border:1px solid #FFECB5;
        font-weight:700;
        margin-bottom:8px;
    }
    .card {
        background: #F7F9FF;
        border: 1px solid #E3E7FF;
        border-radius: 14px;
        padding: 16px 18px;
        margin-top: 8px;
    }
    .eq {
        font-size: 1.35rem;
        font-weight: 800;
        line-height: 1.9;
    }
    .hint {
        background:#F0FFF4;
        border:1px solid #B7F7CE;
        padding:10px 12px;
        border-radius:12px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown('<div class="badge">이송원 선생님이 만든</div>', unsafe_allow_html=True)
st.title("🐾 동물 몸무게 퍼즐 (연립일차방정식의 의미 + 가감법 연습)")
st.caption("1단계: 식2 - 식1처럼 ‘빼기’만으로 한 동물이 사라지게 만들어 바로 값을 찾는 연습")

# -----------------------------
# 2) 유틸: 아이콘 여러 개 찍기
# -----------------------------
def repeat_icons(icon: str, n: int) -> str:
    # 예: "🐷" * 3 → "🐷🐷🐷"
    return icon * n

# -----------------------------
# 3) 문제 만들기 (아이콘을 여러 개로 보여주기)
#
# (식1) A A A = s1   (A를 k개)
# (식2) A A A + B = s2
#  => (식2)-(식1)=B
# -----------------------------
ANIMALS = [
    ("🐷", "돼지"),
    ("🐰", "토끼"),
    ("🦊", "여우"),
    ("🐸", "개구리"),
    ("🐥", "병아리"),
    ("🐱", "고양이"),
    ("🐶", "강아지"),
]

def make_problem():
    (A_icon, A_name), (B_icon, B_name) = random.sample(ANIMALS, 2)

    # 답(무게)은 0~10 정수
    A = random.randint(0, 10)
    B = random.randint(0, 10)

    # 아이콘 개수(사진처럼 2~3개 정도가 보기 좋음)
    k = random.choice([2, 3])

    s1 = k * A
    s2 = k * A + B

    # 너무 큰 수는 피하기(이해 목적)
    if s1 > 20 or s2 > 20:
        return make_problem()

    return {
        "A_icon": A_icon, "A_name": A_name, "A": A, "k": k, "s1": s1,
        "B_icon": B_icon, "B_name": B_name, "B": B, "s2": s2,
    }

# -----------------------------
# 4) 세션 상태 초기화
# -----------------------------
if "student" not in st.session_state:
    st.session_state.student = ""

if "score" not in st.session_state:
    st.session_state.score = 0

if "streak" not in st.session_state:
    st.session_state.streak = 0

if "problem" not in st.session_state:
    st.session_state.problem = make_problem()
    st.session_state.t0 = time.time()

# -----------------------------
# 5) 이름 입력(항상 맨 위)
# -----------------------------
st.subheader("👤 학생 정보")
student_input = st.text_input("이름/학번 (예: 1-3 홍길동)", value=st.session_state.student)

c1, c2 = st.columns([1, 1])
with c1:
    start_btn = st.button("✅ 시작하기", use_container_width=True)
with c2:
    reset_btn = st.button("🔄 초기화", use_container_width=True)

if reset_btn:
    st.session_state.student = ""
    st.session_state.score = 0
    st.session_state.streak = 0
    st.session_state.problem = make_problem()
    st.session_state.t0 = time.time()
    st.rerun()

if start_btn:
    if student_input.strip() == "":
        st.warning("이름을 먼저 입력해주세요!")
        st.stop()
    st.session_state.student = student_input.strip()
    st.success(f"{st.session_state.student}님, 시작합니다!")
    st.rerun()

if st.session_state.student == "":
    st.info("이름을 입력하고 ‘시작하기’를 눌러주세요.")
    st.stop()

# -----------------------------
# 6) 문제 표시(아이콘 여러 개로!)
# -----------------------------
p = st.session_state.problem
A_icons = repeat_icons(p["A_icon"], p["k"])

st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown(f'<div class="eq">(식1)  {A_icons}  =  {p["s1"]} kg</div>', unsafe_allow_html=True)
st.markdown(f'<div class="eq">(식2)  {A_icons}  +  {p["B_icon"]}  =  {p["s2"]} kg</div>', unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# 점수판
st.write(f"**학생:** {st.session_state.student}")
st.write(f"**점수:** {st.session_state.score}점   |   **연속 정답:** {st.session_state.streak}회")

with st.expander("💡 힌트(가감법 느낌)"):
    st.markdown('<div class="hint">', unsafe_allow_html=True)
    st.write("식2 - 식1을 하면, 같은 동물 묶음이 사라지고 한 동물만 남아요!")
    st.write(f"따라서 {p['B_name']} = {p['s2']} - {p['s1']} = {p['B']}")
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# 7) 정답 입력/확인
# -----------------------------
st.subheader("✍️ 정답 입력")
col1, col2 = st.columns(2)
with col1:
    ansA = st.number_input(f"{p['A_icon']} {p['A_name']} 무게(0~10)", min_value=0, max_value=10, value=0, step=1)
with col2:
    ansB = st.number_input(f"{p['B_icon']} {p['B_name']} 무게(0~10)", min_value=0, max_value=10, value=0, step=1)

check = st.button("🎯 정답 확인 (맞으면 자동으로 다음 문제)", use_container_width=True)

if check:
    spent = time.time() - st.session_state.t0
    ok = (int(ansA) == p["A"] and int(ansB) == p["B"])

    if ok:
        st.session_state.streak += 1
        plus = 10 + st.session_state.streak * 2  # 연속 보너스
        st.session_state.score += plus

        st.success(f"🎉 정답! +{plus}점  (소요시간: {spent:.1f}초)")

        # 자동 다음 문제
        time.sleep(0.6)
        st.session_state.problem = make_problem()
        st.session_state.t0 = time.time()
        st.rerun()
    else:
        st.session_state.streak = 0
        st.error("❌ 오답! 연속 정답이 0으로 초기화됩니다.")
        st.info(f"정답: {p['A_icon']} {p['A_name']} = {p['A']}kg,  {p['B_icon']} {p['B_name']} = {p['B']}kg")
