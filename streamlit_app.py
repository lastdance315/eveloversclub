# ...existing code...
import streamlit as st
import random

st.set_page_config(page_title="숫자 야구 게임", layout="centered")
st.title("🎯 숫자 야구 게임")

def new_game():
    # 1-9 중 중복 없이 3개 숫자 생성
    st.session_state.target = "".join(map(str, random.sample(range(1, 10), 3)))
    st.session_state.history = []
    st.session_state.guesses = 0
    st.session_state.finished = False

if "target" not in st.session_state:
    new_game()

col1, col2 = st.columns([3,1])
with col1:
    guess = st.text_input("세 자리 숫자를 입력하세요 (1-9, 중복 불가)", max_chars=3, value="")
with col2:
    submit = st.button("제출")
    restart = st.button("새 게임")

if restart:
    new_game()
    st.experimental_rerun()

if submit:
    g = guess.strip()
    if len(g) != 3 or not g.isdigit():
        st.error("숫자 3자리를 입력하세요.")
    elif any(ch == '0' for ch in g):
        st.error("0은 사용할 수 없습니다. 1-9 사이 숫자를 사용하세요.")
    elif len(set(g)) != 3:
        st.error("중복 없는 3개의 숫자를 입력하세요.")
    elif st.session_state.finished:
        st.info("게임이 이미 끝났습니다. 새 게임을 시작하세요.")
    else:
        target = st.session_state.target
        strikes = sum(1 for i in range(3) if g[i] == target[i])
        balls = sum(1 for ch in g if ch in target) - strikes
        st.session_state.guesses += 1
        entry = {"guess": g, "strikes": strikes, "balls": balls}
        st.session_state.history.insert(0, entry)

        if strikes == 3:
            st.success(f"정답! {target} 를 맞혔습니다. 시도: {st.session_state.guesses}회")
            st.session_state.finished = True
        else:
            st.info(f"{strikes} 스트라이크, {balls} 볼")

st.write("---")
st.subheader("기록")
if st.session_state.history:
    for i, e in enumerate(st.session_state.history, 1):
        st.write(f"{i}. {e['guess']} — {e['strikes']}S {e['balls']}B")
else:
    st.write("아직 시도한 기록이 없습니다.")

with st.expander("힌트/기타"):
    st.write("· 숫자는 1~9의 숫자 3개로 구성되며 중복 불가입니다.")
    st.write("· '새 게임' 버튼을 눌러 언제든지 다시 시작할 수 있습니다.")
# ...existing code...