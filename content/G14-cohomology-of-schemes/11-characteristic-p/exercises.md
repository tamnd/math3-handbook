---
title: Exercises
---

In these exercises $p$ is a prime number and $k$ is a field of characteristic $p$. Smooth schemes are separated and of finite type over $k$.

::: exercise exr:dgen-closed-forms {level=1}
Let $p = 3$.

1. Write $\omega = (z^{11} + 2z^5 + z^3)\,dz$ on $\mathbb{A}^1$ as a sum of an exact form and of a form $\sum_m a_m z^{3m+2}\,dz$. What is $C(\omega)$?
2. Show that $\omega = x^2y^3\,dx + x^3y^2\,dy$ on $\mathbb{A}^2$ is closed, compute $C(\omega)$, and decide if $\omega$ is exact. Find a function $h$ with $\omega = h^2\,dh$.
:::

::: exercise exr:dgen-witt-sum {level=1}
Let $p = 2$.

1. Compute $(1, 1) + (1, 0)$ in $W_2(\mathbb{F}_2)$. Which number modulo $4$ is $(1, 1)$?
2. Let $\mathbb{F}_4 = \{0, 1, \alpha, \alpha + 1\}$ with $\alpha^2 = \alpha + 1$. Show that $x = (\alpha, 0) \in W_2(\mathbb{F}_4)$ satisfies $x^2 + x + 1 = 0$. Deduce $W_2(\mathbb{F}_4) \cong (\mathbb{Z}/4)[T]/(T^2 + T + 1)$.
:::

::: exercise exr:dgen-twist {level=1}

1. Give an equation of $X'$ for the affine curve $X : y^2 = x^3 + tx + 1$ over $\mathbb{F}_5(t)$. Show that $X' = X$ if $X \subset \mathbb{A}^n$ has equations with coefficients in $\mathbb{F}_p$.
2. Let $k = \mathbb{F}_2(t)$, and let $X \subset \mathbb{P}^2_k$ be the conic $x^2 + xy + y^2 = tz^2$. Show that $X$ is smooth, that $X(k)$ is empty and that $X'(k)$ is not. So $X$ and $X'$ are not isomorphic over $k$.
:::

::: exercise exr:dgen-cartier-map {level=2}
Let $D = \frac{d}{dz}$ on $k[z]$, and let $D^{p-1}$ be its power.

1. Show that $C(f\,dz) = g\,dz'$ with the $g \in k[z']$ that satisfies $F^\ast g = -D^{p-1}(f)$.
2. Compute $C\bigl((1 + z + z^2)^4\,dz\bigr)$ for $p = 5$.
3. Deduce the identity $D^{p-1}\bigl(h^{p-1}\,D(h)\bigr) = -D(h)^p$ for all $h \in k[z]$. Check it for $p = 2$ by the product rule.
:::

::: exercise exr:dgen-supersingular {level=2}
Let $p$ be odd, and let $E$ be a curve $y^2 = f(x)$ over a perfect field $k$ as in @prop:dgen-hasse.

