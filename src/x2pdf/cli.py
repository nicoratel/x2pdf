"""Command-line entry point: ``x2pdf`` launches the Streamlit interface."""
import sys
from pathlib import Path

from streamlit.web import cli as stcli


def main():
    app = Path(__file__).parent / "I2PDF.py"
    sys.argv = ["streamlit", "run", str(app), *sys.argv[1:]]
    sys.exit(stcli.main())


if __name__ == "__main__":
    main()
