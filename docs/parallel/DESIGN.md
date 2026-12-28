# Guji Catalog · DESIGN

[简体中文](../i18n/zh-Hans/DESIGN.md) · [繁體中文](../../DESIGN.md) · [日本語](../i18n/ja/DESIGN.md) · [한국어](../i18n/ko/DESIGN.md) · [English](../i18n/en/DESIGN.md) · [Français](../i18n/fr/DESIGN.md)

[README](README.md) · [DESIGN](DESIGN.md) · [DATA](DATA.md) · [RIGHTS](RIGHTS.md) · [MIT](MIT.md)

| 01 | DESIGN |
| --- | --- |
| **简体中文** | 悠游泡泡古籍资料库 |
| **繁體中文** | 悠遊泡泡古籍資料庫 |
| **日本語** | 悠遊泡泡（YoyoPop）古典籍データベース |
| **한국어** | YoyoPop 고문헌 데이터베이스 |
| **English** | YoyoPop · Guji Catalog |
| **Français** | Catalogue des livres anciens de YoyoPop |

| 02 | DESIGN |
| --- | --- |
| **简体中文** | REQ-590　公开书目与版本对照 |
| **繁體中文** | REQ-590　公開書目與版本對照 |
| **日本語** | REQ-590 · 公開書誌と版の照合 |
| **한국어** | REQ-590 · 공개 서지와 판본 대조 |
| **English** | REQ-590 · Public records and edition matching |
| **Français** | REQ-590 · Notices publiques et rapprochement des éditions |

| 03 | DESIGN |
| --- | --- |
| **简体中文** | 以书格新旧站公开详情的规范网址区分来源记录。出版记录、作品、版本和数字原件分层处理。同名不能直接合并，未核准的原件不得公开。逐笔对照公开著录、本站目录、分期与已核准原件，保留差异与待考事项。公开资料与工具独立建仓。 |
| **繁體中文** | 以書格新舊站公開詳情的規範網址區分來源記錄。出版記錄、作品、版本和數位原件分層處理。同名不能直接合併，未核准的原件不得公開。逐筆對照公開著錄、本站目錄、分期與已核准原件，保留差異與待考事項。公開資料與工具獨立建倉。 |
| **日本語** | 書格の新旧サイトの各詳細ページを正規URLで識別し、出版記録、作品、版、デジタル資料を分けて扱います。書名だけでは統合せず、未承認資料は公開しません。公開書誌をサイト内の目録、時代区分、承認済み資料と照合し、相違点と未確定事項を残します。公開データとツールは独立したリポジトリで管理します。 |
| **한국어** | 서격 신·구 사이트의 공개 상세 페이지 대표 URL로 출처를 구별합니다. 출판 기록, 작품, 판본, 디지털 원본을 분리해 다룹니다. 제목만으로 합치지 않으며 미승인 원본은 공개하지 않습니다. 각 공개 서지를 사이트 목록, 시대 구분, 승인 원본과 대조하고 차이와 미확정 사항을 남깁니다. 공개 데이터와 도구는 별도 저장소에서 관리합니다. |
| **English** | Identify sources by the canonical URL of each public detail page on either Shuge site. Keep publication records, works, editions and digital items separate. Never merge by title alone or expose unapproved originals. Compare each public record with local metadata, periods and approved items. Preserve differences and uncertainties. Maintain public data and tools in a separate repository. |
| **Français** | L’URL canonique de chaque fiche publique de l’un ou l’autre site de Shuge identifie la source. Distinguer mentions de publication, œuvres, éditions et fichiers. Ne jamais fusionner sur le seul titre ni diffuser de fichiers non autorisés. Comparer chaque notice au catalogue local, aux périodes et aux fichiers autorisés. Conserver les écarts et les incertitudes. Gérer les données publiques et les outils dans un dépôt distinct. |

