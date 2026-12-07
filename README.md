# 🤖 Gemini AI 멀티 툴 (질문 & 번역)

Google Gemini API와 Streamlit으로 만든 웹 프로그램입니다.

- 💬 **질문에 답변하는 AI**: 궁금한 내용을 입력하면 Gemini가 답변합니다.
- 🌏 **다국어 번역하는 AI**: 원문과 언어를 입력하면 번역해 줍니다.

## 파일 구성

| 파일 | 설명 |
|---|---|
| `gemiapp.py` | 메인 프로그램 |
| `requirements.txt` | 설치할 패키지 목록 (Streamlit Cloud가 자동 설치) |
| `.streamlit/secrets.toml` | API 키 설정 (로컬용, GitHub에 올리지 않음) |
| `.gitignore` | GitHub에 올리지 않을 파일 목록 |

## 로컬에서 실행하기 (아나콘다 프롬프트)

```bash
pip install -r requirements.txt
streamlit run gemiapp.py
```

실행 전에 `.streamlit/secrets.toml`의 `GEMINI_API_KEY`에 본인 키를 넣으세요.

## Streamlit Cloud에 배포하기

1. GitHub에 새 저장소를 만들고 `gemiapp.py`, `requirements.txt`, `.gitignore`, `README.md`를 올립니다.
   (`secrets.toml`은 올리지 않습니다.)
2. https://share.streamlit.io 에 GitHub 계정으로 로그인 → **Create app**
3. 저장소와 브랜치를 고르고 Main file path에 `gemiapp.py` 입력
4. **Advanced settings → Secrets** 칸에 아래 내용을 입력
   ```toml
   GEMINI_API_KEY = "발급받은_API_키"
   ```
5. **Deploy** 클릭
