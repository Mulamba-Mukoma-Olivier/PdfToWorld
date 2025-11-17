import os
import pytest

# Exemple de test : vérifier que app.py existe
def test_app_file_exists():
    assert os.path.exists("app.py"), "Le fichier app.py est introuvable !"

# Exemple : vérifier que le fichier n’est pas vide
def test_app_not_empty():
    assert os.path.getsize("app.py") > 10, "Le fichier app.py semble vide !"
