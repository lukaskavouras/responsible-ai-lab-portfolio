from pathlib import Path

def get_project_root() -> Path:
    """Επιστρέφει τη ρίζα του project (2 επίπεδα πάνω από αυτό το αρχείο)."""
    return Path(__file__).resolve().parents[2]

if __name__ == "__main__":
    print(get_project_root())