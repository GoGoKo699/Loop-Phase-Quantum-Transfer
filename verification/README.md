# Reproduce the transfer checks

From the repository root, use Python 3.10 or newer with assertions enabled. The certificate only needs the Python standard library. The independent numerical integrations use NumPy and SciPy. Tested with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0.

```bash
python3 verification/certify_pulse.py
python3 verification/check_chain.py
```

To install numerical dependencies in an active virtual environment, use `python3 -m pip install numpy scipy`. No external data, randomness, plotting or hardware access is needed.

## Rational pulse and phase check

[certify_pulse.py](certify_pulse.py) uses exact rational bounds. It checks the four intervals in chronological order, the Taylor truncation, the slope bound and both sides of the first positive crossing in the [phase analysis](../science/pulse.md).

```text
Certified 0.50345503290754 < arrival < 0.50345503290755
Certified |phase| <= 0.154802 rad.
First positive crossing lies between 0.154802 and 0.154803 rad.
```

Here phase means the constant offset from the intended loop phase. The proof explains why the estimates cover the entire interval. The assertion about a general time-dependent error budget uses the ordinary propagator norm and a separate amplitude margin.

## Numerical cross-check

[check_chain.py](check_chain.py) calculates the four-step probability by direct matrix exponentials. It then solves the weight equations numerically and integrates the [prescribed contact pulses](../science/controls.md) from a localized input. In each of 24 cases it checks the shared-site amplitude, instantaneous reference equation, weighted growth bound, preserved overlap and terminal probability bounds. Its overlap and final inequalities allow absolute residuals of $`2\times10^{-9}`$ in weighted coordinates.

Representative output for two cells, per-cell loss 0.9 and time 256 follows.

| Class | Guaranteed lower bound | Integrated yield | Supremum |
| --- | ---: | ---: | ---: |
| Real | 0.2283162 | 0.2319185 | 0.2355355 |
| Complex | 0.2635590 | 0.2677476 | 0.2720140 |

Small changes in the last decimal can depend on the numerical library. Each join uses twice the listed per-cell loss. The finite integrations test the formulas and pulse implementation. The [weighted argument](../science/bounds.md) is what excludes every possible real drive.
