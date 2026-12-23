# From a single hop to quantum communication

The first **10 background milestones** build the physical model and identify the channel seen by the receiver. The next **20 research milestones** connect two parts of the argument. A limit on every possible pulse needs a construction showing how closely an experiment can approach it.

Section numbers refer to John Preskill’s [Quantum Information, chapter 3](https://www.preskill.caltech.edu/ph219/chap3_15.pdf), updated October 2018. The [bridge](PRESKILL_BRIDGE.md) translates the channel notation. Each entry lists the earlier steps it uses and links to the relevant argument.

## Background and preliminaries · M01–M10

### M01 · Where is the qubit?

Identify vacuum and a single excitation at the source as the two logical states. Explain how the excitation can occupy a superposition of sites while the receiver still reads just one site.

*Start here · §3.3.2 · [Graph](../science/model.md#graph-and-controls)*

### M02 · How do two triangles fit together?

Draw two triangles with a shared corner and two terminal leaves. Count seven physical sites. Mark the two edges that connect the protected terminals to the lossy interior.

*Uses M01 · §3.5.1 · [Graph](../science/model.md#graph-and-controls)*

### M03 · What sets the direction of flow?

Read the row of a hopping matrix element as the destination. Derive the population current from the amplitude equation and check that the same hop enters the two site balances with opposite signs.

*Uses M01–M02 · §3.5.2 · [Current](../science/model.md#independent-decay)*

### M04 · Which phase survives a change of basis?

Rephase each site and follow the three factors around a triangle. The site phases cancel in their product. Explain why the phase on a terminal edge can be removed independently.

*Uses M02–M03 · §3.2.1 · [Loop phase](../science/model.md#graph-and-controls)*

### M05 · Where does lost probability go?

Apply one decay jump to an occupied site. Track the population it adds to vacuum and the population it removes from the excitation block. Explain why the amplitude decays at half the population rate.

*Uses M01, M03 · §§3.5.1–3.5.2 · [Independent loss](../science/model.md#independent-decay)*

### M06 · How fast does a shared site decay?

Add the two independent loss contributions at a join. Check that the population rate doubles, even though the site has only one amplitude. Distinguish adding decay rates from adding jump amplitudes coherently.

*Uses M02, M05 · §3.5.2 · [Loss convention](../science/model.md#independent-decay)*

### M07 · What counts as successful transfer?

Separate three outcomes for an excited input. The excitation may reach the receiver, stay elsewhere or escape into the bath. Show how conditioning on survival would change the denominator of the arrival probability.

*Uses M03, M05 · §3.2.1 · [Unconditional yield](../science/model.md#independent-decay)*

### M08 · What happens to a superposition?

Track the environment for vacuum and excited inputs. Show that the amplitude reaching the receiver multiplies the input coherence, while the squared modulus determines how much excited population arrives.

*Uses M01, M07 · §3.3.2 · [Dilation](../science/model.md#from-a-single-excitation-to-a-channel)*

### M09 · When can the environment imitate the receiver?

Trace out each side of the dilation in turn. Compare their survival probabilities. At or below half transmission the environment can apply additional damping to reproduce the receiver’s state.

*Uses M08 · §3.4.3 · [Capacity test](../science/capacity.md#why-half-matters)*

### M10 · What must a fair comparison hold fixed?

Specify the graph, independent decay rates, per-edge limits and input. Both classes allow rapid switching and detuning. Explain why comparing their best unconditional yields can decide whether independent channel uses carry quantum information.

*Uses M04, M06–M09 · §§3.4.3–3.5.2 · [Control classes](../science/model.md#graph-and-controls)*

## Narrative and innovation · M11–M30

### M11 · Can all three currents peak together?

For real hopping, add the phase differences required for maximal forward current on the two short edges. Check the resulting difference on the shortcut. Repeat with imaginary forward hoppings and real positive amplitudes.

*Uses M03–M04, M10 · §3.5.2 · [Local obstruction](../science/model.md#independent-decay)*

### M12 · Why give the receiver extra weight?

Differentiate a weighted sum of populations. Each current picks up a difference of weights. Choose equal weights across each terminal edge so that both unknown contact pulses disappear from the derivative.

*Uses M03, M10 · §3.5.2 · [Weights](../science/bounds.md#weigh-the-cost-of-moving-right)*

### M13 · How can one cell bound a whole chain?

Assign geometric weights along the chain and rescale the amplitudes by their square roots. Group the derivative by triangles. Identify the uncompensated term that would remain if a shared site lost population at only the single-cell rate.

*Uses M06, M12 · §3.5.2 · [Cell decomposition](../science/bounds.md#weigh-the-cost-of-moving-right)*

### M14 · Why can real signs change freely?

Use the skew symmetry of the real matrix multiplying the imaginary unit. Compute its determinant and the trace of its square. Recover the largest allowed eigenvalue even when all three signs vary.

*Uses M11, M13 · §3.5.2 · [Real spectral test](../science/bounds.md#two-different-spectral-tests)*

### M15 · What does the complex phase buy?

Replace each contribution to the quadratic form by its magnitude. Use reflection symmetry to solve for the largest eigenvalue. Exhibit the three hopping phases that make every replacement an equality.

*Uses M11, M13–M14 · §3.5.2 · [Complex spectral test](../science/bounds.md#two-different-spectral-tests)*

### M16 · How does an eigenvalue constrain arrival?

Set the maximum weighted growth equal to the loss in one cell. Explain why the larger complex eigenvalue forces a smaller admissible weight and hence permits a larger arrival probability.

*Uses M12–M15 · §3.5.2 · [Weight equations](../science/bounds.md#solve-for-the-weight)*

### M17 · Why can no finite pulse attain the ceiling?

Trace equality back to the cell eigenvectors. Under the required amplitude ratios, a middle site’s growth is bounded by a constant times its population. Explain why it must remain empty from a localized start.

*Uses M13–M16 · §3.5.2 · [Nonattainment](../science/bounds.md#why-the-optimum-is-a-limit)*

### M18 · Which amplitude profile keeps the middle site steady?

Convert the top eigenvector back to physical amplitudes. Compute the two short-edge currents and verify that their difference exactly pays for decay at the middle site in each control class.

*Uses M03, M14–M16 · §3.5.2 · [Matching](../science/controls.md#match-a-cell)*

### M19 · How much current leaves a cell?

Find the input needed to replenish the first site. Use equality of the weighted balance and stationarity of the middle site to infer the outgoing current after both paths recombine.

*Uses M12, M18 · §3.5.2 · [Cell balance](../science/controls.md#match-a-cell)*

### M20 · Can successive cells share one amplitude?

Scale and rotate the next profile until the two expressions for the common site agree. Match the outgoing and incoming currents there. Include both loss contributions when checking the common site’s equation.

*Uses M06, M19 · §3.5.2 · [Joining cells](../science/controls.md#join-cells-without-resetting)*

### M21 · How can the phases stay fixed?

Divide the amplitude equation by the local amplitude. Separate phase drift from population drift and choose constant site energies to cancel the former. Check why the complex construction can use zero site energies.

*Uses M04, M20 · §3.5.2 · [Local fields](../science/controls.md#join-cells-without-resetting)*

### M22 · What must the two contacts do?

Starting from the required steady current, derive the falling source population and rising receiver population. Recover the two contact strengths and check their largest values at opposite ends of the pulse.

*Uses M19–M21 · §3.5.2 · [Contact pulses](../science/controls.md#drive-only-the-contacts)*

### M23 · Is the construction borrowing an excitation?

Count the extra weighted population in the comparison solution, including the small receiver amplitude. Distinguish this mathematical initial vector from the actual experiment, which starts with only the source occupied.

*Uses M07, M17, M22 · §3.5.2 · [Initial conditions](../science/controls.md#remove-the-initial-mismatch)*

### M24 · What does equality on one vector preserve?

For a contraction that preserves the norm of the comparison vector, use positivity to show that the adjoint takes its final vector back to its initial one. Deduce an overlap identity for the actual input.

*Uses M16, M23 · §3.2.1 · [Weighted overlap](../science/controls.md#remove-the-initial-mismatch)*

### M25 · How long does a chosen relative accuracy take?

Bound the part of the final vector orthogonal to the receiver. Derive the relative yield guarantee and explain how linear duration at fixed loss and accuracy can coexist with exponentially small arrival probability.

*Uses M23–M24 · §3.5.2 · [Time guarantee](../science/controls.md#remove-the-initial-mismatch)*

### M26 · Where does the capacity change?

Set each sharp yield equal to one half. Order the two critical losses. Use the approach to the supremum to decide when a finite complex pulse can cross the threshold while every real pulse stays below it.

*Uses M09, M16, M25 · §3.4.3 · [Loss window](../science/capacity.md#the-exact-window)*

### M27 · Can the distinction survive many triangles?

Compare fixed loss per cell with loss decreasing inversely with chain length. Explain how the leading small-loss term in each attenuation exponent determines a different limiting transmission.

*Uses M16, M26 · §3.4.3 · [Weak loss](../science/capacity.md#what-survives-at-large-distance)*

### M28 · Can four settings demonstrate the effect?

Apply the four contact settings in chronological order at loss 0.9. Compare the unconditional arrival probability with the half-transmission threshold and the real ceiling. Identify which comparison rules out every real waveform.

*Uses M07, M10, M26 · §3.4.3 · [Finite pulse](../science/pulse.md)*

### M29 · How much phase error can the pulse tolerate?

Explain why reversing a fixed phase offset leaves the yield unchanged. Check how the remainder estimate covers every offset up to 0.154802 radians and why a repeatable drift during each run requires a separate bound.

*Uses M04, M28 · §3.5.2 · [Calibration](../science/pulse.md#a-rational-certificate)*

### M30 · What has the loop changed?

Connect incompatible current maxima, the spectral bounds and an attainable finite pulse to positive unassisted capacity. State the encoding, receiver access and independence assumptions. Explain why a per-use capacity alone cannot specify a communication rate per second.

*Uses M10, M17, M25–M29 · §§3.3.2, 3.4.3 · [Communication claim](../science/capacity.md)*
