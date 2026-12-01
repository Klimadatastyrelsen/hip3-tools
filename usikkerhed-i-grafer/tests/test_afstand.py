import usikkerhed_funktioner as uf


def test_forbered_xy():
    assert uf.forbered_xy("POINT(524346.5 6287917.25)") == (524346.5, 6287917.25)


def test_bonus_qpunkt_afstand(capsys):
    lokaliteter = {
        "beregningspunkt": {"navn": "Lille Vejle Å", "geometri": "POINT(1.1 0)"},
        "station": {"id": "420", "geometri": "POINT(0 2.2)"},
        "input": [0, 0],
    }

    uf.bonus_qpunkt_afstand(lokaliteter)

    output = capsys.readouterr().out
    assert "Beregningspunkt: Lille Vejle Å" in output
    assert "Q-punkt: 420" in output
    assert "Afstand til input-koordinater (0, 0) fra:" in output
    assert "beregningspunktet: 2m" in output
    assert "Q-punktet: 3m" in output
    assert "Afstand mellem beregningspunktet og Q-punktet: 3m" in output
