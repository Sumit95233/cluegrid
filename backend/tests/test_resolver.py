from app.knowledge.resolver import similar


def test_resolver_similarity():
    assert similar("Rajesh Verma", "Rajesh Verma") == 1.0
