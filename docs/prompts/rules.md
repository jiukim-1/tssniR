# AI Prompt Engineering Master Guide & Parameter Specification

> 적용 범위: 이 문서는 LLM 프롬프트 작성 참고 자료이며 웹사이트의 제품 요구사항, 기술 스택, 보안 정책 또는 개발 우선순위를 결정하지 않습니다. 충돌 시 `ai_system_prompt.md`, `technology_stack.md`, 기능 정의서와 사용자의 최신 지시를 따릅니다.

본 문서는 대규모 언어 모델(LLM)을 효과적으로 활용하기 위한 프롬프트 엔지니어링 마스터 가이드입니다. 제공된 문서의 모든 핵심 설정, 구성 요소, 팁 및 고급 프롬프팅 기법(18종)을 총망라하여, 실제 시스템 프롬프트나 애플리케이션 파이프라인에 즉시 적용할 수 있도록 **주석과 입력용 파라미터(`[ ]`)** 형태로 구성했습니다. 

---

## ⚙️ 1. LLM 제어 매개변수 (LLM Settings)
모델의 답변 생성 방식(무작위성, 길이, 일관성 등)을 제어하는 핵심 API 설정값입니다. 
*(💡 팁: Temperature와 Top_P는 둘 중 하나만 조절하고, 다른 하나는 기본값(1.0)을 유지하는 것을 권장합니다.)*

```yaml
# [Temperature (온도)] 
# 역할: 모델의 무작위성(창의성)을 제어합니다.
# 가이드: 0.0~0.3(사실/QA/코딩), 0.5~0.7(일반 챗봇), 0.8~1.0+(창의적 글쓰기)
TEMPERATURE: [      ]  

# [Top_P (Nucleus Sampling)]
# 역할: 누적 확률을 기반으로 단어 선택 후보군을 제한합니다.
# 가이드: 정확성이 필요하면 낮게(예: 0.1), 다양성이 필요하면 높게(예: 0.9) 설정.
TOP_P: [      ]

# [Max Length / Max Tokens (최대 길이)]
# 역할: 모델이 한 번에 생성할 수 있는 최대 토큰(단어) 수를 제한하여 비용을 통제합니다.
# 가이드: 256(요약/단답), 1024(일반 길이), 2048 이상(긴 에세이/코드)
MAX_TOKENS: [      ]

# [Stop Sequences (정지 시퀀스)]
# 역할: 지정된 문자열이 생성되면 모델이 출력을 즉시 멈추도록 강제합니다.
# 가이드: 텍스트 배열 형태로 입력. 예: ["

", "User:", "11."]
STOP_SEQUENCES: [      ]

# [Frequency Penalty (빈도 페널티)]
# 역할: 모델이 같은 단어를 반복적으로 사용하는 것을 억제합니다.
# 가이드: 0.0(기본) ~ 2.0. 단어 반복을 줄이려면 값을 올립니다.
FREQUENCY_PENALTY: [      ]

# [Presence Penalty (존재 페널티)]
# 역할: 특정 단어가 한 번이라도 등장했는지 여부에 따라 페널티를 주어 새로운 주제를 유도합니다.
# 가이드: 0.0(기본) ~ 2.0. 모델이 화제를 전환하거나 새로운 아이디어를 내게 하려면 높입니다.
PRESENCE_PENALTY: [      ]
```

---

## 🧩 2. 프롬프트 구성 요소 (Prompt Elements)
프롬프트를 체계적으로 조립하기 위한 4가지 블록입니다.

```yaml
# [Instruction (지시사항)] - 필수
# 역할: 모델이 수행해야 할 구체적인 작업 명령입니다. 명확한 동사로 작성하세요.
INSTRUCTION: "[ 예: 주어진 텍스트의 감정을 분석하고 요약해 줘 ]"

# [Context (문맥/배경정보)] - 선택
# 역할: 모델이 작업을 수행하는 데 필요한 외부 정보나 배경 지식입니다.
CONTEXT: "[ 예: (참조할 기사 본문이나 대화의 배경 지식 입력) ]"

# [Input Data (입력 데이터)] - 선택 (작업에 따라 필수)
# 역할: 모델이 직접 처리해야 할 대상 데이터입니다.
INPUT_DATA: "[ 예: '이 영화는 정말 최고였어, 하지만 결말이 아쉽네' ]"

# [Output Indicator (출력 지시자)] - 선택
# 역할: 원하는 출력의 형식이나 시작을 알리는 마커입니다.
OUTPUT_INDICATOR: "[ 예: 'Sentiment:', 'JSON 형식:', 'A:' ]"
```

