# 프로젝트 전체 구성

기준: **2026-11-19**, `feat/korean-focus-expansion-ai` / `0c19f58`와 당시 미커밋 작업 소스. 상태: **현행 디렉터리·대표 연결의 소스 읽기 설명**. 이번 문서 작성으로 게임 로드·UI·효과·저장을 새로 검증하지 않았다.

**2026-12-03 구조 후속:** 책임별 편집 원본과 런타임 조립 경로를 D01에 추가했다. 현재 파일 편집 전에는 [편집 원본 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md)와 [리팩토링 구현 기록](../incidents/2026-12-03-project-refactoring.md)을 읽는다. 아래 기존 대표 경로 중 등록 껍데기로 남은 파일은 새 정의 위치를 안내하는 출발점이며, 생성 출력은 `src/runtime_manifest.json`에서 편집 원본을 찾는다.

## 확인한 범위

HOK는 HOI4 엔진이 읽는 스크립트·이력·지도·표시 자산의 묶음이다. 엔진 소스 자체나 Java/C++ 클래스 프로젝트로 표현하지 않는다. 다음 도표의 폴더 묶음은 역할을 나눈 것이며 위에서 아래로 모든 파일이 실행되는 파이프라인이 아니다.

<a id="d01-project-components"></a>

## D01 · 소스·엔진·화면·유지 문서

```mermaid
---
config:
  theme: dark
---
flowchart LR
    Source["src/runtime/ · 책임별 편집 원본"] -->|"순서대로 바이트 결합"| Builder["tools/build_runtime.py · 조립 입구"]
    Manifest["src/runtime_manifest.json · 출력 경로와 조각 순서"] -->|"허용된 입력·출력 목록"| Builder
    Builder -->|"고정 경로의 생성 출력"| Outputs["common / events / history / localisation / interface / gfx 등"]
    Outputs -->|"게임 시작 전에 생성해 둔 파일"| Engine["HOI4 엔진"]
    Descriptor["descriptor.mod · 모드 선언"] -->|"선택·의존 정보"| Engine["HOI4 엔진"]
    Common["common/ · 콘텐츠·공유 정의"] -->|"등록·조건 평가·효과 실행에 사용"| Engine
    Events["events/ · 사건 정의"] -->|"사건 등록·호출 시 처리"| Engine
    History["history/ · 국가·주·OOB 이력"] -->|"시작 상태의 근거"| Engine
    Map["map/ · 지도 데이터"] -->|"지도 참조"| Engine
    Engine -->|"상태를 표시"| UI["게임 화면"]
    Loc["localisation/ · 언어별 문자열"] -->|"표시 키 해석"| UI
    Interface["interface/ · GUI와 GFX 정의"] -->|"화면·sprite 연결"| UI
    Gfx["gfx/ · 이미지와 모델 자산"] -->|"그림·모델 입력"| UI
    Portraits["portraits/ · 초상화 선택 설정"] -->|"선택 규칙의 입력"| Engine
    Audio["music/ · sound/"] -->|"소리 정의·자산"| Engine
    Docs["docs/ · 명세·좌표·출처·검증 기록"] -.->|"설명·근거 연결"| Common
    Docs -.->|"설명·근거 연결"| History
    Docs -.->|"설명·근거 연결"| Map
    Docs -.->|"설명·근거 연결"| Interface
```

실선 화살표는 라벨에 적은 입력·이용 관계다. 엔진의 데이터베이스별 파일 병합 순서, 모든 자산의 최종 승자, UI가 실제로 출력됐다는 사실을 나타내지 않는다. 점선은 문서의 설명 관계이며 게임 호출이 아니다. 원본 자산을 유지 참조하는 기존 사례도 있으므로 모든 그림이 반드시 HOK `gfx/`에만 있다고 가정하지 않는다. 외부 자산을 새로 도입할 때의 정책과 예외는 해당 작업의 범위·출처 기록을 따른다.

<a id="d02-content-modules"></a>

## D02 · 주요 콘텐츠 묶음과 공용 접점

