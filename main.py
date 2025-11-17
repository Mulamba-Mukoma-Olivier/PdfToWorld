import sys
import subprocess

def run_tests():
    print("Lancement des tests avant démarrage de l'application...")

    result = subprocess.run(
        [sys.executable, "-m", "pytest", "test.py"],
        capture_output=True,
        text=True
    )

    print(result.stdout)
    print(result.stderr)

    if result.returncode != 0:
        print("Tests échoués ! L'application ne sera pas lancée.")
        return False

    print("Tous les tests ont réussi ! Lancement de l'application...")
    return True

def run_app():
    subprocess.run([sys.executable, "app.py"])

if __name__ == "__main__":
    if run_tests():
        run_app()
