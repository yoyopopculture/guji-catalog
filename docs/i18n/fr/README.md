<!-- doc:README:fr -->
[简体中文](../zh-Hans/README.md) · [繁體中文](../../../README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [English](../en/README.md) · **Français** · **[Comparer les six langues](../../parallel/README.md)**

**Guide** · [Conception](DESIGN.md) · [Dictionnaire](DATA.md) · [Licence des données](RIGHTS.md) · [Licence MIT](MIT.md) · [Licence originale](../../../LICENSE)

<!-- content -->
# Guji Catalog · Catalogue des livres anciens de YoyoPop

À partir d’une notice, comparez les dates et pays de production des éditions, consultez les sources et ouvrez les exemplaires numérisés. Le catalogue réunit les notices publiques des deux sites de Shuge sur les livres anciens, manuscrits, peintures, calligraphies, estampages, cartes et photographies.

[Collection actuelle de Shuge](https://www.shuge.org/collections/) · [Ancien catalogue de Shuge](https://old.shuge.org/ebooks/) · [Lire sur YoyoPop](https://culture.yoyopop.net/guji/shuge/) · [Dictionnaire et contrôles](DATA.md) · [Licence des données](RIGHTS.md)

## Dépôts publics

[GitHub](https://github.com/yoyopopculture/guji-catalog) et [Gitee](https://gitee.com/YoyoPop/guji-catalog) diffusent les mêmes notices, correspondances entre éditions et outils de recherche. Comparez les identifiants des derniers commits de `main`. La date et les sommes de contrôle des données figurent dans [snapshot.json](../../../snapshot.json).

## État au 27 décembre 2026

| Niveau | Nombre | Mode de calcul |
| --- | ---: | --- |
| Entrées du catalogue | 2,246 | 774 sur 65 pages du nouveau site et 1 472 sur 165 pages de l’ancien, doublons compris |
| Notices distinctes | 2,015 | Dédoublonnage par URL canonique. Les 774 nouvelles et 1 464 anciennes notices en ont 223 en commun |
| Ensembles rapprochés | 1,970 | Au moins un fichier autorisé par ensemble. Les 45 autres notices ne contiennent que des métadonnées publiques |
| Groupes de description | 2,142 | Par édition et caractéristiques de production, avec 2 147 mentions de provenance ou de publication |
| Fichiers numériques | 6,589 | 3 852 PDF, 2 602 JPEG, 99 TIFF et 36 PNG |

Un même titre peut désigner plusieurs notices. [《史記》](https://www.shuge.org/view/song_ben_shi_ji/) remonte aux Han occidentaux, mais l’édition décrite fut imprimée sous les Song du Sud, durant l’ère Qingyuan. [《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/) distingue la Chine des Qing du Japon d’Edo. [《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/) sépare la datation des grottes, celle des prises de vue et l’année de publication de l’album.

## Couverture et étapes de vérification

Les 2 015 notices publiques distinctes de Shuge sont incluses. Parmi elles, 1 970 (97,77 %) ont au moins un fichier approuvé et 45 se limitent à la notice. Sur 13 490 fichiers recensés, le cumul est passé de 1 034 (7,66 %) à 4 620 (34,25 %), puis à 6 589 (48,84 %). Le dénominateur comprend les dérivés et les fichiers système. Il ne mesure pas si les œuvres sont complètes.

La deuxième étape a ajouté 3 586 fichiers. Sur 310 notices en attente, 309 ont été retenues (1 692 fichiers), auxquelles s’ajoutent 1 197 notices de l’ancien catalogue (1 875 fichiers) et 19 compléments aux notices initiales. La troisième a ajouté 1 969 fichiers (1 909 JPEG, 54 PDF, 6 TIFF) à 62 notices existantes, sans augmenter leur nombre. Sur 8 870 fichiers en attente, il en reste 6 901. Seules les métadonnées des fichiers approuvés sont diffusées.

[Ressources non ouvertes](https://culture.yoyopop.net/guji/shuge/?info=restricted) · Un motif principal est attribué à chaque fichier. On compte 361 fichiers non publiés ou restreints, 1 581 non classés et 4 959 autres répartis comme suit.

| Motif | Fichiers | Vérification proposée |
| --- | ---: | --- |
| Notice associée, fichier ou édition en attente | 1 025 | Comparer en priorité édition, volume, ordre, dimensions et taille (215 PDF et 810 images) |
| Archives et vidéos | 30 | Examiner le contenu des 28 ZIP et vérifier la provenance et les droits des 2 MP4 |
| Titre identique à une notice inédite | 1 375 | Comparer éditions et collections puis vérifier la publication |
| Estampages de Berkeley | 1 415 | Vérifier cote, preuve de publication et conditions pour chaque image |
| Dérivés monochromes ou mobiles | 1 046 | Les distinguer si la provenance et les droits sont établis |
| Copies identiques | 32 | Relier aux notices existantes sans double compte |
| Fichiers système, index et documentation | 36 | Conserver à des fins administratives |

Ces candidats restent à valider. Seuls des totaux sont publiés, sans liste individuelle ni lien de téléchargement.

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
