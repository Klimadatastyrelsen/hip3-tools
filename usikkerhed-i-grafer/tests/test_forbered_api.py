import usikkerhed_funktioner as uf

TRYKNIVEAU_URL = (
    "https://api.dataforsyningen.dk/rest/hydro_model/v1.0/trykniveauobservationer"
)
VANDFOERING_URL = (
    "https://api.dataforsyningen.dk/rest/hydro_model/v1.0/vandfoeringer/100m/stationer"
)


def test_forbered_api_for_boring():
    url, params = uf.forbered_api(boringsid="1.441", indtag=2)

    assert url == TRYKNIVEAU_URL
    assert params == {"boringsid": "1.441_2"}


def test_forbered_api_boring_har_forrang_for_koordinater():
    url, params = uf.forbered_api(x=524346, y=6287917, boringsid="114.1646", indtag=1)

    assert url == TRYKNIVEAU_URL
    assert params == {"boringsid": "114.1646_1"}
    assert "punkt" not in params


def test_forbered_api_for_koordinater():
    url, params = uf.forbered_api(x=524346, y=6287917)

    assert url == VANDFOERING_URL
    assert params == {"punkt": "POINT(524346 6287917)"}
