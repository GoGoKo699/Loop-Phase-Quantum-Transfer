# When a loop opens a quantum channel

The receiver sees a qubit [amplitude-damping channel](model.md). Its single parameter $`\eta`$ is the unconditional probability of arrival for an excited source. We allow quantum codes across independent uses of this fixed input and output interface, without feedback, previously shared entanglement or a loss record.

## Why half matters

The complementary channel has survival $`1-\eta`$ up to an isometry. Amplitude damping composes by multiplying survival probabilities. At $`\eta\le 1/2`$ the environment can reproduce the receiver by applying damping with survival $`\eta/(1-\eta)`$. Such a channel is antidegradable. A reliable quantum code would also let the environment recover a copy, contrary to no-cloning. Tensor products of these channels remain antidegradable, even when different predetermined real pulses are used on different fresh copies.

Above half the receiver can instead reproduce the environment. The [capacity theorem for amplitude damping](../references/RELATED_WORK.md) gives, in qubits per use,

```math
Q(\eta)=\max_{0\le p\le1}
\left[h_2(\eta p)-h_2((1-\eta)p)\right],
\qquad \eta\gt 1/2.
```

Here $`h_2`$ is binary entropy in bits and $`p`$ is the input excitation probability. Already $`p=1/2`$ gives positive coherent information by strict increase of $`h_2`$ below half. This is an asymptotic coding statement. A single transfer above half can still be quite noisy.

## The exact window

For $`n`$ cells set $`d_n=(\log 2)/(4n)`$, with natural log. Use the functions from the [weighted bound](bounds.md) to define two dimensionless population loss rates

```math
k_R(n)=2L_R(d_n),\qquad k_C(n)=2L_C(d_n).
```

Since both functions increase strictly, the supremum of survival in class $`X`$ is above half exactly when $`k\lt k_X(n)`$. The [matching pulses](controls.md) then give a finite-time example above half. At equality even the limiting channel has zero capacity.

| Per-cell loss | Real control can give positive capacity | Complex control can give positive capacity |
| --- | --- | --- |
| Below $`k_R(n)`$ | Yes | Yes |
| From $`k_R(n)`$ up to, excluding, $`k_C(n)`$ | No | Yes |
| At or above $`k_C(n)`$ | No | No |

For one triangle the thresholds are approximately **0.861766** and **0.959887**. At $`k=0.9`$ the two suprema are 0.4853200224 and 0.5215495787. The [four-step example](pulse.md) reaches 0.5034550329 in time 9. Substitution of the certified lower endpoint at $`p=1/2`$ gives more than 0.00547 qubits per independent use. This is a lower bound for that pulse, with no assertion that the pulse maximizes the rate at that duration.

## What survives at large distance?

At fixed positive $`k`$ the ratio of optimal yields is $`(m_R/m_C)^{2n}`$. It grows exponentially even though **both** yields tend to zero. An exponentially large ratio by itself gives no long-distance quantum capacity.

To keep total exposure to loss on a comparable scale, take $`k=\alpha/n`$ with $`\alpha\gt0`$ fixed. A shared site still has twice this rate. As $`d`$ goes to zero, $`L_R(d)/d`$ tends to $`\sqrt6`$ and $`L_C(d)/d`$ tends to $`1+\sqrt3`$. Consequently

```math
\lim_{n\to\infty}\eta_R=e^{-2\alpha/\sqrt6},
\qquad
\lim_{n\to\infty}\eta_C=e^{-2\alpha/(1+\sqrt3)} .
```

For fixed loss-scale parameters strictly between about 0.84893 and 0.94686 the limiting yields straddle half. The exact open interval has endpoints $`\sqrt6\log(2)/2`$ and $`(1+\sqrt3)\log(2)/2`$. For example, at $`\alpha=0.9`$ the distinction persists for all sufficiently large chains.

The time estimate also works in this scaling. In the [construction](controls.md), $`B`$ stays bounded because $`x=O(k)`$. The phase factors $`f,g`$ have positive limits in either class, and $`F`$ tends to a finite positive number. Thus $`T=Cn`$ with a sufficiently large fixed $`C`$ retains any fixed fraction below one of the complex optimum for large $`n`$. Inside the open interval choose this fraction so the guaranteed yield stays above half. This gives a positive lower bound **per use**. It gives no distance-independent rate per unit time.

## Scope

The comparison charges the same instantaneous bound on each physical link in the same graph. It permits arbitrarily fast control and assumes known loss rates, independent decay to vacuum and perfect end memories. Extra drives, measurements of emitted excitations, multiple simultaneous excitations, noisy endpoints or a different power budget change the optimization. At fixed loss a phase cannot keep the channel open indefinitely. Which other loop geometries admit equally sharp real-control bounds remains open here.
