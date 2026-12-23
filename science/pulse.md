# A finite pulse and its phase tolerance

Consider [one triangle](model.md) with site order $`s,a,b,c,t`$. All three internal population loss rates are $`9/10`$. Set all site energies to zero and all three internal forward hoppings to $`i`$. Keep their reverse entries conjugate. For each of the four intervals below use forward contact hoppings $`i h_s`$ and $`i h_t`$.

| Interval | Duration | Source magnitude | Receiver magnitude |
| --- | ---: | ---: | ---: |
| 1 | 2.25 | 0.25 | 1 |
| 2 | 2.25 | 0.50 | 0.75 |
| 3 | 2.25 | 0.75 | 0.50 |
| 4 | 2.25 | 1 | 0.25 |

The receiver contact opens first at full strength. As the source feeds the triangle more strongly, the receiver contact weakens. Only those two magnitudes change. The loop phase remains $`\pi/2`$.

## What the pulse guarantees

Start with one excitation at the source and all other sites empty. Let $`P(\delta)`$ be the receiver population at time 9 when the forward shortcut $`H_{ca}`$ is multiplied by $`e^{i\delta}`$ for the entire pulse, with conjugate change on the reverse. Thus the loop phase in our convention is $`\pi/2-\delta`$. With the remaining settings exact,

```math
0.50345503290754 \lt P(0)\lt 0.50345503290755 .
```

The first positive solution of $`P(\delta)=1/2`$ is strictly between **0.154802 and 0.154803 radians**. Every fixed offset of magnitude at most 0.154802 radians (about 8.87 degrees) retains positive [unassisted quantum capacity](capacity.md) for the fixed channel. This says how accurately this particular pulse must be set near its design phase. It does not bound all possible pulses at other phases or handle shot-to-shot phase averaging.

## A rational certificate

The [certificate program](../verification/certify_pulse.py) checks the inequalities using integers and rational numbers. The steps below explain its analytic error bounds. Introduce a complex variable $`z`$ for the offset, continuing the forward and reverse entries by opposite exponents. Change coordinates by the diagonal matrix

```math
D(z)=\mathrm{diag}(1,1,e^{iz/3},e^{2iz/3},e^{2iz/3}) .
```

For segment $`j`$ put $`B_j=(9/4)D^{-1}G_jD`$ with $`G_j`$ from the [loss equation](model.md). The terminal couplings are unchanged. The forward internal entries of the gauged generator on the short links acquire $`e^{-iz/3}`$ and the shortcut acquires $`e^{iz/3}`$. Write

```math
u(z)=e_t^\dagger e^{B_4}e^{B_3}e^{B_2}e^{B_1}e_s,
\qquad P(z)=u(z)u(-z).
```

For real offsets the gauge is unitary and $`u(-z)=\overline{u(z)}`$. This gives an even analytic continuation of the probability.

**Bound the disk.** Take $`R=33/50`$. For $`|z|\le R`$, the gauged generator plus its adjoint has internal diagonal $`-0.9`$. The absolute off-diagonal row sum there is at most $`4\sinh(0.22)\lt0.9`$. The terminal rows vanish. Thus every exponential is contractive in the Euclidean norm throughout the disk and $`|P(z)|\le1`$. Also $`\|B_j\|_2\le9`$, since both absolute row and column sums are at most $`(9/4)(0.45+1+2e^{0.22})\lt9`$. These scalar inequalities follow, for example, by summing the exponential series through degree six with a geometric tail.

**Bound the exponential truncation.** Replace each exponential by its Taylor polynomial of degree 64. A geometric bound for the omitted terms and a telescoping product over the eight factors in the probability give

```math
\varepsilon=\frac{9^{65}}{65!}\frac{1}{1-9/66},
\qquad E=(1+\varepsilon)^8-1\lt1.2\times10^{-28}.
```

The product bound uses norm at most one for exact factors and at most $`1+\varepsilon`$ for the polynomial factors. At zero the rational value of the polynomial product, enlarged by $`E`$ on each side, gives the displayed enclosure.

**Bound all offsets between the test points.** For $`X=z^2`$, write $`P(z)=\sum_{j\ge0}p_j X^j`$. Cauchy's estimate bounds $`|p_j|`$ by $`R^{-2j}`$ and the polynomial approximation error in that coefficient by $`E R^{-2j}`$. The code propagates derivatives through order 12, multiplying derivative number $`m`$ by $`(3/i)^m`$ to use integer arithmetic after clearing denominators. Differentiating the products uses the binomial rule. The resulting coefficients for $`j=0,\ldots,6`$ are rounded in the code with total error below $`10^{-13}`$ per coefficient.

Put $`A=0.155`$ and $`r=(A/R)^2`$. On $`0\le X\le A^2`$ the series tails for the value and its derivative with respect to $`X`$ are bounded respectively by

```math
\frac{r^7}{1-r},\qquad
\frac{r^6(7-6r)}{R^2(1-r)^2}.
```

These follow by summing the geometric series from index seven and differentiating its majorant. Add the rounding allowances $`10^{-13}/(1-A^2)`$ and $`10^{-13}/(1-A^2)^2`$. The program keeps the linear coefficient and upper-bounds every higher positive derivative term at the far endpoint, dropping negative contributions. Even after these allowances the slope in $`X`$ is below $`-0.14`$. The value error is below $`1.65\times10^{-9}`$. The two checks

```math
P(0.154802)\gt0.500000005,\qquad
P(0.154803)\lt0.499999965
```

therefore locate a unique crossing in this interval. Evenness gives the negative side.

## Errors that change during a run

A different, conservative guarantee covers arbitrary repeatable time-dependent perturbations of the generator. Assume the same vacuum-preserving model with nonnegative loss rates. The nominal and perturbed propagators are contractions in the ordinary norm. Duhamel's formula bounds the change of receiver amplitude by

```math
\int_0^9 \|\widetilde G(\tau)-G(\tau)\|_2\,d\tau .
```

Indeed, insert the generator difference between the perturbed propagator from the insertion time to the end and the ideal one from the beginning to that time. Each factor has norm at most one. Starting at the nominal pulse, an integral at most **0.00243** keeps the amplitude above $`1/\sqrt2`$ by the reverse triangle inequality. The bound applies with the actual pulse duration fixed at 9. A time-varying phase error on the shortcut alone contributes $`2|\sin(\delta(\tau)/2)|`$ to the integrand.

For a comparison under perturbed losses the real-control obstruction still holds if all three instantaneous population rates remain at least $`k_R(1)`$ and the real coupling caps remain one. Extra loss only subtracts from the weighted derivative at the threshold weight. The fixed-offset and general perturbation guarantees quantify separate error budgets.
