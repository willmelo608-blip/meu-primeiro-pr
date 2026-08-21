from calculadora import soma, media


def test_soma():
    assert soma(2, 3) == 5


def test_media():
    assert media([2, 4, 6]) == 4
