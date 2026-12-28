# Guji Catalog · DATA

[简体中文](../i18n/zh-Hans/DATA.md) · [繁體中文](../DATA.md) · [日本語](../i18n/ja/DATA.md) · [한국어](../i18n/ko/DATA.md) · [English](../i18n/en/DATA.md) · [Français](../i18n/fr/DATA.md)

[README](README.md) · [DESIGN](DESIGN.md) · [DATA](DATA.md) · [RIGHTS](RIGHTS.md) · [MIT](MIT.md)

| 01 | DATA |
| --- | --- |
| **简体中文** | 数据字典与查核方法 |
| **繁體中文** | 資料字典與查核方法 |
| **日本語** | データ辞書と検証方法 |
| **한국어** | 데이터 사전과 검증 방법 |
| **English** | Data dictionary and verification |
| **Français** | Dictionnaire des données et vérifications |

| 02 | DATA |
| --- | --- |
| **简体中文** | 本快照用 UTF-8 JSON Lines 保存，空白来源字段可省略。导出后缺字段为 SQL NULL 或空白 CSV 单元格。「待考」表示已处理该字段但证据不足。空白、待考与没有核准原件是三种不同状态。 |
| **繁體中文** | 本快照用 UTF-8 JSON Lines 保存，空白來源欄位可省略。匯出後缺欄位為 SQL NULL 或空白 CSV 儲存格。「待考」表示已處理該欄位但證據不足。空白、待考與沒有核准原件是三種不同狀態。 |
| **日本語** | UTF-8のJSON Lines形式です。出典の空欄は省略でき、出力時にSQLのNULLまたはCSVの空欄になります。「待考」は検討済みで根拠不足の意味です。空欄、年代未確定、承認済み資料なしは別の状態です。 |
| **한국어** | UTF-8 JSON Lines를 사용합니다. 출처의 빈 필드는 생략할 수 있고 SQL NULL 또는 CSV의 빈 셀로 내보냅니다. ‘待考’는 검토했으나 근거가 부족하다는 뜻입니다. 빈칸, 연대 미확정, 승인 원본 없음은 서로 구별합니다. |
| **English** | The snapshot uses UTF-8 JSON Lines. Blank source fields may be omitted and export as SQL NULL or empty CSV cells. 待考 indicates a field was examined but evidence was insufficient. A blank, an uncertain date and the absence of approved items are distinct. |
| **Français** | L’instantané est au format JSON Lines en UTF-8. Les champs vides de la source peuvent être omis et deviennent NULL en SQL ou des cellules vides en CSV. 待考 indique que l’examen n’a pas fourni de preuve suffisante. Distinguer champ vide, date incertaine et absence de fichier autorisé. |

| 03 | DATA |
| --- | --- |
| **简体中文** | 四份资料 |
| **繁體中文** | 四份資料 |
| **日本語** | 四つのデータセット |
| **한국어** | 네 가지 데이터셋 |
| **English** | Four datasets |
| **Français** | Quatre jeux de données |

| 04 | DATA |
| --- | --- |
| **简体中文** | **books**　每个规范来源网址一笔。id 为网址 UTF-8 的 SHA-256 前 16 个十六进制字符，仅作识别。source_url、source_title 保留原站链接和题名。title 为站内显示题名，无站内资料时沿用来源题名。matched 表示曾与原件对照，source_only 只提供来源。reader_url 只用于前者。item_count 为本次对照件数。 |
| **繁體中文** | **books**　每個規範來源網址一筆。id 為網址 UTF-8 的 SHA-256 前 16 個十六進位字元，僅作識別。source_url、source_title 保留原站連結和題名。title 為站內顯示題名，無站內資料時沿用來源題名。matched 表示曾與原件對照，source_only 只提供來源。reader_url 只用於前者。item_count 為本次對照件數。 |
| **日本語** | **books** — 正規URLごとに1件。id はURLのUTF-8バイト列のSHA-256の先頭16桁の十六進表記で、識別専用です。source_url、source_title は元のリンクと題名です。title はサイト内の表示名、なければ元の題名です。matched は資料との照合済み、source_only は出典のみ。reader_url は前者のみ、item_count は照合点数です。 |
| **한국어** | **books** — 대표 URL당 한 건입니다. id 는 URL의 UTF-8 바이트에 대한 SHA-256의 앞 16자리 16진수로 식별에만 씁니다. source_url 과 source_title 은 원래 링크와 제목입니다. title 은 사이트 표시명이며 없으면 출처 제목을 씁니다. matched 는 원본과 대조한 기록이며 source_only 는 출처만 있습니다. reader_url 은 전자에만 있으며 item_count 는 대조한 원본 수입니다. |
| **English** | **books** — One row per canonical source URL. id is the first 16 hexadecimal characters of the SHA-256 of its UTF-8 bytes, for identification only. source_url and source_title retain the link and title. title uses the local display title or falls back to the source. matched records a historical item match, source_only gives only the source. Only matched records have reader_url. item_count counts matched items. |
| **Français** | **books** — Une notice par URL canonique. id reprend les 16 premiers chiffres hexadécimaux du SHA-256 de l’URL en UTF-8, à seule fin d’identification. source_url et source_title conservent le lien et le titre d’origine. title reprend le titre local ou, à défaut, celui de la source. matched signale un rapprochement effectué, source_only une source seule. Seules les notices matched ont un reader_url. item_count compte les fichiers rapprochés. |

| 05 | DATA |
| --- | --- |
| **简体中文** | **listings**　book_id 关联 books.id。series 的 new、old 分别对应新旧目录。page 为快照页码，随原站新增可能变动。listing_title 与 entry_url 保留当次目录题名及链接，可能重复或重定向。以 books.source_url 为引用主链接。 |
| **繁體中文** | **listings**　book_id 關聯 books.id。series 的 new、old 分別對應新舊目錄。page 為快照頁碼，隨原站新增可能變動。listing_title 與 entry_url 保留當次目錄題名及連結，可能重複或重新導向。以 books.source_url 為引用主連結。 |
| **日本語** | **listings** — book_id は books.id を参照します。series の new と old は新旧の目録を表します。page は取得時のページ番号で変わる場合があります。listing_title と entry_url は目録の題名とリンクを重複や転送も含めて残します。引用には books.source_url を使います。 |
| **한국어** | **listings** — book_id 는 books.id 를 참조합니다. series 의 new 와 old 는 각각 새 목록과 옛 목록입니다. page 는 수집 시점의 쪽 번호로 바뀔 수 있습니다. listing_title 과 entry_url 은 중복, 리디렉션을 포함해 당시 목록의 제목과 링크를 보존합니다. 인용에는 books.source_url 을 사용합니다. |
| **English** | **listings** — book_id references books.id. series uses new and old for the respective catalogues. page is the page number at capture and may shift. listing_title and entry_url retain the listed title and link, including duplicates or redirects. Cite books.source_url. |
| **Français** | **listings** — book_id renvoie à books.id. series vaut new ou old selon le catalogue. page donne le numéro de page lors de la capture, susceptible de changer. listing_title et entry_url conservent le titre et le lien affichés, doublons et redirections compris. Citer books.source_url. |

