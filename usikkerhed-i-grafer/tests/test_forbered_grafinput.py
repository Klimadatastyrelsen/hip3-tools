import pytest

import usikkerhed_funktioner as uf


def _grundvand():
    return {
        "data": [
            {
                "observationsdato": "2020-01-01",
                "observerettrykniveau": 1.5,
                "simulerettrykniveau": 1.2,
                "observationsdybde": 3.0,
            },
            {
                "observationsdato": "2020-01-02",
                "observerettrykniveau": 1.6,
                "simulerettrykniveau": 1.3,
                "observationsdybde": 9.0,
            },
        ]
    }


def test_forbered_grafinput_grundvand():
    observationer, simulationer, dybde, meta = uf.forbered_grafinput_grundvand(
        _grundvand(), "1.441"
    )

    assert observationer == {"dato": ["2020-01-01", "2020-01-02"], "y": [1.5, 1.6]}
    assert simulationer == {"dato": ["2020-01-01", "2020-01-02"], "y": [1.2, 1.3]}
    assert dybde == 3.0
    assert meta == {"titel": "Trykniveau, boringsid: 1.441", "y-titel": "trykniveau (m)"}


def test_forbered_grafinput_vandfoering_springer_manglende_vaerdier_over():
    resultater = {
        "observationer": [
            {"dato": "2020-01-01", "vandfoering": 0.2},
            {"dato": "2020-01-02"},
            {"dato": "2020-01-03", "vandfoering": 0.0},
        ],
        "simulationer": [
            {"dato": "2020-01-01", "vandfoering": 0.1},
            {"dato": "2020-01-04"},
        ],
        "beregningspunkt": {"navn": "BP", "geometri": "POINT(1 2)"},
        "stationer": [
            {"id": "Q1", "geometri": "POINT(3 4)"},
            {"id": "Q2", "geometri": "POINT(5 6)"},
        ],
    }

    observationer, simulationer, meta, lokaliteter = uf.forbered_grafinput_vandfoering(
        resultater
    )

    assert observationer == {"dato": ["2020-01-01", "2020-01-03"], "y": [0.2, 0.0]}
    assert simulationer == {"dato": ["2020-01-01"], "y": [0.1]}
    assert meta == {"titel": "Vandføring", "y-titel": "vandføring (m3/s)"}
    assert lokaliteter["beregningspunkt"]["navn"] == "BP"
    assert lokaliteter["station"]["id"] == "Q1"
