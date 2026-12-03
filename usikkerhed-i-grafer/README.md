# Usikkerhedsgrafer

`src.ipynb` viser simulerede og observerede værdier fra HIP i to tilfælde:

- trykniveau for terrænnært grundvand for en boring (defineret ved hjælp af `boringsid`)
- vandføring fra et beregningspunkt (defineret ved hjælp af koordinater)

## Forberedelser

Følgende trin skal kun udføres én gang (første gang, man anvender scriptet).

### 1. Hent repo

Vælg den fortrukne metode, eksempelvis `git clone`:

```bash
cd sti/til/den/mappe/hvori/hip3-tools/placeres
git clone https://github.com/Klimadatastyrelsen/hip3-tools.git
```

### 2. Token

Data hentes fra Dataforsyningens API. Din token skal angives i `token.yaml`:

```yaml
token: "din-dataforsyningen-token"
```

Kopiér `token.yaml.example`, omdøb til `token.yaml` og udskift token.

### 3. Virtuelt miljø

Scriptet køres i python (sørg for at have python installeret på din maskine, før du fortsætter). `pyproject.toml` definerer de nødvendige installationspakker.

Vælg din foretrukne metode, i denne readme-fil beskrives fremgangsmåden for [conda](https://anaconda.org/).

* **Opdater** dit `base`-miljø (`conda-pyproject-toml` muliggør installation fra en toml-fil):

```bash
conda install -c conda-forge conda-pyproject-toml
```

* **Generer** dit virtuelle miljø (navnet efter `--name` kan defineres frit):

```bash
cd sti/til/hip3-tools
conda create --name demo-env --file usikkerhed-i-grafer/pyproject.toml
```

### 4. Fjern output fra git-historikken

Scriptet anvender `jupyter-notebook`, som kan evalueres direkte i browservinduet. For at undgå at git gemmer output fra hver evaluering, kør følgende kommando:

```bash
cd sti/til/hip3-tools
conda activate demo-env
nbstripout --install
```

Ændringer i brugerinput, såsom `boringsid`, `x` og `y`, vil stadigvæk være synlige for git.

## Anvendelse

### Generelt

* **Aktiver** dit virtuelle miljø

```bash
conda activate demo-env
```

* **Start** `jupyter-notebook`

```bash
cd sti/til/hip3-tools
jupyter-notebook usikkerhed-i-grafer/usikkerhed-i-grafer.ipynb
```

* **Beregn** hver celle individuelt: tryk på `Shift` + `Enter` for at evaluere og gå videre til den næste celle.

### Specifikt for terrænnært grundvand

* Definer `boringsid` i afsnit 2.1.
* `boringsid` kan du finde i HIP:
    * gå til den historiske fane,
    * vælg målinger/terrænnært grundvand,
    * tryk på en boring,
    * i det grafvindue, der åbner, kan du se boringsid i overskriften.
* Hvis den valgte boring har flere indtag, vil de som udgangspunkt alle vises i grafen. Tryk på de enkelte navne i signaturen for at vise eller skjule de enkelte tidsserier.

### Specifikt for vandføring

* Definer koordinater i afsnit 3.1 (`x` og `y`). Format: ETRS89 / UTM zone 32N
* Koordinater kan ses i HIP.

### Test

Testfiler er placeret i mappen `tests`. Test kan eksekveres ved hjælp af `pytest` (som allerede er en del af det virtuelle miljø, som er dannet under Forberedelser).

```bash
cd sti/til/hip3-tools/usikkerhed-i-grafer
pytest
```
