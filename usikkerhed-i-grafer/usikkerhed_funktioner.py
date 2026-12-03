import requests
import plotly.graph_objects as go
import math
from pathlib import Path
import yaml


def hent_token(sti_til_yaml='.'):
    konfig_sti = sti_til_yaml / Path("token.yaml")
    with konfig_sti.open(encoding="utf-8") as konfig_fil:
        konfig = yaml.safe_load(konfig_fil)
    token = konfig["token"]
    return token


def forbered_api(x=None, y=None, boringsid=None, indtag=None):
    geometri = f"POINT({x} {y})"
    if boringsid is not None:
        url = "https://api.dataforsyningen.dk/rest/hydro_model/v1.0/trykniveauobservationer"
        param ={
            "boringsid": boringsid.strip() + '_' + str(indtag)
        }
    else:
        url = "https://api.dataforsyningen.dk/rest/hydro_model/v1.0/vandfoeringer/100m/stationer"
        param ={
            "punkt": geometri
        }
    return url, param


def hent_data_fra_API(url, url_param, url_token):

    respons = requests.get(
        url,
        params={**url_param, "token": url_token},
        timeout=60,
    )
    if respons.status_code >= 400:
        print(f"Fejl {respons.status_code} på API: {url}. Fejlen er: {respons.reason}.")
        resultater = None
    else:
        respons.raise_for_status()
        resultater = respons.json()
    return resultater


def forbered_grafinput_grundvand(resultater, boringsid):

    datoer = [linje["observationsdato"] for linje in resultater["data"]]
    obs = [linje['observerettrykniveau'] for linje in resultater["data"]]
    sim = [linje['simulerettrykniveau'] for linje in resultater["data"]]

    observationer = {'dato': datoer, 'y': obs}
    simulationer = {'dato': datoer, 'y': sim}

    observationsdybde = resultater['data'][0]['observationsdybde']

    graf_titel = f"Trykniveau, boringsid: {boringsid.strip()}"
    y_titel = "trykniveau (m)"

    meta = {
        'titel': graf_titel,
        'y-titel': y_titel
    }

    return observationer, simulationer, observationsdybde, meta


def forbered_grafinput_vandfoering(resultater):
    if resultater is None:
        return None, None, None, None

    datoer_obs = list()
    obs = list()

    for linje in resultater['observationer']:
        try:
            obs.append(linje['vandfoering'])
        except KeyError:
            continue
        datoer_obs.append(linje['dato'])

    observationer = {
        'dato': datoer_obs,
        'y': obs
    }

    datoer_sim = list()
    sim = list()

    for linje in resultater['simulationer']:
        try:
            sim.append(linje['vandfoering'])
        except KeyError:
            continue
        datoer_sim.append(linje['dato'])

    simulationer = {
        'dato': datoer_sim,
        'y': sim
    }

    meta = {
        'titel': "Vandføring",
        'y-titel': "vandføring (m3/s)"
    }

    beregningspunkt = resultater["beregningspunkt"]
    station = resultater['stationer'][0]

    lokaliteter = {
        'beregningspunkt': beregningspunkt,
        'station': station
    }

    return observationer, simulationer, meta, lokaliteter


def forbered_tidsserier(alle_tidsserier):

    graf_tidsserier = list()
    obs_farver = ["hsl(26,80%,56%)", "hsl(4, 72%, 40%)", "hsl(46, 82%, 40%)"]
    sim_farver = ["hsl(186,100%,22%)", "hsl(205, 100%, 14%)", "hsl(186, 100%, 50%)"]
    symbol_typer = ["circle", "circle-open", "square"]
    for no, tidsserier in alle_tidsserier.items():
        observationer = tidsserier['obs']
        simulationer = tidsserier['sim']
        try:
            observationsdybde = tidsserier['dybde']
            signatur_suffiks = f" {no}/{observationsdybde}m"
        except KeyError:
            signatur_suffiks = ""

        if observationer is None:
            continue
            
        graf_tidsserier.append(go.Scatter(
            x=observationer['dato'],
            y=observationer['y'],
            mode="lines+markers",
            line={"width": 0.7, "color": obs_farver[no%3-1]},
            marker={"color": obs_farver[no%3-1], 'symbol': symbol_typer[math.ceil(no/3)-1]},
            # farver: (no%3-1) returnerer 0, 1, 2, 0, 1, 2, 0, 1, 2
            # markører: math.ceil(no/3)-1 returnerer 0, 0, 0, 1, 1, 1, 2, 2, 2
            # dermed kan man sammensætte alle farver og markører på 9 unikke måder.
            name=f'observeret {signatur_suffiks}',
            ))
        graf_tidsserier.append(go.Scatter(
            x=simulationer['dato'],
            y=simulationer['y'],
            mode="lines+markers",
            line={"width": 0.7, "color": sim_farver[no%3-1]},
            marker={"color": sim_farver[no%3-1], 'symbol': symbol_typer[math.ceil(no/3)-1]},
            name=f'simuleret   {signatur_suffiks}',
        ))
    return graf_tidsserier


def plot_usikkerheder(tidsserier, meta):
    if meta is None:
        print('Ingen tidsserie fundet, vælg et andet punkt.')
        return
    xakse_format = "%Y-%m-%d"
    fig = go.Figure(
        data = tidsserier
    )

    fig.update_layout(
        title=meta['titel'],
        autosize=True,
        height=700,
        margin={"l": 70, "r": 30, "t": 70, "b": 10},
        legend={
            "orientation": "h",
            "yanchor": "bottom",
            "y": 0,
            "xanchor": "left",
            "x": 0,
            "xref": "container",
            "yref": "container",
            "font": {"size": 11},
            "itemsizing": "constant",
            "itemwidth": 30,
            "entrywidth": 170,
            "entrywidthmode": "pixels",
            "maxheight": 120,
        },
    )
    fig.update_xaxes(
        title="dato",
        tickformat=xakse_format,
        hoverformat=xakse_format,
        automargin=True,
    )
    fig.update_yaxes(
        title=meta['y-titel'],
        automargin=True,
    )
    fig.show()


def forbered_xy(wkt_geom):
    x, y = ((wkt_geom.split('(')[1]).split(')')[0]).split(' ')
    return float(x), float(y)


def bonus_qpunkt_afstand(lokaliteter):
    beregningspunkt = lokaliteter['beregningspunkt']
    x_sim, y_sim = forbered_xy(beregningspunkt['geometri'])

    qpunkt = lokaliteter['station']
    x_obs, y_obs = forbered_xy(qpunkt['geometri'])

    x, y = lokaliteter['input']

    afstand_sim_xy = math.ceil(math.hypot(x_sim - x, y_sim - y))
    afstand_obs_xy = math.ceil(math.hypot(x_obs - x, y_obs - y))
    afstand_sim_obs = math.ceil(math.hypot(x_obs - x_sim, y_obs - y_sim))

    print(f"Beregningspunkt: {beregningspunkt['navn']}")
    print(f"Q-punkt: {qpunkt['id']}")
    print(f"Afstand til input-koordinater ({x}, {y}) fra:")
    print(f"     beregningspunktet: {afstand_sim_xy}m")
    print(f"     Q-punktet: {afstand_obs_xy}m")
    print(f"Afstand mellem beregningspunktet og Q-punktet: {afstand_sim_obs}m")