| 04 | DESIGN |
| --- | --- |
| **简体中文** | REQ-590　开源发布范围修订 |
| **繁體中文** | REQ-590　開源發布範圍修訂 |
| **日本語** | REQ-590 · 公開範囲の改訂 |
| **한국어** | REQ-590 · 공개 범위 변경 |
| **English** | REQ-590 · Revised publication scope |
| **Français** | REQ-590 · Révision du périmètre de diffusion |

| 05 | DESIGN |
| --- | --- |
| **简体中文** | 悠游泡泡的开源项目仅发布至 GitHub 和 Gitee，取代原订的三平台发布方式。内部 GitLab 继续用于团队开发及 CI/CD。 |
| **繁體中文** | 悠遊泡泡的開源專案僅發布至 GitHub 和 Gitee，取代原訂的三平台發布方式。內部 GitLab 繼續用於團隊開發及 CI/CD。 |
| **日本語** | 当初の3サイト公開計画を改め、YoyoPopの公開先をGitHubとGiteeに限定します。内部GitLabは開発とCI/CDに継続利用します。 |
| **한국어** | 당초 세 플랫폼에 공개하려던 계획을 변경해 YoyoPop은 GitHub와 Gitee에만 공개합니다. 내부 GitLab은 개발과 CI/CD에 계속 사용합니다. |
| **English** | YoyoPop publishes open projects on GitHub and Gitee only, replacing the original three-platform plan. Internal GitLab supports development and CI/CD. |
| **Français** | YoyoPop publie uniquement sur GitHub et Gitee, en remplacement du projet initial à trois plateformes. GitLab reste interne pour le développement et la CI/CD. |

| 06 | DESIGN |
| --- | --- |
| **简体中文** | 古籍数据库在 GitHub 使用 `yoyopopculture/guji-catalog`，在 Gitee 使用 `YoyoPop/guji-catalog`。每次发布后，须确认两站均可匿名读取，且 `main` 指向同一笔 Git 提交。 |
| **繁體中文** | 古籍資料庫在 GitHub 使用 `yoyopopculture/guji-catalog`，在 Gitee 使用 `YoyoPop/guji-catalog`。每次發布後，須確認兩站均可匿名讀取，且 `main` 指向同一筆 Git 提交。 |
| **日本語** | GitHubでは `yoyopopculture/guji-catalog`、Giteeでは `YoyoPop/guji-catalog` を使用します。公開後は双方でログインせずに閲覧でき、`main` が同じコミットを指すことを確認します。 |
| **한국어** | GitHub의 `yoyopopculture/guji-catalog` 와 Gitee의 `YoyoPop/guji-catalog` 를 사용합니다. 배포 후 양쪽에서 로그인 없이 읽을 수 있고 `main` 이 같은 커밋을 가리키는지 확인합니다. |
| **English** | The repositories are `yoyopopculture/guji-catalog` on GitHub and `YoyoPop/guji-catalog` on Gitee. After each release verify anonymous access to both and identical Git commits on `main`. |
| **Français** | Les dépôts sont `yoyopopculture/guji-catalog` sur GitHub et `YoyoPop/guji-catalog` sur Gitee. Après chaque publication, vérifier la lecture anonyme des deux dépôts et l’identité des commits de `main`. |

| 07 | DESIGN |
| --- | --- |
| **简体中文** | REQ-598　双站自动同步与查核 |
| **繁體中文** | REQ-598　雙站自動同步與查核 |
| **日本語** | REQ-598 · 二つの公開先の自動同期と検証 |
| **한국어** | REQ-598 · 두 사이트 자동 동기화와 검증 |
| **English** | REQ-598 · Automatic synchronisation and verification |
| **Français** | REQ-598 · Synchronisation et vérification automatiques |

