<!-- doc:README:fr -->
[简体中文](../zh-Hans/README.md) · [繁體中文](../../../README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [English](../en/README.md) · **Français** · **[Comparer les six langues](../../parallel/README.md)**

**Guide** · [Conception](DESIGN.md) · [Dictionnaire](DATA.md) · [Licence des données](RIGHTS.md) · [Licence MIT](MIT.md) · [Licence originale](../../../LICENSE)

<!-- content -->
# Guji Catalog · Catalogue des livres anciens de YoyoPop

## Métadonnées publiques du site

| Titres | Lisibles | Catalogués localement et lisibles | Notices seules | Fiches de fichiers | Consultables | Fonds local | Ajouts à Shuge | Retirés |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4,519 | 4,244 | 2,274 | 275 | 11,824 | 11,813 | 4,355 | 522 | 11 |

Les droits d’accès concernent le site de lecture. Les fiches incluent les éditions retirées. Les 44 notices Shuge sans correspondance sont hors total. Aucun original, aucune image ni aucun chemin de stockage ne sont fournis.

<!-- catalog:categories -->

## Totaux et ajouts par catégorie

Les ajouts cumulés au catalogue initial de Shuge figurent entre parenthèses. Un fichier ajouté à un titre existant augmente uniquement le nombre de fichiers. Les notices communes figurent dans chaque catégorie et une seule fois dans le total.

| Catégorie | Titres | Fiches de fichiers | Titres lisibles | Fichiers consultables |
| --- | ---: | ---: | ---: | ---: |
| Livres anciens | 2,311 (+1,111) | 3,987 (+1,346) | 2,169 (+970) | 3,981 (+1,343) |
| Manuscrits | 204 (+154) | 486 (+141) | 183 (+133) | 486 (+141) |
| Peintures | 1,336 (+899) | 3,641 (+1,302) | 1,258 (+821) | 3,636 (+1,301) |
| Calligraphies | 231 (+88) | 329 (+99) | 220 (+77) | 329 (+99) |
| Estampages | 210 (+159) | 2,262 (+1,505) | 202 (+151) | 2,262 (+1,505) |
| Cartes | 122 (+108) | 431 (+135) | 117 (+103) | 431 (+135) |
| Photographies | 117 (+29) | 722 (+350) | 107 (+19) | 722 (+350) |
| **Total du site** | **4,519 (+2,548)** | **11,824 (+4,877)** | **4,244 (+2,274)** | **11,813 (+4,873)** |

<!-- /catalog:categories -->

À partir d’une notice, comparez les dates et pays de production des éditions, consultez les sources et ouvrez les exemplaires numérisés. Le catalogue réunit les notices publiques des deux sites de Shuge sur les livres anciens, manuscrits, peintures, calligraphies, estampages, cartes et photographies.

[Collection actuelle de Shuge](https://www.shuge.org/collections/) · [Ancien catalogue de Shuge](https://old.shuge.org/ebooks/) · [Lire sur YoyoPop](https://culture.yoyopop.net/guji/shuge/) · [Dictionnaire et contrôles](DATA.md) · [Licence des données](RIGHTS.md)

## Dépôts publics

[GitHub](https://github.com/yoyopopculture/guji-catalog) et [Gitee](https://gitee.com/YoyoPop/guji-catalog) diffusent les mêmes notices, correspondances entre éditions et outils de recherche. Comparez les identifiants des derniers commits de `main`. La date et les sommes de contrôle des données figurent dans [snapshot.json](../../../snapshot.json).

## État au 28 décembre 2026 · Catalogue source de Shuge

| Niveau | Nombre | Mode de calcul |
| --- | ---: | --- |
| Entrées du catalogue | 2,246 | 774 sur 65 pages du nouveau site et 1 472 sur 165 pages de l’ancien, doublons compris |
| Notices distinctes | 2,015 | Dédoublonnage par URL canonique. Les 774 nouvelles et 1 464 anciennes notices en ont 223 en commun |
| Ensembles rapprochés | 1,971 | Au moins un fichier rapproché par ensemble. Les 44 autres notices ne contiennent que des métadonnées |
| Groupes de description | 2,210 | Par édition et caractéristiques de production, avec 2 215 mentions de provenance ou de publication |
| Fichiers numériques | 6,947 | 3 940 PDF, 2 871 JPEG, 100 TIFF et 36 PNG |

Un même titre peut désigner plusieurs notices. [《史記》](https://www.shuge.org/view/song_ben_shi_ji/) remonte aux Han occidentaux, mais l’édition décrite fut imprimée sous les Song du Sud, durant l’ère Qingyuan. [《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/) distingue la Chine des Qing du Japon d’Edo. [《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/) sépare la datation des grottes, celle des prises de vue et l’année de publication de l’album.

## Périmètre du site et du catalogue

Le site de lecture, la plateforme de conservation et le jeu de données partagent un [instantané public](../../../data/site.json). Les sept catégories incluent les notices créées sur place. Le total élimine les doublons. Ouvrez 全站七類統計 hors ligne pour consulter les ensembles décrits ou consultables, les fichiers consultables et les [fichiers indisponibles](https://culture.yoyopop.net/guji/shuge/?info=restricted). Les copies classées et les fichiers système sont comptés séparément.

```sql
SELECT category, catalogued, readable, files, remaining FROM site_stats;
```

## Historique des vérifications

Les huit étapes suivantes retracent les vérifications passées. Consultez `items.access` pour connaître les conditions actuelles. La lecture de certains fichiers a pu être suspendue.

### Trois premières étapes

Les 2 015 notices publiques distinctes de Shuge sont incluses. Parmi elles, 1 971 (97,82 %) ont au moins un fichier approuvé et 44 se limitent à la notice. Sur 13 490 fichiers recensés, le cumul est passé de 1 034 (7,66 %) à 4 620 (34,25 %), puis à 6 589 (48,84 %). Le dénominateur comprend les dérivés et les fichiers système. Il ne mesure pas si les œuvres sont complètes.

La deuxième étape a ajouté 3 586 fichiers. Sur 310 notices en attente, 309 ont été retenues (1 692 fichiers), auxquelles s’ajoutent 1 197 notices de l’ancien catalogue (1 875 fichiers) et 19 compléments aux notices initiales. La troisième a ajouté 1 969 fichiers (1 909 JPEG, 54 PDF, 6 TIFF) à 62 notices existantes, sans augmenter leur nombre. Sur 8 870 fichiers en attente, il en reste 6 901. Seules les métadonnées des fichiers approuvés sont diffusées.

### Huitième examen · Exemplaires et annexes

Six titres gagnent 31 PDF, soit 9 720 pages. Les 25 fichiers de Gu Yi Cong Shu de la bibliothèque de Tianjin excluent Ji Jiu Pian, déjà catalogué séparément. Les 100 images du recueil illustré correspondent chacune à une image du texte.

[鸡峰普济方](https://www.shuge.org/view/ji_feng_pu_ji_fang/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/aca5f3ef5da71633) · [书集传](https://www.shuge.org/view/shu_ji_zhuan/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/385947f51b3dca87) · [新定九宫大成南北词宫谱](https://www.shuge.org/view/xin_ding_jiu_gong_da_cheng/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/86f743bcf7756855) · [精镌合刻三国水浒全传](https://old.shuge.org/ebook/he-ke-san-guo-shui-hu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2b2e3f9fed4a3a1d) · [古逸丛书](https://www.shuge.org/view/gu_yi_cong_shu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/a0514e1a97d4aeaf) · [南北宋志传通俗演义题评](https://old.shuge.org/ebook/nan-bei-song-zhi-zhuan-tong-su-yan-yi/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/9cc0db11516a6834)

[2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'`

### Septième examen · Éditions anciennes et annexes

Les trois versions des illustrations du coton sont distinctes de la version peinte. On distingue les estampages noirs, les estampages bleus et les estampages avec gravures sur bois. Treize images des documents de Wilson complètent A Naturalist in Western China.

[御题棉花图](https://old.shuge.org/ebook/yu-ti-mian-hua-tu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/82c8872ac28c62d1) · [一个博物学家在华西](https://old.shuge.org/ebook/a-naturalist-in-western-china/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d8c2ec1bf47d02e4)

[2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'`

### Sixième vérification des sources

[2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence`

Sur 229 fichiers vérifiés, 96 rejoignent cinq notices. Pour 133 autres, l’édition ou la diffusion séparée reste à justifier. Au total, 6 900 fichiers sur 13 490 (51,15 %) sont ouverts et 6 590 restent fermés. Nous avons comparé l’ordre, les dimensions et les vignettes en gris des 92 photographies ferroviaires du premier volume. Le musée de Cleveland documente le rouleau sous CC0. Shuge distingue les exemplaires ou fascicules des trois PDF.

| Catégorie | Notices | Fichiers avant ajout | Ajouts | Notices concernées | Fichiers actuels | Dernier ajout |
|---|---:|---:|---:|---:|---:|---|
| Livres anciens | 1200 | 2594 | 3 | 3 | 2597 | 2026-12-28 |
| Manuscrits | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| Peintures | 437 | 2338 | 1 | 1 | 2339 | 2026-12-28 |
| Calligraphies | 143 | 230 | 0 | 0 | 230 | 2026-12-28 |
| Estampages | 50 | 754 | 0 | 0 | 754 | 2026-12-28 |
| Cartes | 14 | 296 | 0 | 0 | 296 | 2026-12-28 |
| Photographies | 88 | 280 | 92 | 1 | 372 | 2026-12-28 |
| Total | 1970 | 6804 | 96 | 5 | 6900 | 2026-12-28 |

| Notice de Shuge et auteur | Fichiers ajoutés | Catalogue |
|---|---:|---|
| [京张路工撮影](https://old.shuge.org/ebook/jing-zhang-lu-gong-cuo-ying/) · 未曾 | 92 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/8f9e3fb5931a0afe) |
| [御选唐宋诗醇](https://www.shuge.org/view/yu_xuan_tang_song_shi_chun/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/6a53892d38f06af4) |
| [耕织图系列](https://old.shuge.org/ebook/geng-zhi-tu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/f346c4167df5412d) |
| [古今小说](https://www.shuge.org/view/gu_jin_xiao_shuo/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/c83049416c310386) |
| [新刻江湖历览杜骗新书](https://www.shuge.org/view/du_pian_xin_shu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/77368286faa49171) |

[Library of Congress · 2021668851](https://www.loc.gov/item/2021668851/) · [Cleveland Museum of Art · 1977.5 · CC0](https://www.clevelandart.org/art/1977.5) · [国立公文書館 · 二次利用](https://www.digital.archives.go.jp/secondary-use)

Les 20 thèmes issus des titres et des mots-clés peuvent se recouper. Sur 4 244 notices, 3 165 identifient au moins une institution de conservation actuelle et 1,079 restent à préciser. Nous avons relevé 71 événements de provenance pour 36 notices. Les institutions peuvent détenir des exemplaires distincts. Leur ordre ne suppose aucun transfert. Un tableau vide indique une provenance sans événement vérifié. Les dates de création et de diffusion sont distinctes des dates d’acquisition.

### Cinquième vérification des éditions

[2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence`

Nous avons vérifié 895 fichiers et ajouté 86 pièces à 31 notices existantes. Sur 13 490 fichiers, 6 804 (50,44 %) sont accessibles et 6 686 restent hors collection. Nous avons vérifié les éditions, les dimensions, l’ordre des volumes et les tailles indiqués par Shuge. La mention d’un PDF ne suffit pas pour diffuser des images séparées.

| Catégorie | Notices | Fichiers avant ajout | Ajouts | Notices concernées | Fichiers actuels | Dernier ajout |
|---|---:|---:|---:|---:|---:|---|
| Livres anciens | 1200 | 2565 | 29 | 22 | 2594 | 2026-12-28 |
| Manuscrits | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| Peintures | 437 | 2334 | 4 | 3 | 2338 | 2026-12-28 |
| Calligraphies | 143 | 230 | 0 | 0 | 230 | 2026-12-28 |
| Estampages | 50 | 704 | 50 | 5 | 754 | 2026-12-28 |
| Cartes | 14 | 293 | 3 | 1 | 296 | 2026-12-28 |
| Photographies | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| Total | 1970 | 6718 | 86 | 31 | 6804 | 2026-12-28 |

| Notice de Shuge et auteur | Fichiers ajoutés | Catalogue |
|---|---:|---|
| [万寿山五百罗汉图](https://old.shuge.org/ebook/wan-shou-shan-wu-bai-luo-han-tu/) · 未曾 | 39 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/a5510b5263a7e9e1) |
| [颜勤礼碑](https://old.shuge.org/ebook/yan-qinli-bei/) · 未曾 | 7 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d68f017bbf9f72ed) |
| [说文解字系传](https://www.shuge.org/view/shuo_wen_jie_zi_ji_chuan/) · 未曾 | 4 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/a57d155395fc8247) |
| [皇朝礼器图式](https://www.shuge.org/view/huang_chao_li_qi_tu_shi/) · 未曾 | 4 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/de25428e7179e88a) |
| [地图综要](https://www.shuge.org/view/di_tu_zong_yao/) · 未曾 | 3 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/c1d356f4b00b5b6c) |
| [历代石刻墓志拓片.选辑](https://old.shuge.org/ebook/li-dai-shi-ke-mu-zhi-ta-pian/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/455d5d23f5238ab0) |
| [二刻拍案惊奇](https://old.shuge.org/ebook/er-ke-pai-an-jing-qi/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/1636357addc51323) |
| [九马图卷](https://www.shuge.org/view/jiu_ma_tu_juan/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/25fc750c3cc92e4d) |
| [重校韩夫人题红记](https://old.shuge.org/ebook/ti-hong-ji/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/fdea0d48f276b861) |
| [重订出像附释标注琵琶记](https://old.shuge.org/ebook/xin-ke-chong-ding-chu-xiang-fu-shi-biao-zhu-pi-pa-ji/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/ea1259eefc0ee5cc) |
| [喻世明言](https://old.shuge.org/ebook/yu-shi-ming-yan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/db882a3bf8e41d3e) |
| [一个澳大利亚人在中国](https://old.shuge.org/ebook/an-australian-in-china/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/c17c5b82d3c42c69) |
| [石鼓砚拓本](https://old.shuge.org/ebook/shi-gu-yan-tuo-ben/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/92053dced3bcf34c) |
| [醒世恒言](https://old.shuge.org/ebook/xing-shi-heng-yan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d9c1dd6453bc0277) |
| [镌像古本西游证道书](https://www.shuge.org/view/juan_xiang_gu_ben_xi_you_zheng_dao_shu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/f61633f6920d39f1) |
| [新撰醋葫芦小说](https://old.shuge.org/ebook/xin-zhuan-cu-hu-lu-xiao-shuo/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/641ad7118cd8c4ec) |
| [今古奇观](https://old.shuge.org/ebook/jin-gu-qi-guan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/9c2b3273aba2b58f) |
| [All men are brothers](https://old.shuge.org/ebook/all-men-are-brothers/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/b9d3dd7ba74ba997) |
| [樱华八十图](https://old.shuge.org/ebook/ying-hua-ba-shi-tu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/683835f3be2b0b44) |
| [吴郡名贤图传赞](https://www.shuge.org/view/wu_jun_ming_xian_tu_zhuan_zan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/32a3845c1311591f) |
| [神佛在中国](https://old.shuge.org/ebook/von-chinas-gottern/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/3815572016698b92) |
| [四种争奇](https://old.shuge.org/ebook/si-zhong-zheng-qi/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/10f97c16cb1331b2) |
| [狐媚丛谈](https://www.shuge.org/view/hu_mei_cong_tan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/b09ea0ac8cf782da) |
| [明宣宗行乐图卷](https://old.shuge.org/ebook/ming-xuan-zong-xing-le-tu-juan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d4e5895311c0c411) |
| [新镌全像一见赏心编](https://old.shuge.org/ebook/yi-jian-shang-xin-bian/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/dfefc46a9aedf11e) |
| [新镌批评绣像玉娇梨小传](https://old.shuge.org/ebook/yu-jiao-li/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/8134129743e0b879) |
| [贯华堂第六才子书](https://old.shuge.org/ebook/guan-hua-tang-di-liu-cai-zi-shu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/0d553a3b7c0c22a9) |
| [新编剿闯小说](https://old.shuge.org/ebook/xin-bian-jiao-chuang-xiao-shuo/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/57c6154360030599) |
| [摘锦奇音](https://old.shuge.org/ebook/zhai-jin-qi-yin/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/db69c8336b52df18) |
| [科罗曼德海岸植物图谱](https://old.shuge.org/ebook/plants-of-the-coast-of-coromande/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/cf9134d5cc09916c) |
| [南巡盛典](https://www.shuge.org/view/nan_xun_sheng_dian/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/e740f8939faea0b6) |

### Quatrième vérification

Le 2026-12-28, sur 1 055 fichiers examinés, 129 (116 JPEG et 13 PDF) ont complété 10 notices existantes. Le bilan atteint 6 718 fichiers sur 13 490 (49,80 %) pour les mêmes 1 970 notices. Parmi les 6 772 fichiers exclus, 895 attendent une vérification de l’édition. Un schéma a été reclassé comme doublon. Seuls les répertoires centraux des 28 ZIP ont été contrôlés. Les 2 MP4 ne disposent que de références à une collection. Ces 30 fichiers restent exclus.

Les lots initial, catalog et supplement du champ items.review_batch ont été publiés le 2026-12-27 et le lot recheck le 2026-12-28, heure de Pékin. Les notices communes à plusieurs catégories figurent dans chacune, mais une seule fois dans le total. Les ajouts aux notices existantes ne modifient pas leur nombre.

| Catégorie | Notices | Fichiers avant ajout | Ajouts | Notices concernées | Fichiers actuels | Dernier ajout |
|---|---:|---:|---:|---:|---:|---|
| Livres anciens | 1200 | 2554 | 11 | 5 | 2565 | 2026-12-28 |
| Manuscrits | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| Peintures | 437 | 2303 | 31 | 3 | 2334 | 2026-12-28 |
| Calligraphies | 143 | 229 | 1 | 1 | 230 | 2026-12-28 |
| Estampages | 50 | 618 | 86 | 1 | 704 | 2026-12-28 |
| Cartes | 14 | 293 | 0 | 0 | 293 | 2026-12-27 |
| Photographies | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| Total | 1970 | 6589 | 129 | 10 | 6718 | 2026-12-28 |

| Notice de Shuge et auteur | Fichiers ajoutés | Catalogue |
|---|---:|---|
| [澄秋馆藏器拓](https://www.shuge.org/view/cheng_qiu_guan_cang_qi_ta/) · 未曾 | 86 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/12a95c58fb8772de) |
| [乾隆南巡驻跸图](https://old.shuge.org/ebook/qian-long-nan-xun-zhu-bi-tu/) · 未曾 | 23 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/6ab79554107903b0) |
| [耕织图系列](https://old.shuge.org/ebook/geng-zhi-tu/) · 未曾 | 7 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/f346c4167df5412d) |
| [自杭州行宫游西湖道里图说](https://old.shuge.org/ebook/zi-hangzhou-you-xihu/) · 未曾 | 5 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/62e27865894fccd1) |
| [北京老地图系列](https://old.shuge.org/ebook/map-of-beijing/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2391358f080bbabc) |
| [合乐图卷](https://old.shuge.org/ebook/he-yue-tu-juan/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2cd56af755f7d489) |
| [中国自然历史绘画](https://old.shuge.org/ebook/natural-history-of-china/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d0454720aab81f04) |
| [新镌全像孙庞斗志演义](https://old.shuge.org/ebook/sun-pang-dou-zhi-yan-yi/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/9f2c49adc90c742f) |
| [西湖志纂](https://www.shuge.org/view/xi_hu_zhi_zuan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/03720c21f0661c73) |
| [龙门二十品](https://old.shuge.org/ebook/longmen-er-shi-pin/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/960405a63d3c0859) |

## Utilisation

Lisez directement [books.jsonl](../../../data/books.jsonl), un objet JSON par ligne en UTF-8. Exécutez les commandes suivantes à la racine du dépôt avec Python 3.9 ou ultérieur et sa bibliothèque standard. Aucun accès réseau, compte ou base de production n’est nécessaire.

```bash
python3 scripts/catalog.py --search 医说
python3 scripts/catalog.py --out dist
python3 scripts/explorer.py
python3 -m unittest discover -s tests
```

Vous pouvez aussi lancer `make build`. Ouvrez `dist/index.html` par un double clic pour chercher et comparer les éditions hors ligne. Seuls les liens vers les sources ou la lecture nécessitent une connexion. Pour conserver les zéros initiaux, importez les identifiants de `dist/bibliography.csv` comme texte dans votre tableur. Avec SQLite, ouvrez `dist/guji.sqlite3`.

### Comparer les lieux de production d’une œuvre

```sql
SELECT b.title, b.work_period, p.country, p.period, p.evidence
FROM books b JOIN production p ON p.book_id=b.id
WHERE b.source_title='毛诗品物图考'
ORDER BY p.country;
```

### Compter les fichiers et les octets par format

```sql
SELECT format, count(*) AS files, sum(bytes) AS total_bytes
FROM items GROUP BY format;
```

## Vérification et corrections

Les listes et fiches publiques ont été enregistrées le même jour. Nous avons vérifié chaque URL et titre, comparé chaque ensemble au site de lecture et contrôlé pour chaque fichier l’index autorisé, la taille, la date de modification et la signature du format. Nous n’avons pas examiné chaque page. Un en-tête conforme ne garantit ni l’intégrité du fichier ni la présence de tous les feuillets. En cas de retrait ou de modification des droits, consultez les informations actuelles du dépositaire et du site de lecture.

Indiquez l’identifiant de la notice, le champ, la valeur proposée et une source vérifiable. Ne joignez aux signalements et commits ni originaux, ni données de compte, ni chemins internes, ni secrets de téléchargement, ni documents inédits.

## Licences

La compilation relève de [CC BY 4.0](RIGHTS.md), le code et sa documentation de [MIT](../../../LICENSE). Le jeu de données ne contient ni images, ni originaux, ni pages web intégrales. Il ne vaut pas autorisation de reproduire les originaux par les institutions qui les conservent. YoyoPop gère ce projet indépendamment de Shuge.

## Vérification hebdomadaire des originaux

Chaque lundi, heure de Pékin, nous vérifions les originaux approuvés. Le champ nas_check de snapshot.json conserve ce relevé sans modifier les dates de collecte des notices ni de première publication. checked_on indique la date de vérification. verified compte les fichiers dont la taille et la date de modification correspondent au relevé approuvé. changed et missing énumèrent les identifiants items.id des fichiers modifiés et introuvables respectivement. Ce contrôle exclut le calcul des empreintes des fichiers entiers et l’examen page par page. Les ajouts et les remplacements exigent une approbation distincte.