| 06 | DATA |
| --- | --- |
| **简体中文** | **items**　id 为原件在本数据集的标识符。book_id、group_id 分别表示书目及著录组。format、bytes、item_period 分别为格式、字节数与本件制作或拍摄年代。未提供原件位置。ID 不能用作文件内容摘要。 |
| **繁體中文** | **items**　id 為原件在本資料集的識別碼。book_id、group_id 分別表示書目及著錄組。format、bytes、item_period 分別為格式、位元組數與本件製作或拍攝年代。未提供原件位置。ID 不能用作檔案內容摘要。 |
| **日本語** | **items** — id は資料の識別子、book_id と group_id は書誌と記述グループの識別子です。format、bytes、item_period は形式、バイト数、制作または撮影の年代です。ファイルの場所は公開しません。IDは内容のチェックサムには使えません。 |
| **한국어** | **items** — id 는 데이터셋 안의 원본 식별자입니다. book_id 와 group_id 는 서지와 기술 그룹을 가리킵니다. format, bytes, item_period 는 형식, 바이트 수, 제작 또는 촬영 시기입니다. 원본 경로는 제공하지 않으며 ID는 파일 내용의 체크섬으로 쓸 수 없습니다. |
| **English** | **items** — id identifies an item in this dataset. book_id and group_id identify the record and description group. format, bytes and item_period give format, byte count and production or exposure period. File locations are withheld. IDs are not content checksums. |
| **Français** | **items** — id identifie le fichier dans ce jeu de données. book_id et group_id désignent la notice et le groupe de description. format, bytes et item_period précisent le format, la taille en octets et la période de production ou de prise de vue. Les emplacements restent privés. Les identifiants ne servent pas de sommes de contrôle du contenu. |

| 07 | DATA |
| --- | --- |
| **简体中文** | **production**　group_id 和 sequence 构成复合主键。每组只属于一条书目，可能有多笔制作记载。scope 取 domestic（中国境内）、foreign（国外）或 unknown（待考）。country 按版本当时国别或政权著录，period 为交代年代的原有表述，edition_date 为另行考定的制作年代，event 指明出版等事件，evidence 为依据与限定。制作地不由作者籍贯、现藏地或语言推算。 |
| **繁體中文** | **production**　group_id 和 sequence 構成複合主鍵。每組只屬於一條書目，可能有多筆製作記載。scope 取 domestic（中國境內）、foreign（國外）或 unknown（待考）。country 按版本當時國別或政權著錄，period 為交代年代的原有表述，edition_date 為另行考定的製作年代，event 指明出版等事件，evidence 為依據與限定。製作地不由作者籍貫、現藏地或語言推算。 |
| **日本語** | **production** — group_id と sequence が複合主キーです。各グループは一つの書誌に属し、複数の制作記録を持てます。scope は domestic（中国国内）、foreign（国外）、unknown（未確定）。country は制作当時の国または政権、period は年代の原表記、edition_date は別途考証した制作年代、event は出版などの出来事、evidence は根拠と留保事項です。作者の出身地、現所蔵地、言語から制作地を推定しません。 |
| **한국어** | **production** — group_id 와 sequence 가 복합 기본 키입니다. 그룹 하나는 서지 한 건에 속하고 제작 기록이 여러 건일 수 있습니다. scope 는 domestic(중국 내), foreign(외국), unknown(미확정)입니다. country 는 당시 국가나 정권, period 는 원래 연대 표기, edition_date 는 별도로 고증한 제작 시기, event 는 출판 등의 사건, evidence 는 근거와 한계입니다. 저자 출신지, 현 소장처, 언어로 제작지를 추정하지 않습니다. |
| **English** | **production** — group_id and sequence form the composite primary key. Each group belongs to one record and may have several statements. scope is domestic (within China), foreign or unknown. country identifies the country or polity at production. period retains the source wording, edition_date the independently assessed date, event the action such as publication, and evidence the basis and qualifications. Never infer origin from the author's birthplace, current collection or language. |
| **Français** | **production** — group_id et sequence forment la clé primaire composée. Un groupe appartient à une notice et peut contenir plusieurs mentions. scope vaut domestic (en Chine), foreign (à l’étranger) ou unknown (indéterminé). country désigne le pays ou pouvoir politique de l’époque, period la formulation d’origine, edition_date la datation établie séparément, event l’événement tel que la publication, evidence les indices et réserves. Ne pas déduire le lieu de production de l’origine de l’auteur, du lieu de conservation ou de la langue. |

| 08 | DATA |
| --- | --- |
| **简体中文** | 共用著录与分件权限 |
| **繁體中文** | 共用著錄與分件權限 |
| **日本語** | 書誌の共有と資料別の利用条件 |
| **한국어** | 서지 공유와 파일별 이용 권한 |
| **English** | Shared records and item access |
| **Français** | Notices communes et accès par fichier |

| 09 | DATA |
| --- | --- |
| **简体中文** | `data/site.json` 的 `version` 与 `snapshot.json` 的 `site_version` 相同。全站汇总见 `totals` 和 `kinds`，另导出为 `site_stats`。分件明细只涵盖原有书格对照范围。用 `python3 scripts/sync_site.py data/site.json` 重建对照，再执行 `make build`。 |
| **繁體中文** | `data/site.json` 的 `version` 與 `snapshot.json` 的 `site_version` 相同。全站彙總見 `totals` 和 `kinds`，另匯出為 `site_stats`。分件明細只涵蓋原有書格對照範圍。用 `python3 scripts/sync_site.py data/site.json` 重建對照，再執行 `make build`。 |
| **日本語** | `data/site.json` の `version` は `snapshot.json` の `site_version` と同じです。サイト全体の集計は `totals` と `kinds` にあり、`site_stats` として出力します。明細は当初の書格照合分のみです。`python3 scripts/sync_site.py data/site.json` で再生成し、`make build` を実行します。 |
| **한국어** | `data/site.json`의 `version`은 `snapshot.json`의 `site_version`과 같습니다. 사이트 전체 통계는 `totals`와 `kinds`에 있으며 `site_stats`로 내보냅니다. 개별 파일은 처음 대조한 슈거 목록만 포함합니다. `python3 scripts/sync_site.py data/site.json`으로 다시 생성한 뒤 `make build`를 실행하세요. |
| **English** | The `version` in `data/site.json` equals `site_version` in `snapshot.json`. Site counts appear in `totals` and `kinds` and export as `site_stats`. Item details cover the original Shuge matches. Run `python3 scripts/sync_site.py data/site.json` to regenerate the tables, then `make build`. |
| **Français** | La `version` de `data/site.json` correspond à `site_version` dans `snapshot.json`. Les statistiques du site figurent dans `totals` et `kinds`, exportés dans `site_stats`. Seuls les fichiers rapprochés du catalogue Shuge initial sont détaillés. Pour reconstruire les tables, exécutez `python3 scripts/sync_site.py data/site.json` puis `make build`. |

