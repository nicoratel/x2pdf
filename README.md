# x2pdf

Extraction interactive de la fonction de distribution de paires (PDF, G(r)) à partir de
données de diffusion des rayons X / électrons, via une interface web [Streamlit](https://streamlit.io).

Le calcul suit le formalisme de PDFgetX3 :

1. soustraction optionnelle d'un fond (référence) : `I = Iexp - bgscale * Iref`
2. mise à l'échelle affine à grand Q
3. fonction de structure réduite `F(Q) = Q (S(Q) - 1)` à partir de `<f²>` et `<f>²`
4. suppression du fond polynomial (paramètre `rpoly`)
5. modification de Lorch optionnelle
6. transformée de Fourier en sinus → G(r)

Les facteurs de diffusion atomiques sont calculés avec les coefficients de
Waasmaier & Kirfel (*Acta Cryst.* (1995). A51, 416-431), tabulés dans `elements_info.yaml`.

## Installation

Python ≥ 3.9 requis.

```bash
git clone <url-du-depot>
cd x2pdf
pip install -e .
```

> La version du paquet est déduite du tag git (`setuptools-scm`). Sans dépôt git,
> la version `0.0.0` est utilisée.

## Utilisation

```bash
x2pdf
```

Cette commande lance l'application Streamlit dans le navigateur. Les arguments
supplémentaires sont transmis à Streamlit, par exemple :

```bash
x2pdf --server.port 8502
x2pdf --server.headless true
```

### Onglet « Define Sample and Reference »

- Renseigner la **longueur d'onde** (Å) et l'**unité** de l'axe des abscisses des fichiers :
  `tth` (2θ), `q_nm` (Q en nm⁻¹) ou `q_A` (Q en Å⁻¹).
- Charger le fichier de l'**échantillon** et, optionnellement, celui de la **référence**
  (fond : capillaire, porte-échantillon…).
- Format des fichiers : texte à deux colonnes (abscisse, intensité), lisible par `numpy.loadtxt`.

### Onglet « Extract xPDF »

- Saisir la **composition chimique** (ex. `Au`, `NaCl`, `Au3Cu`).
- Choisir `rmin`, `rmax`, `rstep` et, éventuellement, un nom d'échantillon.
- Ajuster les paramètres avec les curseurs : `bgscale`, `qmin`, `qmax`, `qmaxinst`, `rpoly`, Lorch.
- Avec une référence, le bouton **Optimize bgscale** cherche le `bgscale` qui maximise un pic
  de la PDF (position et tolérance réglables).
- **Download PDF Results** télécharge le résultat au format `.gr`
  (`<nom_échantillon>.gr`, ou `xPDF_results.gr` par défaut).

## Utilisation en bibliothèque

```python
from x2pdf.utilities import read_file
from x2pdf.pdf_extraction import compute_xPDF

q, I = read_file("echantillon.xy", wavelength=0.71, unit="tth")
```

Voir la docstring de `compute_xPDF` pour la liste complète des paramètres.

## Structure

```
src/x2pdf/
├── cli.py             # point d'entrée `x2pdf`
├── I2PDF.py           # application Streamlit
├── pdf_extraction.py  # calcul de la PDF
├── compute_f0.py      # facteurs de diffusion atomiques
├── utilities.py       # lecture des fichiers, conversions 2θ / Q
└── elements_info.yaml # coefficients de Waasmaier & Kirfel
```

## Auteur

Nicolas Ratel-Ramond
