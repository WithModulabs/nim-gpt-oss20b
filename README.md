# NVIDIA API 키 발급 방법

1. [NVIDIA Build Settings - API Keys](https://build.nvidia.com/settings/api-keys) 페이지에 접속합니다.
2. 로그인 후, "Create API Key" 버튼을 클릭하여 새로운 API 키를 생성합니다.
3. 발급된 키를 .env 파일의 `NVIDIA_API_KEY` 항목에 복사해 넣으세요.

> 참고: API 키는 노출되지 않도록 주의하세요. 외부에 공개된 저장소에는 절대 올리지 마세요.

# Tavily API 키 발급 방법

1. [Tavily 홈페이지](https://www.tavily.com/)에 접속합니다.
2. 회원가입 및 로그인 후, 대시보드에서 API 키를 생성합니다.
3. 발급된 키를 .env 파일의 `TAVILY_API_KEY` 항목에 복사해 넣으세요.

> 참고: Tavily API 키 역시 외부에 노출되지 않도록 주의하세요.
# 폴더 구조

```
nim-gpt-oss20b/
├── .env                # 환경 변수 파일 (API 키 등)
├── .git/               # Git 버전 관리 폴더
├── .gitignore          # Git 무시 파일 목록
├── .python-version     # Python 버전 지정 파일
├── .venv/              # Python 가상환경 폴더
├── main.py             # 프로젝트 메인 실행 파일
├── pyproject.toml      # Python 프로젝트 및 의존성 설정 파일
├── README.md           # 프로젝트 설명 파일
└── uv.lock             # 패키지 잠금(lock) 파일
```

## 폴더/파일 설명
- **.env**: API 키 등 민감한 환경 변수 저장
- **.git/**: Git 버전 관리 시스템 폴더(코드 변경 이력 등)
- **.gitignore**: Git에 포함하지 않을 파일/폴더 목록
- **.python-version**: 프로젝트에서 사용할 Python 버전 명시
- **.venv/**: Python 가상환경(패키지 격리)
- **main.py**: 주요 실행 코드, LLM 질의 및 Agent 예제 포함
- **pyproject.toml**: 프로젝트 메타정보 및 의존성 관리
- **README.md**: 프로젝트 설명 및 사용법 안내
- **uv.lock**: 의존성 패키지 버전 고정(lock)
# NVIDIA API 키 발급 방법

1. [NVIDIA Build Settings - API Keys](https://build.nvidia.com/settings/api-keys) 페이지에 접속합니다.
2. 로그인 후, "Create API Key" 버튼을 클릭하여 새로운 API 키를 생성합니다.
3. 발급된 키를 .env 파일의 `NVIDIA_API_KEY` 항목에 복사해 넣으세요.

> 참고: API 키는 노출되지 않도록 주의하세요. 외부에 공개된 저장소에는 절대 올리지 마세요.
# main.py 설명

## 개요
이 프로젝트의 `main.py`는 NVIDIA NIM(OpenAI 호환 API)와 Tavily 웹 검색 API, openai-agents 프레임워크를 활용하여 다양한 자연어 처리 및 웹 검색 기능을 수행하는 예제입니다.

## 주요 기능
1. **NVIDIA NIM API를 통한 LLM 질의**
	- `openai` 패키지의 `OpenAI` 클라이언트를 사용하여 NVIDIA NIM API(`openai/gpt-oss-20b` 모델)에 프롬프트를 전송하고, 스트리밍 방식으로 응답을 출력합니다.
	- 예시 프롬프트:
	  - "How many 'r's in strawberry?"
	  - 수학적 조합 문제
2. **비동기 Agent 및 웹 검색 도구**
	- `openai-agents` 프레임워크와 `tavily-python`을 활용하여, 웹 검색 기능이 포함된 Agent를 생성합니다.
	- Agent는 "NVIDIA NIM의 엔터프라이즈 이점"에 대해 200단어 이내로 요약하는 질의에 답변합니다.
	- 웹 검색은 Tavily API를 통해 수행됩니다.
3. **실행 구조**
	- 메인 진입점에서 비동기 Agent 실행(`asyncio.run`)과 단순 인사 메시지 출력을 모두 포함합니다.

## 의존성
- `openai`
- `openai-agents`
- `tavily-python`

## 환경 변수
- `NVIDIA_API_KEY`와 `TAVILY_API_KEY`가 코드 내에 하드코딩되어 있습니다(실제 서비스에서는 보안상 환경변수 사용 권장).

## 실행 예시
```bash
uv run main.py
```
