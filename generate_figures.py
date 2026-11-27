"""Generate display coordinates; exact endpoint definitions remain in the paper."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

from verify_independent import enclosure, spectral_data


def middle(interval):
    lo, hi = map(Fraction, interval)
    return float((lo+hi)/2)


def second(poly):
    return middle(enclosure(poly, bits=40))


def star(r):
    adjacency = (1, 0, -(r+2), 0, r)
    laplacian = (1, -(r+5), 3*r+7, -(r+3))
    return second(adjacency), second(laplacian)


def tail(k):
    multisets = [
        ("T",)*k+("C5",),
        *(("T",)*(k+1)+(f"P{j}",) for j in range(1, 5)),
        ("T",)*(k+2),
    ]
    return [(second(a), second(b)) for a, b in map(spectral_data, multisets)]


def steps(start, values):
    for endpoint, height in values:
        yield start, endpoint, height
        start = endpoint


def emit(name, triples):
    rows = list(triples)
    left = [f"({a:.10f},{h:.10f})" for a, _, h in rows]
    right = [f"({b:.10f},{h:.10f})" for _, b, h in rows]
    segments = "\n".join(f"{a} {b} (nan,nan)" for a, b in zip(left,right))
    plots = (
        f"\\addplot[black,line width=.46pt,no marks,unbounded coords=jump] coordinates{{{segments}}};\n"
        f"\\addplot[black,only marks,mark=o,mark size=.76pt] coordinates{{{' '.join(left)}}};\n"
        f"\\addplot[black,only marks,mark=*,mark size=.76pt] coordinates{{{' '.join(right)}}};\n"
    )
    return f"\\def\\{name}{{%\n{plots}}}\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parent
    parser.add_argument("--certificate", type=Path, default=root/"certificates.json")
    parser.add_argument("--out", type=Path, required=True)
    options = parser.parse_args()
    data = json.loads(options.certificate.read_text(encoding="utf-8"))
    transition = [(middle(row[0]["adjacency_box"]), middle(row[0]["laplacian_box"]))
                  for row in data["transition"]]
    s3 = 3**0.5
    low = [star(r) for r in range(1, 25)]
    upper = [row for k in range(4, 9) for row in tail(k)]
    global_steps = [*steps(0, low[:18]), (1, s3, 3),
                    *steps(s3, transition), *steps(transition[-1][0], upper)]
    sections = (
        emit("GlobalSteps", global_steps),
        emit("LowSteps", steps(low[2][0],low[3:])),
        emit("HighSteps", steps(transition[-1][0],upper)),
    )
    options.out.write_text(
        "% Generated display coordinates. See exact definitions in the paper.\n"
        +"".join(sections), encoding="utf-8", newline="\n",
    )


if __name__ == "__main__":
    main()
