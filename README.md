# Python Scripts Collection

This is my collection of useful Python scripts for various tasks.

## Scripts

- `generate-qrcode.py`: Generates a QR code from a given URL or text.

## How to run the scripts

1. [Install `uv`](https://docs.astral.sh/uv/getting-started/installation/) and then [install Python using `uv`](https://docs.astral.sh/uv/guides/install-python/), note that your Python version should be 3.13 or higher.
2. Clone this repository:
    ```bash
    git clone https://github.com/ZureTz/python-scripts
    cd python-scripts
    ```
3. Run `uv sync` to install dependencies.
4. Rename `config.example.toml` to `config.toml` and modify it as needed.
5. Run the desired script using Python. For example:
    ```bash
    uv run generate-qrcode.py --input='https://example.com'
    ```