| 10 | DATA |
| --- | --- |
| **简体中文** | `books.site_description` 与 `books.site_rights_note` 提供站内说明及权利注记。书目 `access` 汇总全站可读版本，`mixed` 表示各件权限不同。分件以 `items.access` 与 `items.rights_note` 为准。可下载为 `download`，仅可阅读为 `read_only`，仅列书目为 `catalog_only`。这些状态只描述站内服务，转载须另查权利说明。 |
| **繁體中文** | `books.site_description` 與 `books.site_rights_note` 提供站內說明及權利註記。書目 `access` 彙總全站可讀版本，`mixed` 表示各件權限不同。分件以 `items.access` 與 `items.rights_note` 為準。可下載為 `download`，僅可閱讀為 `read_only`，僅列書目為 `catalog_only`。這些狀態只描述站內服務，轉載須另查權利說明。 |
| **日本語** | `books.site_description` と `books.site_rights_note` はサイトの説明と権利注記です。書誌の `access` は閲覧可能な各版の状態をまとめ、`mixed` は条件が異なることを示します。個別に `items.access` と `items.rights_note` を確認してください。`download` はダウンロード可、`read_only` は閲覧のみ、`catalog_only` は書誌のみです。転載条件は別途確認してください。 |
| **한국어** | `books.site_description`과 `books.site_rights_note`는 사이트의 설명과 권리 안내입니다. 서지의 `access`는 열람 가능한 판본을 종합하며 `mixed`는 자료마다 권한이 다름을 뜻합니다. 개별 권한은 `items.access`와 `items.rights_note`를 확인하세요. `download`는 다운로드 가능, `read_only`는 열람 전용, `catalog_only`는 서지 공개만 뜻합니다. 전재 조건은 별도로 확인하세요. |
| **English** | `books.site_description` and `books.site_rights_note` give the site description and rights note. Book `access` summarizes readable versions on the site. `mixed` means permissions vary. Check `items.access` and `items.rights_note` for each item. `download` allows downloads, `read_only` allows viewing and `catalog_only` lists metadata only. Check reuse terms separately. |
| **Français** | `books.site_description` et `books.site_rights_note` reprennent la description et les droits indiqués sur le site. Le champ `access` de la notice résume les versions consultables. `mixed` indique des droits variables. Vérifiez `items.access` et `items.rights_note` pour chaque fichier. `download` autorise le téléchargement, `read_only` la consultation seule et `catalog_only` limite l’accès à la notice. Vérifiez les conditions de réutilisation séparément. |

| 11 | DATA |
| --- | --- |
| **简体中文** | 题名、年代和文献 |
| **繁體中文** | 題名、年代和文獻 |
| **日本語** | 題名、年代と典拠 |
| **한국어** | 제목, 연대와 문헌 |
| **English** | Titles, dates and documentation |
| **Français** | Titres, dates et sources |

| 12 | DATA |
| --- | --- |
| **简体中文** | books.category、era、subjects 为类型、分类分期和主题。新版依标签，旧版沿用可核准版本的既有分类，没有对照的旧版保留空值。分类分期不等于成书年。responsibility、imprint、holding、rights_note 摘自公开字段，可能包含同页不同版本的资料。legacy_statement 是旧版书名或出版标示。这些字段按来源保留原有文字，并未将每一项自动配给某一份原件。 |
| **繁體中文** | books.category、era、subjects 為類型、分類分期和主題。新版依標籤，舊版沿用可核准版本的既有分類，沒有對照的舊版保留空值。分類分期不等於成書年。responsibility、imprint、holding、rights_note 摘自公開欄位，可能包含同頁不同版本的資料。legacy_statement 是舊版書名或出版標示。這些欄位按來源保留原有文字，並未將每一項自動配給某一份原件。 |
| **日本語** | books.category、era、subjects は種類、分類上の時代、主題です。新版はタグ、旧版は対応する承認済みの版の分類を使い、未照合は空欄にします。時代区分は成立年とは異なります。responsibility、imprint、holding、rights_note は公開項目からの抜粋で、同じページの複数の版を含む場合があります。legacy_statement は旧版の題名または出版表示です。原文を保ち、個別の資料には自動で割り当てません。 |
| **한국어** | books.category, era, subjects 는 유형, 분류 시대, 주제입니다. 새 목록은 태그를, 옛 목록은 대조한 승인 판본의 기존 분류를 씁니다. 대응이 없으면 비워 둡니다. 분류 시대는 저술 연도와 다릅니다. responsibility, imprint, holding, rights_note 는 공개 필드 발췌로 같은 페이지의 여러 판본을 포함할 수 있습니다. legacy_statement 는 옛 제목이나 출판 표기입니다. 원문을 보존하고 개별 원본에 자동 배정하지 않습니다. |
| **English** | books.category, era and subjects record type, classification period and topics. New entries use tags. Old entries retain classifications of matched approved editions, leaving unmatched entries blank. Classification does not date composition. responsibility, imprint, holding and rights_note extract public fields that may cover several editions on one page. legacy_statement retains the earlier title or imprint. Preserve the wording without automatically assigning each statement to a file. |
| **Français** | books.category, era et subjects indiquent le type, la période de classement et les sujets. Le nouveau catalogue utilise les étiquettes. L’ancien reprend le classement des éditions autorisées correspondantes ou laisse le champ vide. Le classement ne date pas la composition. responsibility, imprint, holding et rights_note reprennent des champs publics qui peuvent concerner plusieurs éditions de la même page. legacy_statement conserve l’ancien titre ou la mention de publication. Le texte d’origine reste intact sans affectation automatique à un fichier particulier. |

