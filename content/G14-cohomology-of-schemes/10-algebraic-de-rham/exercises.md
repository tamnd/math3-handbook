---
title: Exercises
---

In these exercises $k$ is a field, and smooth schemes are separated and of finite type over $k$.

::: exercise exr:adrc-three-points {level=1}
Let $k$ have characteristic $0$ and $X = \mathbb{A}^1 \smallsetminus \{0, 1, -1\}$. Give a basis of $H^1_{\mathrm{dR}}(X/k)$. Write the classes of $\frac{dz}{z^3 - z}$ and of $\frac{z\,dz}{(z^2 - 1)^2}$ in this basis.
:::

::: exercise exr:adrc-quadric {level=1}
Draw the Hodge diamond of $\mathbb{P}^1 \times \mathbb{P}^1$. Find the ring $\bigoplus_n H^n_{\mathrm{dR}}(\mathbb{P}^1 \times \mathbb{P}^1/k)$ by generators and relations, and the class $c_1(\mathcal{O}(a, b))$ in it.
:::

::: exercise exr:adrc-dlog {level=1}
Let $u$ be a unit on a smooth scheme $X$ over $k$. Show that $\frac{du}{u}$ is closed and that $u \mapsto \bigl[\frac{du}{u}\bigr]$ is a homomorphism $\Gamma(X, \mathcal{O}_X)^\times \to H^1_{\mathrm{dR}}(X/k)$. Find its kernel for $X = \mathbb{G}_m$, in characteristic $0$ and in characteristic $\ell > 0$.
:::

::: exercise exr:adrc-node {level=2}
Let $k$ have characteristic $0$ and $B = k[x, y]/(xy)$, the ring of two lines that cross.

1. Find a basis of $\Omega_{B/k}$ over $k$, and show that $x\,dy$ is not $0$ but $x \cdot x\,dy = y \cdot x\,dy = 0$.
2. Compute the cohomology of $B \to \Omega_{B/k} \to \Omega^2_{B/k}$.
3. Compute $\Omega_{B/k}/dB$. Which two facts about smooth curves fail here?
:::

::: exercise exr:adrc-punctured-plane {level=2}
Let $k$ have characteristic $0$ and $X = \mathbb{A}^2 \smallsetminus \{0\}$. Compute all $H^n_{\mathrm{dR}}(X/k)$, and give a cochain for a basis of $H^3_{\mathrm{dR}}(X/k)$. Why does the result show that $X$ is not affine? Which sphere has the same Betti numbers?
:::

::: exercise exr:adrc-residue-sequence {level=2}
Let $k$ have characteristic $0$, and let $X$ be a smooth projective curve that is geometrically connected, of genus $g$. Let $P_1, \dots, P_r \in X(k)$ with $r \geq 1$, $D = \sum P_i$ and $j : U = X \smallsetminus D \to X$.

1. Show that $\mathcal{O}_X \to \Omega^1_X(\log D)$ has the same hypercohomology as $j_\ast\mathcal{O}_U \to j_\ast\Omega^1_U$, and that this is $H^n_{\mathrm{dR}}(U/k)$. For $m \geq 1$ compare $\mathcal{O}_X(mD)/\mathcal{O}_X((m-1)D)$ with the next quotient of forms.
2. Deduce an exact sequence $0 \to H^1_{\mathrm{dR}}(X/k) \to H^1_{\mathrm{dR}}(U/k) \to k^r \to k \to 0$. What is $\dim_k H^1_{\mathrm{dR}}(U/k)$? Compare with two examples of the text.
:::

::: exercise exr:adrc-chern-line {level=2}
Use the cover $U_0$, $U_1$ of $\mathbb{P}^1$ and $z = x_1/x_0$. Give cochains for $c_1(\mathcal{O}(m))$ and, from the bases $dz$ and $dw$ with $w = z^{-1}$, for $c_1(\Omega^1_{\mathbb{P}^1})$. Compare the two results.
:::

::: exercise exr:adrc-two-quadrics {level=2}
Let $X$ be a smooth projective surface that is geometrically connected.

1. Show $h^{1,1} = 2h^{1,0} - \chi(X, \Omega^1_X)$.
2. Let $X \subset \mathbb{P}^4$ be a smooth complete intersection of two quadrics. Find $h^{1,0}$, $h^{0,1}$, $h^{0,2}$ and $h^{1,1}$. What are the dimensions of the groups $H^n_{\mathrm{dR}}(X/k)$?
:::

::: exercise exr:adrc-gysin {level=3}
Let $k$ have characteristic $0$, let $X$ be a smooth curve over $k$, $P \in X(k)$ and $U = X \smallsetminus \{P\}$. Deduce from @exr:adrc-residue-sequence a long exact sequence
$$ \cdots \to H^{n-2}_{\mathrm{dR}}(P/k) \xrightarrow{\ \gamma\ } H^n_{\mathrm{dR}}(X/k) \to H^n_{\mathrm{dR}}(U/k) \to H^{n-1}_{\mathrm{dR}}(P/k) \to \cdots . $$
Show that $\gamma(1) = c_1(\mathcal{O}_X(P))$. For projective and geometrically connected $X$ deduce that $c_1(\mathcal{O}_X(P)) \neq 0$.
:::

