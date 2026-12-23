# What reaches the receiver?

Two routes connect sites $`a`$ and $`c`$. One is a direct hop. The other passes through $`b`$. Their relative phase survives any change of the three site phase conventions. Loss makes the comparison consequential. A weaker effective coupling can send an excitation along the same route but leave it exposed to decay for longer.

## Graph and controls

Join $`n\ge 1`$ triangles in series. In cell $`j`$ the edges are $`a_j b_j`$, $`b_j c_j`$ and $`a_j c_j`$. Identify $`c_j=a_{j+1}`$ at each join. Attach the source $`s`$ only to $`a_1`$ and the receiver $`t`$ only to $`c_n`$. The chain has $`2n+3`$ sites. In the one-excitation basis a site label denotes the location of that excitation. The vacuum is an additional state.

Measure time in inverse hopping units and set $`\hbar=1`$. The vacuum is stationary. The excitation Hamiltonian is Hermitian, supported on the graph, with arbitrary real locally integrable site energies. Each edge has its own instantaneous bound $`|H_{vu}(\tau)|\le 1`$. We compare two sets of open-loop controls.

| Class | Allowed hopping from $`u`$ to $`v`$ |
| --- | --- |
| Real | Any signed real number in $`[-1,1]`$ in a fixed site basis |
| Complex | Any complex number in the unit disk, with conjugate reverse hopping |

Both classes permit time dependence, rapid switching and detuning. No limit on total duration is imposed in the supremum. Finite protocols count the entire time from preparation at the source. There are no extra edges, protected intermediate memories, measurements, feedback or injections. An effective Hamiltonian produced by driving real couplers must obey the comparison through its actual microscopic pulses.

For nonzero links define the loop phase by the argument of $`H_{ba}H_{cb}H_{ac}`$. The product is invariant under rephasing site states. Real signs give zero or $`\pi`$. Taking all three forward hoppings equal to $`i`$ in the order $`a,b,c`$ gives $`\pi/2`$. For fixed hopping phases a constant change of basis can make both contacts and the two short links of each triangle real, leaving each loop phase on its shortcut.

## Independent decay

Each cell contributes a population loss rate $`k\gt 0`$ at each of its three sites. Thus a shared site has rate $`2k`$. The two leaves are protected. In dimensional units $`k`$ is the ratio of the per-cell population decay rate to the common hopping cap. For site $`u`$ with total rate $`\gamma_u`$, the jump is $`\sqrt{\gamma_u}\,|{\rm vac}\rangle\langle u|`$. Each loss channel is independent.

Let $`z(0)=e_s`$ for the initially excited input. The excitation block of the density matrix is $`zz^\dagger`$, where

```math
\dot z=Gz,\qquad G=-iH-\tfrac12\,\mathrm{diag}(\gamma).
```

Indeed, the jump terms feed only the vacuum, and the remaining block obeys $`\dot\rho_1=G\rho_1+\rho_1G^\dagger`$. The missing norm is the vacuum probability. In particular the arrival probability at time $`T`$ is $`\eta=|z_t(T)|^2`$, with all trials included.

Writing $`p_v=|z_v|^2`$ gives a useful sign check. For an oriented edge from $`u`$ to $`v`$,

```math
J_{uv}=2\,\mathrm{Im}(\overline{z_v}H_{vu}z_u),\qquad
\dot p_v=\sum_{u\sim v}J_{uv}-\gamma_v p_v .
```

Thus positive real amplitudes and $`H_{vu}=i`$ send current toward $`v`$. At fixed moduli the three forward currents can then be maximal simultaneously. With real hopping each maximum would require a site phase difference of $`\pi/2`$ modulo $`\pi`$. Adding the two short-edge differences contradicts the shortcut requirement. The [weighted bound](bounds.md) quantifies this obstruction at every instant.

## From a single excitation to a channel

Encode a qubit in vacuum and one excitation at the source. The vacuum input leaves the rest of the apparatus in vacuum. For the excited input a dilation has a receiver excitation with complex amplitude $`z_t(T)`$ and an orthogonal failure environment with squared norm $`1-\eta`$. The latter includes excitation elsewhere in the chain and emission into the bath. Tracing out those degrees of freedom and correcting the known output phase gives Kraus operators

```math
K_0=|0\rangle\langle0|+\sqrt{\eta}\,|1\rangle\langle1|,
\qquad K_1=\sqrt{1-\eta}\,|0\rangle\langle1| .
```

This channel identity includes inputs entangled with a reference. The [capacity comparison](capacity.md) assumes independent uses, each initialized in vacuum outside the input. It concerns unassisted quantum information per use with this encoding and receiver access.
