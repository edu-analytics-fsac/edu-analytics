"""Tests unitaires pour le calcul du taux de réussite."""
import pandas as pd # type: ignore
import pytest # type: ignore

# Ajustez l'import selon la structure de votre projet (ex: from src.pass_rate import ...)
from pass_rate import calculate_pass_rate 

def test_calculate_pass_rate_normal():
    """Test avec des notes valides normales."""
    df = pd.DataFrame({"grade": [10, 12, 8, 15, 5]})
    # 3 réussites sur 5 notes valides = 60.0%
    assert calculate_pass_rate(df) == 60.0

def test_calculate_pass_rate_rounding():
    """Test de l'arrondi à 2 décimales."""
    df = pd.DataFrame({"grade": [10, 8, 8]})
    # 1 réussite sur 3 = 33.333...% -> 33.33%
    assert calculate_pass_rate(df) == 33.33

def test_ignore_invalid_grades():
    """Les notes hors 0-20, manquantes ou non numériques doivent être ignorées."""
    # -5 et 25 sont hors limites, "abc" et None sont non valides
    df = pd.DataFrame({"grade": [10, -5, 25, "abc", None, 12]})
    # 2 réussites sur 2 notes valides (10 et 12) = 100.0%
    assert calculate_pass_rate(df) == 100.0

def test_no_valid_grades():
    """Test du cas limite sans aucune note valide."""
    df = pd.DataFrame({"grade": [None, "abc", -5, 25]})
    assert calculate_pass_rate(df) == 0.0

def test_empty_dataframe():
    """Test avec un DataFrame vide."""
    df = pd.DataFrame({"grade": []})
    assert calculate_pass_rate(df) == 0.0

def test_missing_column():
    """Test de la gestion d'une colonne manquante."""
    df = pd.DataFrame({"autre_colonne": [10, 12]})
    with pytest.raises(ValueError):
        calculate_pass_rate(df)

       
@pytest.mark.parametrize("invalid_input", [
    [10, 12, 15],
    "hello",
    123,
    None,
    (10, 12, 15),
    pd.Series([10, 12, 15])
])
def test_calculate_pass_rate_invalid_input(invalid_input):
    """Vérifie que TypeError est levée pour une entrée invalide."""
    with pytest.raises(TypeError):
        calculate_pass_rate(invalid_input)
