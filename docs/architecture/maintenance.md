# 다이어그램 유지·갱신 안내

## 책임별 소스 분리 후속 기록 2026년 12월 3일

[편집 원본 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md)와 [이관 인덱스](../data/HOK_RUNTIME_SOURCE_INDEX.json)를 연결하고, D01의 원본→manifest/조립기→엔진 출력 관계 및 D05의 등록→처리 helper 관계를 갱신했다. D18 본문은 지도자 처리의 실제 이관 위치를 연결했다. D01·D05는 항상 다크 설정으로 실제 렌더하고 시각 확인했으며, 원본은 각 Markdown의 Mermaid 블록에 유지한다. 외부 렌더 자료는 `C:\hoi\test\project-refactor-20261203\diagrams\`에 있다.

그 밖의 중점 선행·배치, 국가/인물 관계, 지도/State·저장 관계 도표는 기존 ID·지리·효과 순서가 유지되어 의도적으로 유지했다. State 이미지·갤러리·manifest도 재생성하지 않았다. 소스 검사·엔진 로드와 실제 UI/진행/저장 미검증은 [구현 기록](../incidents/2026-12-03-project-refactoring.md)에서 구분한다. 이전 날짜의 실행·렌더 기록은 당시 기준으로 보존한다.

기준: **2026-11-19**. 이 문서는 코드 변경 시 **영향받는 그림과 근거를 함께 찾는 절차**다. 최초 도표는 `feat/korean-focus-expansion-ai` / `0c19f58` 및 당시 미커밋 소스를 읽어 작성했다. 문서화 요청은 게임 코드 수정·검사 도구·렌더러 설치·게임 실행·커밋·배포를 승인하지 않는다.

**현재 표시 규칙은 항상 다크 모드다.** README·Markdown 이미지·Mermaid 원본/미리보기·갤러리·SVG/PNG 내보내기에 모두 적용한다. 관련 작업 전에는 [다이어그램 스킬](../../.agents/skills/hok-architecture-diagrams/SKILL.md)과 [항상 다크 후속 기록](#always-dark-diagrams-20261119)을 읽는다. 아래 라이트 제공·전환 기록은 이전 단계의 이력이다.

## 변경한 곳에서 갱신할 그림 찾기

| 변경 경로·관계 | 우선 확인할 문서 | 함께 확인할 접점 |
|---|---|---|
| 디렉터리·기능 모듈·대표 입구 추가/이동 | [전체 구성](overview.md) | [도표 목차](README.md)와 아래 각 주제 |
| `common/national_focus/`의 보상 호출·선행·배타·배치 | [콘텐츠 연결](content-flow.md) | shared effect/trigger·결정 해금·AI·좌표 명세 |
| `common/decisions/`, `events/`, `common/on_actions/`의 처리·시점 | [콘텐츠 연결](content-flow.md), [수명주기](load-and-lifecycle.md) | 호출자·재호출·대상 scope·flag/variable 소유·지연 처리 |
| `common/scripted_effects/`, `common/scripted_triggers/` | [콘텐츠 연결](content-flow.md), [도메인/scope](domain-model.md) | 모든 관련 호출자와 조건 분기; 산둥 helper면 [산둥 사례](shandong-government.md) |
| 캐릭터·국가 이력·모집/이동/승격 | [도메인](domain-model.md), [수명주기](load-and-lifecycle.md) | [초상화·이름](presentation-assets.md), 해당 기능의 시퀀스 |
| `map/`, `history/states/` 또는 콘텐츠의 지리 참조 | [지도 개요](map-data.md), [State 상세 S01–S12](states/README.md) | 정의/scope S01–S03·지리/분할 S04–S06·소유/이전 S07–S09·영향/저장/슬롯 S10–S12; 지도 파일 불변이어도 대상 변경을 추적 |
| 주 개발 사업의 버전/완료 표식·건설 공간 조건 | [State 영향·저장·슬롯](states/change-impact.md) | 국가 버전 표식과 주 완료 표식, 신규 게임/기존 저장, 공유 슬롯과 유형별 상한을 구분 |
| `localisation/`, GFX·GUI·이미지·초상화 참조 | [표시 자산](presentation-assets.md) | 활성 언어·번역·원본 참조와 실제 소비 화면 |
| descriptor·런처 pointer·의존/서브모드·초기화·저장 경로 | [로드와 수명주기](load-and-lifecycle.md) | 물리 사본·선택된 구성·기록 시점; 실제 실행 확인과 구분 |
| 지원·출범·귀순·지도자·중국 인정 | [산둥 사례](shandong-government.md) | [현행 출범 계약](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#19-shandong-warlord-integration-implementation), [지도자 계약](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#21-shandong-weng-wenhao-leader-implementation) |

경로는 영향 후보를 찾는 입구다. 실제 호출·참조·scope가 달라지는지를 보고 수정 범위를 정한다. 모든 코드 수정에 모든 그림을 바꾸거나 날짜만 일괄 갱신하지 않는다. 보상 숫자·문구만 바뀌고 도표의 관계가 같으면 해당 명세를 갱신하고 그림은 유지한 이유를 변경 기록에 남기면 된다.

<a id="d19-document-maintenance"></a>

## D19 · 문서 갱신 과정

이 상태도는 **문서 관리 과정**이며 게임 내부의 상태 머신·flag 정의가 아니다. 각 단계에서 허용된 작업 모드를 먼저 적용한다.

```mermaid
---
config:
  theme: dark
