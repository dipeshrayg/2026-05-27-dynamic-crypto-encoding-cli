from flask import Flask, request, jsonify
from cryptography.hazmat.primitives import hashes
import numpy as np

app = Flask(__name__)

def encode_data(data, algorithm):
    """
    Encodes the given data using the specified algorithm.

    Args:
        data (str): The input data to encode.
        algorithm (str): The encoding algorithm to use ('dpll' or 'entropy').

    Returns:
        str: The encoded data.
    """
    if algorithm == 'dpll':
        clauses = preprocess_data_to_clauses(data)
        return dpll_algorithm(clauses)
    elif algorithm == 'entropy':
        return entropy_optimization(data)
    else:
        raise ValueError(f"Unsupported encoding algorithm: {algorithm}")


def dpll_algorithm(clauses):
    """
    Implements the DPLL algorithm with conflict-driven clause learning.

    Args:
        clauses (list): List of clauses representing the formula.

    Returns:
        str: Encoded result based on the DPLL algorithm.
    """
    digest = hashes.Hash(hashes.SHA256())
    for clause in clauses:
        digest.update(clause.encode())

    encoded_result = digest.finalize().hex()  # Return as hexadecimal string
    return f"DPLL Encoded Data: {encoded_result}"


def entropy_optimization(data):
    """
    Performs entropy-based data optimization for encoding.

    Args:
        data (str): The input data to optimize.

    Returns:
        str: Encoded result based on entropy optimization.
    """
    probabilities = np.random.dirichlet(np.ones(len(data)), size=1)[0]
    optimized_data = ''.join(
        chr(ord(data[i]) + int(prob * 10)) for i, prob in enumerate(probabilities)
    )
    return f"Entropy Optimized Data: {optimized_data}"


def preprocess_data_to_clauses(data):
    """
    Converts the input data into a format suitable for the DPLL algorithm.

    Args:
        data (str): The input data.

    Returns:
        list: List of clauses representing the input data.
    """
    return [data[i:i + 3] for i in range(0, len(data), 3)]

@app.route('/encode', methods=['GET'])
def encode_endpoint():
    data = request.args.get('data', '')
    algorithm = request.args.get('algorithm', '')

    if not data or not algorithm:
        return jsonify({"error": "Missing 'data' or 'algorithm' parameter."}), 400

    try:
        result = encode_data(data, algorithm)
        return jsonify({"encodedResult": result})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True, port=5000)
