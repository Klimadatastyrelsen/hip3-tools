from pathlib import Path

import usikkerhed_funktioner as uf

ROOT = Path(__file__).resolve().parents[1]


def test_hent_data_fra_api_for_boring():
    url, params = uf.forbered_api(boringsid="1.441", indtag=1)
    result = uf.hent_data_fra_API(url, params, uf.hent_token(ROOT))

    assert isinstance(result, dict)
    data = result["data"]
    assert data
    linje = data[0]
    assert linje["boringsid"] == "1.441_1"
    assert "observationsdato" in linje
    assert "observerettrykniveau" in linje
    assert "simulerettrykniveau" in linje


def test_hent_data_fra_api_for_vandfoering():
    url, params = uf.forbered_api(x=524346, y=6287917)
    result = uf.hent_data_fra_API(url, params, uf.hent_token(ROOT))

    print(result["observationer"][0].keys())

    assert result["observationer"]
    assert result["simulationer"]
    assert {"dato", "vandfoering"} <= result["observationer"][0].keys()
    assert {"dato", "vandfoering"} <= result["simulationer"][0].keys()
    assert "navn" in result["beregningspunkt"]
    assert result["stationer"]


def test_hent_data_fra_api_returnerer_none_ved_ukendt_sti(capsys):
    url = "https://api.dataforsyningen.dk/rest/hydro_model/v1.0/findes-ikke"
    result = uf.hent_data_fra_API(url, {}, uf.hent_token(ROOT))

    assert result is None
    output = capsys.readouterr().out
    assert "Fejl 404" in output
    assert url in output
    assert "Not Found" in output
