# cat‑fact‑cli

A **tiny** CLI utility that fetches and displays a random cat fact.

## Features
- One‑liner installation (`pip install -r requirements.txt` – but actually no deps).
- Instant output, perfect for demos, scripts, or a quick laugh.
- Zero configuration, just run.

## Usage
```bash
python cat_fact_cli.py
```
The script will print a fun fact about cats.

## How it works
It calls the public API `https://catfact.ninja/fact`, parses the JSON response, and prints the `fact` field.

## License
MIT – see the `LICENSE` file (included in the repo).