::: exercise exr:adrc-abelian-surface {level=3}
Let $k$ have a characteristic different from $2$, and let $X = E \times E'$ be the product of two curves as in @prop:adrc-elliptic. Find the Hodge diamond and all $\dim_k H^n_{\mathrm{dR}}(X/k)$. Show that the product gives an isomorphism $\Lambda^2H^1_{\mathrm{dR}}(X/k) \cong H^2_{\mathrm{dR}}(X/k)$.
:::

::: exercise exr:adrc-pole-order {level=3 compute=true}
Let $k$ have characteristic $0$, let $f \in k[x]$ have the degree $2g + 1$ and no multiple root, and let $U$ be the curve $y^2 = f(x)$. It is the complement of one point $O$ in a smooth projective curve $X$ of genus $g$. At $O$ the functions $x$ and $y$ have poles of the orders $2$ and $2g + 1$.

1. Show that $x^i\,dx/y$ with $0 \leq i < 2g$ is a basis of $H^1_{\mathrm{dR}}(U/k)$. Find the order of $x^i\,dx/y$ at $O$.
2. Let $P_m$ be the space of the classes of forms on $U$ with a pole of order at most $m$ at $O$. Find $\dim_k P_m$ for all $m \geq 0$. What is $P_0$?
3. For $f = x^5 + 1$ write $x^8\,dx/y$, $x^9\,dx/y$ and $x^{13}\,dx/y$ in the basis by hand. Check the results with the program of this chapter.
4. Use the program for $y^2 = x^7 - x + 1$ and $n = 6, \dots, 12$. Which prime numbers can divide the denominators for $x^n\,dx/y$?
:::

::: exercise exr:adrc-periods {level=4}
Let $E$ be the curve $y^2 = x^3 + ax + b$ over $\mathbb{C}$, as in @prop:adrc-elliptic, and $\omega = dx/y$. The space $E^{\mathrm{an}}$ is a torus $\mathbb{R}^2/\mathbb{Z}^2$. We choose its coordinates $t_1$, $t_2$ such that $dt_1 \wedge dt_2$ agrees with the orientation of $E^{\mathrm{an}}$ as a complex manifold. Let $\gamma_1$, $\gamma_2$ be the loops of $t_1$ and $t_2$, moved away from $O$. Put $\omega_i = \int_{\gamma_i}\omega$ and $\eta_i = \int_{\gamma_i}x\omega$. We show the relation of Legendre,
$$ \omega_1\eta_2 - \omega_2\eta_1 = 8\pi i . $$

1. Let $\alpha$, $\beta$ be closed smooth forms of degree $1$ on the torus with the integrals $\alpha_i$, $\beta_i$ over $\gamma_i$. Show $\int \alpha \wedge \beta = \alpha_1\beta_2 - \alpha_2\beta_1$.
2. Let $\rho$ be a smooth function that is $1$ near $O$ and $0$ outside a small disc around $O$. Show that $\tilde{\eta} = x\omega - d(2\rho x^2/y)$ is a closed smooth form on all of $E^{\mathrm{an}}$ with the integrals $\eta_1$, $\eta_2$. How does it come from the cocycle $[\eta]$?
3. Compute $\int \omega \wedge \tilde{\eta}$ by Stokes' theorem and a residue at $O$.
4. Compare with @thm:adrc-poincare: which number did the algebraic trace give, and which factor comes from topology? Deduce that $[\omega]$ and $[\eta]$ go to a basis of $H^1(E^{\mathrm{an}}, \mathbb{C})$.
:::

::: exercise exr:adrc-lean {level=2 lean=true}
Prove in Lean that $d(z^m) = mz^{m-1}\,dz$ in the module of differentials of $k[z]$ over $k$. Deduce that $d(z^\ell) = 0$ in characteristic $\ell$.

```lean
import Mathlib.RingTheory.Kaehler.Basic
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.Algebra.CharP.Defs

open Polynomial KaehlerDifferential

variable (k : Type*) [Field k]

theorem d_pow (m : ℕ) :
    D k k[X] (X ^ m) = ((m : k[X]) * X ^ (m - 1)) • D k k[X] X := by
  sorry

theorem d_pow_char (l : ℕ) [CharP k l] : D k k[X] (X ^ l) = 0 := by
  sorry
```
:::

## Talk about it

1. Which results of this chapter hold over every field, and which need characteristic $0$? Is there a pattern for affine and for projective schemes?
2. A cochain for a class on a curve is a pair of forms and a function. Explain to a reader of calculus what the function is for.
3. The Hodge numbers of a surface are finer than its Betti numbers. Find two diamonds in this chapter with the same $\dim_k H^1_{\mathrm{dR}}$ and different $h^{0,2}$.

Project: extend the program to plane curves $y^r = f(x)$ over a field with $\ell$ elements. For projective $X$ the groups are finite, but for the affine curve they are not. Which classes on the affine curve come from $X$?
