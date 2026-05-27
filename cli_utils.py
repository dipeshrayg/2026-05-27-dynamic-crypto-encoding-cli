import argparse


def parse_args():
    """
    Parses command-line arguments for the CLI tool.

    Returns:
        argparse.Namespace: Parsed arguments including input data and selected algorithm.
    """
    parser = argparse.ArgumentParser(
        description="Dynamic Crypto Encoding CLI Tool: Transform data using innovative cryptographic algorithms."
    )
    parser.add_argument(
        'data',
        type=str,
        help="The data string to encode."
    )
    parser.add_argument(
        '-a', '--algorithm',
        type=str,
        choices=['dpll', 'entropy'],
        default='dpll',
        help="The encoding algorithm to use (default: dpll)."
    )

    return parser.parse_args()


def format_output(data):
    """
    Formats the output data for display in the terminal.

    Args:
        data (str): Encoded data to format.

    Returns:
        str: Formatted output string for display.
    """
    formatted_data = f"\n=== Encoded Output ===\n{data}\n====================\n"
    return formatted_data

# Example of how these functions can be used
if __name__ == "__main__":
    args = parse_args()
    print("Input Data:", args.data)
    print("Selected Algorithm:", args.algorithm)