from src.common.dataio import get_project_root

def test_root_exists():
    assert get_project_root().exists()