| 13 | DATA |
| --- | --- |
| **简体中文** | work_label、work_period 描述成书、创作或所摄对象的年代。item_label、item_period 描述本版制作、拓印或拍摄年代。dating_note 记录判读依据。影像的出版年见 production.event，不以出版年替代拍摄年。不要把作者生卒、序跋、馆藏登记或上网日期直接当成作品年。 |
| **繁體中文** | work_label、work_period 描述成書、創作或所攝對象的年代。item_label、item_period 描述本版製作、拓印或拍攝年代。dating_note 記錄判讀依據。影像的出版年見 production.event，不以出版年替代拍攝年。不要把作者生卒、序跋、館藏登記或上網日期直接當成作品年。 |
| **日本語** | work_label と work_period は成立、創作、被写体の年代を表し、item_label と item_period は本版の制作、採拓、撮影の年代を表します。dating_note が判定の根拠です。写真の出版は production.event を参照し、出版年で撮影年を置き換えません。作者の生没年、序跋、所蔵登録、公開の日付だけで作品年を決めません。 |
| **한국어** | work_label 과 work_period 는 저술, 창작 또는 피사체의 연대입니다. item_label 과 item_period 는 해당 판본의 제작, 탁본 채취 또는 촬영 시기입니다. dating_note 에 판단 근거를 기록합니다. 사진 출판은 production.event 에서 확인하고 촬영 연도와 구별합니다. 저자의 생몰년, 서문·발문, 소장 등록일, 온라인 공개일만으로 작품 연대를 정하지 않습니다. |
| **English** | work_label and work_period describe composition, creation or the photographed subject. item_label and item_period date the edition, rubbing or exposure. dating_note records the evidence. See production.event for photographic publication, which may differ from exposure. An author's lifetime, preface, colophon, accession or upload date alone cannot date the work. |
| **Français** | work_label et work_period décrivent la période de composition, de création ou du sujet photographié. item_label et item_period datent la production de l’édition, l’estampage ou la prise de vue. dating_note précise les indices. Voir production.event pour la publication des photos, distincte de la prise de vue. Les dates de vie de l’auteur, d’une préface, d’une postface, d’une entrée en collection ou d’une mise en ligne ne suffisent pas à dater l’œuvre. |

| 14 | DATA |
| --- | --- |
| **简体中文** | 1,971 套中，404 套可列作品或对象分期，1,823 套至少一件可列本件年代，两者兼有 368 套，两栏均待考 112 套。共有 6,281 件原件可列本件分期。「可列分期」涵盖约年、时段及年号，不代表精确年份。 |
| **繁體中文** | 1,971 套中，404 套可列作品或對象分期，1,823 套至少一件可列本件年代，兩者兼有 368 套，兩欄均待考 112 套。共有 6,281 件原件可列本件分期。「可列分期」涵蓋約年、時段及年號，不代表精確年份。 |
| **日本語** | 1,971組中、作品・被写体の年代があるもの404組、最低1点の資料年代があるもの1,823組、両方あるもの368組、両方未確定のもの112組です。資料6,281点に年代があります。概年、期間、年号も含み、年を確定したとは限りません。 |
| **한국어** | 1,971세트 중 작품이나 피사체의 연대가 있는 것은 404세트, 원본 한 점 이상에 연대가 있는 것은 1,823세트, 둘 다 있는 것은 368세트, 둘 다 미확정인 것은 112세트입니다. 원본 6,281점에 연대가 있습니다. 추정 연도, 기간, 연호도 포함하므로 정확한 연도만 뜻하지 않습니다. |
| **English** | Of 1,971 sets, 404 have a period for the work or subject, 1,823 have at least one dated item, 368 have both and 112 have neither. Periods are available for 6,281 items and may be approximate dates, intervals or reign eras. |
| **Français** | Sur 1 971 ensembles, 404 ont une période pour l’œuvre ou le sujet, 1 823 au moins un fichier daté, 368 les deux et 112 aucun des deux. Une période est disponible pour 6 281 fichiers. Elle peut être une date approximative, un intervalle ou une ère de règne. |

| 15 | DATA |
| --- | --- |
| **简体中文** | 对照方式 |
| **繁體中文** | 對照方式 |
| **日本語** | 照合手順 |
| **한국어** | 대조 절차 |
| **English** | Matching procedure |
| **Français** | Méthode de rapprochement |

| 16 | DATA |
| --- | --- |
| **简体中文** | 1. 汇总书格新版 65 页、旧版 165 页的公开条目。旧站指向 new.shuge.org 的链接改用 www.shuge.org 核对。另核实《东都事略》与《宣大山西三镇图说》两条重定向，原链接保留于 listings。相同规范网址合并索引，仅同名不合并。 |
| **繁體中文** | 1. 匯總書格新版 65 頁、舊版 165 頁的公開條目。舊站指向 new.shuge.org 的連結改用 www.shuge.org 核對。另核實《東都事略》與《宣大山西三鎮圖說》兩條轉址，原連結保留於 listings。相同規範網址合併索引，僅同名不合併。 |
| **日本語** | 1. 新65ページと旧165ページの公開項目を集約します。旧版の new.shuge.org へのリンクを www.shuge.org で照合し、《東都事略》と《宣大山西三鎮圖說》の転送も確認しました。元リンクを listings に残し、正規URLが一致する場合だけ統合します。 |
| **한국어** | 1. 새 목록 65쪽과 옛 목록 165쪽의 공개 항목을 모았습니다. 옛 new.shuge.org 링크는 www.shuge.org 에서 확인하고 《東都事略》와 《宣大山西三鎮圖說》의 리디렉션도 검증했습니다. 원래 링크는 listings 에 남기고 대표 URL이 같은 항목만 병합합니다. |
| **English** | 1. Collect public listings from 65 current and 165 earlier pages. Check old links to new.shuge.org on www.shuge.org. Verify redirects for 《東都事略》 and 《宣大山西三鎮圖說》 separately. Preserve the original links in listings. Merge identical canonical URLs only. |
| **Français** | 1. Réunir les entrées des 65 pages actuelles et des 165 anciennes. Vérifier les anciens liens new.shuge.org sur www.shuge.org et les redirections de 《東都事略》 et 《宣大山西三鎮圖說》. Garder les liens d’origine dans listings. Regrouper uniquement les URL canoniques identiques. |

