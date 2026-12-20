from trashpr import slug


def test_slug() -> None:
    assert slug("Hello World") == "hello-world"