```mermaid
---
config:
  theme: dark
---
flowchart TB
    Focus["common/national_focus · 중점"] -->|"공용 보상 호출"| Effects["common/scripted_effects · 재사용 효과"]
    Decisions["common/decisions · 결정과 범주"] -->|"공용 처리 호출"| Effects
    Event["events · 사건과 선택지"] -->|"공용 처리 호출"| Effects
    Actions["common/on_actions · 엔진 callback 연결"] -->|"등록한 처리 호출"| Effects
    Actions -->|"지정 사건 참조"| Event
    Triggers["common/scripted_triggers · 재사용 조건"] -.->|"조건식에서 사용"| Focus
    Triggers -.->|"조건식에서 사용"| Decisions
    Triggers -.->|"limit 등에서 사용"| Effects
    AI["common/ai_strategy_plans · AI 계획"] -.->|"선택 대상·선호 설정"| Focus
    Effects -->|"부여·교체 등"| Spirits["ideas · dynamic_modifiers · 국민정신과 보정"]
    Effects -->|"소속·역할 등"| Characters["characters · 인물 정의"]
    Economy["군사·산업·연구 콘텐츠"] --- Focus
    Economy --- Decisions
    Economy --- Event
    Economy --- Effects
```

실선 화살표는 해당 묶음에서 나타나는 대표 호출·변경 관계다. 모든 중점이나 사건이 공용 효과를 거친다는 뜻은 아니다. 점선은 평가/설정 참조, 방향 없는 선은 기능 묶음의 접점이다. AI 계획에 대상이 있다는 사실은 실제 선택·완료나 특정 시점의 실행을 보장하지 않는다.

## 코드에서 찾을 대표 입구

| 기능 묶음 | 대표 소스 | 다음에 볼 자료 |
|---|---|---|
| 한국 중점·결정 | [korea.txt](../../common/national_focus/korea.txt), [KOR_decision.txt](../../common/decisions/KOR_decision.txt) | [콘텐츠 연결](content-flow.md), [2차 확장 기록](../HOK_KOREAN_SECOND_WAVE_PLAN.md) |
| 재벌·시민사회 내정 | [공용 효과](../../common/scripted_effects/HOK_KOR_civic_effects.txt), [사건](../../events/HOK_KOR_civic_events.txt), [callback](../../common/on_actions/HOK_KOR_civic_on_actions.txt) | [내정 명세](../HOK_KOREAN_CHAEBOL_CIVIL_SOCIETY_SPEC.md) |
| 민주 지원·봉기·산둥 정부 | [지원 결정](../../common/decisions/HOK_KOR_democratic_support.txt), [일본 봉기 효과](../../common/scripted_effects/HOK_KOR_democratic_intelligence_effects.txt), [중국 정부 효과](../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt) | [산둥 사례](shandong-government.md), [민주 지원 명세](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md) |
| AI 선택 | [역사 AI 계획](../../common/ai_strategy_plans/KOR_historical_strategy_plan.txt), [대안 AI 계획](../../common/ai_strategy_plans/KOR_alternate_strategy_plan.txt) | 대상 중점의 조건·가중치·배치와 구분 |
| 군사·산업·연구 연계 | [한국 MIO](../../common/military_industrial_organization/organizations/KOR_organization.txt), [연구망 효과](../../common/scripted_effects/HOK_KOR_research_network_effects.txt) | [기능 연동 명세](../HOK_KOREAN_FEATURE_INTEGRATION_SPEC.md) |
| 국가·지도·표시 | [한국 이력](<../../history/countries/KOR - Korea.txt>), [지도](../../map/), [표시 정의](../../interface/) | [도메인](domain-model.md), [지도](map-data.md), [표시](presentation-assets.md) |

대표 소스를 열거한 목록이며 전 세계 콘텐츠·모든 폴더를 감사한 목록이 아니다. 상세 ID·수량·보상은 연결한 명세와 현행 소스를 확인한다. 옛 문서의 당시 수량을 현재 수량으로 복사하지 않는다.

## 갱신 조건과 제외 범위

새 기능군·공통 helper·디렉터리 역할이 바뀌면 D01/D02와 위 입구 표를 갱신한다. 기존 기능의 수치·문구만 바뀌고 연결이 같다면 전체 구성도를 다시 그리지 않아도 된다. 새 모듈을 추가할 때에는 [유지 안내](maintenance.md)의 경로별 표에서 상세 문서 담당도 확인한다.

원본/서브모드의 실제 덮어쓰기, 세부 지도 정합성, 모든 사건의 호출 가능성과 주기, 게임 성능·AI·저장 호환은 이 개요의 검증 대상이 아니다. 해당 기능별 문서와 기록을 따른다.

[도표 목차](README.md) · [루트 README](../../README.md)