| 17 | DATA |
| --- | --- |
| **简体中文** | 2. 对照 2,015 个详情页的 canonical 和题名。仅提取简短著录字段，去除 HTML、部分注释与多余空白，保留异题。编目快照与页面可能有时间差。 |
| **繁體中文** | 2. 對照 2,015 個詳情頁的 canonical 和題名。僅提取簡短著錄欄位，去除 HTML、部分註釋與多餘空白，保留異題。編目快照與頁面可能有時間差。 |
| **日本語** | 2. 詳細2,015ページのcanonicalと題名を確認します。短い記述項目だけを抽出し、HTML、一部の注記、余分な空白を除き、異題を残します。取得時点の差が生じることがあります。 |
| **한국어** | 2. 상세 페이지 2,015개의 canonical과 제목을 대조했습니다. 짧은 서지 필드만 추출하고 HTML, 일부 주석, 여분의 공백을 제거하되 다른 제목은 남겼습니다. 목록과 상세 페이지의 수집 시점은 다를 수 있습니다. |
| **English** | 2. Compare canonical links and titles on 2,015 detail pages. Extract short fields, strip HTML, selected notes and excess whitespace, and retain title variants. The catalogue and detail pages may reflect different moments. |
| **Français** | 2. Comparer les liens canonical et les titres de 2 015 fiches. Extraire les champs courts, retirer le HTML, certaines notes et les espaces superflus, en conservant les variantes de titre. Un décalage entre les captures est possible. |

| 18 | DATA |
| --- | --- |
| **简体中文** | 3. 书格详情快照采集于 2026-12-27。原有 6,916 件已核验，新增 31 件经只读检查，未逐页鉴定内容。资料库保留元数据与出处，不分发原件或未核准明细。 |
| **繁體中文** | 3. 書格詳情快照採集於 2026-12-27。原有 6,916 件已核驗，新增 31 件經唯讀檢查，未逐頁鑑定內容。資料庫保留詮釋資料與出處，不分發原件或未核准明細。 |
| **日本語** | 3. 書格のページは 2026-12-27 に収集しました。既存の 6,916 件を維持し、新規 31 件を読み取り専用で検査しました。全ページの鑑定はしていません。資料と出典の情報のみを配布し、原本や未公開の明細は含みません。 |
| **한국어** | 3. 서격 페이지는 2026-12-27에 수집했습니다. 기존 6,916건을 유지하고 추가된 31건을 읽기 전용으로 점검했으며 모든 페이지 내용을 검증하지는 않았습니다. 메타데이터와 출처만 제공하며 원본과 미공개 목록은 제외했습니다. |
| **English** | 3. Shuge pages were captured on 2026-12-27. The 6,916 previously checked items are retained, and 31 additions were inspected read-only. This did not verify every page. The dataset contains metadata and sources. It excludes originals and individual records for withheld files. |
| **Français** | 3. Les pages de Shuge datent du 2026-12-27. Les 6 916 fichiers vérifiés ont été conservés et 31 ajouts examinés en lecture seule, sans contrôle exhaustif de chaque page. Le catalogue contient métadonnées et sources, sans originaux ni liste des fichiers exclus. |

| 19 | DATA |
| --- | --- |
| **简体中文** | 4. 原件 ID 由 book_id 和公开附件 ID 组合后取短摘要。著录组由 book_id 及组内公开附件 ID 排序组合后取短摘要。分组改变时 ID 可能改变。多版共用一条书目，著录组不等于独立的物理版本。 |
| **繁體中文** | 4. 原件 ID 由 book_id 和公開附件 ID 組合後取短摘要。著錄組由 book_id 及組內公開附件 ID 排序組合後取短摘要。分組改變時 ID 可能改變。多版共用一條書目，著錄組不等於獨立的物理版本。 |
| **日本語** | 4. 資料IDは book_id と公開添付ID、グループIDは book_id とソート済み公開添付ID群を組み合わせた短いダイジェストです。組み替えでIDが変わる場合があります。一書誌に複数の版があり、各群が物理的に独立した版とは限りません。 |
| **한국어** | 4. 원본 ID는 book_id 와 공개 첨부 ID를, 그룹 ID는 book_id 와 정렬한 공개 첨부 ID 목록을 결합해 짧은 해시로 만듭니다. 그룹 변경 시 ID도 바뀔 수 있습니다. 한 서지에 여러 판본이 있으며 그룹과 물리적 판본이 일대일로 대응하지 않을 수 있습니다. |
| **English** | 4. Item IDs use a short digest of book_id and the public attachment ID. Group IDs combine book_id and sorted public attachment IDs in a short digest. Regrouping can change IDs. Several editions may share a record. A group need not represent a distinct physical edition. |
| **Français** | 4. L’identifiant d’un fichier est une empreinte courte de book_id et de l’identifiant public de la pièce jointe. Celui du groupe combine book_id et les identifiants publics triés. Un regroupement peut le modifier. Plusieurs éditions peuvent partager une notice. Un groupe ne correspond pas nécessairement à une édition matérielle distincte. |

| 20 | DATA |
| --- | --- |
| **简体中文** | 5. 对无核准对照的 44 笔来源不生成阅读网址、原件或推定年代。此状态并不表示来源未公开，也不表示与另一条已收书目无关。 |
| **繁體中文** | 5. 對無核准對照的 44 筆來源不生成閱讀網址、原件或推定年代。此狀態並不表示來源未公開，也不表示與另一條已收書目無關。 |
| **日本語** | 5. 承認済み対応資料がない44件に閲覧URL、資料、推定年代を作りません。出典が非公開とは限らず、他の書誌と関連する場合もあります。 |
| **한국어** | 5. 승인된 대응 자료가 없는 44건에 열람 URL, 원본, 추정 연대를 만들지 않습니다. 해당 출처가 비공개라는 뜻은 아니며 다른 서지와 관련이 있을 수 있습니다. |
| **English** | 5. For 44 sources without approved matches, generate no reader links, items or inferred dates. These sources may be public and may relate to other records. |
| **Français** | 5. Ne créer ni lien de lecture, ni fichier, ni datation déduite pour les 44 sources sans correspondance autorisée. Elles peuvent être publiques et liées à d’autres notices. |

| 21 | DATA |
| --- | --- |
| **简体中文** | 标记与视图 |
| **繁體中文** | 旗標與視圖 |
| **日本語** | フラグとビュー |
| **한국어** | 플래그와 뷰 |
| **English** | Flags and views |
| **Français** | Indicateurs et vues |

| 22 | DATA |
| --- | --- |
| **简体中文** | flags（可并存） · 说明 · 本版记录数 |
| **繁體中文** | flags（可並存） · 說明 · 本版記錄數 |
| **日本語** | フラグ（併用可） · 説明 · 件数 |
| **한국어** | 플래그(중복 가능) · 의미 · 건수 |
| **English** | Flags (may overlap) · Meaning · Records |
| **Français** | Indicateurs cumulables · Signification · Notices |

