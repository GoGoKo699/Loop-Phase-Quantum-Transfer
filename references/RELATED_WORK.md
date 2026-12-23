# Related work

The distinction studied here is whether an internally lossy network can carry quantum information when real couplers are allowed to vary arbitrarily in time. A faster first peak with one static Hamiltonian would leave that question open.

## Phases on triangles

[Zimborás and colleagues](https://arxiv.org/abs/1208.4049) studied loop phases, transport direction and speed, including a chain of triangles and trapping. [Sağlam, Paternostro and Müstecaplıoğlu](https://arxiv.org/abs/2101.01472) investigated entanglement transfer on triangular chains. [Annoni, Frigerio and Paris](https://arxiv.org/abs/2308.14747) are especially close geometrically. Their Figures 9, 10 and 15 already feature the quarter-turn phase and chains of triangles with terminal handles. They compare phase settings, transport peaks and spectra.

This project uses that familiar geometry to compare two entire control classes. The lossy [spectral inequality](../science/bounds.md) holds pointwise for all real signed links, including changing magnitudes, signs and local fields. The [construction](../science/controls.md) reaches both optima in the limit. A known favorable phase thus admits a comparison against the best real waveform at any duration.

[Novo and Ribeiro](https://arxiv.org/abs/2012.00448) show how Floquet driving can synthesize complex effective couplings. Their Figure 2 illustrates a reduction of effective strength. Here the unit cap applies to instantaneous physical couplings, and loss continues during modulation. A real drive that produces a useful effective phase remains covered by the instantaneous real bound.

## Loss and bounded control

[Yuan, Koch, Salamon and Tannor](https://doi.org/10.1103/PhysRevA.85.033417) analyze population transfer through decaying intermediates, including exact low-dimensional limits and the connectivity needed for unit transfer. [Stefanatos and Khaneja](https://doi.org/10.1109/CDC.2005.1582589) use integrated Gram matrices in dissipative bilinear control with active coordinates and protected partners. The present setup has two protected leaves.

[Wang and colleagues](https://doi.org/10.1103/4x8d-cmyx) show how engineering a zig-zag transfer Hamiltonian reduces intermediate occupation and improves remote Bell generation on a superconducting processor. The physical motivation is similar. Their device and Bell-generation fidelity are different from the idealized single-input channel used here. None of the present probabilities represents a measurement on that processor.

[Reciprocal Lossy Quantum Transfer](https://github.com/GoGoKo699/Reciprocal-Lossy-Quantum-Transfer) establishes a path optimum by [integrated currents and stationary matching](https://github.com/GoGoKo699/Reciprocal-Lossy-Quantum-Transfer/blob/ac710b02ed2c2f1721aebf5a5fc0ab6e85ac9ad5/science/exact-optimum.md) and uses [exponential weights](https://github.com/GoGoKo699/Reciprocal-Lossy-Quantum-Transfer/blob/ac710b02ed2c2f1721aebf5a5fc0ab6e85ac9ad5/science/linear-time.md) for a uniform chain. Those ideas underlie the comparison solution and increasing weights here. On a path a real gauge suffices. On a triangle the three phase differences must close, and separate bounds on each edge lose that constraint. Keeping the full three-site quadratic form gives the two different sharp factors. The overlap with a norm-preserving trajectory controls the error relative to the limiting yield.

## Quantum communication

[Giovannetti and Fazio, Section III A](https://arxiv.org/abs/quant-ph/0405110) give the qubit amplitude-damping capacity and its threshold. We use their survival convention and Eq. (36) together with the low-transmissivity argument following it. [Ballistic Quantum Capacity Delay](https://github.com/GoGoKo699/Ballistic-Quantum-Capacity-Delay) studies the arrival of positive capacity for passive spatial modes under lattice propagation. The [window here](../science/capacity.md) instead varies loss and the allowed phases on the same device with the same one-site ports.

The [learning bridge](../learning/PRESKILL_BRIDGE.md) identifies the textbook ingredients. The [bibliography](references.bib) gives the primary sources and associated projects. These comparisons concern the stated models and do not establish exhaustive priority.
