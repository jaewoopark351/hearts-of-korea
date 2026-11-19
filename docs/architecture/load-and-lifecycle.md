# 파일 출처와 실행 수명주기

기준일: **2026-11-19 (Asia/Seoul)**. 작업 소스는 `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc`의 **미커밋 변경을 포함한 현재 checkout**이다. 이 문서는 소스와 유지 기록을 읽어 작성한 구조 설명이다. 이번 문서화에서 게임·검사 스크립트·진단·저장 왕복을 실행하지 않았다.

[구조 문서 안내](README.md) · [프로젝트 README](../../README.md) · [산둥 정부의 구체적인 호출과 scope](shandong-government.md)

<a id="d13-physical-sources"></a>

## D13. 물리 파일과 기록된 실행 구성

아래 실선은 **웡원하오 구현 기록에 남은 두 모드 실행 구성**의 선택·경로·입력을 나타낸다. 화살표는 일반적인 파일 우선순위나 실행 순서를 보장하지 않는다. 점선은 선언 또는 역사 출처다.

```mermaid
---
config:
  theme: dark
---
flowchart LR
    Recorded["Weng 검증에 기록된 enabled_mods<br/>HOK → 외부 English Translation"]
    HOKPointer["사용자 mod/hearts of korea.mod<br/>path 필드"]
    TranslationPointer["사용자 mod/번역 모드 .mod<br/>path 필드"]
    Repo["작업 저장소<br/>C:/hoi/hearts_of_korea"]
    Translation["외부 번역 저장소<br/>C:/hoi/Hearts of Korea English Translation Anime Modder's Edition"]
    Vanilla["설치 HOI4 원본<br/>정의·구문·이름·GFX·자산<br/>읽기 전용"]
    Engine["기록한 구성으로 시작한 엔진<br/>데이터베이스별 파일 발견·등록"]
    Declared["descriptor의 선언된 dependency<br/>Korean Language"]
    Workshop["원작 Workshop 2898629778<br/>읽기 전용 역사 출처"]

    Recorded -->|첫 번째 항목| HOKPointer
    Recorded -->|두 번째 항목| TranslationPointer
    HOKPointer -->|path로 연결| Repo
    TranslationPointer -->|path로 연결| Translation
    Repo -->|게임용 파일 입력| Engine
    Translation -->|선택된 번역 파일 입력| Engine
    Vanilla -->|본체 입력| Engine
    Repo -.->|descriptor 선언| Declared
    Workshop -.->|원작·계속개발 출처| Repo
```

[저장소 descriptor](../../descriptor.mod)의 `dependencies = { "Korean Language" }`와 `supported_version = "1.19.*"`는 선언이다. launcher pointer의 `path`는 실제 물리 사본을 지정한다. 원작 Workshop 경로 `C:/Program Files (x86)/Steam/steamapps/workshop/content/394360/2898629778/`는 역사 자료이며 이 도표의 활성 모드 경로가 아니다. 설치 원본은 `C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV/`다.

**선언과 관측은 따로 읽는다.** [웡원하오 구현 기록](../incidents/2026-11-19-shandong-weng-wenhao.md)의 최종 실행은 HOK와 외부 English Translation의 두 항목을 기록했다. 이 목록만으로 선언된 의존성의 충족·불충족이나 그 모드의 모든 파일 로드를 판정하지 않는다. 본체의 두 현지화 채널 정책은 [현지화 계약](../incidents/2026-09-01-localisation-contract.md)을 따른다. 외부 번역이 선택됐다는 사실도 모든 키를 실제로 덮어썼다는 증거는 아니다.

문서 작성 중 **2026-11-19 읽기 시점**의 live `dlc_load.json` 선택은 HOK → HOK anime → `ugc_1862018480.mod`의 **세 항목**이었다. 이는 위의 과거 두 모드 검증 구성과 다르다. 설정을 변경하지 않았으며, 세 항목의 실제 프로세스 로드·상호작용은 이번에 확인하지 않았다. 현재 선택 목록을 이전 실행의 통과 구성으로 바꾸어 기록하지 않는다.

