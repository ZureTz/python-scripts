import os
import tomllib
import argparse
import qrcode
from datetime import datetime


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert input strings to QR codes")
    parser.add_argument(
        "--input",
        type=str,
        required=True,
        help="Input string to be converted to a QR code",
    )
    parser.add_argument(
        "--config",
        type=str,
        required=False,
        default="config.toml",
        help="Path to the configuration file (optional, default: config.toml)",
    )
    return parser.parse_args()


def load_config(file_path: str) -> dict:
    with open(file_path, "rb") as file:
        config = tomllib.load(file)
        return config


def main():
    # Parse command-line arguments
    args = parse_args()
    # Load configuration from config.example.toml
    config = load_config(args.config)
    print("Configuration loaded: {}".format(config))

    # Convert input string to QR code
    image = qrcode.make(args.input)
    
    # Get output path from configuration
    file_save_directory = config["qrcode"]["output_path"]
    # Save the QR code image using 2004-06-27 format current time as filename
    current_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Join directory and filename
    file_save_path = os.path.join(file_save_directory, current_time) + ".png"

    # Ensure output directory exists
    os.makedirs(file_save_directory, exist_ok=True)

    # Open the target file in binary mode and save the image (satisfies type checker expecting a binary stream)
    with open(file_save_path, "wb") as f:
        image.save(f, kind="png")
    print("QR code saved to: {}".format(file_save_path))


if __name__ == "__main__":
    main()
