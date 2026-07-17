"""Run or compile every executable example shipped with the textbook."""

from pathlib import Path
import hashlib
import os
import sqlite3
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT / "code"


def run_python(name: str) -> str:
    result = subprocess.run(
        [sys.executable, str(CODE / name)],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def test_python() -> None:
    expected = {
        "basics.py": "Temperature: 68.0",
        "control_flow.py": "-2 negative\n0 zero\n3 positive",
        "structures.py": "Ada 11.0\nGrace 10.33",
        "algorithms.py": "4\nNone",
        "recursion.py": "120",
        "paradigms.py": "[1, 4, 9]\n25",
        "concurrency.py": "[2, 4, 6, 8]",
        "ml_linear.py": "2.0 1.0",
        "attention.py": "[0.665, 0.245, 0.09]",
        "data_pipeline.py": "2 75",
        "types_example.py": "4.0",
        "project_task_tracker.py": "1: read chapter (pending)\n2: run tests (pending)\n1: read chapter (done)\n2: run tests (pending)",
    }
    for name, want in expected.items():
        got = run_python(name)
        assert got == want, f"{name}: expected {want!r}, got {got!r}"

    crypto = run_python("crypto_demo.py").splitlines()
    assert crypto[0].startswith("SHA-256: ")
    assert crypto[1] == "HMAC hex length: 64"
    assert crypto[2] == "HMAC verifies: True"
    assert len(crypto[0].split(": ", 1)[1]) == 64


def test_sql() -> None:
    connection = sqlite3.connect(":memory:")
    script = (CODE / "db_queries.sql").read_text()
    rows = connection.executescript(script)
    result = connection.execute(
        "SELECT title FROM books WHERE available = 1 ORDER BY year DESC"
    ).fetchall()
    assert result == [("Algorithms",), ("Databases",)]
    connection.close()


def test_c() -> None:
    with tempfile.TemporaryDirectory() as directory:
        binary = Path(directory) / "c_memory"
        subprocess.run(
            ["gcc", "-std=c17", "-Wall", "-Wextra", "-Werror", str(CODE / "c_memory.c"), "-o", str(binary)],
            check=True,
            capture_output=True,
            text=True,
        )
        result = subprocess.run([str(binary)], check=True, capture_output=True, text=True)
        assert result.stdout.strip() == "value=42\nsame value through pointer=42"


def test_javascript() -> None:
    result = subprocess.run(
        ["node", str(CODE / "web_url.js")], check=True, capture_output=True, text=True
    )
    assert result.stdout.strip() == "https:\nexample.org\nnetworks"


if __name__ == "__main__":
    test_python()
    test_sql()
    test_c()
    test_javascript()
    print("All code examples passed.")