파일 충돌을 판단하려면 해당 데이터베이스의 파일명 처리, ID 중복, `replace_path`, 현지화 채널과 실제 활성 사본을 각각 조사해야 한다. 이 도표는 모든 디렉터리에 같은 병합 규칙이 있다거나 뒤의 모드가 항상 이긴다는 규칙을 제시하지 않는다.

<a id="d14-lifecycle"></a>

## D14. 정의 등록, 새 게임 이력, 런타임, 저장

이 도표는 서로 다른 수명주기를 구분하는 **개념 흐름**이다. 디렉터리 나열이나 파일에 적힌 순서가 모든 정의의 실행 순서라는 뜻은 아니다.

```mermaid
---
config:
  theme: dark
---
flowchart TB
    Inputs["선택된 물리 소스와 설치 원본"]
    Definitions["데이터베이스별 정의 발견·등록<br/>캐릭터 / scripted trigger·effect / 중점 / GFX / 현지화"]
    Entry{"진입 경로"}
    History["새 게임 초기화<br/>국가 이력·시작 인물 모집 등"]
    Restore["저장 불러오기<br/>저장된 런타임 상태 복원"]
    Runtime["게임 중 평가·실행<br/>조건 조회 / 중점 완료 / 결정 / 사건 / 명시적 effect 호출"]
    Save["게임 저장<br/>그 시점의 국가·인물 등 상태 기록"]

    Inputs --> Definitions
    Definitions --> Entry
    Entry -->|새 게임| History
    Entry -->|기존 저장| Restore
    History --> Runtime
    Restore --> Runtime
    Definitions -.->|등록된 ID와 표시 참조 사용| Runtime
    Runtime --> Save
    Save -->|다음 불러오기| Restore
```

`common/scripted_effects`에 정의를 작성하는 것과 그 효과가 호출되는 것은 별개다. 중점·결정·사건 등 실제 호출부와 진입 scope를 찾아야 한다. `available` 같은 반복 조회 조건과 `completion_reward`의 순차 효과도 구분한다. 소스가 존재하거나 오류가 조용하다는 사실만으로 등록·평가·지급·UI 표시를 모두 입증할 수 없다.

산둥 지도자는 이 구분의 구체적인 사례다. [캐릭터 정의](../../common/characters/HOK_KCH_characters.txt)는 인물과 역할을 정의하고, [KCH 국가 이력](../../history/countries/KCH%20-%20Korean%20China.txt)은 새 게임에 전용 인물을 모집하며, [출범 효과](../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt)는 실제 생성국으로 이동·승격한다. 자세한 scope는 [D18](shandong-government.md#d18-weng-lifecycle)을 따른다. 기존 저장을 불러오는 것을 새 history 인물이 다시 초기화된다는 보장으로 사용하지 않는다.

<a id="evidence-and-maintenance"></a>

## 근거와 유지 조건

| 이 문서의 설명 | 유지 근거·한계 |
|---|---|
| 물리 출처·원작/설치본/개발 저장소의 구분 | [전면 편입 구현 기록](../incidents/2026-11-19-shandong-full-integration.md)의 자료 위치, [웡원하오 구현 기록](../incidents/2026-11-19-shandong-weng-wenhao.md)의 실제 구성. 현재 live 선택과 과거 실행은 구분 |
| 현행 산둥 규칙 | [설계 19절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#19-shandong-warlord-integration-implementation)과 [21절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#21-shandong-weng-wenhao-leader-implementation). 초기 설계 절을 현재 구현으로 대체 사용하지 않음 |
| 소스·실제 효과·UI·저장 증거 | 위 incident에 연결된 당시 소스와 관측을 사용. 이번 새 문서 자체는 재실행·재검증 결과가 아님 |
| 데이터베이스별 병합·덮어쓰기 | 이 문서에서 포괄 입증하지 않음. 실제 충돌을 다룰 때 해당 loader·파일명·ID·활성 사본을 별도 확인 |

launcher pointer·실제 모드 구성·번역 경로·descriptor 의존성·대상 엔진이 바뀌면 D13을 갱신한다. 인물 모집을 history 밖으로 옮기거나 효과 호출·저장 마이그레이션을 추가하면 D14와 [산둥 문서](shandong-government.md)를 함께 대조한다. 변경 시점의 소스와 검증 조건은 기존 기록을 덮지 말고 새 근거에 연결한다.