| 08 | DESIGN |
| --- | --- |
| **简体中文** | 公开书目主分支更新时，逐笔检查新提交、快照摘要、关联完整性与原件公开范围。验证通过后自动发布到两站。两站默认分支的提交编号一致，且可匿名读取该提交，才视为同步完成。若网络中断，恢复后只补发落后的一站。分支有冲突时停止发布，保留既有历史供维护者核对。 |
| **繁體中文** | 公開書目主分支更新時，逐筆檢查新提交、快照摘要、關聯完整性與原件公開範圍。驗證通過後自動發布到兩站。兩站預設分支的提交編號一致，且可匿名讀取該提交，才視為同步完成。若網路中斷，恢復後只補發落後的一站。分支有衝突時停止發布，保留既有歷史供維護者核對。 |
| **日本語** | 主ブランチの更新時に、新しい各コミット、スナップショットのチェックサム、参照関係、資料の公開範囲を検証し、合格後に両方へ公開します。既定ブランチのIDが一致し、双方で当該コミットを匿名で読めることが完了条件です。通信復旧後は遅れた側だけに再送します。履歴が分岐した場合は停止し、確認用に履歴を保持します。 |
| **한국어** | 주 브랜치가 갱신되면 새 커밋마다 스냅샷 체크섬, 참조 무결성, 원본 공개 범위를 검증한 뒤 양쪽에 배포합니다. 기본 브랜치의 커밋 ID가 일치하고 해당 커밋을 양쪽에서 익명으로 읽을 수 있어야 완료됩니다. 네트워크 복구 후에는 뒤처진 쪽에만 다시 보냅니다. 이력이 갈라지면 배포를 멈추고 검토를 위해 기존 기록을 보존합니다. |
| **English** | On each main branch update, check every new commit, snapshot checksums, relationships and item approvals before publishing to both hosts. Success requires matching default branch IDs and anonymous access to that commit on both hosts. After an outage retry only the lagging host. Stop on divergence and preserve history for review. |
| **Français** | À chaque mise à jour de la branche principale, vérifier chaque nouveau commit, les sommes de contrôle, les relations et les autorisations de diffusion des fichiers avant publication. La synchronisation est terminée quand les branches par défaut désignent le même commit et que celui-ci est lisible sans compte sur les deux sites. Après une panne réseau, ne reprendre que sur le site en retard. En cas de divergence, arrêter la publication et conserver l’historique pour examen. |

| 09 | DESIGN |
| --- | --- |
| **简体中文** | 读者可分别执行下列指令，比对两站的第一栏提交编号。 |
| **繁體中文** | 讀者可分別執行下列指令，比對兩站的第一欄提交編號。 |
| **日本語** | 次のコマンドを実行して第1列のコミットIDを比較できます。 |
| **한국어** | 아래 명령을 각각 실행해 첫 열의 커밋 ID를 비교할 수 있습니다. |
| **English** | Run both commands and compare the commit IDs in the first column. |
| **Français** | Exécutez les deux commandes et comparez les identifiants de commit dans la première colonne. |

```sh
git ls-remote https://github.com/yoyopopculture/guji-catalog.git HEAD refs/heads/main
git ls-remote https://gitee.com/YoyoPop/guji-catalog.git HEAD refs/heads/main
```

| 11 | DESIGN |
| --- | --- |
| **简体中文** | REQ-599　发布来源与多语文档 |
| **繁體中文** | REQ-599　發布來源與多語文件 |
| **日本語** | REQ-599 · 公開元と多言語文書 |
| **한국어** | REQ-599 · 배포 원본과 다국어 문서 |
| **English** | REQ-599 · Publication source and translations |
| **Français** | REQ-599 · Source de publication et documentation multilingue |

