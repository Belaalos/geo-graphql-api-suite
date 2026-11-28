def test_countries_query_returns_list(gql):
    data = gql("{ countries { code name } }")
    assert len(data["countries"]) > 200
    codes = {c["code"] for c in data["countries"]}
    assert "EG" in codes


def test_country_by_code_with_variable(gql):
    query = """
        query ($code: ID!) {
            country(code: $code) { code name capital currency }
        }
    """
    country = gql(query, {"code": "EG"})["country"]
    assert country["name"] == "Egypt"
    assert country["capital"] == "Cairo"
    assert country["currency"] == "EGP"


def test_unknown_country_code_is_null(gql):
    query = "query ($code: ID!) { country(code: $code) { name } }"
    assert gql(query, {"code": "XX"})["country"] is None