---

## 💡 3. 프롬프트 작성 팁 (General Tips for Designing Prompts)
프롬프트 성능을 극대화하기 위한 디자인 규칙입니다.

```yaml
DESIGN_RULES:
  # [Start Simple (단순하게 시작하기)]
  # 처음에는 단순하게 시작하고 요소를 하나씩 추가하며 반복 테스트하세요.
  ITERATION_STAGE: "[ 1차 초안 / 2차 맥락 추가 / 3차 제약조건 추가 ]"

  # [Specificity (구체성)]
  # 원하는 결과물의 길이나 대상 독자를 명확히 서술하세요.
  SPECIFICITY_DETAIL: "[ 예: 3문장 이내로, 고등학생이 이해할 수 있는 쉬운 용어로 작성해 ]"

  # [Avoid Impreciseness (모호함 피하기)]
  # '적당히', '너무 길지 않게' 대신 수치화된 명확한 지시를 내리세요.
  DIRECT_COMMAND: "[ 예: 50단어 이내로 요약해 (O) ]"

  # [To do or not to do? (긍정 명령어 사용)]
  # '~하지 마라'보다 '~해라'라는 긍정 지시가 훨씬 효과적입니다.
  DO_COMMAND_RULE: "[ 예: 인사말을 생략하고 본론만 바로 출력해 (O) ]"
```

---

## 🚀 4. 고급 프롬프팅 기법 총망라 (Prompting Techniques)
문서에 제시된 18가지 프롬프팅 기법입니다. 태스크의 특성과 난이도에 맞춰 필요한 기법의 파라미터를 채워 활용하세요.