| 12 | DESIGN |
| --- | --- |
| **简体中文** | HomeLab 上的私有 GitLab 仓库是唯一发布来源。合入受保护的 `main` 分支后，GitLab CI/CD 自动检查并发布，无须启动个人电脑。对外只提供 GitHub 和 Gitee 两个入口。各说明文档均可切换六种语言并逐段对读。标识符、引文、查询和数据值维持原文。 |
| **繁體中文** | HomeLab 上的私有 GitLab 倉庫是唯一發布來源。合入受保護的 `main` 分支後，GitLab CI/CD 自動檢查並發布，無須啟動個人電腦。對外只提供 GitHub 和 Gitee 兩個入口。各說明文件均可切換六種語言並逐段對讀。識別碼、引文、查詢和資料值維持原文。 |
| **日本語** | HomeLabの非公開GitLabリポジトリが唯一の公開元です。保護された `main` にマージすると、個人のパソコンを起動しなくてもGitLab CI/CDが検証と公開を行います。公開先はGitHubとGiteeのみです。各文書は6言語で切り替え、段落ごとに対照できます。識別子、引用、クエリ、データ値は原文を保持します。 |
| **한국어** | HomeLab의 비공개 GitLab 저장소만 배포 원본으로 사용합니다. 보호된 `main` 에 병합하면 개인 컴퓨터를 켜지 않아도 GitLab CI/CD가 자동으로 검증하고 배포합니다. GitHub와 Gitee만 공개합니다. 문서는 6개 언어로 전환하고 문단별로 대조할 수 있습니다. 식별자, 인용문, 질의문, 데이터 값은 원문을 유지합니다. |
| **English** | The private GitLab repository on HomeLab is the sole publication source. Merging into protected `main` triggers validation and release by GitLab CI/CD independently of personal computers. Only GitHub and Gitee are public. Each document offers six languages and paragraph-by-paragraph comparison. Identifiers, quotations, queries and data values retain their original form. |
| **Français** | Le dépôt GitLab privé de HomeLab est la seule source de publication. La fusion dans la branche protégée `main` déclenche les contrôles et la publication par GitLab CI/CD, même si les ordinateurs personnels sont éteints. Seuls GitHub et Gitee sont publics. Chaque document se lit en six langues avec une comparaison par paragraphe. Identifiants, citations, requêtes et valeurs conservent leur forme d’origine. |

| 13 | DESIGN |
| --- | --- |
| **简体中文** | REQ-606　书目提要与来源 |
| **繁體中文** | REQ-606　書目提要與來源 |
| **日本語** | REQ-606　書誌解説と出典 |
| **한국어** | REQ-606　서지 설명 및 출처 |
| **English** | REQ-606　Record notes and sources |
| **Français** | REQ-606　Résumés et sources |

| 14 | DESIGN |
| --- | --- |
| **简体中文** | 按书格原页标明撰稿人，保留完整介绍链接。新增可检索的中文提要、逐件首次核准批次和未开放统计。以公开原件集合校验各批次，逐条比对离线详情快照。六语说明共用同一份数据。 |
| **繁體中文** | 按書格原頁標明撰稿人，保留完整介紹連結。新增可檢索的中文提要、逐件首次核准批次和未開放統計。以公開原件集合校驗各批次，逐條比對離線詳情快照。六語說明共用同一份資料。 |
| **日本語** | 書格の筆者と全文へのリンクを記録し、中国語解説の検索、資料別の初回承認、未公開集計を追加します。公開資料と各回を照合し、書誌を保存済みのページと突き合わせます。6 言語の説明で同じデータを使います。 |
| **한국어** | 서격 작성자와 전문 링크를 표시하고 중국어 설명 검색, 파일별 최초 승인 단계, 미공개 통계를 추가합니다. 공개 자료와 각 단계를 대조하고 저장된 페이지와 서지를 개별 확인합니다. 6개 언어의 안내는 같은 데이터를 사용합니다. |
| **English** | Credit the writer and link to the full Shuge entry. Add searchable Chinese notes, the first approval round for each item and aggregate exclusions. Verify each batch against public items and compare each record with its offline page snapshot. All six guides refer to the same data. |
| **Français** | Conserver la signature et le lien vers le texte intégral de Shuge. Ajouter les résumés chinois interrogeables, la première validation de chaque fichier et les exclusions agrégées. Comparer chaque lot aux fichiers publics et les notices aux pages archivées. Les six guides décrivent les mêmes données. |

