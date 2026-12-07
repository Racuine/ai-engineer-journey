# Projet 1 : analyse de la Jupiler Pro League (2021-2024)

Analyse exploratoire de trois saisons du championnat belge de football avec pandas : nettoyage, statistiques, reconstruction des classements et évaluation des favoris des bookmakers.

## Données

- Source : [football-data.co.uk](https://www.football-data.co.uk/belgiumm.php), un CSV par saison (2021-22, 2022-23, 2023-24).
- Placez les fichiers dans `data/` sous les noms `Jupilerproleague_21_22.csv`, `Jupilerproleague_22_23.csv` et `Jupilerproleague_23_24.csv`.
- Les fichiers bruts ne sont pas versionnés (voir `.gitignore`) : téléchargez-les depuis le lien ci-dessus.

## Contenu

`02_projet_football.ipynb` répond à sept questions :

1. Répartition domicile / nul / extérieur par saison
2. Nombre moyen de buts par match
3. Équipes les plus prolifiques à domicile (total et par match)
4. Classements reconstruits (points, buts pour/contre, différence)
5. Validation des classements (champions réels, buts marqués = buts encaissés)
6. Fiabilité des favoris des bookmakers (Bet365), avec analyse de calibration
7. Points cumulés de deux équipes au fil de la saison

## Qualité des données

- Contrôles réalisés : nombre de matchs par saison, doublons, valeurs manquantes, cohérence des noms d'équipes, conversion des dates.
- Un seul match de la saison 2021-22 n'a pas de cotes : il est écarté de l'analyse des favoris.
- [À COMPLÉTER : autres problèmes rencontrés et décisions prises.]

## Résultats principaux

- Les classements reconstruits correspondent aux champions réels et les buts marqués égalent les buts encaissés sur chaque saison.
- Le favori des bookmakers gagne 52,1 % (2021-22), 55,6 % (2022-23) et 54,8 % (2023-24) des matchs : mieux que le hasard, mais loin de la certitude.
- [À COMPLÉTER : pourcentage de victoires à domicile et nombre moyen de buts par match.]

## Limites

Trois saisons seulement, un seul bookmaker analysé : les petites différences d'une saison à l'autre ne sont pas forcément significatives.

## Lancer le projet

```bash
uv sync
uv run jupyter lab
```

Ouvrez ensuite `02_projet_football.ipynb` et choisissez **Redémarrer et tout exécuter**.

## Suite

Ces données serviront de base à la phase 2 du parcours : un modèle de ML classique pour prédire le résultat d'un match.
