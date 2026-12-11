# 계속개발 아이콘 AI 원본 위치 기록

2026-12-11에 계속개발 추가 콘텐츠용으로 제작한 PNG 원본의 위치·출처 기록이다. 생성 도구는 내장 `image_gen.imagegen`이며 실제 모델 식별자는 도구에서 제공하지 않았다. 사람이 그린 원화나 공개 소재 다운로드로 표시하지 않는다. 원작자·기존 외부 소재의 크레딧과 이번 AI 제작 기여는 구분한다.

파일별 프롬프트·참조 입력·선택 원본 해시·수정 이력·콘텐츠 ID·새 sprite·최종 DDS 대응은 [현재 자산 manifest](../../../../docs/data/HOK_CONTINUATION_AI_ICON_REWORK_MANIFEST.json)에 기록한다. 작업 기준·원작 제외·실제 검증과 남은 한계는 [구현 기록](../../../../docs/incidents/2026-12-11-continuation-ai-icon-rework.md), 최초 제작 기준은 [계획](../../../../docs/HOK_CONTINUATION_AI_ICON_REWORK_PLAN.md)을 읽는다. 과거 제작 기록을 이번 그림의 생성 출처로 바꾸지 않는다.

2026-12-11 후속 요청으로 PNG 345개·833,905,569바이트의 외부 보관본을 `C:\hoi\test\archive-ai-icon-originals-20261211-01\original\src\artwork\HOK_CONTINUATION\ai_icon_rework\`에 만들었다. 모든 원본·사본의 크기와 SHA-256이 일치한다. 일부 교정 전 PNG는 후속 AI 편집의 참조 입력이며 런타임에서 직접 읽지 않는다. 파일별 이전/현재 경로와 해시는 현행 manifest의 `original_archive` 및 [보관 안내](../../../../docs/HOK_DEVELOPMENT_ARTIFACT_ARCHIVE.md#ai-icon-originals-20261211)를 따른다.

**현재 상태는 외부 보관·검증 및 저장소 PNG 사본 345개 제거 완료다.** 최초 제거 요청은 자동 승인 검토에서 `blocked by policy`로 차단됐지만, 이후 사용자가 PNG 345개 제거를 명시 요청했고 원본/사본의 크기·SHA-256 재대조 후 해당 PNG만 제거했다. 이 폴더에는 위치 기록 README만 유지한다. 제거·최종 보존 확인 기록은 `C:\hoi\test\remove-ai-icon-original-copies-20261211-01\`에 있다. 외부 보관본을 후속 재사용 기준으로 삼고 덮어쓰거나 임시 정리 대상으로 취급하지 않는다. 미채택 CNDP 지역 시안·시험 비교표·변환 helper·검사 보고서·백업의 기존 위치는 `C:\hoi\test\ai-icon-rework-20261211-01\`에 유지한다.

런타임에는 `gfx/interface/{goals,ideas,decisions}/HOK_KOR/ai_rework/`의 알파 포함 BGRA32 DDS를 사용한다. 변환은 투명 경계 자르기·비율 유지 축소·형식 변환이며, 실제 강화판에만 기존 DDS의 정확한 I·II·III 배지 픽셀을 보존한다. 이 배지는 AI가 그린 글자로 기록하지 않는다. 이전 DDS·sprite와 원작/공유 소비자는 보존한다.
