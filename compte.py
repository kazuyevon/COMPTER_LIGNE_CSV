"""
Script pour compter le nombre de lignes dans tous les fichiers CSV
du répertoire courant.
"""

import csv
import os


def count_csv_lines(file_path):
    """
    Compte le nombre de lignes dans un fichier CSV.
    
    Args:
        file_path (str): Chemin vers le fichier CSV à analyser
        
    Returns:
        int: Nombre total de lignes dans le fichier (y compris l'en-tête)
    """
    # Ouvre le fichier en mode lecture avec gestion automatique de la fermeture
    with open(file_path, 'r', newline='') as file:
        # Crée un lecteur CSV pour parser le fichier
        reader = csv.reader(file)
        # Compte toutes les lignes en utilisant une génératrice
        line_count = sum(1 for row in reader)
    return line_count


# Initialisation des compteurs
count_total = 0  # Compteur total de lignes dans tous les fichiers CSV

# Récupère le répertoire de travail actuel
current_directory = os.getcwd()

# Liste tous les fichiers CSV dans le répertoire courant
csv_files = [file for file in os.listdir(current_directory) if file.endswith('.csv')]

# Compteur du nombre de fichiers CSV trouvés
count_file = 0

# Parcourt chaque fichier CSV trouvé
for file in csv_files:
    count_file += 1
    # Construit le chemin complet vers le fichier
    file_path = os.path.join(current_directory, file)
    # Compte les lignes du fichier actuel
    line_count = count_csv_lines(file_path)
    # Affiche le résultat pour ce fichier
    print(f"Le fichier {file} contient {line_count} lignes.")
    # Ajoute le nombre de lignes au total
    count_total += line_count

# Affiche les statistiques finales
print(f"Total de fichier : {count_file}")
# Affiche le total de lignes et le total sans les en-têtes (en supposant 1 en-tête par fichier)
print(f"Total de ligne : {count_total} lignes sans les en-têtes {count_total-count_file}")

# Attend que l'utilisateur appuie sur Entrée avant de fermer la console
input("Appuyez sur Entrée pour fermer la console...")



