import sys
from pathlib import Path

# Adiciona src ao path
sys.path.insert(0, str(Path(__file__).parent / "src"))

# Carrega o .env da raiz
from dotenv import load_dotenv
load_dotenv()

# Importa e executa
from jobs_linkedin.main import run

if __name__ == "__main__":
    run()