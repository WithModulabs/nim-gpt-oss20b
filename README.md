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

# Gemma 3 (270M) 데모 사용법

## 개요
`gemma3-270m.py`는 Hugging Face Transformers를 사용하여 `google/gemma-3-270m` 모델을 로드하고 간단한 프롬프트에 대한 응답을 생성하는 예제입니다. CUDA 사용 가능 시 4bit 양자화로 메모리를 절약하고, CPU 환경에서는 FP32로 안전하게 실행되도록 구성했습니다.

## 사전 준비
- Hugging Face 토큰 준비 및 로그인
	- `.env` 파일에 `HUGGINGFACE_HF_TOKEN`을 추가하거나, CLI에서 로그인합니다.
	- CLI 로그인(선택):
		```powershell
		huggingface-cli login
		```
- 필요 패키지(상황별)
	- 기본: `transformers`, `huggingface_hub`, `python-dotenv`
	- 4bit 양자화(GPU): `bitsandbytes`
	- device_map 자동 설정: `accelerate`

## 실행 방법
- 한 번만 프롬프트 입력(대화형):
	```powershell
	uv run .\gemma3-270m.py
	# 콘솔에 표시되는 "프롬프트를 입력하세요:"에 문장을 입력
	```
- 비대화형(CLI 인자 전달):
	```powershell
	uv run .\gemma3-270m.py "How many 'r's in strawberry?"
	```

## 동작 방식 요약
- CUDA가 있으면: `BitsAndBytesConfig(load_in_4bit=True)` + `device_map="auto"`
- CUDA가 없으면: CPU FP32로 로드
- 안전성: `model.eval()`, `torch.no_grad()`, `do_sample=False`로 탐욕적 디코딩 사용(샘플링 비활성화) → NaN/Inf 확률 문제 회피

## 오류/트러블슈팅
- `accelerate` 필요 오류: `uv pip install accelerate`
- `bitsandbytes` 관련 오류(4bit 설정 시): `uv pip install bitsandbytes`
- Hugging Face 모델 접근 권한 오류(gated repo): 해당 모델 페이지에서 접근 권한 요청 후, 토큰으로 인증 필요
- Windows symlink 경고: 개발자 모드 활성화 또는 관리자 권한 실행(경고 무시 가능)

## 참고 파일
- `gemma3-270m.py`: Gemma 3 (270M) 모델 로딩 및 추론 예제
