from src.app.main import app


def test_title():
    assert app.title == 'AI API Contract Governance Studio'
