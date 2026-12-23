# Loop Phase Quantum Transfer

**Can the phase around one triangle turn a link with zero quantum capacity into a usable quantum channel?** Yes. With the same five sites, edge limits and losses, a fixed quarter turn around the triangle lets a four-step pulse cross the threshold for quantum communication. Every time-dependent real hopping protocol stays below it, even with arbitrary local energy shifts.

A protected source feeds a lossy triangle at one corner. A protected receiver connects to another. The excitation can take a direct shortcut or pass through the third corner. With real couplings, the two phase differences that maximize forward current on the longer route add up to the wrong phase for the shortcut. A loop phase lets all three currents work together.

## Five sites, one threshold

Use a hopping cap of one on each edge and independent population loss at rate 0.9 on each of the three internal sites. The numbers below include all losses.

| Control | Arrival probability | Unassisted quantum capacity |
| --- | ---: | --- |
| Best real control, supremum over time | 48.5320% | Zero |
| Four-step complex pulse, duration 9 | 50.3455% | Positive |
| Best complex control, supremum over time | 52.1550% | Positive for sufficiently close finite pulses |

The [four-step pulse](science/pulse.md) changes only the two contact strengths. It keeps the arrival probability above half for any fixed loop-phase error up to **0.154802 radians** in magnitude, with all other settings exact. This is a theoretical prediction with a rational numerical certificate.

The input qubit uses vacuum and a single excitation. The receiver gets just its own site. This gives an amplitude-damping channel whose quantum capacity is positive exactly above half transmission. Capacity refers to coding across fresh independent uses, with no loss record or preshared entanglement. A single use can still lose nearly half the excitations.

## Beyond one triangle

Join $`n`$ triangles corner to corner. Each cell contributes a population decay rate $`k`$ at each of its sites, so a shared corner has total rate $`2k`$. The exact supremum is $`m^{-2n}`$ with a different [attenuation factor](science/bounds.md) for each control class. [Explicit bounded pulses](science/controls.md) approach it from an empty interior in time linear in the number of triangles at fixed loss and relative accuracy.

At fixed positive loss both yields eventually drop below half. When per-cell loss is $`0.9/n`$, the [capacity distinction](science/capacity.md) persists for all sufficiently long chains.

## Read the argument

1. [Model and receiver channel](science/model.md) defines the controls, the loop phase and the unconditional observable.
2. [The all-waveform bound](science/bounds.md) reduces the control problem to two three-dimensional eigenvalue calculations.
3. [Matching pulses](science/controls.md) prove sharpness and bounds the finite-time deficit.
4. [Capacity window](science/capacity.md) translates the result into operational loss thresholds.
5. [Finite pulse and calibration](science/pulse.md) gives a reproducible example, a phase tolerance and a separate time-dependent error bound.

[Related work](references/RELATED_WORK.md) traces the chiral-walk, lossy-transfer and channel-capacity ingredients. For a guided route, start with the [bridge from Preskill](learning/PRESKILL_BRIDGE.md) and the [30 milestones](learning/MILESTONES.md). The [reading guide](llms.txt) maps questions to proofs and checks.

## Reproduce the numbers

From the repository root run

```bash
python3 verification/certify_pulse.py
python3 verification/check_chain.py
```

The first command uses only the standard library. The second uses NumPy and SciPy to integrate both protocols and test the finite-duration bounds. See [verification instructions and expected results](verification/README.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
