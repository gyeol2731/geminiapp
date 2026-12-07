# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 13:39:36 2026

@author: user

Gemini AI 멀티 툴 (질문 & 번역) - Streamlit 웹 프로그램
실행 방법:  streamlit run gemiapp.py
"""

import streamlit as st
from google import genai

# ------------------------------------------------------------
# 1. 페이지 기본 설정
# ------------------------------------------------------------
st.set_page_config(
    page_title="Gemini AI 멀티 툴",
    page_icon="🤖",
    layout="wide",
)

# 사용할 Gemini 모델 이름 (secrets.toml에 GEMINI_MODEL이 있으면 그 값을 사용)
DEFAULT_MODEL = "gemini-2.5-flash"


# ------------------------------------------------------------
# 2. Gemini 클라이언트 준비 (API 키는 secrets에서 읽기)
# ------------------------------------------------------------
@st.cache_resource
def get_client(api_key):
    """API 키로 Gemini 클라이언트를 만든다. (한 번만 만들고 재사용)"""
    return genai.Client(api_key=api_key)


def load_settings():
    """secrets.toml에서 API 키와 모델 이름을 읽어 온다."""
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        api_key = None
    try:
        model = st.secrets.get("GEMINI_MODEL", DEFAULT_MODEL)
    except Exception:
        model = DEFAULT_MODEL
    return api_key, model


def ask_gemini(client, model, prompt):
    """Gemini에게 프롬프트를 보내고 답변 텍스트를 돌려준다."""
    response = client.models.generate_content(model=model, contents=prompt)
    return response.text


API_KEY, MODEL_NAME = load_settings()

# ------------------------------------------------------------
# 3. 화면 구성 - 제목
# ------------------------------------------------------------
st.markdown(
    "<h1 style='text-align: center;'>🤖 Gemini AI 멀티 툴 (질문 &amp; 번역)</h1>",
    unsafe_allow_html=True,
)
st.divider()

if not API_KEY:
    st.error(
        "Gemini API 키가 없습니다. `.streamlit/secrets.toml` 파일에 "
        "`GEMINI_API_KEY = \"발급받은 키\"` 를 입력하거나, "
        "Streamlit Cloud의 Settings → Secrets에 등록해 주세요."
    )
    st.stop()

client = get_client(API_KEY)

# 화면을 왼쪽/오른쪽 두 칸으로 나누기
left, right = st.columns(2, gap="large")

# ------------------------------------------------------------
# 4. 왼쪽 칸 - 질문에 답변하는 AI
# ------------------------------------------------------------
with left:
    st.subheader("💬 질문에 답변하는 AI")
    st.write("궁금한 내용을 입력하면 Gemini가 답변해 드립니다.")

    with st.form("qa_form"):
        question = st.text_area(
            "질문 입력",
            placeholder="여기에 질문을 입력하세요...",
            height=110,
        )
        qa_button = st.form_submit_button("답변 생성하기")

    if qa_button:
        if question.strip() == "":
            st.warning("질문을 입력해 주세요.")
        else:
            with st.spinner("Gemini가 답변을 생성하는 중입니다..."):
                try:
                    prompt = (
                        "다음 질문에 한국어로 친절하고 정확하게 답변해 줘.\n\n"
                        f"질문: {question}"
                    )
                    answer = ask_gemini(client, MODEL_NAME, prompt)
                    st.success("답변이 생성되었습니다!")
                    st.markdown(answer)
                except Exception as e:
                    st.error(f"답변 생성 중 오류가 발생했습니다: {e}")

# ------------------------------------------------------------
# 5. 오른쪽 칸 - 다국어 번역하는 AI
# ------------------------------------------------------------
with right:
    st.subheader("🌏 다국어 번역하는 AI")
    st.write("원문과 번역할 언어를 입력하면 깔끔하게 번역해 드립니다.")

    with st.form("translate_form"):
        source_text = st.text_area(
            "번역할 원문 입력",
            placeholder="번역할 내용을 입력하세요...",
            height=110,
        )
        target_lang = st.text_input(
            "번역할 언어 입력",
            placeholder="예: 영어, 일본어, 중국어, 스페인어 등",
        )
        tr_button = st.form_submit_button("번역하기")

    if tr_button:
        if source_text.strip() == "":
            st.warning("번역할 원문을 입력해 주세요.")
        elif target_lang.strip() == "":
            st.warning("번역할 언어를 입력해 주세요.")
        else:
            with st.spinner(f"{target_lang}(으)로 번역하는 중입니다..."):
                try:
                    prompt = (
                        f"다음 문장을 {target_lang}(으)로 자연스럽게 번역해 줘. "
                        "설명 없이 번역 결과만 출력해 줘.\n\n"
                        f"원문: {source_text}"
                    )
                    result = ask_gemini(client, MODEL_NAME, prompt)
                    st.success(f"{target_lang} 번역 결과")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"번역 중 오류가 발생했습니다: {e}")
