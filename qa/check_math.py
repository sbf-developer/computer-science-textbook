"""Verify numerical identities and worked examples used in the textbook."""

import math


def close(actual: float, expected: float, tolerance: float = 1e-12) -> None:
    assert math.isclose(
        actual, expected, rel_tol=tolerance, abs_tol=tolerance
    ), f"expected {expected}, got {actual}"


def main() -> None:
    # Chapter 1 and Chapter 5: Celsius to Fahrenheit.
    close(9 / 5 * 20 + 32, 68)
    close(9 / 5 * 0 + 32, 32)
    close(9 / 5 * 100 + 32, 212)

    # Chapter 2: binary representation and entropy.
    assert 0b1011 == 11
    assert 2**12 == 4096
    close(-sum((1 / 4) * math.log2(1 / 4) for _ in range(4)), 2)

    # Chapter 3: the one-level cache model.
    close(0.9 * 2 + 0.1 * (2 + 80), 10)

    # Chapter 7: the displayed Big-O witness is valid for n >= 1.
    for n in range(1, 101):
        assert 3 * n**2 + 4 * n + 7 <= 14 * n**2

    # Chapter 8: induction examples.
    for n in range(1, 101):
        assert sum(range(1, n + 1)) == n * (n + 1) // 2
        assert sum(2**k for k in range(n + 1)) == 2 ** (n + 1) - 1

    # Chapter 15: Bayes' rule example.
    posterior = 0.90 * 0.01 / (0.90 * 0.01 + 0.05 * 0.99)
    close(posterior, 0.15384615384615385, 1e-10)

    # Chapter 17: softmax scores [2, 1, 0].
    scores = [2.0, 1.0, 0.0]
    denominator = sum(math.exp(score) for score in scores)
    weights = [math.exp(score) / denominator for score in scores]
    for actual, expected in zip(weights, [0.6652409558, 0.2447284711, 0.0900305732]):
        close(actual, expected, 1e-9)
    close(sum(weights), 1.0)

    # Chapter 23: Little's Law worked examples.
    close(20 * 0.25, 5)
    close(50 * 0.4, 20)

    print("Mathematical checks passed.")


if __name__ == "__main__":
    main()
