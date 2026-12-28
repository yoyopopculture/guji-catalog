<!-- doc:DATA:ko -->
[简体中文](../zh-Hans/DATA.md) · [繁體中文](../../DATA.md) · [日本語](../ja/DATA.md) · **한국어** · [English](../en/DATA.md) · [Français](../fr/DATA.md) · **[6개 언어 대조](../../parallel/DATA.md)**

[이용 안내](README.md) · [설계](DESIGN.md) · **데이터 사전** · [이용 조건](RIGHTS.md) · [MIT 라이선스](MIT.md) · [영문 원본](../../../LICENSE)

<!-- content -->
# 데이터 사전과 검증 방법

UTF-8 JSON Lines를 사용합니다. 출처의 빈 필드는 생략할 수 있고 SQL NULL 또는 CSV의 빈 셀로 내보냅니다. ‘待考’는 검토했으나 근거가 부족하다는 뜻입니다. 빈칸, 연대 미확정, 승인 원본 없음은 서로 구별합니다.

## 네 가지 데이터셋

- **books** — 대표 URL당 한 건입니다. id 는 URL의 UTF-8 바이트에 대한 SHA-256의 앞 16자리 16진수로 식별에만 씁니다. source_url 과 source_title 은 원래 링크와 제목입니다. title 은 사이트 표시명이며 없으면 출처 제목을 씁니다. matched 는 원본과 대조한 기록이며 source_only 는 출처만 있습니다. reader_url 은 전자에만 있으며 item_count 는 대조한 원본 수입니다.
- **listings** — book_id 는 books.id 를 참조합니다. series 의 new 와 old 는 각각 새 목록과 옛 목록입니다. page 는 수집 시점의 쪽 번호로 바뀔 수 있습니다. listing_title 과 entry_url 은 중복, 리디렉션을 포함해 당시 목록의 제목과 링크를 보존합니다. 인용에는 books.source_url 을 사용합니다.
- **items** — id 는 데이터셋 안의 원본 식별자입니다. book_id 와 group_id 는 서지와 기술 그룹을 가리킵니다. format, bytes, item_period 는 형식, 바이트 수, 제작 또는 촬영 시기입니다. 원본 경로는 제공하지 않으며 ID는 파일 내용의 체크섬으로 쓸 수 없습니다.
- **production** — group_id 와 sequence 가 복합 기본 키입니다. 그룹 하나는 서지 한 건에 속하고 제작 기록이 여러 건일 수 있습니다. scope 는 domestic(중국 내), foreign(외국), unknown(미확정)입니다. country 는 당시 국가나 정권, period 는 원래 연대 표기, edition_date 는 별도로 고증한 제작 시기, event 는 출판 등의 사건, evidence 는 근거와 한계입니다. 저자 출신지, 현 소장처, 언어로 제작지를 추정하지 않습니다.

## 서지 공유와 파일별 이용 권한

`data/site.json`의 `version`은 `snapshot.json`의 `site_version`과 같습니다. 사이트 전체 통계는 `totals`와 `kinds`에 있으며 `site_stats`로 내보냅니다. 개별 파일은 처음 대조한 슈거 목록만 포함합니다. `python3 scripts/sync_site.py data/site.json`으로 다시 생성한 뒤 `make build`를 실행하세요.

`books.site_description`과 `books.site_rights_note`는 사이트의 설명과 권리 안내입니다. 서지의 `access`는 열람 가능한 판본을 종합하며 `mixed`는 자료마다 권한이 다름을 뜻합니다. 개별 권한은 `items.access`와 `items.rights_note`를 확인하세요. `download`는 다운로드 가능, `read_only`는 열람 전용, `catalog_only`는 서지 공개만 뜻합니다. 전재 조건은 별도로 확인하세요.

## 제목, 연대와 문헌

books.category, era, subjects 는 유형, 분류 시대, 주제입니다. 새 목록은 태그를, 옛 목록은 대조한 승인 판본의 기존 분류를 씁니다. 대응이 없으면 비워 둡니다. 분류 시대는 저술 연도와 다릅니다. responsibility, imprint, holding, rights_note 는 공개 필드 발췌로 같은 페이지의 여러 판본을 포함할 수 있습니다. legacy_statement 는 옛 제목이나 출판 표기입니다. 원문을 보존하고 개별 원본에 자동 배정하지 않습니다.

work_label 과 work_period 는 저술, 창작 또는 피사체의 연대입니다. item_label 과 item_period 는 해당 판본의 제작, 탁본 채취 또는 촬영 시기입니다. dating_note 에 판단 근거를 기록합니다. 사진 출판은 production.event 에서 확인하고 촬영 연도와 구별합니다. 저자의 생몰년, 서문·발문, 소장 등록일, 온라인 공개일만으로 작품 연대를 정하지 않습니다.

1,971세트 중 작품이나 피사체의 연대가 있는 것은 404세트, 원본 한 점 이상에 연대가 있는 것은 1,823세트, 둘 다 있는 것은 368세트, 둘 다 미확정인 것은 112세트입니다. 원본 6,281점에 연대가 있습니다. 추정 연도, 기간, 연호도 포함하므로 정확한 연도만 뜻하지 않습니다.

## 대조 절차

