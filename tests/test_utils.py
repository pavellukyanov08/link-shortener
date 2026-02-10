from app.utils import generate_unique_code


def test_generate_code_default():
    """Тест генерации кода с параметрами по умолчанию"""
    code = generate_unique_code()
    assert len(code) == 6
    assert code.isalnum()


def test_generate_code_custom_length():
    """Тест генерации кода с кастомной длиной"""
    code = generate_unique_code(10)
    assert len(code) == 10
    assert code.isalnum()


def test_generate_code_uniqueness():
    """Тест уникальности генерируемых кодов"""
    codes = [generate_unique_code() for _ in range(100)]
    # Большинство кодов должны быть уникальными
    unique_codes = set(codes)
    assert len(unique_codes) > 90


def test_generate_code_characters():
    """Тест что код содержит только допустимые символы"""
    import string
    allowed = set(string.ascii_letters + string.digits)
    
    for _ in range(10):
        code = generate_unique_code()
        assert set(code).issubset(allowed)