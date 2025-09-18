"""
MAL Plug‑in Package
===================

This package contains optional plug‑ins for the Mishrin AI Language (MAL).
Each module defines a ``LEXICON`` dictionary mapping symbols to words, and
an ``ACTIONS`` dictionary mapping verbs to callable action functions.

To load a plug‑in at runtime, call ``load_pack_module('<packname>')`` from
``mal_runtime``. The module will be imported and its lexicon and actions
will be merged into the active runtime state.
"""
