def test_continents_have_countries(gql):
    data = gql("{ continents { code name countries { code } } }")
    assert len(data["continents"]) == 7
    for continent in data["continents"]:
        assert len(continent["countries"]) > 0


def test_nested_language_fields(gql):
    data = gql('{ country(code: "EG") { languages { code name } } }')
    codes = {lang["code"] for lang in data["country"]["languages"]}
    assert "ar" in codes


def test_filter_returns_exact_match(gql):
    query = """
        query ($filter: String!) {
            countries(filter: { code: { eq: $filter } }) { code }
        }
    """
    assert gql(query, {"filter": "DE"})["countries"] == [{"code": "DE"}]