1. 새 목록 65쪽과 옛 목록 165쪽의 공개 항목을 모았습니다. 옛 new.shuge.org 링크는 www.shuge.org 에서 확인하고 《東都事略》와 《宣大山西三鎮圖說》의 리디렉션도 검증했습니다. 원래 링크는 listings 에 남기고 대표 URL이 같은 항목만 병합합니다.
2. 상세 페이지 2,015개의 canonical과 제목을 대조했습니다. 짧은 서지 필드만 추출하고 HTML, 일부 주석, 여분의 공백을 제거하되 다른 제목은 남겼습니다. 목록과 상세 페이지의 수집 시점은 다를 수 있습니다.
3. 서격 페이지는 2026-12-27에 수집했습니다. 기존 6,916건을 유지하고 추가된 31건을 읽기 전용으로 점검했으며 모든 페이지 내용을 검증하지는 않았습니다. 메타데이터와 출처만 제공하며 원본과 미공개 목록은 제외했습니다.
4. 원본 ID는 book_id 와 공개 첨부 ID를, 그룹 ID는 book_id 와 정렬한 공개 첨부 ID 목록을 결합해 짧은 해시로 만듭니다. 그룹 변경 시 ID도 바뀔 수 있습니다. 한 서지에 여러 판본이 있으며 그룹과 물리적 판본이 일대일로 대응하지 않을 수 있습니다.
5. 승인된 대응 자료가 없는 44건에 열람 URL, 원본, 추정 연대를 만들지 않습니다. 해당 출처가 비공개라는 뜻은 아니며 다른 서지와 관련이 있을 수 있습니다.

## 플래그와 뷰

| 플래그(중복 가능) | 의미 | 건수 |
| --- | --- | ---: |
| title_variant | 목록과 상세 페이지의 제목이 다름. 일부는 합집에 실린 개별 작품 | 21 |
| spacing | 공백을 정규화하면 제목이 일치함 | 1 |
| redirect | 리디렉션 확인 | 2 |
| same_title | 제목은 같으나 대표 URL이 다름 | 77 |
| work_unknown | 작품이나 피사체의 연대 미확정 | 1,567 |
| item_unknown | 원본 한 점 이상의 연대 미확정 | 185 |
| multiple_groups | 서지 하나에 여러 판본 기술 그룹이 있음 | 149 |

bibliography 는 서지별 요약입니다. review 는 플래그가 있거나 출처만 있는 서지를 담습니다. item_origins 는 원본과 제작 기록을 연결합니다. 제작 기록이 여러 건이면 같은 원본이 반복되므로 용량과 수량은 items 에서 집계하세요.

합법적으로 확보한 HTML을 별도 디렉터리에 확장자 없이 서지 ID로 저장하고 `python3 scripts/catalog.py --compare /path/to/snapshots` 를 실행하세요. 출처에 접속하지 않고 짧은 필드를 오프라인에서 비교합니다. 정정 후 공개 범위를 재확인하고 버전을 기록한 뒤 snapshot.json 을 갱신합니다. SQLite와 CSV는 오프라인으로 다시 만들 수 있습니다. 원본의 현재 상태는 보관자가 별도로 확인해야 합니다.

## 서지 설명 및 출처

description은 서격의 공개 페이지를 바탕으로 YoyoPop이 오프라인에서 자동 작성한 중국어 검색용 설명입니다. 소개문 속 용어, 관련 서명, 형태 단서와 연결 정보를 담습니다. 용어가 등장해도 주제가 확정되지는 않으며 수량은 다른 판본을 가리킬 수 있습니다. source_keywords는 페이지 키워드와 분류, source_features는 수량·장정·재료 단서(1,134건)입니다. 전문과 이미지는 source_url에서 확인하세요.

2,015건 전체에 설명, 검색어, 소개문 작성자 source_byline이 있습니다. 원저작물의 책임자 responsibility와 구분합니다. 최초 승인 단계는 initial, catalog, supplement, recheck, versions, sources, attachments, holdings입니다. 4차의 제목, 판본, 순서, 화소, 용량, PDF 이미지 구조 대조 근거는 items.review_evidence에 있습니다. book_id와 books.id를 연결하여 source_title, source_byline, source_url을 확인하고 작성자 未曾와 YoyoPop 편집 버전을 밝혀 주세요. 추가로 group_id가 변경될 수 있어 파일 id로 대조합니다.

```sql
SELECT review_batch, COUNT(*) AS files, COUNT(DISTINCT book_id) AS records
FROM items GROUP BY review_batch
ORDER BY CASE review_batch WHEN 'initial' THEN 1 WHEN 'catalog' THEN 2 WHEN 'supplement' THEN 3 WHEN 'recheck' THEN 4 WHEN 'versions' THEN 5 WHEN 'sources' THEN 6 WHEN 'attachments' THEN 7 ELSE 8 END;
```

[2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence`

[2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence`
[2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'`

[2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'`


`books.topics` · `books.custodians` · `books.custody_history` (JSON · date, text) · `books.custody_note` · `books.source_url` · `books.reference_url`

제목과 출처 키워드에 따른 20개 주제는 중복될 수 있습니다. 1,971건 중 1,308건에서 현재 소장처를 하나 이상 확인했고 663건은 미상입니다. 36건에 소장 이력 71건을 기록했습니다. 여러 소장처는 서로 다른 판본을 가리킬 수 있어 이관 순서를 뜻하지 않습니다. 빈 배열은 확인된 이력이 없음을 뜻합니다. 제작일과 공개일은 입수일과 구분합니다.
