# From a decaying qubit to a lossy network

Start with John Preskill’s [Lecture Notes for Ph219/CS219, Quantum Information, Chapter 3, *Foundations II: Measurement and Evolution*](https://www.preskill.caltech.edu/ph219/chap3_15.pdf), updated October 2018. A good first question is what to count when an excitation survives but never reaches the receiver.

## 1. Find the environment

Read Sections 3.2.1 and 3.3.2 on operator sums and dilation, then Section 3.4.3, especially Eqs. (3.111)–(3.114). In the notes $`p`$ is a decay probability. In the [receiver channel](../science/model.md#from-a-single-excitation-to-a-channel) make the substitution $`p=1-\eta`$. Here $`\eta`$ is the probability that an initially excited source leaves the receiver excited.

In a five-site run imagine that 50% reaches the receiver, 20% stays elsewhere and 30% escapes. The effective environment includes the unobserved sites as well as the bath. Its total failure probability is 50%. Dividing 50 by 70 would instead answer a question conditioned on survival. There is no survival measurement in this model.

With the output phase corrected, the excited population scales by $`\eta`$ and the input coherence by $`\sqrt{\eta}`$. Trace the same dilation over the receiver. The complementary output carries an excitation with probability $`1-\eta`$. When this is the larger share, a second damping step can reproduce the receiver. The [capacity argument](../science/capacity.md#why-half-matters) explains the consequence and cites the coding result separately. In that formula the letter $`p`$ is reused for input population.

## 2. Move decay inside the device

Read Sections 3.5.1–3.5.2, in particular the Lindblad equation (3.133). Replace a single decaying atom by a basis state for each possible excitation location. For site $`u`$ use the jump $`\sqrt{\gamma_u}|{\rm vac}\rangle\langle u|`$. Project the master equation onto the excitation sector. The recycling term goes to vacuum, while the two anticommutator terms leave half the population loss rate on each amplitude.

With hopping off, a site of rate 0.9 therefore has amplitude factor $`e^{-0.45\tau}`$ and population factor $`e^{-0.9\tau}`$. Turn on one link. Differentiate the two populations and identify a current entering one and leaving the other. This gives the [local balance law](../science/model.md#independent-decay).

## 3. Ask what a phase can change

One isolated link can absorb its phase into the basis. On three links around a loop, multiply the hopping factors and watch the site phases cancel. A phase difference of a quarter turn on each of two short real links gives a half turn between the endpoints. The direct real link then carries zero current at that instant.

A comparison of a few pulses cannot rule out a clever switching strategy. The step beyond the notes is to weight population more heavily toward the receiver and bound its derivative at every instant. In [the spectral argument](../science/bounds.md) real hopping gives an imaginary skew matrix, while arbitrary phases allow a matrix with positive off-diagonal entries. The two largest eigenvalues set different costs for moving right.

## 4. Recover an experiment from a bound

The favorable eigenvector has support throughout the triangle, but the input must be localized. Follow [the construction](../science/controls.md#remove-the-initial-mismatch) with two vectors in mind. One is a mathematical comparison solution with a small interior tail. The other is the physical state, propagated with the same controls and no tail. Equality for the first preserves an overlap that constrains the second.

Finish by tracing the [four contact settings](../science/pulse.md) back to the receiver channel. The [milestone map](MILESTONES.md) gives a longer route through the intermediate arguments.