| 15 | DESIGN |
| --- | --- |
| **简体中文** | REQ-608　补件及来源 |
| **繁體中文** | REQ-608　補件及來源 |
| **日本語** | REQ-608　追加資料と出典 |
| **한국어** | REQ-608　추가 자료 및 출처 |
| **English** | REQ-608　New items and sources |
| **Français** | REQ-608　Ajouts et sources |

| 16 | DESIGN |
| --- | --- |
| **简体中文** | 复核批次按逐件核准依据与线上索引对账，保留未开放汇总。 |
| **繁體中文** | 復核批次按逐件核准依據與線上索引對帳，保留未開放彙總。 |
| **日本語** | 資料ごとの根拠と公開索引を照合し、未公開分は集計のみとします。 |
| **한국어** | 자료별 근거를 공개 색인과 대조하며 미공개 자료는 통계만 남깁니다. |
| **English** | Reconcile evidence for each item with the live index and report only aggregates for excluded files. |
| **Français** | Comparer les justificatifs de chaque ajout avec l’index public et conserver les exclusions sous forme agrégée. |

| 17 | DESIGN |
| --- | --- |
| **简体中文** | REQ-622　第七轮旧版与附件复核 |
| **繁體中文** | REQ-622　第七輪舊版與附件復核 |
| **日本語** | REQ-622　第7回　旧版と付録の照合 |
| **한국어** | REQ-622　제7차 검토 · 구판과 부록 |
| **English** | REQ-622　Round seven · Earlier editions and attachments |
| **Français** | REQ-622　Septième examen · Éditions anciennes et annexes |

| 18 | DESIGN |
| --- | --- |
| **简体中文** | 旧版《御题棉花图》的墨拓、蓝拓与石刻拓并图木刻印本各立一组，与绘本分列。《一个博物学家在华西》另收威尔逊相关文书 13 张。 |
| **繁體中文** | 舊版《御題棉花圖》的墨拓、藍拓與石刻拓並圖木刻印本各立一組，與繪本分列。《一個博物學家在華西》另收威爾遜相關文書 13 張。 |
| **日本語** | 旧版『御題棉花図』の墨拓、藍拓、石刻拓と木版画を併用した版をそれぞれ別の組とし、絵画版と区別しました。『一個博物学家在華西』にはウィルソン関連文書の画像13点を追加しました。 |
| **한국어** | 구판 『어제면화도』의 묵탁본, 남탁본, 석각 탁본과 목판화를 결합한 판본을 각각 분류하고 회화본과 구분했습니다. 『한 박물학자의 중국 서부 여행』에 윌슨 관련 문서 이미지 13장을 추가했습니다. |
| **English** | The earlier cotton illustrations record has three separate groups for black rubbings, blue rubbings and rubbings with woodblock prints. The painted edition remains separate. A Naturalist in Western China gains 13 images of Wilson’s papers. |
| **Français** | Les trois versions des illustrations du coton sont distinctes de la version peinte. On distingue les estampages noirs, les estampages bleus et les estampages avec gravures sur bois. Treize images des documents de Wilson complètent A Naturalist in Western China. |

| 19 | DESIGN |
| --- | --- |
| **简体中文** | REQ-623　第八轮馆藏附本核对 |
| **繁體中文** | REQ-623　第八輪館藏附本核對 |
| **日本語** | REQ-623　第8回　所蔵本と付録の照合 |
| **한국어** | REQ-623　제8차 검토 · 소장본과 부록 |
| **English** | REQ-623　Round eight · Library copies and supplements |
| **Français** | REQ-623　Huitième examen · Exemplaires et annexes |

