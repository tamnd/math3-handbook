---
title: The Laplace transform
---

No later chapter needs this link to N4, the volume on differential equations.

## Two maps from the half-plane to the disc {#sec:ztrf-link-n4 link=N4}

In N4 a causal function $v(t)$ has the Laplace transform $V(s) = \int_0^\infty v(t) e^{-st}\, dt$ (@def:lsys-laplace), and the transfer function @eq:lsys-transfer of a stable circuit has its poles in $\operatorname{Re} s < 0$. Take samples at the times $nT$. The function $e^{s_0 t}$ has the transform $\frac{1}{s - s_0}$, and its samples $e^{s_0 T n}$ have the z-transform $\frac{1}{1 - e^{s_0 T}/z}$. So sampling takes the pole $s_0$ to $z = e^{s_0 T}$. The map $z = e^{sT}$ takes the left half-plane to the disc without $0$, but it is not injective. The points $s$ and $s + \frac{2\pi i}{T}$ go to the same $z$. This is the folding of Chapter 2.

The bilinear transform is another map. In the unit of time $\frac T2$ it is $z = \frac{1 + sT/2}{1 - sT/2}$, and
$$ \frac{1 + sT/2}{1 - sT/2} = 1 + sT + \frac{(sT)^2}{2} + \frac{(sT)^3}{4} + \cdots $$
agrees with $e^{sT}$ up to the terms of order 2. It is what you get when the integrals in the equations of the circuit are replaced by the [[trapezoidal-rule|trapezoidal rule]]. It is injective, so nothing is folded, and for this it bends the frequencies. For the circuit of Section 1.8 with $T/RC = 0.1$ the sampled pole is $e^{-0.1} = 0.90484$ (@prop:ltis-rc-sampled), and the bilinear pole is $\frac{0.95}{1.05} = 0.90476$.