---
stateDiagram-v2
    [*] --> Locate
    state "변경한 파일·ID·관계 찾기" as Locate
    state "기존 그림의 영향 확인" as Assess
    state "영향받은 그림·소스 표 수정" as Update
    state "관계 유지 근거 기록" as Retain
    state "문서와 근거 읽기 검토" as Review
    state "미확인·후속 항목 표시" as Pending
    state "해당 범위의 문서 갱신 완료" as Done
    Locate --> Assess
    Assess --> Update : 연결·scope·시점이 변경됨
    Assess --> Retain : 그림의 관계가 같음
    Update --> Review
    Retain --> Review
    Review --> Pending : 근거가 부족함
    Pending --> Update : 추가 근거를 확보함
    Review --> Done : 범위와 근거가 대응함
    Done --> [*]
```

`Pending`은 사실을 추측해 그리는 대신 남기는 항목이다. 문서 요청 중 실제 실행이 필요해졌다고 해서 게임을 실행하지 않는다. 기존 사건 기록의 관측을 참조하거나 미검증으로 남긴다. 도표 작성이 새 게임 검증을 수행했다는 뜻이 되지 않도록 한다.

## 코드 수정과 함께 하는 순서

1. [AGENTS.md](../../AGENTS.md)에서 현재 요청 모드를 확인한다. 실제 소스와 기존 미커밋 작업을 기준으로 삼는다.
2. 위 표로 해당 도표·명세를 찾는다. 바뀐 ID의 직접 호출자·공유 helper·다른 분기까지 필요한 만큼 읽는다.
3. 호출과 단순 참조, 조건과 효과, 로드와 실행, 생성국과 원국 scope를 구분해 바뀐 관계만 수정한다. 새 기능은 기존의 작은 도표에 연결하거나 별도 기능 페이지로 나눈다.
4. 아래 작성 틀의 근거 경로·기준 시점·상태를 함께 갱신한다. 파일 이동 시 상대 링크도 고친다. 새 페이지는 목차 표에 추가하고 도면 ID는 기존 번호와 충돌하지 않게 정한다.
5. 변경한 Markdown·Mermaid 블록·링크를 읽고 실제 소스와 대조한다. 중괄호나 화살표 모양이 맞다는 것만으로 게임 동작까지 확인됐다고 적지 않는다. 렌더링을 실제 확인했는지도 따로 적는다.
6. 완료 기록에 수정한 도표와 의도적으로 유지한 도표, 남은 항목을 구분한다. 테스트·UI·저장 증거는 별도 기록을 링크하고 같은 실행 결과를 여러 단계의 성공으로 합산하지 않는다.

현지화·표식/변수 표시·지리 참조를 다룰 때는 [변경 영향 검토 절차](../HOK_CHANGE_COVERAGE_REVIEW.md)와 해당 스킬을 먼저 읽는다. 중점 배치를 바꿀 때는 [배치 계획](../HOK_KOREAN_FOCUS_LAYOUT_PLAN.md)·[좌표 명세](../HOK_KOREAN_FOCUS_LAYOUT_COORDINATES.md)를 읽고, 도표의 선행 관계와 화면 좌표를 혼동하지 않는다.

<a id="diagram-template"></a>

## 새 도표·기능 페이지 작성 틀

다음 항목을 새 페이지나 해당 도표 바로 위·아래에 둔다. 예시는 작성 양식이며 아직 구현하지 않은 기능의 사실을 대신 채우지 않는다.

| 항목 | 작성할 내용 |
|---|---|
| 대상·질문 | 어떤 기능의 어떤 관계를 설명하는가 |
| 기준 | 확인 날짜, branch/commit, 필요한 경우 미커밋 변경·버전·구성 |
| 상태 | 현행 소스 설명 / 개념 요약 / 설계안 / 미확인 중 해당 구분 |
| 도면 ID | 유지할 ID와 명시 anchor. 기존 번호를 재사용하거나 재배열하지 않음 |
| Mermaid | 문서 안 한 블록을 편집 원본으로 사용. ASCII 노드 ID와 따옴표 label 권장 |
| 근거 | 실제 정의·직접 호출자·공유 helper·관련 명세의 상대 링크 및 주요 ID |
| 범례·범위 | 화살표 의미, 생략한 분기, scope/수명주기와 다루지 않는 범위 |
| 갱신 조건 | 어떤 소스·참조·분기를 바꾸면 이 도표도 읽어야 하는가 |
| 확인 상태 | 소스 읽기 / 렌더링 / 실제 UI / 효과 실행 / 저장을 구분하고 미수행은 그대로 표시 |

파일 경로와 ID를 주 연결점으로 삼고, 수시로 바뀌는 행 번호·전체 중점 수·보상 수치를 그림에 과도하게 넣지 않는다. 이름은 한국어로 설명하되 코드에서 찾을 핵심 ID는 본문 근거 표에 함께 둔다. 한 그림이 너무 커지면 기능·질문별로 분리하며 전체 ID 목록은 기존 명세나 데이터 목록으로 연결한다.

## 최초 작성의 범위

최초 작성에서는 새 architecture 문서·README 진입 안내·관련 작업 시 읽을 AGENTS 링크만 작성했다. Mermaid 텍스트는 유지 문서이며 게임 스크립트·에셋·설정이 아니다. 당시에는 별도 `.mmd`·SVG·PNG 복제본, 자동 추출기·빌드 단계·CI·검사 스크립트를 추가하지 않았고, 소스·문서 읽기 검토만 수행해 실제 렌더링·게임·테스트를 실행하지 않았다.

이후 이미지 미리보기를 도입할 때도 편집 원본과 출력 위치를 구분한다. 아래 [State 이미지 후속](#state-preview-render-20261119)은 Markdown 원본·문서 그림·외부 보조 자료를 나눠 기록한다. 이 도표 체계가 게임 실행이나 새 테스트 자료의 저장소 반입을 승인하지는 않는다. 기존 시험 PNG 4개의 정리 미결도 유지한다.

## 최초 작성의 읽기 검토 기록

2026-11-19에는 architecture Markdown **9개·Mermaid 19블록**과 README 진입 안내·AGENTS의 조건부 읽기 링크를 작성했다. 대표 소스·문서 상대 경로·명시 anchor·화살표 범례를 읽기 대조했고, 외부 번역/서브모드의 선택 후보와 과거 검증 구성을 구분했다. 실제 Mermaid 렌더링·게임·검사 스크립트는 실행하지 않았다. 이 수량은 최초 작성 시점의 기록이며 이후의 전체 모드 수량이나 검증 완료율이 아니다.

저장소의 `.git`과 Markdown을 제외한 **1,750파일·235,342,721바이트**는 작업 전후 경로·크기·개별 SHA-256으로 구성한 목록의 지문이 모두 `AE82AB65DDAADC9FD80D10FD0EC5C4DB343CB876007DFD1DD727C78D85F8FB0D`로 같았다. 이 대조는 비문서 파일을 보존했는지 확인한 읽기이며 게임 동작 검사가 아니다. 비교값은 세션 메모리에서 대조했고 별도 검사기·백업·진단 출력 파일을 만들지 않았다. branch/HEAD와 기존 미커밋 작업도 유지했으며 커밋·푸시·업로드는 하지 않았다.

<a id="state-docs-20261119"></a>

## State 상세 확장 기록 · 2026-11-19

[State 전용 문서](states/README.md) **5개와 S01–S12 도표 12개**를 추가했다. 정의/객체 관계·scope, 지리/한국 분할, 국가 관계/이전, 영향/저장/슬롯을 네 주제 페이지로 나눴다. architecture 전체는 이 시점에 Markdown 14개·Mermaid 31블록이며, 위 최초 작성의 9개·19블록 기록은 당시 이력으로 유지한다. 루트/구조도 README, 지도 개요, 도메인, 이 안내에 진입·갱신 링크를 연결했다.

대표 정의·현재 분할 JSON·공유 trigger/effect·CNDP 결정·설치본 명령/슬롯 설정을 읽고 도표와 대조했다. 교차 읽기에서 S06의 새 지형 변경도 공통 소비자 검토로 이어지도록 연결했고, S09의 주 선택 표식과 국가 참여 표식을 분리해 비행장 이전의 생성국 scope를 맞췄다. 소스의 현행 관계와 과거 실행 기록을 구분했으며 실제 Mermaid 렌더링·게임·효과·저장·검사기는 실행하지 않았다.

이번 확장 전후에도 비문서 파일 **1,750개·235,342,721바이트**의 경로·크기·개별 SHA-256 목록 지문은 위 최초 작성 기록과 같은 `AE82AB65DDAADC9FD80D10FD0EC5C4DB343CB876007DFD1DD727C78D85F8FB0D`였다. 세션 메모리에서 읽기 대조했으며 별도 검사기·출력·백업 파일은 만들지 않았다. 기존 미커밋 게임 변경·branch/HEAD를 유지했고 커밋·푸시·업로드는 하지 않았다. 기존 시험 PNG 4개의 정리 미결도 유지한다.

<a id="state-preview-render-20261119"></a>

## State 이미지 제공 후속 · 2026-11-19

사용자가 그림 위치를 다시 물은 후속에서는 문서의 Mermaid 원본을 **실제 SVG 12개·PNG 12개**로 렌더링했다. 종전에는 Markdown 코드만 있고 독립 그림 파일이 없었다. 지금은 [오프라인 갤러리](states/images/index.html), [그림 다운로드 표](states/README.md#image-render-followup), 루트 README의 대표 이미지와 각 도표 앞의 미리보기로 볼 수 있다. 나머지 D 도표 19개는 이번 이미지 생성 범위에서 제외하고 Mermaid 원본으로 유지했다.

| 경로·자료 | 역할 |
|---|---|
| `states/definition-and-scope.md`, `geography-and-splits.md`, `ownership-and-transfer.md`, `change-impact.md` | 계속 수정할 Mermaid 원본 12블록. 미리보기 아래 접힌 원본을 편집 |
| `states/images/S01.svg`–`S12.svg`, `S01.png`–`S12.png` | 확대용 벡터와 바로 보는 문서용 래스터 파생물. 게임 에셋·시험 화면·별도 편집 원본이 아님 |
| [states/images/index.html](states/images/index.html) | 로컬 이미지 12개를 모아 보는 문서 갤러리. 초기판은 JavaScript 없이 열렸으며, 현재는 아래 다크 모드 후속의 내장 전환 코드 사용. CDN 연결은 없음 |
| [states/images/manifest.json](states/images/manifest.json) | 각 원본 블록 SHA-256, SVG/PNG 크기·해시, 렌더러 버전·설정·출처 기록 |
| `C:\hoi\test\state-diagrams-render-20261119\` | 외부 작업 폴더. `render_state_diagrams.py`, 격리 `venv`, Mermaid 배포 파일, 브라우저 임시 프로필, `output` 초안과 `inspect_gallery.py`·`gallery-check.json`·`gallery-desktop.png` 보관. 저장소·게임·업로드에 복사하지 않음 |

렌더링은 [Mermaid 공식 사용법](https://mermaid.js.org/config/usage.html)의 로컬 브라우저 SVG 생성 방식을 사용했다. 내려받은 `mermaid@12.3.0/dist/mermaid.min.js`의 출처 URL·해시와 Playwright `1.65.2`, Chromium `158.0.8127.36`, Malgun Gothic 글꼴·배율 1.5 설정은 manifest에 남겼다. 별도 라이브러리·패키지 설정을 저장소에 넣지 않았다. 최종 문서 그림·갤러리·manifest는 **26파일·2,386,129바이트**다.

아래는 최초 라이트 이미지 생성 명령의 이력이다. 현재는 [항상 다크 후속](#always-dark-diagrams-20261119)의 단일 생성 명령을 사용한다. 환경이 없으면 현재 manifest의 버전·설정을 기준으로 새 외부 작업 폴더를 준비한다. 그림 파일을 직접 고치지 않는다.

```powershell
& 'C:\hoi\test\state-diagrams-render-20261119\venv\Scripts\python.exe' 'C:\hoi\test\state-diagrams-render-20261119\render_state_diagrams.py'
```

출력은 외부 `output\`에서 먼저 확인한 뒤 SVG/PNG·`index.html`·`manifest.json`만 위 문서 경로로 반영한다. 원본 블록이 달라졌으면 해당 그림도 갱신하고, 관계가 같으면 기존 도면 ID를 유지한다. 렌더링 보조 파일·라이브러리·브라우저 프로필을 함께 복사하지 않는다.

이번에는 이미지 12개의 한글·연결선·경계를 시각 확인했다. 코드 식별자가 글자 중간에서 꺾이지 않도록 자동 줄바꿈을 끄고, S08의 긴 helper 이름은 접두사를 생략했으며 `> 1`은 “1보다 큼”으로 풀어 써 비교 의미를 보존했다. 원본의 조건·관계는 유지했다. 최종 갤러리도 로컬 Chromium에서 PNG **12개 로드·외부 요청 0개**와 첫 화면을 확인했다. 게임 코드·지도·설정·게임 에셋이나 HOI4 실행·효과·저장 검증은 이번 작업에 포함하지 않았다.

문서 이미지 폴더와 Markdown을 제외한 기존 **1,750파일·235,342,721바이트**의 경로·크기·개별 SHA-256 목록 지문은 작업 전후 모두 `AE82AB65DDAADC9FD80D10FD0EC5C4DB343CB876007DFD1DD727C78D85F8FB0D`로 같았다. 새 문서 이미지 26파일만 이 보존 대조에서 별도로 구분했으며 branch/HEAD·기존 게임 작업은 유지했다. 커밋·푸시·업로드는 하지 않았다.

<a id="state-dark-mode-20261119"></a>

## State 갤러리 다크 모드 · 2026-11-19

사용자가 갤러리의 다크 모드를 요청해 **다크 기본·다크/라이트 전환·선택 기억**을 추가했다. 배경뿐 아니라 도표 자체도 동일한 Mermaid 원본에서 다시 렌더링했다. 선택한 모드에 따라 PNG 미리보기와 SVG 확대·PNG 다운로드 링크가 함께 바뀐다. 저장이 차단된 브라우저에서도 화면 전환은 동작하고, 다시 로드하면 기본 다크로 열린다. 외부 서버·폰트·라이브러리 요청은 없다.

기존 라이트 `S01.svg`–`S12.svg`·`S01.png`–`S12.png` **24개는 해시 대조로 그대로 보존**했다. 다크 `S01.dark.svg`–`S12.dark.svg`·`S01.dark.png`–`S12.dark.png` 24개를 추가하고 `index.html`·`manifest.json`을 갱신했다. 문서 이미지 폴더는 현재 **50파일·4,681,025바이트**다. Markdown의 12개 Mermaid 블록·게임 파일·주/프로빈스 관계는 바꾸지 않았다. Markdown 미리보기는 기존 라이트 파일을 유지한다.

| 위치 | 역할·이전 자료와의 관계 |
|---|---|
| `C:\hoi\test\state-diagrams-dark-20261119\` | 이번 외부 작업 폴더. 이전 `state-diagrams-render-20261119`는 그대로 보존 |
| `source_renderer.py`·`mermaid-12.3.0.min.js` | 이전 외부 helper·Mermaid 배포 파일의 작업용 사본. 기존 원본은 수정하지 않음 |
| `render_dark_diagrams.py`·`gallery_template.html` | 다크 렌더 설정과 갤러리 템플릿. 편집할 도표 내용은 계속 프로젝트 Markdown에 둠 |
| `light-manifest.before.json`·`gallery.before.html` | 갤러리 갱신 직전 원본 manifest·HTML 보존 사본 |
| `output\` | 라이트 참조 사본·다크 초안·갤러리·manifest. 프로젝트 설명 링크는 최종 `states/images/` 위치 기준 상대 경로이므로 외부 초안에서의 상위 Markdown 연결은 제공하지 않음 |
| `inspect_modes.py`·`mode-observations.json`·`gallery-*.png`·`S04-gallery-dark.png` | 외부의 갤러리 동작·시각 확인 자료. 저장소에 넣지 않음 |
| [이미지 manifest](states/images/manifest.json)의 `darkRenderer`·`gallery` | 다크 도구 버전·테마 설정·템플릿 해시·helper 경로. 개별 도면의 다크 SVG/PNG 해시·크기도 함께 보존 |

이전 이중 테마 단계에서는 라이트 원본과 다크 원본을 순서대로 생성했다. 아래 명령과 순서는 그때의 이력이며 현재는 [항상 다크 후속](#always-dark-diagrams-20261119)의 단일 생성 명령을 사용한다.

```powershell
& 'C:\hoi\test\state-diagrams-render-20261119\venv\Scripts\python.exe' 'C:\hoi\test\state-diagrams-dark-20261119\render_dark_diagrams.py'
```

외부 `output\`에서 확인한 다크 SVG/PNG 24개와 `index.html`·`manifest.json`만 프로젝트 `states/images/`에 반영한다. helper는 라이트 이미지의 원본 블록 해시가 오래됐으면 중단한다. 생성 라이브러리·가상 환경·임시 프로필·확인 자료는 외부 작업 폴더에 남긴다.

로컬 Chromium에서 기본 다크, 라이트 전환·재로드, 키보드 Enter로 다크 선택·재로드, 420px 폭, localStorage 읽기/쓰기 차단을 관측했다. 각 경우 PNG **12개 로드**, 이미지 12개와 관련 링크 36개의 모드 일치, 선택 버튼 `aria-pressed`, 가로 넘침 없음이 확인됐고 외부 요청·페이지 오류는 0개였다. 대표 클래스·지리·분할·시퀀스 그림과 갤러리의 데스크톱·모바일 화면도 시각 확인했다. 이는 격리한 문서 브라우저의 관측이며 사용자가 열어 둔 VS Code 탭을 직접 조작하거나 HOI4를 실행한 결과가 아니다. 기존 시험 PNG 4개의 정리 미결도 유지한다.

이번에도 문서 이미지 폴더와 Markdown을 제외한 기존 1,750파일·235,342,721바이트의 경로·크기·개별 SHA-256 목록 지문은 전후 모두 `AE82AB65DDAADC9FD80D10FD0EC5C4DB343CB876007DFD1DD727C78D85F8FB0D`로 같았다. 기존 게임 작업과 branch/HEAD를 유지했으며 커밋·푸시·업로드는 하지 않았다.

<a id="always-dark-diagrams-20261119"></a>

## 모든 문서 다이어그램 항상 다크 · 2026-11-19

사용자가 Markdown 미리보기의 밝은 S11 그림을 제시하며 모든 다이어그램과 `AGENTS.md`·`SKILL.md`의 강제 다크 규칙을 요청했다. **README·Markdown 미리보기·Mermaid 원본/미리보기·갤러리·PNG/SVG 내보내기를 모두 다크로 고정**했다. 앞선 갤러리 전환 기능과 라이트 미리보기 보존은 이전 단계의 이력이며 현재 표시 정책이 아니다.

[AGENTS.md](../../AGENTS.md)에 공통 규칙과 조건부 필수 읽기 링크를 추가하고, [다이어그램 전용 SKILL.md](../../.agents/skills/hok-architecture-diagrams/SKILL.md)를 만들었다. `skill-creator`의 작성 기준을 적용해 프로젝트의 문서 도표에 범위를 한정했다. 기존 증거 스크린샷·게임 아트·게임 코드의 임의 재색칠/수정으로 확대하지 않는다. 스킬의 frontmatter·이름·링크는 수동 읽기로 확인했으며 별도 스킬 검사기·게임 검증은 실행하지 않았다.

아키텍처의 **31개 Mermaid 블록**과 [기존 중점 좌표 문서](../HOK_KOREAN_FOCUS_LAYOUT_COORDINATES.md)의 분야 관계도 **1개**에 `config: theme: dark` frontmatter를 명시했다. 원본의 연결·조건·ID·설명·수치와 도면 ID는 유지했다. README와 State 4개 주제·목차의 현재 표시/다운로드 링크는 모두 `Sxx.dark.png`·`Sxx.dark.svg`를 사용한다.

State 12도표를 새 원본에서 다시 렌더링했다. 기존 `S01.svg`–`S12.svg`·`S01.png`–`S12.png` 경로도 같은 다크 이미지의 호환 사본으로 바꿔 예전 링크로 열어도 밝은 그림이 나오지 않게 했다. `.dark` 정식 파일 24개와 기본 경로 사본 24개는 각각 해시가 같았다. 갤러리는 정적인 다크 전용으로 만들고 테마 버튼·라이트 CSS·저장값 읽기·전환 JavaScript를 제거했다. OS와 브라우저가 라이트이거나 과거 라이트 선택이 저장돼 있어도 다크를 유지한다.

| 현재/이전 위치 | 역할·보존 관계 |
|---|---|
| `states/images/Sxx.dark.svg`·`Sxx.dark.png` | 현재 정식 다크 파생물. 내용 편집은 Markdown Mermaid에서 수행 |
| `states/images/Sxx.svg`·`Sxx.png` | 기존 파일명을 유지한 다크 호환 사본. 밝은 버전이 아님 |
| `C:\hoi\test\state-diagrams-always-dark-20261119\legacy-light-originals\` | 바꾸기 전 밝은 SVG/PNG 24개·2,371,864바이트의 보존 사본. 종전 프로젝트 기본 경로에서 먼저 복사하고 기존 manifest 해시와 대조한 뒤 프로젝트 파일을 다크 사본으로 교체. 이동·삭제가 아님 |
| [현재 manifest](states/images/manifest.json) | schema 2·`renderMode: dark-only`. 현재 원본/그림 해시, `compatibilityAliases`의 다크 호환 사본, `legacyLight`의 외부 밝은 원본 경로와 과거 해시를 구분 |
| `C:\hoi\test\state-diagrams-always-dark-20261119\` | 이번 helper·다크 갤러리 템플릿·이전 helper/라이브러리 사본·임시 프로필·`output` 초안·변경 전 manifest/HTML·읽기/표시 확인 자료. 이전 두 작업 폴더는 유지 |

현재 문서 이미지 폴더는 **50파일·4,592,185바이트**다. 재생성은 라이트 렌더를 먼저 실행하지 않고 아래 명령 한 번으로 수행한다. helper는 현재 Markdown 12블록에서 다크 정식 파일과 기본 경로 사본, 정적 갤러리와 manifest를 외부 `output\`에 만든다. 외부 원본·도구 환경이 없어졌다면 manifest와 이 경로 기록을 기준으로 새 외부 작업 폴더를 준비한다.

```powershell
& 'C:\hoi\test\state-diagrams-render-20261119\venv\Scripts\python.exe' 'C:\hoi\test\state-diagrams-always-dark-20261119\render_dark_diagrams.py'
```

출력을 읽고 확인한 뒤 위 48개 SVG/PNG와 `index.html`·`manifest.json`만 프로젝트 문서 폴더에 반영한다. helper·라이브러리·백업·확인 자료를 함께 반입하지 않는다. 이 절의 원본/파생물 정책은 이후 도표 수정에도 적용한다.

이번 State 12도표의 실제 SVG/PNG 생성과 대표 S01·S11을 시각 확인했다. 로컬 Chromium을 라이트 설정으로 두고 과거 키에 `light`를 저장한 상태에서도 다크 CSS·PNG 12개·다크 그림 링크 36개가 유지됐다. 재로드·420px 폭에서도 같았고 외부 요청·페이지 오류·가로 넘침은 0개였다. 갤러리에는 script·테마 버튼이 없다. 밝은 원본의 외부 사본 24개는 이전 manifest와 불일치 0개, 기본 경로의 다크 사본 24개도 정식 다크 파일과 불일치 0개였다. 관측 자료는 외부 `display-observations.json`·`gallery-always-dark.png`·`S11-always-dark.png`·`gallery-mobile.png`에 있다.

이 확인은 격리한 문서 브라우저와 실제 문서 파일의 범위다. 사용자의 VS Code Markdown 미리보기를 직접 조작하거나 나머지 20개 Mermaid 도표를 새로 렌더링한 결과로 확장하지 않는다. 게임·지도·에셋·런타임 설정은 그대로 유지하며 기존 시험 PNG 4개의 정리 미결도 유지한다.

문서 이미지 폴더와 Markdown을 제외한 기존 **1,750파일·235,342,721바이트**의 경로·크기·개별 SHA-256 목록 지문도 이번 작업 전후 `AE82AB65DDAADC9FD80D10FD0EC5C4DB343CB876007DFD1DD727C78D85F8FB0D`로 같았다. branch/HEAD·기존 미커밋 게임 작업은 유지했고 커밋·푸시·업로드는 하지 않았다.

## 산둥 자치령 계약 반영 · 2026-11-19

[최신 출범 계약 22절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#22-shandong-dominion-implementation)에 따라 D15의 DLC 조건, D16의 국가 지위, D17의 진입/마무리 라벨과 S09의 지위 라벨을 자치령/TfV로 갱신했다. D18 지도자와 S07/S08 관계는 그대로이며 S08의 `can_form` 설명 본문만 TfV로 맞췄다. 기존 사건 기록의 피감독국 UI·효과·저장 결과를 자치령 관측으로 고치지 않는다.

다크 Mermaid 원본에서 S09 정식 그림·기본 경로 다크 사본 4개와 manifest를 갱신하고 실제 그림을 시각 확인했다. 변경 없는 S01/S07은 전체 렌더 때 생긴 내부 SVG ID 차이 대신 이전 그림 바이트를 유지했다. 전체 문서 그림은 현재 50파일·4,593,058바이트다. 생성 초안/초기 후보와 최종 구분, 소스 전후 기준은 `C:\hoi\test\shandong-dominion-20261119\`의 `diagram-manifest.before.json`, `output\`, `diagram-changed-files.json`, `diagram-final-changes.json`을 따른다. 현재 재생성 helper·템플릿 경로도 manifest에 기록돼 있다. 게임 실행·UI·효과·저장은 이번 문서 그림 확인으로 입증하지 않는다.

## 산둥 중점의 CHI 지지도·70일 반영 · 2026-11-19

[최신 계약 23절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#23-shandong-focus-chi-support-and-duration)에 따라 D15의 기본 70일·실존 CHI 민주 지지도 50% 이상·공유 helper 두 호출 경로와 D17의 전체 진입 조건을 갱신했다. D16/D18/S07/S08/S09는 효과 처리 순서·주 적격 관계가 그대로여서 Mermaid 원본을 유지하고 S08의 진입 조건 설명 본문만 갱신했다. State의 PNG/SVG 원본 블록이 바뀌지 않아 이미지와 manifest를 재생성하지 않았다. 모든 다크 설정은 유지한다.

이번 소스·독립 읽기 확인과 실제 UI/기간/취소/저장 미검증은 23절에서 구분한다. 보조 자료 위치는 `C:\hoi\test\shandong-focus-support-20261119\`이며 게임을 실행하거나 사용자 세션을 조작한 기록이 아니다. 과거 35일 진행·자치령 전환 단계의 관측을 이번 조건/기간의 통과로 바꾸지 않는다.

[도표 목차](README.md) · [State 상세 목차](states/README.md) · [루트 README](../../README.md)
