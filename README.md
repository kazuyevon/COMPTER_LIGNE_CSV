# Compteur de Lignes CSV

Un script Python simple qui compte le nombre de lignes dans tous les fichiers CSV présents dans le répertoire courant.

## Description

Ce script parcourt automatiquement tous les fichiers avec l'extension `.csv` dans le répertoire où il est exécuté, compte le nombre de lignes dans chacun d'eux, et affiche :
- Le nombre de lignes pour chaque fichier CSV
- Le nombre total de fichiers CSV trouvés
- Le nombre total de lignes (y compris les en-têtes)
- Le nombre total de lignes de données (sans les en-têtes, en supposant un en-tête par fichier)

## Prérequis

- Python 3.x
- Aucune dépendance externe requise (utilise uniquement les modules standard `csv` et `os`)

## Installation

Aucune installation n'est nécessaire. Il suffit d'avoir Python installé sur votre système.

## Utilisation

1. Placez le script `compte.py` dans le répertoire contenant vos fichiers CSV, ou
2. Naviguez vers le répertoire contenant vos fichiers CSV et exécutez :

```bash
python compte.py
```

Le script analysera automatiquement tous les fichiers `.csv` du répertoire courant et affichera les résultats.

## Exemple de sortie

```
Le fichier donnees1.csv contient 150 lignes.
Le fichier donnees2.csv contient 203 lignes.
Le fichier donnees3.csv contient 87 lignes.
Total de fichier : 3
Total de ligne : 440 lignes sans les en-têtes 437
Appuyez sur Entrée pour fermer la console...
```

## Fonctionnalités

- **Comptage automatique** : Détecte et analyse automatiquement tous les fichiers CSV
- **Rapport détaillé** : Affiche le nombre de lignes pour chaque fichier individuellement
- **Statistiques globales** : Calcule et affiche le total de fichiers et de lignes
- **Exclusion des en-têtes** : Calcule le nombre de lignes de données (en excluant les en-têtes)

## Structure du code

- `count_csv_lines(file_path)` : Fonction qui compte les lignes d'un fichier CSV donné
- Script principal : Parcourt le répertoire, identifie les fichiers CSV, et génère les statistiques

## Notes

- Le script compte toutes les lignes, y compris les en-têtes
- Le calcul des lignes sans en-têtes suppose qu'il y a exactement un en-tête par fichier CSV
- Le script ne parcourt que le répertoire courant (pas les sous-répertoires)
- Les fichiers CSV sont traités avec l'encodage par défaut du système

## Auteur

Créé pour faciliter le comptage de lignes dans des fichiers CSV.
