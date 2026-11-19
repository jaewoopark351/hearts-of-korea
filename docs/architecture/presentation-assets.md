# 현지화와 시각 자산의 표시 경로

[구조도 색인](README.md) · [저장소 README](../../README.md)

기준일: **2026-11-19 (Asia/Seoul)**. 브랜치 `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc`와 **기존 미커밋 변경을 포함한 현재 작업 파일**을 기준으로 작성했다. 이 문서는 키·sprite·텍스처의 참조 구조를 설명하며 새 UI 관측이나 전역 로드 순서의 증명이 아니다.

<a id="localisation-path"></a>

## D11. 이름·설명·툴팁에서 최종 문자열까지

게임 코드의 ID와 화면의 문장은 분리된다. 중점의 이름/설명처럼 ID에서 파생되는 키와 `custom_effect_tooltip`처럼 명시한 키를 모두 추적해야 한다. 도표의 파일들은 정의 후보를 뜻하며 모든 키가 모든 후보 파일에 존재한다는 뜻은 아니다.

```mermaid
---
config:
  theme: dark
---
flowchart LR
    D11_CONTENT["중점·결정·인물의 표시 필드"] -->|"명시적 키 또는 ID 기반 키"| D11_KEY["이름·설명·효과·가용 조건 키"]
    D11_KEY -->|"해당 키가 정의된 경우"| D11_KOREAN["localisation/korean · l_korean"]
    D11_KEY -->|"해당 키가 정의된 경우"| D11_LEGACY["localisation/english · l_english"]
    D11_KEY -->|"저장소에 없는 상속 키"| D11_VANILLA["설치본 localisation"]
    D11_KOREAN -->|"한국어 정의 후보"| D11_RESOLVE["활성 언어와 실제 로드 결과"]
    D11_LEGACY -->|"본체의 레거시 한국어 정의 후보"| D11_RESOLVE
    D11_VANILLA -->|"상속 정의 후보"| D11_RESOLVE
    D11_TRANSLATION["선택된 번역·서브모드"] -.->|"동명 파일·동일 키의 덮어쓰기 후보"| D11_RESOLVE
    D11_LANGUAGE["게임 언어 · 모드 선택/순서"] -->|"선택 조건"| D11_RESOLVE
    D11_RESOLVE -->|"최종 문자열"| D11_UI["게임 화면 · 실제 표시 확인은 별도"]
```

본체는 [두 언어 채널 계약](../incidents/2026-09-01-localisation-contract.md)에 따라 `_l_korean.yml`과 `_l_english.yml`에 **같은 한국어 본문**을 유지한다. `english/`라는 디렉터리명만 보고 영어 번역이 들어 있다고 판단하지 않는다. 두 채널의 헤더, UTF-8 BOM, 키·기술 토큰과 paired 본문을 함께 보존한다.

현재 본체 소스와 기록된 검증 구성의 별도 번역 사본을 세 사례로 나눌 수 있다.

| 사례 | 현재 정의·참조와 경계 |
|---|---|
| 산둥 출범의 고유 효과 | [한국 중점](../../common/national_focus/korea.txt)의 `custom_effect_tooltip = HOK_KOR_chinese_government_effect_tt`가 [한국어 전용 파일](../../localisation/korean/HOK_KOR_chinese_government_l_korean.yml)과 [paired English 파일](../../localisation/english/HOK_KOR_chinese_government_l_english.yml)의 같은 본문을 참조한다. 읽은 별도 English Translation 사본에는 이 전용 파일·키가 없다. |
| 기존 중점의 설명·옛 효과 키 | 본체 [한국어](../../localisation/korean/korea_focus_l_korean.yml)·[레거시 English](../../localisation/english/korea_focus_l_english.yml)와 별도로, 기록된 검증 구성의 English Translation 사본에는 동명 English 파일에 기존 `_desc`·`_tt`의 낡은 영어가 남아 있다. 그 사본이 선택되었을 때 대조할 덮어쓰기 후보이며, 고유 효과 안내가 존재한다는 사실을 영어 설명 전체 갱신으로 확대하지 않는다. |
| 산둥 전용 웡원하오의 이름 | [전용 캐릭터](../../common/characters/HOK_KCH_characters.txt)는 새 ID `HOK_KCH_weng_wenhao`와 별개로 `name = CHI_weng_wenhao`를 사용한다. 이 이름 키는 설치본 `nsb_characters_l_korean.yml`의 “웡원하오”와 English 채널의 “Weng Wenhao”를 상속한다. 새 캐릭터 ID와 같은 이름의 현지화 키를 자동으로 요구하지 않는다. |