1. Let $f = x^3 + 1$ and $p \equiv 2$ modulo $3$. Show that $c = 0$, and that $E$ has exactly $p + 1$ points over $\mathbb{F}_p$.
2. For $f = x^3 + 1$ and $p = 5$ find a function $g$ on $U_y$ with $\frac{dx}{y} = dg$.
3. Let $L$ be the image of the map $F^\ast : H^1_{\mathrm{dR}}(E'/k) \to H^1_{\mathrm{dR}}(E/k)$. Show that $\dim_k L = 1$. Show that $L$ is the subspace $H^0(E, \Omega^1_E)$ if and only if $c = 0$.
:::

::: exercise exr:dgen-hodge-twist {level=2}

1. Let $X$ be smooth and proper over $k$. Show that $X$ and $X'$ have the same Hodge numbers and the same numbers $\dim_k H^m_{\mathrm{dR}}$.
2. Let $E$ be as in @prop:dgen-hasse with the coefficient $c$. Which coefficient belongs to $E'$?
3. Let $k$ be the field with $p^2$ elements. Show that $\#E(k) \equiv 1 - c^{p+1}$ modulo $p$. Check this for $y^2 = x^3 + x + 1$ and $p = 5$, where a computer counts $27$ points over the field with $25$ elements.
:::

::: exercise exr:dgen-hasse-compute {level=2 compute=true}
Compute the Hasse coefficient $c$ of $y^2 = x^3 + x + 1$ for all odd primes $p < 100$ with $p \neq 31$. For which of them is $c = 0$? Show that $c$ determines the number $N$ of points over $\mathbb{F}_p$ if $p > 16$, and find $N$ from $c$ for $p = 97$. Compare all the numbers with a direct count. Why do we leave out $31$?
:::

::: exercise exr:dgen-lift-affine {level=3}
Let $k$ be perfect and $X$ smooth over $k$. A lift of an open set $U \subset X$ is a sheaf of rings $\tilde{\mathcal{O}}_U$ on $U$ as in @sec:dgen-deligne-illusie. An isomorphism of lifts is linear over $W_2(k)$ and the identity on $\mathcal{O}_U$.

1. Show that each point of $X$ has an affine open neighbourhood with a lift. Show that two lifts of an affine open set $U$ are isomorphic. Show that the automorphisms of a lift are the maps $1 + pD : \tilde{y} \mapsto \tilde{y} + p\,D(y)$ with derivations $D \in \Gamma(U, \mathcal{T}_X)$.
2. Take a cover $\mathfrak{U}$ by affine open sets $U_\lambda$ with lifts $A_\lambda$, and isomorphisms $\psi_{\lambda\mu} : A_\lambda \to A_\mu$ on $U_\lambda \cap U_\mu$ for $\lambda < \mu$. Define $D_{\lambda\mu\nu}$ by $\psi_{\mu\nu}\psi_{\lambda\mu} = \psi_{\lambda\nu}(1 + pD_{\lambda\mu\nu})$. Show that this is a cocycle, and that its class in $H^2(X, \mathcal{T}_X)$ is $0$ if and only if $X$ has a lift.
3. Deduce that every smooth affine scheme and every smooth curve over $k$ has a lift.
:::

::: exercise exr:dgen-product-curves {level=3}
Let $k$ be any field, of characteristic $0$ or $p$. Let $C_1$ and $C_2$ be smooth projective curves over $k$ that are geometrically connected, of genus $g_1$ and $g_2$. Let $\mathcal{L}$ on $C_1$ and $\mathcal{M}$ on $C_2$ be invertible of positive degree, and let $\mathcal{N} = \mathcal{L} \boxtimes \mathcal{M}$ on $X = C_1 \times C_2$.

1. Show $H^j(X, \Omega^i_X \otimes \mathcal{N}) = 0$ for $i + j > 2$. No lift is needed, and no condition on $p$.
2. Let $g_1 \geq 1$ and $g_2 \geq 2$. Choose $\mathcal{M}$ with $H^1(X, \Omega^1_X \otimes \mathcal{N}) \neq 0$. So the bound $i + j > n$ in @thm:dgen-vanishing cannot be replaced by $i + j \geq n$.
:::

::: exercise exr:dgen-obstruction {level=4 source=deligneillusie1987}
Let $k$ be perfect and $X$ smooth over $k$, of any dimension. For an affine cover $(U_\lambda)$ of $X$ a *splitting* consists of $\mathcal{O}_{X'}$-linear maps $\hat{f}_\lambda : \Omega^1_{U'_\lambda} \to F_\ast\Omega^1_{U_\lambda}$ and, for $\lambda < \mu$, linear maps $\hat{h}_{\lambda\mu}$ from $\Omega^1_{X'}$ to $F_\ast\mathcal{O}_X$ on $U'_\lambda \cap U'_\mu$. The values of $\hat{f}_\lambda$ are closed forms, and $\hat{f}_\lambda$ induces $C^{-1}$. Moreover $\hat{f}_\mu - \hat{f}_\lambda = d \circ \hat{h}_{\lambda\mu}$ and $\hat{h}_{\lambda\mu} + \hat{h}_{\mu\nu} = \hat{h}_{\lambda\nu}$. We show that $X$ has a lift to $W_2(k)$ if and only if there is a splitting for some affine cover. This is a part of [@deligneillusie1987, Section 3].

1. Let $A_\lambda$, $\psi_{\lambda\mu}$ and $D_{\lambda\mu\nu}$ be as in @exr:dgen-lift-affine, for a cover so fine that each $A_\lambda$ has a lift of Frobenius $G_\lambda$. Let $f_\lambda$ be the map of $G_\lambda$. Define $h_{\lambda\mu}$ by the comparison of $G_\mu$ with $\psi_{\lambda\mu}G_\lambda\psi_{\lambda\mu}^{-1}$, and show $f_\mu - f_\lambda = d \circ h_{\lambda\mu}$.
2. Show that $(h_{\lambda\mu} + h_{\mu\nu} - h_{\lambda\nu})(dy') = D_{\lambda\mu\nu}(y)^p$.
3. Deduce that a lift gives a splitting.
4. Let a splitting be given for the same cover. Find linear maps $g_\lambda : \Omega^1_{U'_\lambda} \to F_\ast\mathcal{O}_{U_\lambda}$ with $\hat{f}_\lambda - f_\lambda = d \circ g_\lambda$. Show that the maps $\hat{h}_{\lambda\mu} - h_{\lambda\mu} - g_\mu + g_\lambda$ have their values in $\mathcal{O}_{X'}$. Conclude that $X$ has a lift.
:::

::: exercise exr:dgen-lean {level=2 lean=true}
Let $B$ be an algebra over a ring $k$, and let $p = 0$ in $B$. Prove in Lean that $d(f^p) = 0$ in the module of differentials, and that $d$ is linear for the multiplication by $p$th powers.

```lean
import Mathlib.RingTheory.Kaehler.Basic
import Mathlib.Algebra.CharP.Defs

open KaehlerDifferential

variable (k B : Type*) [CommRing k] [CommRing B] [Algebra k B]

theorem d_pow_char (p : ℕ) [CharP B p] (f : B) : D k B (f ^ p) = 0 := by
  sorry

theorem d_pow_char_mul (p : ℕ) [CharP B p] (f g : B) :
    D k B (f ^ p * g) = f ^ p • D k B g := by
  sorry
```
:::

## Talk about it

1. The sequence $E_1^{i,j}$ for a smooth projective scheme over $\mathbb{Q}$ degenerates, and the proof looks at finite fields. What is it about dimensions that makes this possible?
2. Explain "division by $p$" to a friend who knows only that $p = 0$ in $k$. Which part does $W_2(k)$ play?
3. Compare the use of $\dim X < p$ in this chapter with the use of a denominator $m + 1$ in the integral of $z^m\,dz$. Are they the same obstacle?

Project: extend the program to a smooth plane curve $g(x, y) = 0$ of degree $4$ over $\mathbb{F}_p$. Its forms have a basis of three elements, and $C$ has a matrix of size $3$. Find the matrix for some curves, and compare its trace with the number of points modulo $p$.
