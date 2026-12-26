---
title: The theorem of Liouville and Arnold
---

Now we put the pieces together. The result is the **Liouville-Arnold theorem** [@arnold1989, §49].

## The theorem

::: theorem thm:larn-liouville-arnold (Liouville-Arnold theorem) {lean="none: math3-lean proves this for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Let $(N, \omega)$ be a symplectic manifold of dimension $2n$, let $F_1, \dots, F_n$ be integrals in involution of $H$, and let $\mathcal{T}$ be a compact regular component of a level set $M_f$.

1. $\mathcal{T}$ is an embedded submanifold, it is invariant under the flow of $H$, and it is diffeomorphic to the torus $T^n$.
2. There are angles $\varphi = (\varphi_1, \dots, \varphi_n)$ modulo $2\pi$ on $\mathcal{T}$ and a vector $\nu \in \mathbb{R}^n$ such that every motion on $\mathcal{T}$ is
$$ \varphi(t) = \varphi(0) + t\nu . $$ {#eq:larn-linear-motion}
3. The angles come from a basis of the lattice $\Gamma$ of @eq:larn-stabilizer and a point $x_0$. Another basis and another point give the angles $\varphi' = A\varphi + c$ with $A \in \mathrm{GL}_n(\mathbb{Z})$ and a constant $c$, and the vector $\nu' = A\nu$.
:::

::: proof
By @lem:larn-regular-component and @prop:larn-commuting, $\mathcal{T}$ is an embedded submanifold with $n$ complete commuting fields that are independent at each point. It is connected and compact, so @thm:larn-tori with $Y = \mathcal{T}$ gives $d = n$ and the diffeomorphism $\Psi \colon T^n \to \mathcal{T}$. A motion starting in $\mathcal{T}$ is a connected curve in $M_f$, so it stays in the component $\mathcal{T}$.

On $\mathcal{T}$ we have $X_H = \sum_ia_iX_{F_i}$ with constants $a_i$. By @prop:larn-action the motion through $x$ is $g^{ta}(x)$ with $a = (a_1, \dots, a_n)$. Write $a = \sum_j\frac{\nu_j}{2\pi}v_j$ in the basis of $\Gamma$. Then $g^{ta}$ adds $t\nu_j$ to $\varphi_j$, by @eq:larn-psi.

If $v_j = \sum_iA_{ij}v'_i$, then $\sum_j\varphi_jv_j = \sum_i(\sum_jA_{ij}\varphi_j)v'_i$. So $\varphi' = A\varphi$ for the same point $x_0$, and another point adds a constant. The derivative in $t$ gives $\nu' = A\nu$.
:::

A torus as in the theorem is called an **invariant torus** of $H$. The hypotheses are all needed. Without compactness we get $T^d \times \mathbb{R}^{n - d}$ if the fields are complete, and no conclusion if they are not. Without regularity the component can be a point, as at a minimum of $H$, or a separatrix.

The numbers $\nu_j$ are the frequencies of the torus. They depend on the choice of the angles. For $\nu = (1, 0)$ and $\varphi' = (\varphi_1 + \varphi_2, \varphi_2)$ they do not change, but for $\varphi' = (\varphi_1, \varphi_1 + \varphi_2)$ they become $(1, 1)$. What does not depend on the choice is the set of all numbers $\langle z, \nu\rangle = \sum_jz_j\nu_j$ with $z \in \mathbb{Z}^n$.

## Quasi-periodic motion

::: definition def:larn-quasi-periodic (Quasi-periodic motion)
A motion $x(t)$ is a **quasi-periodic motion** with the frequencies $\nu_1, \dots, \nu_m$ if
$$ x(t) = u(\nu_1t, \dots, \nu_mt) , \qquad t \in \mathbb{R} , $$ {#eq:larn-quasi-periodic}
with a continuous map $u$ on the torus $T^m$. A vector $\nu \in \mathbb{R}^n$ is nonresonant if $\langle z, \nu\rangle \ne 0$ for all $z \in \mathbb{Z}^n$ with $z \ne 0$. Otherwise it is resonant.
:::

::: lean def:larn-quasi-periodic
:::

So all motions on an invariant torus are quasi-periodic. In this book periodic motions are a special case, with $m = 1$.

::: example ex:larn-two-oscillators (Two oscillators with two ratios)
Let $n = 2$ in @ex:larn-oscillators, with $f_1, f_2 > 0$. By @ex:larn-action-oscillators, $\Gamma$ has the basis $v_1 = (2\pi/\nu_1, 0)$, $v_2 = (0, 2\pi/\nu_2)$. As $H = F_1 + F_2$, $a = (1, 1)$, and the frequencies are $\nu_1$ and $\nu_2$. With $q^i$ of amplitude $r_i$,
$$ q^1 = r_1\sin(\nu_1t + c_1) , \qquad q^2 = r_2\sin(\nu_2t + c_2) . $$
For $\nu = (1, 2)$ every motion has the period $2\pi$, and $\langle(2, -1), \nu\rangle = 0$. For $\nu = (1, \sqrt2)$ the vector is nonresonant, since $\sqrt2$ is irrational. The motion never repeats. Its orbit is dense in the torus by @prop:vff-kronecker, so the curve in the plane of $q^1$ and $q^2$ is dense in the rectangle $\lvert q^i\rvert \le r_i$. This is @fig:larn-opening.
:::

For $n = 2$ and $\nu_1 \ne 0$ the orbits are those of $\partial_1 + \alpha\,\partial_2$ with $\alpha = \nu_2/\nu_1$. By @prop:vff-kronecker they are closed for rational $\alpha$ and dense for irrational $\alpha$ (@fig:larn-kronecker).

::: figure fig:larn-kronecker {fig=c8-larn-kronecker width=0.95}
One orbit on the torus $T^2$, drawn in the square $[0, 2\pi]^2$ of the angles. (a) $\nu = (3, 2)$: the orbit closes after three turns in $\varphi_1$ and two in $\varphi_2$. (b) $\nu = (1, \sqrt2)$: the first $18$ turns in $\varphi_1$. The orbit never closes, and its points come near every point.
:::

## Time averages

How much time does a motion spend in a part of the torus? For a nonresonant $\nu$ the answer is: as much as the volume of this part demands.

::: proposition prop:larn-weyl (Time average and space average)
Let $\nu \in \mathbb{R}^n$ be nonresonant and let $u \colon T^n \to \mathbb{C}$ be continuous. Then
$$ \lim_{T \to \infty}\frac1T\int_0^Tu(\varphi + t\nu)\,dt = \frac1{(2\pi)^n}\int_{[0, 2\pi]^n}u\,d\varphi_1 \cdots d\varphi_n , $$ {#eq:larn-weyl}
uniformly in $\varphi \in T^n$. In particular every orbit $\{\varphi + t\nu \mid t \ge 0\}$ is dense in $T^n$.
:::

::: proof
Write $A_T(u)$ for the time average on the left and $\bar u$ for the right side. First let $u = e^{i\langle z, \varphi\rangle}$ with $z \in \mathbb{Z}^n$. For $z = 0$ both are $1$. For $z \ne 0$ we have $\bar u = 0$, and with $\langle z, \nu\rangle \ne 0$
$$ \lvert A_T(u)\rvert = \left\lvert\frac{e^{iT\langle z, \nu\rangle} - 1}{iT\langle z, \nu\rangle}\right\rvert \le \frac2{T\lvert\langle z, \nu\rangle\rvert} \to 0 . $$ {#eq:larn-weyl-rate}
Both sides are linear in $u$, so the claim holds for all finite sums of such functions. These sums form a complex algebra of continuous functions on the compact torus. The algebra contains $1$, separates points and is closed under conjugation. By @thm:sw-complex it is dense in $C(T^n, \mathbb{C})$. Given $u$ and $\varepsilon > 0$, choose a sum $w$ with $\lvert u - w\rvert \le \varepsilon$ everywhere. Then $\lvert A_T(u) - A_T(w)\rvert \le \varepsilon$ and $\lvert\bar u - \bar w\rvert \le \varepsilon$. So $\lvert A_T(u) - \bar u\rvert \le 3\varepsilon$ for all large $T$, and all $\varphi$.

If an orbit does not meet an open set $V \ne \varnothing$, take a continuous $u \ge 0$ that is $0$ outside $V$ and positive somewhere in it. Its time average is $0$ for all $T$, but $\bar u > 0$. This is a contradiction.
:::

::: lean prop:larn-weyl
:::

For sequences in place of flows, such averages are the subject of Weyl's theorem on equal distribution [@weyl1916]. If $\langle z, \nu\rangle = 0$ with $z \ne 0$, then the function $\langle z, \varphi\rangle$ modulo $2\pi$ is constant on each orbit. So no orbit is dense, and the statement fails for $u = e^{i\langle z, \varphi\rangle}$. The proof gives no speed for all $u$. The bound @eq:larn-weyl-rate is poor when some $\lvert\langle z, \nu\rangle\rvert$ is small. These small divisors return in @sec:kam-small-divisors, where @def:kam-diophantine bounds them from below.

::: check chk:larn-theorem
1. A torus of dimension 3 has $\nu = (1, \sqrt2, 1 + \sqrt2)$. Is $\nu$ resonant? Is an orbit closed or dense?
2. Find $A \in \mathrm{GL}_2(\mathbb{Z})$ that carries $\nu = (2, 3)$ to $(1, 0)$.
3. For $\nu = (1, \sqrt2)$, find the time average of $\cos^2\varphi_1 \sin^2\varphi_2$ along any orbit.
:::