별도 번역 사본의 읽기 기준 위치는 `C:\hoi\Hearts of Korea English Translation Anime Modder's Edition`이다. 이는 [기록된 두 모드 검증 구성](load-and-lifecycle.md#d13-physical-sources)에 포함된 별도 저장소이며, 문서 작성 중 읽은 현재 선택 목록과 구분한다. 위 상대 링크들은 본체 소스를 가리킨다. 언어별 실제 표시와 저장 증거는 [산둥 출범 기록](../incidents/2026-11-19-shandong-full-integration.md) 및 [지도자 구현 기록](../incidents/2026-11-19-shandong-weng-wenhao.md)의 각 소스·실행 조건에 한정한다.

<a id="sprite-image-path"></a>

## D12. sprite 이름과 실제 텍스처

이름의 현지화와 초상화의 GFX 참조는 서로 다른 경로다. 아래는 프로젝트 소유 아이콘과, 사용자가 명시적으로 승인한 웡원하오의 기본 게임 초상화 재사용을 **각 기본 정의에서** 추적한 사례다. 선택된 번역·서브모드의 동일 sprite나 텍스처 후보가 최종 표시를 바꿀 수 있다.

```mermaid
---
config:
  theme: dark
---
flowchart LR
    subgraph D12_LOCAL["프로젝트 소유 아이콘 사례"]
        D12_FOCUS["korea.txt · 중점 icon"] -->|"GFX 이름 참조"| D12_LOCAL_GFX["interface의 전용 sprite 정의"]
        D12_LOCAL_GFX -->|"texturefile 상대 경로"| D12_LOCAL_DDS["프로젝트 gfx의 실제 DDS"]
    end
    subgraph D12_WENG["승인된 기본 게임 초상화 재사용 사례"]
        D12_CHARACTER["HOK_KCH_weng_wenhao · civilian.large"] -->|"GFX_portrait_chi_weng_wenhao"| D12_BASE_GFX["설치본 _leader_portraits.gfx"]
        D12_BASE_GFX -->|"texturefile 상대 경로"| D12_BASE_DDS["설치본 Portrait_China_weng_wenhao.dds"]
    end
    D12_LOCAL_DDS -->|"기본 정의 후보"| D12_RESOLVE["선택된 구성의 sprite·텍스처 해석"]
    D12_BASE_DDS -->|"기본 정의 후보"| D12_RESOLVE
    D12_SUBMOD["선택된 서브모드의 GFX·텍스처 후보"] -.->|"재정의·파일 충돌 가능"| D12_RESOLVE
    D12_RESOLVE -->|"선택된 텍스처"| D12_RENDER["게임 렌더링 · 실제 화면은 별도 증거"]
```

프로젝트 소유 사례는 [한국 중점](../../common/national_focus/korea.txt)의 `GFX_HOK_KOR_focus_secret_intelligence_service` → [전용 GFX](../../interface/HOK_KOR_democratic_support_intelligence.gfx)의 같은 sprite → [실제 중점 DDS](../../gfx/interface/goals/HOK_KOR/democratic_intelligence/secret_intelligence_service.dds)로 연결된다. 같은 GFX 파일에는 국민정신·결정용 sprite도 있지만, 각 sprite는 자기 `texturefile` 경로를 따로 가진다.

웡원하오는 [전용 캐릭터](../../common/characters/HOK_KCH_characters.txt)의 `civilian.large`에서 기본 정의상 `interface/_leader_portraits.gfx` → `gfx/leaders/CHI/Portrait_China_weng_wenhao.dds`로 이어지는 sprite를 참조한다. 이 경로가 현재 모든 구성의 최종 이미지라는 뜻은 아니다. 선택된 사본과 과거 검증 구성은 [D13](load-and-lifecycle.md#d13-physical-sources)에서 구분하고, 설치본 참조와 실제 화면 증거는 [현행 지도자 명세 21절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#21-shandong-weng-wenhao-leader-implementation) 및 [실행 기록](../incidents/2026-11-19-shandong-weng-wenhao.md)을 따른다. 이 사례에는 새 sprite·이미지 사본을 추가하지 않았다. 이는 해당 인물의 원본 초상화를 쓰라는 **명시적 요청에 따른 한정된 예외**이며, [일반 이미지 보관·참조 규칙](../../AGENTS.md)의 적용 범위를 바꾸지 않는다.

## 주요 소스와 읽을 조건

| 확인할 내용 | 소스·필수 안내 |
|---|---|
| 명시적 효과 키와 중점 아이콘 소비자 | [한국 중점](../../common/national_focus/korea.txt) |
| 현재 산둥 효과 본문·가용 안내 | [한국어 전용 파일](../../localisation/korean/HOK_KOR_chinese_government_l_korean.yml), [paired English 파일](../../localisation/english/HOK_KOR_chinese_government_l_english.yml) |
| 인물 ID·이름 키·대형 초상화 참조 | [산둥 전용 캐릭터](../../common/characters/HOK_KCH_characters.txt) |
| 프로젝트 소유 sprite·실제 이미지 사례 | [전용 GFX](../../interface/HOK_KOR_democratic_support_intelligence.gfx), [중점 DDS](../../gfx/interface/goals/HOK_KOR/democratic_intelligence/secret_intelligence_service.dds) |
| 표시·조건·효과 문구를 검토하거나 바꿀 때 | [현지화 검토 스킬](../../.agents/skills/hok-localisation-review/SKILL.md), [변경 영향 검토 절차](../HOK_CHANGE_COVERAGE_REVIEW.md), [두 채널 계약](../incidents/2026-09-01-localisation-contract.md) |
| 이미지 입력·예전 제작 자료·출처를 재사용할 때 | [개발 자료 보관 안내](../HOK_DEVELOPMENT_ARTIFACT_ARCHIVE.md). 보관 자료를 읽는 행위와 제작·실행 권한은 별개다. |
| 웡원하오 재사용의 범위나 검증을 바꿀 때 | [현행 명세 21절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#21-shandong-weng-wenhao-leader-implementation), [지도자 구현 기록](../incidents/2026-11-19-shandong-weng-wenhao.md) |

## 갱신 기준과 범위

- 이름·설명·가용/취소·효과·해금 안내의 키나 소비자를 바꾸면 **D11과 실제 정의 파일·활성 번역 경로**를 대조한다. 본체 paired 두 파일만 맞춘 결과를 모든 언어·로드 구성의 표시 완료로 기록하지 않는다.
- `icon`, `picture`, `portraits`, sprite 이름이나 `texturefile`을 바꾸면 **D12의 소비자 → sprite → 실제 파일**을 끝까지 따라간다. 바닐라 상속과 프로젝트 사본, 이미지 출처와 실제 활성 파일을 구분한다.
- 새 렌더링 결과는 해당 소스·언어·모드 구성을 기록한 실행 문서에 남긴다. 이 페이지에는 관계와 갱신 조건을 유지하고 오래된 검증 수치·화면을 새 소스의 증거로 옮기지 않는다.

| 처리 | 이 문서의 범위 |
|---|---|
| 수정 | 현재 표시 경로 두 도표와 대표 소비자·정의·텍스처의 연결을 문서화했다. |
| 의도적 유지 | 본체의 한국어 paired 채널, 현행 고유 효과 키, 기존 프로젝트 자산과 승인된 원본 초상화 참조를 유지한다. |
| 제외 | 번역 저장소·현지화·GFX·이미지의 수정, 이미지 생성·변환, 렌더러 실행과 게임 조작은 이번 문서 작업에 포함하지 않는다. |
| 미확인 | 도표만으로 모든 키의 등록·최종 승자·글꼴/잘림·실제 초상화 렌더링을 보증하지 않는다. 이미 관측한 사례도 위 실행 기록의 조건과 범위에 한정한다. |