| 23 | DATA |
| --- | --- |
| **简体中文** | title_variant · 目录与详情异题，部分是合辑收录的单种 · 21 |
| **繁體中文** | title_variant · 目錄與詳情異題，部分是合輯收錄的單種 · 21 |
| **日本語** | title_variant · 目録と詳細の異題。合輯中の単独作品の場合もある · 21 |
| **한국어** | title_variant · 목록과 상세 페이지의 제목이 다름. 일부는 합집에 실린 개별 작품 · 21 |
| **English** | title_variant · Listing and detail titles differ, sometimes an individual title within a collection · 21 |
| **Français** | title_variant · Titres différents entre liste et fiche, parfois une œuvre d’un recueil · 21 |

| 24 | DATA |
| --- | --- |
| **简体中文** | spacing · 正规化空白后题名一致 · 1 |
| **繁體中文** | spacing · 正規化空白後題名一致 · 1 |
| **日本語** | spacing · 空白を正規化すると題名が一致 · 1 |
| **한국어** | spacing · 공백을 정규화하면 제목이 일치함 · 1 |
| **English** | spacing · Titles agree after normalising whitespace · 1 |
| **Français** | spacing · Titres identiques après normalisation des espaces · 1 |

| 25 | DATA |
| --- | --- |
| **简体中文** | redirect · 确认重定向 · 2 |
| **繁體中文** | redirect · 確認轉址 · 2 |
| **日本語** | redirect · 転送を確認済み · 2 |
| **한국어** | redirect · 리디렉션 확인 · 2 |
| **English** | redirect · Verified redirect · 2 |
| **Français** | redirect · Redirection vérifiée · 2 |

| 26 | DATA |
| --- | --- |
| **简体中文** | same_title · 同题名但规范网址不同 · 77 |
| **繁體中文** | same_title · 同題名但規範網址不同 · 77 |
| **日本語** | same_title · 題名は同じで正規URLが異なる · 77 |
| **한국어** | same_title · 제목은 같으나 대표 URL이 다름 · 77 |
| **English** | same_title · Same title at different canonical URLs · 77 |
| **Français** | same_title · Même titre mais URL canoniques distinctes · 77 |

| 27 | DATA |
| --- | --- |
| **简体中文** | work_unknown · 作品或对象年代待考 · 1,567 |
| **繁體中文** | work_unknown · 作品或對象年代待考 · 1,567 |
| **日本語** | work_unknown · 作品または被写体の年代未確定 · 1,567 |
| **한국어** | work_unknown · 작품이나 피사체의 연대 미확정 · 1,567 |
| **English** | work_unknown · Work or subject date unresolved · 1,567 |
| **Français** | work_unknown · Période de l’œuvre ou du sujet incertaine · 1,567 |

| 28 | DATA |
| --- | --- |
| **简体中文** | item_unknown · 至少一件本件年代待考 · 185 |
| **繁體中文** | item_unknown · 至少一件本件年代待考 · 185 |
| **日本語** | item_unknown · 少なくとも1点の資料年代が未確定 · 185 |
| **한국어** | item_unknown · 원본 한 점 이상의 연대 미확정 · 185 |
| **English** | item_unknown · At least one item lacks a date · 185 |
| **Français** | item_unknown · Au moins un fichier sans date établie · 185 |

| 29 | DATA |
| --- | --- |
| **简体中文** | multiple_groups · 同一书目有多组版本著录 · 149 |
| **繁體中文** | multiple_groups · 同一書目有多組版本著錄 · 149 |
| **日本語** | multiple_groups · 一書誌に複数の版の記述グループがある · 149 |
| **한국어** | multiple_groups · 서지 하나에 여러 판본 기술 그룹이 있음 · 149 |
| **English** | multiple_groups · Multiple edition groups for a single record · 149 |
| **Français** | multiple_groups · Plusieurs groupes d’éditions pour la même notice · 149 |

| 30 | DATA |
| --- | --- |
| **简体中文** | bibliography 按书目汇总，review 收录带标记或仅有来源的记录，item_origins 将原件与对应制作著录连接。一组多笔制作记载时，item_origins 会重复出现同一原件，容量和件数请直接查 items。 |
| **繁體中文** | bibliography 按書目匯總，review 收錄帶旗標或僅有來源的記錄，item_origins 將原件與對應製作著錄連接。一組多筆製作記載時，item_origins 會重複出現同一原件，容量和件數請直接查 items。 |
| **日本語** | bibliography は書誌単位の集計、review はフラグ付きまたは出典のみの書誌、item_origins は資料と制作記録の結合です。複数の記録があると同じ資料が繰り返されるため、容量と点数は items から集計します。 |
| **한국어** | bibliography 는 서지별 요약입니다. review 는 플래그가 있거나 출처만 있는 서지를 담습니다. item_origins 는 원본과 제작 기록을 연결합니다. 제작 기록이 여러 건이면 같은 원본이 반복되므로 용량과 수량은 items 에서 집계하세요. |
| **English** | bibliography summarises records. review contains flagged and source-only records. item_origins joins each item to production statements and repeats items when a group has multiple statements. Count files and bytes directly from items. |
| **Français** | bibliography récapitule les notices. review regroupe les notices signalées ou sans autre donnée que la source. item_origins relie fichiers et mentions de production. Plusieurs mentions par groupe répètent le même fichier. Calculer les tailles et quantités directement dans items. |

