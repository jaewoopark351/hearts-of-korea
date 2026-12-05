# 파일 출처와 실행 수명주기

기준일: **2026-11-19 (Asia/Seoul)**. 작업 소스는 `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc`의 **미커밋 변경을 포함한 현재 checkout**이다. 이 문서는 소스와 유지 기록을 읽어 작성한 구조 설명이다. 이번 문서화에서 게임·검사 스크립트·진단·저장 왕복을 실행하지 않았다.

[구조 문서 안내](README.md) · [프로젝트 README](../../README.md) · [산둥 정부의 구체적인 호출과 scope](shandong-government.md)

**2026-12-05 병무청 후속:** `c67b3f58ce03fd8a2b40b6a279efdb9fa568f71c` 위의 미커밋 구현을 읽어 [추가 소집의 국가 상태·예약](#mma-callup-lifecycle-20261205)을 기록했다. D13의 과거 물리 구성과 D14의 등록·새 게임·저장 개념도는 유지한다. 이번 추가 설명은 소스 확인이며 엔진·정상 기간·저장 검증을 실행한 기록이 아니다.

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

<a id="mma-callup-lifecycle-20261205"></a>

## 병무청 추가 소집의 국가 상태와 예약

[D20](content-flow.md#d20-mma-callup-sequence)은 중점 완료 국가에서 처리되는 실제 호출 경로를 설명한다. 이 기능은 새 게임 history나 매번 불러오기에서 시작하지 않는다. [381 보상 조각](../../src/runtime/common/national_focus/korea/381_focus_HOK_KOR_nrsc_manpower_coordination/07_completion_reward.part)의 두 II 지급 경로 뒤에서 `HOK_KOR_mma_callup_begin`을 한 번 호출하며, 기존에 중점을 완료한 저장을 순회하여 소급 시작하는 콜백은 추가하지 않았다.

| 소유·시점 | 실제 소스·상태 | 소스 해석과 검증 경계 |
|---|---|---|
| 등록과 최초 시작 | [진행 효과](../../common/scripted_effects/HOK_KOR_mma_callup_effects.txt)의 `begin`, [공용 조건](../../common/scripted_triggers/HOK_KOR_mma_callup_triggers.txt)의 `has_mandate`·`is_active` | 정의가 로드되는 일과 시작 효과가 실행되는 일은 다르다. 최초 시작만 `started`, 현재 회차 1, 해결수 0, 수락수 0을 기록한다. 파시즘 정부와 병무청 II가 있어야 유효한 예약으로 이어진다. |
| 국가에 남는 진행 이력 | `HOK_KOR_mma_callup_started/ended/completed`, `stopped_government/stopped_idea`, `round`, `resolved_count`, `accepted_count` | 표식과 변수는 완료 국가의 소유이며, helper의 지역 변수로 취급하지 않는다. `round`는 다음/현재 처리할 1~5회 번호이고 해결수·수락수는 서로 다른 값이다. 정의의 소스 보존과 실제 저장 왕복 확인은 별개다. |
| 예약·표시·미응답 | `scheduled_N`, `shown_N`, `popup_N`, `resolved_N`, `awaiting_choice`; [사건 정의](../../events/HOK_KOR_mma_callup.txt)의 `.11`~`.15`·`.1`~`.5` | 국가 표식과 엔진의 지연 사건 예약은 같은 대상이 아니다. 예정 사건은 도착 때 현재 표식을 다시 검사하고, 미응답 상태에서는 다음 회차를 예약하지 않는다. 기존 예약을 저장했다는 주장은 실제 로드 후 시점 확인을 요구한다. |
| 선택 처리 | [진행 효과](../../common/scripted_effects/HOK_KOR_mma_callup_effects.txt)의 `accept_N/defer_N → finish_N` | 두 선택 모두 해당 회차를 해결한다. 수락만 인력과 수락수를 증가시키며 1~4회는 다음 90일 예약, 5회는 완료·종료를 기록한다. 이 종료는 병무청 II를 제거하지 않는다. |
| 정부 상실 기록 | [정부 변경 후크](../../common/on_actions/HOK_KOR_mma_callup_on_actions.txt) → `on_government_change` 처리, 도착·선택 시 `recheck` | 후크 등록 소스는 시작·미종료 국가만 검사하여 파시즘 상실 시 영구 종료와 이유를 기록한다. 짧은 상실→복귀 사이의 실제 호출·기록은 엔진 검증 대상이다. 날짜를 넘기며 전 국가·전 중점을 매일 순회하는 경로는 추가하지 않았다. |
| 정신 상실 기록 | [병무청 II 정의](../../common/ideas/HOK_KOR_fascist_mobilization__002_HOK_KOR_nrsc_manpower_administration_2.txt)의 `on_remove` → `on_idea_removed` 처리 | II 제거는 추가 소집의 영구 종료 이유가 된다. 별도 숙련인력 정신의 제거는 이 종료 조건에 포함하지 않는다. 이미 지급한 인력을 회수하거나 정부·II 복귀 시 자동 초기화하는 효과는 없다. |
| 종료 뒤 늦은 사건·오래된 창 | `clear_pending`과 `can_dispatch_N/can_show_N/can_answer_N`, 수락·보류와 대체 무효 선택의 `recheck` | 대기·예약 표식을 지워 앞으로 도착한 예약을 무효화한다. 엔진 큐를 직접 삭제하거나 이미 열린 창을 강제로 닫는 명령은 아니다. 실제 열린 창은 상실 뒤에도 A/B 목록이 유지됐으나 선택 시 guard로 지급·예약 없이 닫혔다. 정적 툴팁에 유효 조건과 무효 통지 처리를 명시하며 새 무효 버튼의 자동 추가를 전제하지 않는다. 중복 창을 닫았다는 사실만으로 유효한 다른 회차를 종료하지 않는다. |

본체 표시의 새 파일은 [Korean](../../localisation/korean/HOK_KOR_mma_callup_l_korean.yml)·[English 채널](../../localisation/english/HOK_KOR_mma_callup_l_english.yml)이며 둘 다 한국어 본문을 제공한다. 실제 영어는 `C:/hoi/Hearts of Korea English Translation Anime Modder's Edition/localisation/english/HOK_KOR_mma_callup_l_english.yml`와 같은 저장소의 기존 동원 모듈이 맡는다. 선택된 모드·locale·같은 파일명 덮어쓰기와 최종 UI를 확인하기 전에는 이 경로의 존재만으로 영어 표시를 보증하지 않는다.

이번 후속은 새로운 저장을 실제 생성·로드한 결과가 아니다. 시작 전·90일 대기·미응답·일부 처리·5회 완료·상실 종료 상태의 저장 복원, 기완료 구저장의 무소급, 정상 기간·AI·다른 DLC·멀티플레이는 [병무청 계획의 검증 범위](../HOK_KOREAN_COMMUNIST_FASCIST_REWARD_PROSE_PLAN.md#military-manpower-agency-callup-plan)에 따라 따로 판정한다. 이전 공산·파시즘 보상 작업의 실행·저장 확인을 이 새 사건 체인의 증거로 재사용하지 않는다.

<a id="evidence-and-maintenance"></a>

## 근거와 유지 조건

| 이 문서의 설명 | 유지 근거·한계 |
|---|---|
| 물리 출처·원작/설치본/개발 저장소의 구분 | [전면 편입 구현 기록](../incidents/2026-11-19-shandong-full-integration.md)의 자료 위치, [웡원하오 구현 기록](../incidents/2026-11-19-shandong-weng-wenhao.md)의 실제 구성. 현재 live 선택과 과거 실행은 구분 |
| 현행 산둥 규칙 | [설계 19절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#19-shandong-warlord-integration-implementation)과 [21절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#21-shandong-weng-wenhao-leader-implementation). 초기 설계 절을 현재 구현으로 대체 사용하지 않음 |
| 소스·실제 효과·UI·저장 증거 | 위 incident에 연결된 당시 소스와 관측을 사용. 이번 새 문서 자체는 재실행·재검증 결과가 아님 |
| 데이터베이스별 병합·덮어쓰기 | 이 문서에서 포괄 입증하지 않음. 실제 충돌을 다룰 때 해당 loader·파일명·ID·활성 사본을 별도 확인 |

launcher pointer·실제 모드 구성·번역 경로·descriptor 의존성·대상 엔진이 바뀌면 D13을 갱신한다. 인물 모집을 history 밖으로 옮기거나 효과 호출·저장 마이그레이션을 추가하면 D14와 [산둥 문서](shandong-government.md)를 함께 대조한다. 변경 시점의 소스와 검증 조건은 기존 기록을 덮지 말고 새 근거에 연결한다.
