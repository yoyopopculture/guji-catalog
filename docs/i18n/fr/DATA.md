<!-- doc:DATA:fr -->
[简体中文](../zh-Hans/DATA.md) · [繁體中文](../../DATA.md) · [日本語](../ja/DATA.md) · [한국어](../ko/DATA.md) · [English](../en/DATA.md) · **Français** · **[Comparer les six langues](../../parallel/DATA.md)**

[Guide](README.md) · [Conception](DESIGN.md) · **Dictionnaire** · [Licence des données](RIGHTS.md) · [Licence MIT](MIT.md) · [Licence originale](../../../LICENSE)

<!-- content -->
# Dictionnaire des données et vérifications

L’instantané est au format JSON Lines en UTF-8. Les champs vides de la source peuvent être omis et deviennent NULL en SQL ou des cellules vides en CSV. 待考 indique que l’examen n’a pas fourni de preuve suffisante. Distinguer champ vide, date incertaine et absence de fichier autorisé.

## Quatre jeux de données

- **books** — Une notice par URL canonique. id reprend les 16 premiers chiffres hexadécimaux du SHA-256 de l’URL en UTF-8, à seule fin d’identification. source_url et source_title conservent le lien et le titre d’origine. title reprend le titre local ou, à défaut, celui de la source. matched indique des fichiers autorisés, source_only une source seule. Seules les notices matched ont un reader_url. item_count compte les fichiers rapprochés.
- **listings** — book_id renvoie à books.id. series vaut new ou old selon le catalogue. page donne le numéro de page lors de la capture, susceptible de changer. listing_title et entry_url conservent le titre et le lien affichés, doublons et redirections compris. Citer books.source_url.
- **items** — id identifie le fichier dans ce jeu de données. book_id et group_id désignent la notice et le groupe de description. format, bytes et item_period précisent le format, la taille en octets et la période de production ou de prise de vue. Les emplacements restent privés. Les identifiants ne servent pas de sommes de contrôle du contenu.
- **production** — group_id et sequence forment la clé primaire composée. Un groupe appartient à une notice et peut contenir plusieurs mentions. scope vaut domestic (en Chine), foreign (à l’étranger) ou unknown (indéterminé). country désigne le pays ou pouvoir politique de l’époque, period la formulation d’origine, edition_date la datation établie séparément, event l’événement tel que la publication, evidence les indices et réserves. Ne pas déduire le lieu de production de l’origine de l’auteur, du lieu de conservation ou de la langue.

## Titres, dates et sources

books.category, era et subjects indiquent le type, la période de classement et les sujets. Le nouveau catalogue utilise les étiquettes. L’ancien reprend le classement des éditions autorisées correspondantes ou laisse le champ vide. Le classement ne date pas la composition. responsibility, imprint, holding et rights_note reprennent des champs publics qui peuvent concerner plusieurs éditions de la même page. legacy_statement conserve l’ancien titre ou la mention de publication. Le texte d’origine reste intact sans affectation automatique à un fichier particulier.

work_label et work_period décrivent la période de composition, de création ou du sujet photographié. item_label et item_period datent la production de l’édition, l’estampage ou la prise de vue. dating_note précise les indices. Voir production.event pour la publication des photos, distincte de la prise de vue. Les dates de vie de l’auteur, d’une préface, d’une postface, d’une entrée en collection ou d’une mise en ligne ne suffisent pas à dater l’œuvre.

Sur 1 970 ensembles, 359 ont une période pour l’œuvre ou le sujet, 1 763 au moins un fichier daté, 322 les deux et 170 aucun des deux. Une période est disponible pour 5 908 fichiers. Elle peut être une date approximative, un intervalle ou une ère de règne.

## Méthode de rapprochement

1. Réunir les entrées des 65 pages actuelles et des 165 anciennes. Vérifier les anciens liens new.shuge.org sur www.shuge.org et les redirections de 《東都事略》 et 《宣大山西三鎮圖說》. Garder les liens d’origine dans listings. Regrouper uniquement les URL canoniques identiques.
2. Comparer les liens canonical et les titres de 2 015 fiches. Extraire les champs courts, retirer le HTML, certaines notes et les espaces superflus, en conservant les variantes de titre. Un décalage entre les captures est possible.
3. Comparer les identifiants, sources, périodes et fichiers autorisés aux fiches publiques du site de lecture. Vérifier en lecture seule la présence, la taille, l’heure de modification à la seconde et la signature dans les 1 024 premiers octets. Ne pas exporter les chemins physiques, horodatages, noms d’origine ou listes privées. Les 6 589 fichiers concordaient.
4. L’identifiant d’un fichier est une empreinte courte de book_id et de l’identifiant public de la pièce jointe. Celui du groupe combine book_id et les identifiants publics triés. Un regroupement peut le modifier. Plusieurs éditions peuvent partager une notice. Un groupe ne correspond pas nécessairement à une édition matérielle distincte.
5. Ne créer ni lien de lecture, ni fichier, ni datation déduite pour les 45 sources sans correspondance autorisée. Elles peuvent être publiques et liées à d’autres notices.

## Indicateurs et vues

| Indicateurs cumulables | Signification | Notices |
| --- | --- | ---: |
| title_variant | Titres différents entre liste et fiche, parfois une œuvre d’un recueil | 21 |
| spacing | Titres identiques après normalisation des espaces | 1 |
| redirect | Redirection vérifiée | 2 |
| same_title | Même titre mais URL canoniques distinctes | 77 |
| work_unknown | Période de l’œuvre ou du sujet incertaine | 1,611 |
| item_unknown | Au moins un fichier sans date établie | 237 |
| multiple_groups | Plusieurs groupes d’éditions pour la même notice | 116 |

bibliography récapitule les notices. review regroupe les notices signalées ou sans autre donnée que la source. item_origins relie fichiers et mentions de production. Plusieurs mentions par groupe répètent le même fichier. Calculer les tailles et quantités directement dans items.

Pour renouveler la vérification, placez les captures HTML obtenues légalement dans un dossier distinct, avec pour nom l’identifiant de notice sans extension. Exécutez `python3 scripts/catalog.py --compare /path/to/snapshots`. Les champs courts sont comparés hors ligne sans contacter la source. Après correction, revérifiez le périmètre de diffusion, consignez la version et actualisez snapshot.json. SQLite et CSV se reconstruisent hors ligne. Seul le dépositaire peut vérifier séparément l’état actuel des originaux.

## Résumés et sources

YoyoPop génère hors ligne des résumés de recherche en chinois (description) à partir des pages publiques de Shuge. Ils signalent termes, titres associés, indices matériels et correspondances. Une mention ne détermine pas le sujet et les quantités peuvent concerner une autre édition. source_keywords regroupe mots-clés et catégories. source_features indique quantité, reliure ou matériaux pour 1 134 notices. Consulter source_url pour le texte intégral et les images.

Les 2 015 notices ont un résumé, des mots-clés et une signature source_byline distincte des auteurs de l’œuvre (responsibility). items.review_batch indique la première validation (initial, catalog ou supplement). Le bloc coverage de snapshot.json donne les ajouts successifs et les motifs d’exclusion. Révision du 2026-12-28 sans changer la date de collecte.

```sql
SELECT review_batch, COUNT(*) AS files, COUNT(DISTINCT book_id) AS records
FROM items GROUP BY review_batch
ORDER BY CASE review_batch WHEN 'initial' THEN 1 WHEN 'catalog' THEN 2 ELSE 3 END;
```
