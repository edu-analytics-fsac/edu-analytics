"""Calcul du taux de réussite des étudiants (EduAnalytics)."""
import pandas as pd # type: ignore

def calculate_pass_rate(df: pd.DataFrame, column: str = "grade") -> float:
    """Cal
    cule le pourcentage d'étudiants ayant une note >= 10/20.

    Les notes manquantes, non numériques ou hors de l'intervalle [0, 20] sont ignorées.
    Si aucune note valide n'est trouvée, la fonction retourne 0.0.
    Le résultat est arrondi à 2 décimales.

    Args:
        df: DataFrame pandas contenant les notes.
        column: Nom de la colonne contenant les notes (par défaut 'grade').

    Returns:
        float: Le taux de réussite en pourcentage.

    Raises:
        TypeError: Si l'entrée n'est pas un DataFrame.
        ValueError: Si la colonne spécifiée est introuvable.
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Un DataFrame pandas est attendu.")

    if column not in df.columns:
        raise ValueError(f"Colonne '{column}' introuvable dans le DataFrame.")

    # 1. Convertir en numérique, forcer les erreurs en NaN (ignore le texte)
    grades = pd.to_numeric(df[column], errors="coerce")

    # 2. Filtrer pour ne garder que les notes valides (entre 0 et 20)
    valid_grades = grades.dropna()
    valid_grades = valid_grades[(valid_grades >= 0) & (valid_grades <= 20)]

    # 3. Gérer le cas sans note valide
    if valid_grades.empty:
        return 0.0

    # 4. Calculer le taux de réussite (notes >= 10)
    passed = (valid_grades >= 10).sum()
    total = len(valid_grades)
    
    rate = (passed / total) * 100

    # 5. Retourner arrondi à 2 décimales
    return round(float(rate), 2)