```yaml
# ---------------------------------------------------------
# [ 1단계: 기본 및 예시 기반 기법 ]
# ---------------------------------------------------------

# 1. [Zero-Shot Prompting]
# 역할: 예시 제공 없이 지시문만으로 모델의 자체 능력(Zero-shot)을 활용
ZERO_SHOT_TASK: "[ 예: 다음 문장을 스페인어로 번역해: '안녕하세요' ]"

# 2. [Few-Shot Prompting]
# 역할: 모델이 패턴을 학습할 수 있도록 프롬프트 내에 몇 가지 입출력 데모를 제공
FEW_SHOT_DEMOS:
  - Input: "[ 예시 입력 1 ]"
    Output: "[ 예시 정답 1 ]"
  - Input: "[ 예시 입력 2 ]"
    Output: "[ 예시 정답 2 ]"

# ---------------------------------------------------------
# [ 2단계: 추론 및 논리 강화 기법 ]
# ---------------------------------------------------------

# 3. [Chain-of-Thought (CoT) Prompting]
# 역할: 복잡한 산술/논리 문제를 풀기 위해 중간 추론 과정(Step-by-step)을 명시
COT_TRIGGER: "[ 예: Let's think step by step. ]"
COT_REASONING_PATH: "[ 문제 분해 -> 각 부분 계산 -> 결과 합산 -> 최종 답안 ]"

# 4. [Meta Prompting]
# 역할: 구체적인 내용보다는 문제 해결의 '구조'나 '문법(Syntax)'에 집중하도록 지시
META_STRUCTURE: "[ 예: 1. 단계별 추론 작성 -> 2. 최종 답안을 LaTeX 박스 안에 작성할 것 ]"

# 5. [Self-Consistency (자기 일관성)]
# 역할: CoT를 여러 번 수행하여 가장 많이 등장한(다수결) 답을 최종 정답으로 채택
CONSISTENCY_SAMPLES: "[ 예: 3 (생성할 서로 다른 추론 경로의 개수 지정) ]"

# 6. [Generate Knowledge Prompting]
# 역할: 예측을 수행하기 전에, 모델이 먼저 관련 배경 지식을 생성하도록 유도하여 정확도 향상
KNOWLEDGE_GENERATION_PROMPT: "[ 예: 골프의 점수 계산 규칙에 대해 먼저 설명해 줘 ]"

# 7. [Prompt Chaining]
# 역할: 복잡한 작업을 여러 단계로 쪼개어, 앞선 프롬프트의 결과를 다음 프롬프트의 입력으로 사용
CHAIN_STEP_1: "[ 예: 문서에서 질문과 관련된 인용문만 모두 추출해 ]"
CHAIN_STEP_2: "[ 예: 추출된 인용문을 바탕으로 최종 답변을 친절한 어조로 작성해 ]"

# 8. [Tree of Thoughts (ToT)]
# 역할: 여러 중간 생각(Thoughts)을 트리 형태로 전개하며 BFS/DFS로 최적의 경로를 탐색
TOT_CANDIDATES_PER_STEP: "[ 예: 5 (각 단계별로 평가할 생각의 수) ]"
TOT_EVALUATION: "[ 예: 이 생각이 정답으로 갈 수 있는지 sure/maybe/impossible 로 평가해 ]"

# ---------------------------------------------------------
# [ 3단계: 외부 도구 및 검색 연동 기법 ]
# ---------------------------------------------------------

# 9. [Retrieval Augmented Generation (RAG)]
# 역할: 환각(Hallucination)을 줄이기 위해 외부 문서/위키백과 등을 검색하여 컨텍스트에 병합
RAG_RETRIEVAL_QUERY: "[ 예: 사용자의 질문 키워드를 기반으로 벡터 DB 검색 쿼리 입력 ]"

# 10. [Automatic Reasoning and Tool-use (ART)]
# 역할: 추론 과정 중 필요할 때 외부 도구를 자동으로 호출하고 결과를 통합하여 진행
ART_TOOL_LIBRARY: "[ 예: [Search API], [Python Code Exec], [Calculator] ]"

# 11. [Program-Aided Language Models (PAL)]
# 역할: 자연어 추론 대신 Python 등의 코드를 생성하여 백엔드에서 실행한 뒤 정답을 도출
PAL_RUNTIME_ENV: "[ 예: Python 3.9 환경에서 datetime 모듈을 사용하여 날짜 계산 코드 작성 ]"

# 12. [ReAct (Reason + Act)]
# 역할: 모델이 스스로 생각(Thought)하고 행동(Action)을 번갈아 하며 외부 환경(Observation)과 상호작용
REACT_TRAJECTORY_FORMAT: "[ Thought: ~ -> Action: [Search/Finish] -> Observation: ~ ]"

# ---------------------------------------------------------
# [ 4단계: 최적화, 피드백 및 확장 기법 ]
# ---------------------------------------------------------

# 13. [Automatic Prompt Engineer (APE)]
# 역할: LLM을 최적화 알고리즘으로 사용하여, 가장 높은 점수를 받을 수 있는 지시문(Prompt)을 자동 탐색
APE_SCORING_METRIC: "[ 예: 생성된 프롬프트 후보군 중 로그 확률(Log Probability)이 가장 높은 것 선택 ]"

# 14. [Active-Prompt]
# 역할: 모델의 불확실성(Uncertainty)이 가장 높은 질문을 선별해 사람이 직접 CoT 예시를 주석으로 추가
ACTIVE_UNCERTAINTY_THRESHOLD: "[ 예: 모델의 답변 불일치도가 0.8 이상인 항목을 선별하여 사람에게 할당 ]"

# 15. [Directional Stimulus Prompting]
# 역할: 작은 튜닝 모델이 생성한 힌트(Stimulus)를 활용해 대형 블랙박스 LLM의 출력을 원하는 방향으로 유도
DIRECTIONAL_HINT: "[ 예: 요약문에 반드시 포함되어야 할 핵심 키워드 리스트 입력 ]"

# 16. [Reflexion]
# 역할: 과거에 실패한 경험을 언어적 피드백(Self-reflection)으로 변환하여 장기 기억에 저장 후 개선
REFLEXION_MEMORY: "[ 예: 이전 시도에서 파이썬 코드가 실패한 이유와 단위 테스트 오류 내용 입력 ]"

# 17. [Multimodal CoT Prompting]
# 역할: 텍스트뿐만 아니라 시각 정보(이미지)를 결합하여 다중 양식 기반의 추론(Rationale) 생성
MULTIMODAL_VISION_INPUT: "[ 예: 분석할 이미지 URL 또는 Base64 인코딩 데이터 ]"

# 18. [GraphPrompts]
# 역할: 그래프 기반 데이터 구조에 프롬프팅 프레임워크를 적용하여 다운스트림 태스크 최적화
GRAPH_PROMPT_TARGET: "[ 예: 노드 분류(Node Classification) 또는 링크 예측(Link Prediction) ]"
```