| 20 | DESIGN |
| --- | --- |
| **简体中文** | 6 套书新增 31 件 PDF，共 9,720 页。天津图书馆藏《古逸丛书》补入 25 件，《急就篇》已另立书目。附图册的 100 幅插图逐幅对应正文。 |
| **繁體中文** | 6 套書新增 31 件 PDF，共 9,720 頁。天津圖書館藏《古逸叢書》補入 25 件，《急就篇》已另立書目。附圖冊的 100 幅插圖逐幅對應正文。 |
| **日本語** | 6 書目に PDF 31 件、計 9,720 ページを追加しました。天津図書館所蔵『古逸叢書』25 件には別途登録済みの『急就篇』を含めません。別冊挿絵 100 図は本文の画像と個別に照合しました。 |
| **한국어** | 6개 서목에 PDF 31건, 총 9,720쪽을 추가했습니다. 톈진도서관의 『고일총서』 25건에서 이미 별도로 등록한 『급취편』은 제외했습니다. 별책 삽화 100점은 각각 본문의 그림과 일치합니다. |
| **English** | Six titles gain 31 PDFs totalling 9,720 pages. The 25 Tianjin Library files for Gu Yi Cong Shu exclude Ji Jiu Pian, already catalogued separately. Each of the 100 images in the separate illustration volume matches an image in the text volumes. |
| **Français** | Six titres gagnent 31 PDF, soit 9 720 pages. Les 25 fichiers de Gu Yi Cong Shu de la bibliothèque de Tianjin excluent Ji Jiu Pian, déjà catalogué séparément. Les 100 images du recueil illustré correspondent chacune à une image du texte. |

| 21 | DESIGN |
| --- | --- |
| **简体中文** | REQ-657　共用著录与分件权限 |
| **繁體中文** | REQ-657　共用著錄與分件權限 |
| **日本語** | REQ-657　書誌の共有と資料別の利用条件 |
| **한국어** | REQ-657　서지 공유와 파일별 이용 권한 |
| **English** | REQ-657　Shared records and item access |
| **Français** | REQ-657　Notices communes et accès par fichier |

| 22 | DESIGN |
| --- | --- |
| **简体中文** | 阅读站、修复平台及公开数据集使用同一版书目与分件记录。保留书格来源目录及历史核准批次，另列全站现行七类统计。按分件核对制作年代、说明和取用状态，整套权利附注不得直接套用到其他版本。离线导出只含公开书目字段和汇总。 |
| **繁體中文** | 閱讀站、修復平台及公開資料集使用同一版書目與分件記錄。保留書格來源目錄及歷史核准批次，另列全站現行七類統計。按分件核對製作年代、說明和取用狀態，整套權利附註不得直接套用到其他版本。離線匯出只含公開書目欄位和彙總。 |
| **日本語** | 3プロジェクトで書誌と資料情報を共有します。出典目録と照合履歴を保存し、現在の全サイト統計を別に示します。年代、説明、利用条件は個々の資料で確認し、別の版に適用しません。オフライン出力は公開項目と集計値のみです。 |
| **한국어** | 세 프로젝트가 같은 서지와 파일 기록을 사용합니다. 출처 목록과 대조 이력을 보존하고 현재 사이트 통계는 따로 표시합니다. 각 자료의 연대, 설명 및 이용 조건을 확인하며 다른 판본에 일괄 적용하지 않습니다. 오프라인으로는 공개 필드와 집계값만 내보냅니다. |
| **English** | All three projects use the same records. Keep the source catalogue and its review history separate from current site totals. Check dates, descriptions and access per item. Each edition may carry different restrictions. Offline exports include public fields and aggregates only. |
| **Français** | Les trois projets utilisent les mêmes notices. Le catalogue source et son historique sont distincts des statistiques actuelles du site. Les dates, descriptions et droits sont vérifiés par fichier et peuvent varier selon les éditions. Les exports hors ligne contiennent les champs publics et les agrégats. |
