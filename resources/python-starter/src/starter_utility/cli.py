"""Example command-line application."""
import argparse

def main() -> None:
    parser = argparse.ArgumentParser(description="Starter utility")
    parser.add_argument("text", nargs="?", default="Hello, developer")
    args = parser.parse_args()
    print(args.text)

if __name__ == "__main__":
    main()
