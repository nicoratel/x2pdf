# x2pdf

[![PyPI](https://img.shields.io/pypi/v/x2pdf.svg)](https://pypi.org/project/x2pdf/)

Interactive extraction of the pair distribution function (PDF, G(r)) from X-ray / electron
scattering data, through a [Streamlit](https://streamlit.io) web interface.

The calculation follows the PDFgetX3 formalism:

1. optional background (reference) subtraction: `I = Iexp - bgscale * Iref`
2. affine scaling at high Q
3. reduced structure function `F(Q) = Q (S(Q) - 1)` from `<f²>` and `<f>²`
4. polynomial background removal (`rpoly` parameter)
5. optional Lorch modification
6. sine Fourier transform → G(r)

Atomic scattering factors are computed with the Waasmaier & Kirfel coefficients
(*Acta Cryst.* (1995). A51, 416-431), tabulated in `elements_info.yaml`.

## Installation

Python ≥ 3.9 is required. Install from [PyPI](https://pypi.org/project/x2pdf/):

```bash
pip install x2pdf
```

It is recommended to use a dedicated virtual environment (`venv`, conda…):

```bash
python -m venv x2pdf-env
source x2pdf-env/bin/activate    # Windows: x2pdf-env\Scripts\activate
pip install x2pdf
```

To upgrade to the latest release:

```bash
pip install --upgrade x2pdf
```

### Development install

```bash
git clone https://github.com/nicoratel/x2pdf.git
cd x2pdf
pip install -e .
```

> The package version is derived from the git tag (`setuptools-scm`). Without a git
> repository, version `0.0.0` is used.

## Usage

```bash
x2pdf
```

This starts the Streamlit application in your browser. Additional arguments are passed
to Streamlit, for example:

```bash
x2pdf --server.port 8502
x2pdf --server.headless true
```

### "Define Sample and Reference" tab

- Enter the **wavelength** (Å) and the **unit** of the x axis of your files:
  `tth` (2θ), `q_nm` (Q in nm⁻¹) or `q_A` (Q in Å⁻¹).
- Upload the **sample** file and, optionally, the **reference** file
  (background: capillary, sample holder…).
- File format: two-column text file (x axis, intensity), readable by `numpy.loadtxt`.

### "Extract xPDF" tab

- Enter the **chemical composition** (e.g. `Au`, `NaCl`, `Au3Cu`).
- Choose `rmin`, `rmax`, `rstep` and, optionally, a sample name.
- Adjust the parameters with the sliders: `bgscale`, `qmin`, `qmax`, `qmaxinst`, `rpoly`, Lorch.
- With a reference file, the **Optimize bgscale** button finds the `bgscale` that maximises
  a PDF peak (position and tolerance are adjustable).
- **Download PDF Results** downloads the result as a `.gr` file
  (`<sample_name>.gr`, or `xPDF_results.gr` by default).

## Library usage

```python
from x2pdf.utilities import read_file
from x2pdf.pdf_extraction import compute_xPDF

q, I = read_file("sample.xy", wavelength=0.71, unit="tth")
```

See the `compute_xPDF` docstring for the full list of parameters.

## Project layout

```
src/x2pdf/
├── cli.py             # `x2pdf` entry point
├── I2PDF.py           # Streamlit application
├── pdf_extraction.py  # PDF calculation
├── compute_f0.py      # atomic scattering factors
├── utilities.py       # file reading, 2θ / Q conversions
└── elements_info.yaml # Waasmaier & Kirfel coefficients
```

## Author

Nicolas Ratel-Ramond
