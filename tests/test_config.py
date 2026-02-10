from app.config import settings


def test_settings_exist():
    assert settings is not None
    assert hasattr(settings, 'database_url')
    assert hasattr(settings, 'base_url')


def test_settings_values():
    """Тест значений настроек"""
    assert settings.database_url is not None
    assert settings.base_url is not None


def test_settings_types():
    """Тест типов настроек"""
    assert isinstance(settings.database_url, str)
    assert isinstance(settings.base_url, str)