| 31 | DATA |
| --- | --- |
| **简体中文** | 重新验证公开详情时，可将自行合法取得的 HTML 快照按书目 ID 存到独立目录（不加扩展名），执行 `python3 scripts/catalog.py --compare /path/to/snapshots`。程序仅离线核对短字段，不会向来源站发出请求。校正后应重新核对公开范围、记录版本并更新 snapshot.json。现行快照可完全离线重建 SQLite 与 CSV，原件现况核验需要原件保管方另行操作。 |
| **繁體中文** | 重新驗證公開詳情時，可將自行合法取得的 HTML 快照按書目 ID 存到獨立目錄（不加副檔名），執行 `python3 scripts/catalog.py --compare /path/to/snapshots`。程式僅離線核對短欄位，不會向來源站發出請求。校正後應重新核對公開範圍、記錄版本並更新 snapshot.json。現行快照可完全離線重建 SQLite 與 CSV，原件現況核驗需要原件保管方另行操作。 |
| **日本語** | 再照合は適法に取得したHTMLを別のディレクトリに書誌IDのみのファイル名（拡張子なし）で保存し、`python3 scripts/catalog.py --compare /path/to/snapshots` を実行します。出典には接続せず、短い項目だけをオフラインで比較します。訂正後は公開範囲を再確認し、版を記録して snapshot.json を更新します。SQLiteとCSVはオフラインで再構築できます。原資料の現状確認は保管者が別途行います。 |
| **한국어** | 합법적으로 확보한 HTML을 별도 디렉터리에 확장자 없이 서지 ID로 저장하고 `python3 scripts/catalog.py --compare /path/to/snapshots` 를 실행하세요. 출처에 접속하지 않고 짧은 필드를 오프라인에서 비교합니다. 정정 후 공개 범위를 재확인하고 버전을 기록한 뒤 snapshot.json 을 갱신합니다. SQLite와 CSV는 오프라인으로 다시 만들 수 있습니다. 원본의 현재 상태는 보관자가 별도로 확인해야 합니다. |
| **English** | For a fresh comparison save lawfully obtained HTML snapshots in a separate directory named by record ID without extensions. Run `python3 scripts/catalog.py --compare /path/to/snapshots`. The tool compares short fields offline without contacting the source. After corrections check publication scope again, record the version and update snapshot.json. SQLite and CSV can be rebuilt offline. Current original files must be checked separately by their custodian. |
| **Français** | Pour renouveler la vérification, placez les captures HTML obtenues légalement dans un dossier distinct, avec pour nom l’identifiant de notice sans extension. Exécutez `python3 scripts/catalog.py --compare /path/to/snapshots`. Les champs courts sont comparés hors ligne sans contacter la source. Après correction, revérifiez le périmètre de diffusion, consignez la version et actualisez snapshot.json. SQLite et CSV se reconstruisent hors ligne. Seul le dépositaire peut vérifier séparément l’état actuel des originaux. |

| 32 | DATA |
| --- | --- |
| **简体中文** | 书目提要与来源 |
| **繁體中文** | 書目提要與來源 |
| **日本語** | 書誌解説と出典 |
| **한국어** | 서지 설명 및 출처 |
| **English** | Record notes and sources |
| **Français** | Résumés et sources |

| 33 | DATA |
| --- | --- |
| **简体中文** | description 是悠游泡泡按书格公开详情离线自动编写的中文检索提要，含原介绍出现的词语、相关题名、形制线索和本库对照情况。词语出现不等于主题判定，数字可能涉及其他版本。source_keywords 来自网页关键词及分类标签，source_features 记录数量、装帧或材料线索（1,134 条有记录）。原文和图片请查 source_url。 |
| **繁體中文** | description 是悠遊泡泡按書格公開詳情離線自動編寫的中文檢索提要，含原介紹出現的詞語、相關題名、形制線索和本庫對照情況。詞語出現不等於主題判定，數字可能涉及其他版本。source_keywords 來自網頁關鍵詞及分類標籤，source_features 記錄數量、裝幀或材料線索（1,134 條有記錄）。原文和圖片請查 source_url。 |
| **日本語** | description は書格の公開ページを基に悠遊泡泡がオフラインで自動作成した中国語の検索用解説です。紹介文に現れる語や関連書名、形態、対応状況を示します。言及は主題の確定を意味せず、数量が別版を指す場合もあります。source_keywords はページのキーワードと分類、source_features は数量・装丁・素材の手掛かり（1,134 件）です。全文と画像は source_url をご覧ください。 |
| **한국어** | description은 서격의 공개 페이지를 바탕으로 YoyoPop이 오프라인에서 자동 작성한 중국어 검색용 설명입니다. 소개문 속 용어, 관련 서명, 형태 단서와 연결 정보를 담습니다. 용어가 등장해도 주제가 확정되지는 않으며 수량은 다른 판본을 가리킬 수 있습니다. source_keywords는 페이지 키워드와 분류, source_features는 수량·장정·재료 단서(1,134건)입니다. 전문과 이미지는 source_url에서 확인하세요. |
| **English** | YoyoPop generates Chinese description notes offline from public Shuge pages. They identify terms in the introduction, related titles, physical clues and matched items. A mention does not establish subject classification. Quantities can concern other editions. source_keywords combines page keywords and categories. source_features records clues about extent, binding or materials for 1,134 records. See source_url for the complete introduction and images. |
| **Français** | YoyoPop génère hors ligne des résumés de recherche en chinois (description) à partir des pages publiques de Shuge. Ils signalent termes, titres associés, indices matériels et correspondances. Une mention ne détermine pas le sujet et les quantités peuvent concerner une autre édition. source_keywords regroupe mots-clés et catégories. source_features indique quantité, reliure ou matériaux pour 1 134 notices. Consulter source_url pour le texte intégral et les images. |

| 34 | DATA |
| --- | --- |
| **简体中文** | 2,015 条均有提要、检索词和原页撰稿人 source_byline。书格撰稿人与古籍责任人 responsibility 分开记录。 八轮首次核准批次依次是 initial、catalog、supplement、recheck、versions、sources、attachments 和 holdings。第四轮核对题名、版本、分幅顺序、像素、容量及相关 PDF 的图像结构，items.review_evidence 记录各补件的核准依据。按 book_id 关联 books 的 source_title、source_byline 和 source_url，引用原页撰稿人未曾及悠游泡泡整理版本。新增同版附件后 group_id 可能变化，跨版本请用原件 id 对照。 |
| **繁體中文** | 2,015 條均有提要、檢索詞和原頁撰稿人 source_byline。書格撰稿人與古籍責任人 responsibility 分開記錄。 八輪首次核准批次依次為 initial、catalog、supplement、recheck、versions、sources、attachments 和 holdings。第四輪核對題名、版本、分幅順序、像素、容量及相關 PDF 的影像結構，items.review_evidence 記錄各補件的核准依據。依 book_id 關聯 books 的 source_title、source_byline 和 source_url，引用原頁撰稿人未曾及悠遊泡泡整理版本。新增同版附件後 group_id 可能變化，跨版本請用原件 id 對照。 |
| **日本語** | 2,015 件すべてに解説、検索語、紹介文の筆者 source_byline があり、原著の責任者 responsibility と区別しています。 初回承認の区分は initial、catalog、supplement、recheck、versions、sources、attachments、holdings です。第4回の題名、版、順序、寸法、容量、PDF 画像構成の照合根拠は items.review_evidence にあります。book_id と books.id を結び source_title、source_byline、source_url を取得し、筆者の未曾と悠遊泡泡の版を明記してください。追加で group_id が変わる場合はファイルの id で照合します。 |
| **한국어** | 2,015건 전체에 설명, 검색어, 소개문 작성자 source_byline이 있습니다. 원저작물의 책임자 responsibility와 구분합니다. 최초 승인 단계는 initial, catalog, supplement, recheck, versions, sources, attachments, holdings입니다. 4차의 제목, 판본, 순서, 화소, 용량, PDF 이미지 구조 대조 근거는 items.review_evidence에 있습니다. book_id와 books.id를 연결하여 source_title, source_byline, source_url을 확인하고 작성자 未曾와 YoyoPop 편집 버전을 밝혀 주세요. 추가로 group_id가 변경될 수 있어 파일 id로 대조합니다. |
| **English** | All 2,015 records have notes, keywords and a source_byline crediting the page writer, distinct from the creators in responsibility. First approval is labelled initial, catalog, supplement, recheck, versions, sources, attachments or holdings. For the fourth round, items.review_evidence gives the relevant checks on title, edition, sequence, dimensions, file size and PDF image structure. Join book_id to books.id for source_title, source_byline and source_url. Cite the page writer 未曾 and the YoyoPop revision. Adding files can change group_id. Match individual items across releases by id. |
| **Français** | Les 2 015 notices ont un résumé, des mots-clés et une signature source_byline distincte des auteurs de l’œuvre (responsibility). Les huit étapes de première validation sont initial, catalog, supplement, recheck, versions, sources, attachments et holdings. Pour la quatrième étape, items.review_evidence précise les contrôles de titre, édition, ordre, dimensions, taille et structure des images PDF. Relier book_id à books.id pour source_title, source_byline et source_url. Citer la signature 未曾 et la révision de YoyoPop. Un ajout peut changer group_id. Utiliser id pour suivre un fichier. |

