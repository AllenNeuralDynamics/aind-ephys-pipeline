# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'AIND Ephys Pipeline'
copyright = '2025-2026, AIND'
author = 'AIND'

version = '1.0'
release = '1.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.viewcode',
    'sphinx.ext.napoleon',
    'sphinx.ext.intersphinx',
    'sphinxcontrib.mermaid',
]

# Napoleon settings
napoleon_google_docstring = True
napoleon_numpy_docstring = True
napoleon_include_init_with_doc = False
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = True
napoleon_use_admonition_for_examples = False
napoleon_use_admonition_for_notes = False
napoleon_use_admonition_for_references = False
napoleon_use_ivar = False
napoleon_use_param = True
napoleon_use_rtype = True
napoleon_type_aliases = None

# Intersphinx settings
intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
    'numpy': ('https://numpy.org/doc/stable/', None),
    'scipy': ('https://docs.scipy.org/doc/scipy/', None),
}

templates_path = ['_templates']
exclude_patterns = []

language = 'en'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'furo'
html_static_path = ['_static']
html_favicon = "_static/favicon.ico"
html_theme_options = {
    "light_logo": "light-logo.svg",
    "dark_logo": "dark-logo.svg",
}

# -- Mermaid configuration ---------------------------------------------------
# https://github.com/mgaitan/sphinxcontrib-mermaid

# Enable zoom functionality for all mermaid diagrams
mermaid_d3_zoom = True

# Enable fullscreen modal viewing for all mermaid diagrams
mermaid_fullscreen = True

# Customize fullscreen button (optional)
mermaid_fullscreen_button_text = "⛶"
mermaid_fullscreen_button_opacity = "70"  # Percentage value (70 = 70%)

# -- Parameter editor webapp -------------------------------------------------
# Ship params_app/ with this docs version's schema and defaults. The JSONs go to
# <outdir>/pipeline/ so the app's relative "../pipeline/..." fetches work unchanged.
import shutil
from pathlib import Path

_repo_root = Path(__file__).resolve().parents[2]


def _copy_params_app(app, exception):
    if exception is not None or app.builder.format != "html":
        return
    out = Path(app.outdir)
    shutil.copytree(_repo_root / "params_app", out / "params_app", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("serve.py", "__pycache__"))
    (out / "pipeline").mkdir(exist_ok=True)
    for name in ("default_params_schema.json", "default_params.json"):
        shutil.copy2(_repo_root / "pipeline" / name, out / "pipeline" / name)


def setup(app):
    app.connect("build-finished", _copy_params_app)
