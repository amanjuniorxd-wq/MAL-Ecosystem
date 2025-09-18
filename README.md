# Mishrin AI Language (MAL) Ecosystem ⚡

The Mishrin AI Language (MAL) is a universal symbolic language designed for efficient human‑AI communication. MAL uses a compact set of symbols (emojis and ASCII tokens) to represent concepts, actions and logic, making it easy to learn for humans and cheap to parse for machines.

This repository contains the core MAL runtime and a collection of plug‑ins that extend the language into various domains such as gaming, finance, education, health, politics and science. Anyone can contribute new packs by following the provided template.

## Features

* **Core runtime:** Implements tokenization, interpretation and execution of MAL sentences. It also includes a plug‑in loader for optional packs.
* **Modular packs:** Each pack adds domain‑specific vocabulary and actions. Packs included here cover gaming, finance, education, health, politics and science.
* **Open architecture:** Packs are loaded dynamically at runtime. You can create your own by adding a Python module under `mal_ecosystem/packs/`.
* **JSON outputs:** Execution results are returned as JSON dictionaries, ready to be consumed by other systems or APIs.

## Quick Start

Assuming you have Python 3 installed:

```bash
# Navigate into the repository directory
cd mal_ecosystem

# Run the runtime in demonstration mode
python mal_runtime.py

# Example session inside Python
>>> from mal_runtime import parse_mal, interpret_to_json, execute, load_pack_module
>>> load_pack_module('finance')  # load the finance pack
{'status': "Pack 'finance' loaded"}
>>> tokens = parse_mal('🙋 invest 📈')
>>> cmd = interpret_to_json(tokens)
>>> result = execute(cmd)
>>> print(result)
{'action': 'invest', 'object': 'stocks', 'status': 'Invested in stocks'}
```

## Pack Template

To create your own MAL pack:

1. Create a new file under `mal_ecosystem/packs/`, for example `mydomain.py`.
2. Define a `LEXICON` dictionary mapping symbols to tokens.
3. Define one or more action functions that return dictionaries with keys such as `action`, `object` and `status`.
4. Define an `ACTIONS` dictionary that maps verbs to your action functions.
5. Load your pack at runtime via `load_pack_module('mydomain')`.

Example pack skeleton:

```python
# mal_ecosystem/packs/mydomain.py
LEXICON = {
    '✨': 'magic',
    '🔮': 'future',
}

def action_cast(obj=None):
    return {'action': 'cast', 'object': obj, 'status': f'Casting {obj}'}

ACTIONS = {
    'cast': action_cast,
}
```

## Contributing

We welcome contributions! To add a new pack:

1. Fork the repository on GitHub.
2. Create a module in `mal_ecosystem/packs/` following the pack template.
3. Add any necessary tests or examples.
4. Submit a pull request with a description of your pack and why it is useful.

## License

This project is licensed under the MIT License. See the `LICENSE` file for more information.