```sql
SELECT review_batch, COUNT(*) AS files, COUNT(DISTINCT book_id) AS records
FROM items GROUP BY review_batch
ORDER BY CASE review_batch WHEN 'initial' THEN 1 WHEN 'catalog' THEN 2 WHEN 'supplement' THEN 3 WHEN 'recheck' THEN 4 WHEN 'versions' THEN 5 WHEN 'sources' THEN 6 WHEN 'attachments' THEN 7 ELSE 8 END;
```

| 36 | DATA |
| --- | --- |
| **简体中文** | [2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence` |
| **繁體中文** | [2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence` |
| **日本語** | [2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence` |
| **한국어** | [2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence` |
| **English** | [2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence` |
| **Français** | [2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence` |

| 37 | DATA |
| --- | --- |
| **简体中文** | [2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence` [2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'` |
| **繁體中文** | [2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence` [2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'` |
| **日本語** | [2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence` [2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'` |
| **한국어** | [2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence` [2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'` |
| **English** | [2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence` [2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'` |
| **Français** | [2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence` [2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'` |

| 38 | DATA |
| --- | --- |
| **简体中文** | [2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'` |
| **繁體中文** | [2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'` |
| **日本語** | [2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'` |
| **한국어** | [2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'` |
| **English** | [2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'` |
| **Français** | [2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'` |

| 39 | DATA |
| --- | --- |
| **简体中文** |  `books.topics` · `books.custodians` · `books.custody_history` (JSON · date, text) · `books.custody_note` · `books.source_url` · `books.reference_url` |
| **繁體中文** |  `books.topics` · `books.custodians` · `books.custody_history` (JSON · date, text) · `books.custody_note` · `books.source_url` · `books.reference_url` |
| **日本語** |  `books.topics` · `books.custodians` · `books.custody_history` (JSON · date, text) · `books.custody_note` · `books.source_url` · `books.reference_url` |
| **한국어** |  `books.topics` · `books.custodians` · `books.custody_history` (JSON · date, text) · `books.custody_note` · `books.source_url` · `books.reference_url` |
| **English** |  `books.topics` · `books.custodians` · `books.custody_history` (JSON · date, text) · `books.custody_note` · `books.source_url` · `books.reference_url` |
| **Français** |  `books.topics` · `books.custodians` · `books.custody_history` (JSON · date, text) · `books.custody_note` · `books.source_url` · `books.reference_url` |

| 40 | DATA |
| --- | --- |
| **简体中文** | 内容主题取自题名和来源关键词，20 个主题可交叉统计。1,971 套中 1,308 套至少有一家可辨的现藏机构，663 套待考。36 套有 71 条递藏事件。并列机构可能各藏不同版本，不代表先后转藏。空数组表示暂无可靠事件。成书和开放日期不算入藏时间。 |
| **繁體中文** | 內容主題依題名和來源關鍵詞整理，20 個主題可交叉統計。1,971 套中 1,308 套至少有一家可辨的現藏機構，663 套待考。36 套有 71 條遞藏事件。並列機構可能各藏不同版本，不代表先後轉藏。空陣列表示暫無可靠事件。成書和開放日期不算入藏時間。 |
| **日本語** | 題名と出典の索引語に基づく 20 主題は重複可能です。1,971 件中 1,308 件で少なくとも一つの現所蔵機関を特定し、663 件は未詳です。36 件に 71 件の来歴を記録しました。複数の機関は別の伝本を含み、移管順を示しません。空の配列は来歴未確認を示します。成立・公開日は収蔵日と区別します。 |
| **한국어** | 제목과 출처 키워드에 따른 20개 주제는 중복될 수 있습니다. 1,971건 중 1,308건에서 현재 소장처를 하나 이상 확인했고 663건은 미상입니다. 36건에 소장 이력 71건을 기록했습니다. 여러 소장처는 서로 다른 판본을 가리킬 수 있어 이관 순서를 뜻하지 않습니다. 빈 배열은 확인된 이력이 없음을 뜻합니다. 제작일과 공개일은 입수일과 구분합니다. |
| **English** | The 20 overlapping topics derive from titles and source keywords. Of 1,971 records, 1,308 identify at least one current holder and 663 are unresolved. There are 71 documented custody events for 36 records. Institutions may hold separate copies. Their order does not imply transfers. An empty array means no verified event. Creation and publication dates are distinct from acquisition dates. |
| **Français** | Les 20 thèmes issus des titres et des mots-clés peuvent se recouper. Sur 1 971 notices, 1 308 identifient au moins une institution de conservation actuelle et 663 restent à préciser. Nous avons relevé 71 événements de provenance pour 36 notices. Les institutions peuvent détenir des exemplaires distincts. Leur ordre ne suppose aucun transfert. Un tableau vide indique une provenance sans événement vérifié. Les dates de création et de diffusion sont distinctes des dates d’acquisition. |
