# Reproduce the exact spectral envelope certificates

This package uses the verifier and reference certificate from research baseline 180377fbbfdd1556a535756e7c887406fe8109ab. The verifier takes no graph census as input. It reconstructs the integer matrices, enumerates trees and supergraphs and rooted multisets, and certifies root counts and signs over rational or quadratic fields. The generated plots use rounded coordinates for display only.

Use CPython 3.12.10 and the frozen requirements. From a copy of this directory on a clean environment run:

```sh
python -m venv .venv
# Activate .venv according to your platform before the remaining commands.
python -m pip install -r requirements.txt
python -u verify_independent.py --certificate certificates.regenerated.json
python -c "from pathlib import Path; assert Path('certificates.json').read_bytes() == Path('certificates.regenerated.json').read_bytes()"
```

The exact program checks 2450 rooted branches, 307 degree-five residual combinations, 198 trees with no survivor of order 22, 2459 labeled supergraph states, 795 budget vectors, twenty successive transition levels with their ties, seven plateau types, and the interval signs for seventeen dominance rules. Logs record the results and the zero exit code. Wall time may vary.

The source manuscript defines all graph families and limits. The hash manifest covers the files distributed with this reproduction package. The math uses exact Python and SymPy computations, including polynomial root counts. No proof-assistant kernel check is claimed.

Generate the TeX data for the figures with `python generate_figures.py --out spectral-data.tex`. This step uses the supplied reference certificate and exact bisection before rounding display coordinates. The paper's breakpoints are defined by exact graph eigenvalues.
