# Hearts of Korea 개발 자료 보관 안내

최초 기록일: 2026-11-05. 과거 `.local-artifacts` 보관 기록 갱신일: 2026-11-06(KST). AI 원본 외부 사본·보관 규칙 갱신일: 2026-12-11(KST). 이 문서는 외부로 보관한 개발 자료의 위치, 과거 경로의 대응 관계와 후속 이미지 작업의 자료 확인 절차를 기록한다. 새 테스트·중간 산출물 및 게임에서 직접 읽지 않는 이미지 제작 원본·참조/편집 입력은 `C:\hoi\test\<작업 또는 실행 ID>\`에 저장한다. 작업 권한과 공통 보존 규칙은 [AGENTS.md](../AGENTS.md)를 따른다. 아래 1~5절의 과거 보관 검증과 6절의 새 AI 원본 사본 검증은 별개이며, 이번에 과거 보관본 전체를 재검증한 것은 아니다.

## 1. 현재 보관 위치와 자료 역할

이전 위치는 `C:\hoi\hearts_of_korea\.local-artifacts\`다. 2026-11-06(KST)에 자료 전체를 외부로 복사하고 검증한 뒤 저장소의 원본 폴더를 제거했다. 새 출력용으로 이 디렉터리를 다시 만들지 않는다.

현재 보관 기준 경로: `C:\hoi\test\archive-local-artifacts-20261106\`

아래 경로는 모두 위 기준 경로에 상대적이다.

| 경로 | 용도 |
|---|---|
| `original\.local-artifacts\` | 저장소의 기존 자료를 복사·검증한 내용 보존 기준본. 과거 이미지 원본·프롬프트·미리보기·가공 레시피·테스트 증거를 찾을 때 우선 참조 |
| `archive-record.json` | 이전·이후 경로, 보존 방식, 복사 및 제거 전 검증 시각, 저장소 원본 제거 결과 |
| `copy-verification.json` | 저장소 원본을 남긴 상태에서 완료한 최초 복사 검증 기록 |
| `source-manifest.json` | 보관 전 파일별 상대 경로·바이트 크기·SHA-256·기존 생성 및 수정 시각·속성 |
| `source-directories.json` | 빈 디렉터리를 포함한 기존 상대 디렉터리 구조 |
| `baseline-git-state.json` | 작업 시작 전 저장소 branch·commit·working-tree 상태 |
| `repository-preservation-manifest.json` | 자료 폴더 외 저장소 파일의 보존 여부를 확인하기 위한 작업 전 목록·해시 |
| `post-cleanup-verification.json` | 원본 제거 후 저장소 나머지 파일의 크기·SHA-256 보존 및 보관 경로 확인 결과 |
| `HOK_DEVELOPMENT_ARTIFACT_ARCHIVE.before.md` | 이번 갱신 전 보관 안내 문서의 사본 |
| `archive-artifacts.ps1`, `finalize-archive.ps1`, `verify-preservation.ps1` | 이번 보관·검증·원본 제거·보존 확인에 사용한 외부 작업용 helper |

내용 보존 기준본의 전체 경로는 `C:\hoi\test\archive-local-artifacts-20261106\original\.local-artifacts\`다. `original`이라는 디렉터리 이름은 기존 자료의 보관 역할을 뜻하며, 실제 수행 방식은 폴더 직접 이동이 아니라 파일별 복사·검증 후 저장소 원본 제거다. 이번 작업에서는 별도의 추가 보존 사본을 만들지 않았다.

보관 자료와 기록 파일은 일반 개발 중 읽기 전용 참고자료로 취급한다. 이는 현재 운영체제의 읽기 전용 속성이나 ACL을 설정했다는 뜻이 아니다. 이 문서 자체는 보관 자료의 수정·삭제·추가 이동이나 스크립트 실행을 허가하지 않는다.

## 2. 검증 이력과 현재 확인 범위

### 2.1. 2026-11-05에 작성된 과거 보관 기록

이번 갱신 전 문서에는 보관 기준 경로가 `C:\hoi\test\archive-local-artifacts-20261105\`이며, 그 아래 `original\.local-artifacts\`와 추가 사본 `.local-artifacts\`를 보존했다고 기록되어 있었다.

| 항목 | 기존 문서에 기록된 결과 |
|---|---|
| 파일 수 | 3,894개 |
| 하위 디렉터리 수 | 867개 |
| 파일 합계 | 248,647,167바이트 |
| 대조 범위 | 상대 경로·대소문자·디렉터리 구조·파일 크기·SHA-256 |
| 불일치 | 0건 |
| 최종 검증 기록 시각 | `2026-11-05T13:26:04.7991610Z` |
| 기록된 완료 상태 | 원본 폴더 외부 이동, 검증한 추가 사본 보존, 저장소의 기존 폴더 없음 |

기존 문서에는 원본 삭제 명령이 자동 정책 검토에서 `blocked by policy`로 차단된 뒤 원본 폴더를 외부로 직접 이동했다고도 적혀 있었다. 그러나 2026-11-06 재확인 때 위 20261105 보관 경로와 그 안의 `archive-record.json`은 확인되지 않았고, 저장소에는 `.local-artifacts`가 존재했다. 따라서 이 소절은 기존 문서의 과거 기록을 보존한 것이며, 당시 외부 파일·검증 결과·완료 방식을 이번에 재확인했다는 뜻이 아니다. 과거 기록의 디렉터리 수 867개와 이번 실측 871개도 구분한다. 현재 상태는 다음 소절의 새 검증 결과를 따른다.

### 2.2. 2026-11-06(KST)에 실제 수행한 보관·검증

작업 시작 전 저장소는 `feat/korean-focus-expansion-ai` branch, commit `fd2ea2716f62b9c8dd33836b220ceb4dedac5e01`이며 working tree는 clean이었다. 이 상태와 이번 문서 수정 이후의 상태를 구분한다.

| 항목 | 이번에 확인한 결과 |
|---|---|
| 보존 방식 | 상대 경로를 유지해 파일별 복사 → SHA-256 대조 → 제거 직전 재대조 → 저장소 원본 제거 |
| 파일 수 | 3,894개 |
| 하위 디렉터리 수 | 871개, 자료 트리 루트 제외·빈 디렉터리 포함 |
| 파일 합계 | 248,647,167바이트, 십진 MB 기준 약 248.65MB |
| 대조 범위 | 상대 경로와 대소문자·빈 디렉터리를 포함한 구조·파일 수·파일 크기·SHA-256 |
| 불일치 | 0건 |
| 최초 복사 검증 완료(UTC) | `2026-11-05T15:56:37.9255015Z` |
| 제거 직전 재검증 완료(UTC) | `2026-11-05T15:58:32.4052296Z` |
| 저장소 원본 제거 완료(UTC) | `2026-11-05T15:58:33.9043558Z`, 한국 시각 2026-11-06 00:58:33 |
| 최종 기록 상태 | `archived_source_removed`, `source_removal_performed = true` |
| 완료 상태 | 새 외부 기준본 존재, 저장소의 기존 `.local-artifacts` 폴더 없음, 추가 보존 사본 생성하지 않음 |

위 수량과 용량은 자료 트리 한 벌의 값이며 외부 helper·manifest·문서 백업의 크기를 합친 값이 아니다. 원본 제거 전 별도 읽기 검토에서도 보관 파일 전체의 SHA-256과 디렉터리 구조가 manifest와 일치함을 확인했다. 기존 파일의 생성·수정 시각은 manifest에 기록했지만, 복사본 파일시각까지 모두 동일하다고 별도 검증한 것은 아니다.

원본 제거 후 `2026-11-05T15:59:51.7992478Z`에 확인한 결과, 이 안내 문서를 제외한 저장소 파일 1,742개의 크기·SHA-256 불일치는 0건이었다. 저장소의 옛 자료 폴더가 없고 외부 보관본이 존재함도 재확인했다. 상세 결과는 `post-cleanup-verification.json`에 기록했다.

이 안내 갱신 전 참조 조사에서는 `docs`의 54개 파일, 515개 행에 과거 `.local-artifacts` 참조가 있었다. 과거 문서·manifest·보관 스크립트의 원문은 유지하고 아래 중앙 대응표를 통해 찾는다. 조사 대상 런타임 텍스트 341개에서는 이 폴더를 직접 참조하는 경로가 발견되지 않았다. 조사 범위는 `common/events/gfx/history/interface/localisation/map/music/portraits/sound` 아래와 `descriptor.mod` 중 확장자가 `.anim/.asset/.csv/.gfx/.gui/.mod/.txt/.yml`인 파일이다. 이 결과는 해당 범위의 텍스트 검색 결과이며, 게임 실행이나 엔진 동작 검증은 수행하지 않았다.

## 3. 과거 경로를 찾는 방법

과거 문서·manifest·스크립트에 다음과 같은 경로가 있으면 `.local-artifacts` 아래의 상대 경로를 그대로 유지해 현재 내용 보존 기준본에서 찾는다.

| 과거 표기 | 현재 해석 |
|---|---|
| `.local-artifacts/<상대 경로>` | `C:\hoi\test\archive-local-artifacts-20261106\original\.local-artifacts\<상대 경로>` |
| `<PROJECT>/.local-artifacts/<상대 경로>` | 위와 동일 |
| `C:\hoi\hearts_of_korea\.local-artifacts\<상대 경로>` | 위와 동일 |
| `C:\hoi\test\archive-local-artifacts-20261105\original\.local-artifacts\<상대 경로>` | 위와 동일한 상대 경로를 현재 기준본에서 확인 |
| `C:\hoi\test\archive-local-artifacts-20261105\.local-artifacts\<상대 경로>` | 위와 동일한 상대 경로를 현재 기준본에서 확인 |

파일명 대소문자와 남은 상대 경로를 보존한다. 과거 기록의 경로는 일괄 치환하지 않고 이 대응표를 통해 해석한다. 20261105 경로의 대응은 과거 참조를 현재 보관본에서 찾기 위한 해석 규칙이며, 확인되지 않은 과거 외부 보관본 자체를 이동·복구했다는 뜻이 아니다.

필요한 파일이 현재 기준본에 없으면 `source-manifest.json`과 `source-directories.json`을 확인하고 누락이나 해시 불일치를 경로와 함께 보고한다. 이번 작업에서 만들지 않은 추가 사본이 존재한다고 가정하지 않는다. 확인되지 않은 원본을 찾았다고 주장하거나 출처를 지어내지 않는다. 원본을 임의로 대체·재생성한 뒤 과거 자료인 것처럼 취급하지 않는다. 사용자가 별도로 승인한 신규 이미지 제작은 해당 작업의 범위와 출처 기록을 따른다.

## 4. 이미지 제작·수정 전 확인 순서

이미지 작업이 승인된 경우 다음 순서로 자료를 확인한다.

1. 현재 저장소의 완성 이미지, GFX·sprite 연결, 관련 명세·크레딧·manifest를 읽는다. 필요한 원본 이미지·프롬프트·합성 레시피·원출처·기록된 해시는 위 경로 대응표를 이용해 찾는다. 대화 기억 대신 실제 파일로 작업 기준을 확인한다.
2. 중간 출력은 새 `C:\hoi\test\<새 작업 또는 실행 ID>\`에서 만든다. 필요한 과거 입력만 새 작업 폴더에 복사하고 원래 보관 위치를 기록한다. 보관 기준본을 작업 폴더로 사용하거나 덮어쓰지 않는다.
3. 과거 스크립트의 원문은 보관본에서 유지한다. 재사용이 승인된 경우 필요한 스크립트를 새 외부 작업 폴더에 복사하고, 복사본 내부에 고정된 입력·출력·보고서·미리보기·백업 경로를 읽어 조정한다. 과거 입력은 대응표로 찾고 새 출력은 현재 작업의 외부 경로로 설정한다. 저장소의 옛 `.local-artifacts`, 보관 기준본 또는 업로드 패키지에 출력하는 스크립트를 그대로 실행하지 않는다. 레시피를 읽는 행위는 실행이나 추가 이미지 변경을 허가하지 않는다.
4. 승인 범위의 완성된 런타임 이미지와 프로젝트 소유 GFX·상대 참조를 저장소에 통합한다. 채택한 생성·재사용 원본과 참조/편집 입력은 외부 작업 경로에 보존하고, 관련 크레딧과 manifest에는 실제 출처·선택한 입력·제작 또는 가공 방법·원본/출력 해시·새 외부 경로를 기록한다. 원작자·사용 조건과 런타임 내부 상대 참조 규칙을 유지한다. 문서에 직접 쓰는 최종 PNG/SVG는 문서 경로에 남긴다. 기존 파일의 이관은 해당 범위가 승인됐을 때만 수행한다.

이 안내는 과거 자료 재사용을 돕는 개발 문서다. Workshop 배포 허용 목록에 자동으로 포함되는 파일이나 이미지·게임 코드 변경 권한이 아니다.

## 5. 위치 변경 시 갱신

승인된 작업으로 자료 위치가 바뀌면 이 문서의 이전·이후 경로, 원본·보관 기준본·추가 사본의 실제 구분, manifest 위치, 경로 대응표와 실제 검증 결과를 함께 갱신한다. 기존 검증 이력과 새 검증을 구분하고 과거 기록을 현재 상태처럼 덮어쓰지 않는다. 이 문서 자체의 위치를 바꾸면 `AGENTS.md`의 상대 링크와 필수 열람 조건도 함께 갱신한다.

<a id="ai-icon-originals-20261211"></a>

## 6. 2026-12-11 계속개발 AI 원본 외부 보관

사용자는 계속개발 아이콘의 AI PNG 원본 345개를 `C:\hoi\test\<작업ID>\`로 이관하고 AGENTS.md·이미지 생성 SKILL.md의 보관 규칙을 수정하도록 요청했다. 기준 소스는 `feat/korean-focus-expansion-ai` / `7559fbe568bce3cd2f23c95df81087319e2a6c1c`, 시작 시 working tree는 clean이었다. 이전 이미지 통합·게임 검증과 이번 보관 작업을 구분한다.

| 역할 | 실제 위치·상태 |
|---|---|
| 구현 당시 원본·제거한 저장소 사본 | `C:\hoi\hearts_of_korea\src\artwork\HOK_CONTINUATION\ai_icon_rework\`; PNG 345개 제거 완료, 위치 기록 README만 유지 |
| 후속 재사용용 외부 보관 기준본 | `C:\hoi\test\archive-ai-icon-originals-20261211-01\original\src\artwork\HOK_CONTINUATION\ai_icon_rework\`; 상대 경로와 파일 이름 보존 |
| 작업·검증 기준 경로 | `C:\hoi\test\archive-ai-icon-originals-20261211-01\` |
| 파일별 이전/새 경로·크기·SHA-256 | 외부 `source-manifest.json`; 프로젝트의 [현행 자산 manifest](data/HOK_CONTINUATION_AI_ICON_REWORK_MANIFEST.json) `original_archive.files`에도 대응 유지 |
| 복사·독립 검증 | 외부 `copy-verification.json`, `independent-copy-verification.json` |
| 현재 실제 제거 상태 | 외부 `archive-record.json`; `archived_source_removed`, `source_removal_performed=true` |
| 지침·문서의 변경 전 사본 | 외부 `metadata-before/`, `metadata-backup-manifest.json` |
| 최초 복사 단계의 파일 보존·참조 확인 | 외부 `final-verification.json`; 당시 제거 차단 상태의 과거 검증 |
| 후속 사본 제거·최종 보존 확인 | `C:\hoi\test\remove-ai-icon-original-copies-20261211-01\`의 `verified-removal-scope.json`, `removal-result.json`, `final-verification.json` |

원본·사본 **345개·833,905,569바이트**를 파일별 크기·SHA-256으로 대조했고, 복사 후 원본 재대조와 별도 독립 대조 모두 불일치 0건이다. 이는 새 보관본의 실제 측정 결과이며 이전 생성 시점에 수행하지 않은 검증을 소급 주장하지 않는다. 보관본을 임시 출력이나 삭제 가능한 캐시로 취급하지 않는다.

**현재는 외부 보관·검증 및 저장소 PNG 사본 제거 완료다.** 최초 제거 명령은 자동 승인 검토에서 실행 전 `blocked by policy`로 거절됐고 추가 사유는 제공되지 않았다. 이후 사용자가 PNG 345개 제거를 명시 요청했고, 새 외부 작업 `C:\hoi\test\remove-ai-icon-original-copies-20261211-01\`에서 제거 직전 저장소/보관본의 크기·SHA-256을 모두 재대조한 후 목록의 PNG 345개만 제거했다. 제거한 파일은 총 833,905,569바이트이며 외부 보관본은 345개 그대로 유지한다. 이전 차단 단계의 기록은 새 작업의 `archive-record.json.before`·`final-verification.json.before`에 보존했다. 이 절의 파일 이관 단계에서는 기존 Git 객체를 유지했다. 이후 별도 요청으로 수행한 PNG 이력 정리는 다음 절로 구분한다.

현재 manifest의 `selected_original`·`selected_path`·지원 입력 경로는 검증한 외부 보관본을 가리킨다. 과거 생성 호출의 `reference_images`·`input_refs`·`revisions`·`history`·`revision_history`·`supplied_path_at_edit`·`input_path_history`는 당시 기록으로 보존하고, 재사용 시 `original_archive.files`·`archived_input_locations`·`archived_preserved_input_path` 및 기록된 SHA로 현재 입력을 찾는다. 같은 파일명이 수정판으로 바뀐 공작기계·양산의 과거 입력은 이름만으로 대체하지 말고 별도 `_input_r1.png`와 해당 해시를 사용한다.

새 보관 방침은 AGENTS.md와 이 PC의 `C:\Users\jaewo\.codex\skills\.system\imagegen\SKILL.md`에 반영했다. 해당 SKILL.md는 저장소 밖 전역 스킬이며 변경 전 사본은 위 metadata 백업에 보존한다. 채택 생성 원본·편집 입력도 외부에 보존하고, 게임에서 읽는 DDS·GFX 및 유지 문서 이미지는 저장소에 둔다. 이전 자료 전체를 이관하는 승인이 아니므로 다른 제작 원본·문서 그림과 기존 검증 스크린샷 4개·815,391바이트는 이번에 이동하지 않는다.

<a id="ai-png-history-cleanup-20261211"></a>

## 7. 2026-12-11 PNG 345개 Git 이력 정리

사용자는 로컬 작업 파일을 유지하면서 확인한 PNG 원본 345개만 과거 Git 이력에서 제거하도록 별도 승인했다. 원격 이력 교체가 필요하다는 설명 뒤 받은 해당 범위의 요청이며, 다른 이력 정리나 `main` 변경에 대한 상시 권한이 아니다. 작업·검증 경로는 `C:\hoi\test\git-prune-ai-originals-20261211-01\`다.

| 역할 | 위치·확인 결과 |
|---|---|
| 정리 전 Git 전체 복구용 사본 | 위 작업 경로의 `repository-before.git/`; 1,987개 파일·963,113,511바이트를 복사·SHA-256 대조하고 `git fsck --full` 통과. refs·reflog·index와 무관한 도달 불가능 객체도 포함 |
| 정리 전 작업 파일·수정 문서 | `baseline-state.json`의 16,357개 파일 경로·크기·SHA-256, `working-files-before/`의 기존 수정 문서 7개 |
| 제거 범위 | `exact-removed-paths.json`; `src/artwork/HOK_CONTINUATION/ai_icon_rework/`의 PNG 345개만 |
| 이전 구현 커밋 | `7559fbe568bce3cd2f23c95df81087319e2a6c1c`; 원래 PNG 포함 이력은 외부 Git 백업에서 확인 |
| PNG를 제외한 같은 구현 커밋 | `e661b7c72eb0cca847600478007bae30fffec0ea`; 같은 부모 `9064e1b565b4062f957799db781ba04900d2b3e2`, 작성자·committer·날짜·메시지 바이트 보존 |
| 정확한 tree·작업 파일 보존 | `rewrite-candidate.json`, `local-rewrite-verification.json`; PNG 외 모든 경로·mode·OID 동일, index만 갱신해 로컬 작업 파일 유지 |
| 원격 새 이력 확인 | `remote-history-verification.json`, `remote-after.git/`; 새 mirror 복제에서 대상 경로 0개·345개 PNG blob 모두 없음, `fsck` 통과 |
| 표적 객체 정리 | `object-scope-audit.json`, `prune-plan.json`, `local-object-cleanup.json` |
| 기록 커밋·후속 푸시와 최종 확인 | `commit-result.json`, `final-verification.json` |

대상 파일은 기존 마지막 커밋 하나에만 추가됐고 다른 66개 커밋·`main`·다른 참조에서 같은 PNG를 재사용하지 않았다. 위 구현 커밋에서 345경로만 제외한 tree를 만들고, 그 외 16,357개 경로의 mode·OID와 tree 행 외 커밋 원문 바이트가 같음을 확인했다. 로컬 브랜치/index만 교체해 게임용 파일과 기존 미커밋 문서를 보존했다. 원격 feature 브랜치는 기존 값이 정확히 `7559fbe...`일 때만 교체하는 명시적 lease로 갱신했고 `main`은 `525aae3886becfdf583372dc0caec77cef605ee5` 그대로였다.

전역 reflog 만료나 무관한 객체 삭제는 하지 않았다. 이전 커밋을 붙잡던 reflog 항목 3개만 정리하고 다른 항목의 새 OID·작성 정보·메시지를 보존했다. 대상 PNG blob 345개·연결된 tree 10개·교체된 commit 1개만 제거하는 dry-run을 검증한 뒤 실행했고, 무관한 도달 불가능 객체 1,001개는 별도 보존 tree를 추가 root로 전달해 유지했다. 정리 직후 `.git` 파일 크기 합계는 **963,113,511 → 154,324,815바이트**, 감소량 **808,788,696바이트**였고 전체 객체 검사는 통과했다. 후속 문서 커밋 등에 따른 크기 변화는 최종 외부 검증 기록과 구분한다.

PNG 원본과 생성 출처는 6절의 외부 보관본·manifest에서 계속 찾는다. 과거 문서의 `7559fbe`는 당시 구현·검증의 실제 커밋이므로 일괄 치환하지 않고 이 대응표로 해석한다. 원격의 선택 브랜치 이력과 새 복제본을 확인한 결과이며, 호스팅 서비스의 비공개 참조·캐시·물리 저장소 전체를 관리적으로 삭제한 결과는 아니다. 게임용 DDS·GFX·스크립트·세이브나 플레이셋은 변경하지 않았고 새 게임 검증을 실행하지 않았다.
