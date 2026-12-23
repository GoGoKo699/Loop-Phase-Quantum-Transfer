# Pulses that approach the bound

The [upper bound](bounds.md) suggests a way to move the excitation. Keep a weak, steady current in the triangles, feed it from the source and collect it in the receiver. Only the two terminal strengths need to vary. We first construct a comparison solution with small auxiliary amplitudes, then prove a relative guarantee for the **same pulses from a localized input**.

Fix $`k\gt0`$ and a control class. Use its $`m=e^{2d}`$, $`x=\sinh d`$ and $`y=\sinh(2d)`$. Orient each internal edge from earlier to later in the order $`a,b,c`$.

## Match a cell

| Class | Forward hopping | $`\theta`$ | Current factors $`(f,g)`$ |
| --- | --- | --- | --- |
| Real | $`1`$ | $`\arctan(k/(2y))`$ | $`(\sin\theta,\sin 2\theta)`$ |
| Complex | $`i`$ | $`0`$ | $`(1,1)`$ |

Here $`f`$ multiplies the two short-edge currents and $`g`$ the shortcut current. Define

```math
B=\frac{4xf}{k},\qquad
b_0=\frac{B}{\sqrt m}=\frac{2(1-m^{-1})f}{k},\qquad
F=k+2b_0 f+\frac{2g}{m}.
```

In the first triangle take physical amplitudes proportional to
$`(e^{i\theta},b_0,m^{-1}e^{-i\theta})`$. In weighted coordinates the corresponding triple is $`(e^{i\theta},B,e^{-i\theta})`$. It is a top eigenvector with eigenvalue $`k/2`$.

For complex controls this follows from the two symmetric eigenvector equations for $`M`$. For real controls the middle equation gives $`(k/2)B=2x\sin\theta`$. The real and imaginary parts of the first equation are

```math
y\sin\theta=(k/2)\cos\theta,\qquad
xB+y\cos\theta=(k/2)\sin\theta .
```

The first follows from the phase choice. The second follows by substituting $`B`$ and $`(k/2)^2=y^2+2x^2`$. The last row follows by conjugation and reflection.

With first-site modulus one, the two short currents are $`2b_0 f`$ and $`2b_0 f/m`$. Their difference is $`k b_0^2`$, so the middle population is stationary. The left site needs inflow $`F`$ to cover its loss and both outward currents. The right site supplies $`F/m^2`$ after its loss. To see this last identity, the three internal population derivatives without external currents are $`-F,0,J_{\rm out}`$. Their weighted sum vanishes by eigenvector equality, so $`m^2 J_{\rm out}=F`$.

## Join cells without resetting

Scale the first triple by $`\epsilon`$. Multiply each successive triple by another factor $`e^{-2i\theta}/m`$. The right amplitude of one cell then equals the left amplitude of its neighbor, including phase. The net internal derivatives at this common site cancel. Each side has already charged its share $`k`$ of the total decay $`2k`$ there.

A stationary population also needs the correct phase evolution. For each internal site $`v`$ set a constant energy

```math
H_{vv}=-\mathrm{Re}\sum_{u\sim v,\ u\ {\rm internal}}
                 H_{vu}\frac{z_u}{z_v}.
```

All internal ratios are finite and fixed. This cancels phase drift because $`\dot z_v/z_v`$ has imaginary part equal to the negative of the total real field in that equation. The contacts below contribute purely imaginary hopping ratios. Set both terminal energies to zero. For the complex choice every site energy is zero.

## Drive only the contacts

Choose any duration $`T\gt0`$. For $`0\le\tau\le T`$ use the two magnitudes

```math
h_s(\tau)=\frac{1}{\sqrt{1+4(T-\tau)/F}},\qquad
h_t(\tau)=\frac{1}{\sqrt{1+4\tau/F}} .
```

They never exceed one. Use the same forward hopping phase as in the table, oriented from source toward receiver. These are prescribed functions of time. No site has to be measured.

For the comparison solution choose

```math
\epsilon^2=\frac{1}{F(T+F/4)},\quad
S^2=\frac{T-\tau+F/4}{T+F/4},\quad
R^2=\frac{\tau+F/4}{T+F/4}.
```

Set the terminal moduli to $`S`$ and $`m^{-n}R`$. With real hopping, put the source phase a quarter turn ahead of its neighbor and the receiver a quarter turn behind its neighbor. With complex hopping all phases can be zero. Rotate the common phase so the initial source amplitude is 1.

Indeed, $`h_s S=h_t R=F\epsilon/2`$. The incoming and outgoing currents are therefore $`F\epsilon^2`$ and $`m^{-2n}F\epsilon^2`$, exactly as needed by the stationary chain and by the derivatives of the two terminal populations. Together with the phase conditions this verifies the full linear equation.

## Remove the initial mismatch

Let $`U`$ be the propagator over the pulse in **weighted** coordinates. It is a contraction. Write the initial and final comparison vectors as

```math
X=e_s+v,\qquad Y=e^{i\phi}e_t+w,\qquad UX=Y,
```

where $`v\perp e_s`$ and $`w\perp e_t`$. Their extra squared norms coincide,

```math
\|v\|^2=\|w\|^2=D
=\frac{1+n(1+B^2)+F^2/4}{F(T+F/4)}.
```

There are $`n+1`$ distinct junction or end sites of weighted modulus $`\epsilon`$, $`n`$ middle sites of modulus $`B\epsilon`$, and one small terminal of modulus $`F\epsilon/2`$. This comparison vector has norm greater than one. It is only a solution of a linear equation.

As $`I-U^\dagger U`$ is positive semidefinite and its quadratic form vanishes on $`X`$, it annihilates $`X`$. Hence $`U^\dagger Y=X`$ and $`\langle Y,Ue_s\rangle=1`$. For the **actual** experiment put $`r=|\langle e_t,Ue_s\rangle|`$. Cauchy–Schwarz on the component orthogonal to the receiver gives

```math
1-r\le\sqrt D\sqrt{1-r^2}.
```

If $`r\lt1`$, square and cancel $`1-r`$. The case $`r=1`$ satisfies the same bound directly. Returning to ordinary populations yields

```math
m^{-2n}\left(\max\left\{0,\frac{1-D}{1+D}\right\}\right)^2
\le \eta(T)\le m^{-2n}.
```

For fixed $`n,k`$, letting $`T`$ grow proves sharpness. More quantitatively, the relative yield deficit is at most $`4D`$. For fixed $`k`$, duration $`O(n/\delta)`$ suffices for relative error $`0\lt\delta\lt1`$. This controls accuracy relative to a yield that can itself be exponentially small. The [capacity window](capacity.md) identifies when successful transfer still supports quantum communication.
