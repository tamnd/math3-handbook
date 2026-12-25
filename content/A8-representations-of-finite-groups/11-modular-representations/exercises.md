---
title: Exercises
---

::: exercise exr:modr-s3-simples {level=1}
Show that the trivial module and $V_0$ are the only simple $\mathbb{F}_2[S_3]$-modules. Use $\dim J = 1$ from @sec:modr-indecomposable.
:::

::: exercise exr:modr-a4-regular {level=1}
Show that $A_4$ has $3$ classes of $2$-regular elements and $2$ classes of $3$-regular elements. How many simple $\overline{\mathbb{F}}_3[A_4]$-modules are there?
:::

::: exercise exr:modr-c3-radical {level=1}
Let $G = \langle g \rangle \cong C_3$. Show that $J(\mathbb{F}_3[G])$ has the basis $g - 1$, $(g - 1)^2$.
:::

::: exercise exr:modr-c7 {level=1}
Find the Brauer characters at $g$ of the three simple $\mathbb{F}_2[C_7]$-modules, with $F$ as in @sec:modr-brauer.
:::

::: exercise exr:modr-cyclic-snf {level=2}
Prove part 2 of @prop:modr-cyclic-p without Jordan form. Use @thm:snf-elementary for the module over $k[x]$.
:::

::: exercise exr:modr-p-group-count {level=2}
Prove part 1 of @prop:modr-p-group by counting. Let $G$ be a $p$-group acting on a finite $\mathbb{F}_p$-space $V \ne 0$. Show that the number of fixed vectors is divisible by $p$. Then treat any $k$ of characteristic $p$.
:::

::: exercise exr:modr-s3-reduction {level=2}
Let $\rho$ be the representation of $S_3$ on the lattice $L$ of sum $0$ in $\mathbb{Z}^3$. Find a composition series of $L/3L$ over $\mathbb{F}_3$, and so check the row of $\chi_2$ in $D_{S_3, 3}$. Do the same for $L/2L$ over $\mathbb{F}_2$.
:::

::: exercise exr:modr-coprime-brauer {level=2}
Let $p \nmid |G|$. Use @cor:modr-coprime to show that each Brauer character $\varphi_j$ is an irreducible character, and that $\varphi_V$ determines the $k[G]$-module $V$ up to isomorphism.
:::

::: exercise exr:modr-cyclic-cartan {level=2}
Let $G = C_p \times C_m$ with $p \nmid m$, and let $k \supseteq F$ be algebraically closed. Find $l$, the simple modules, $D$ and $C$.
:::

::: exercise exr:modr-klein {level=2}
Let $k = \mathbb{F}_2$, $G = \langle a, b \rangle \cong C_2 \times C_2$, and $n \ge 1$. On $V = k^n \oplus k^n$, let $a$ act by $(u, w) \mapsto (u, w + u)$ and $b$ by $(u, w) \mapsto (u, w + Nu)$, with $N = J_n(0)$. Show that this is a module, and that each endomorphism has the form $(u, w) \mapsto (Tu, Tw + Su)$ with $T$ a polynomial in $N$. Deduce that $V$ is indecomposable.
:::

::: exercise exr:modr-abelian-count {level=3}
Prove @thm:modr-number-simples for abelian $G$ directly. Write $G = P \times H$ with $P$ a $p$-group and $p \nmid |H|$, and use @prop:modr-p-group.
:::

::: exercise exr:modr-defect-column {level=3}
In @thm:modr-defect-zero, let $S = \bar\chi$. Show that the column of $S$ in $D$ has one nonzero entry, a $1$ in the row of $\chi$, and that $P_S = S$. Check that this agrees with @thm:modr-cdc. Then check that $\chi_2$ of $S_3$ vanishes on the elements of even order.
:::

::: exercise exr:modr-a4-cartan {level=3}
Find $D$ and $C$ for $A_4$ at $p = 2$, over $k \supseteq \mathbb{F}_4$. Find the principal indecomposable modules.
:::

::: exercise exr:modr-cauchy-binet {level=3}
Use the Cauchy-Binet formula to write $\det D^{\mathsf T}D$ as a sum of squares of minors of $D$. Find $\det C = 8$ for $S_4$ at $p = 2$ and $\det C = 3$ for $S_3$ at $p = 3$ this way.
:::

::: exercise exr:modr-reciprocity {level=4 source=serre1977}
Prove @thm:modr-cdc in three steps.

1. Show that $\dim_k \operatorname{Hom}_{k[G]}(P_j, M)$ is the number of times $S_j$ is a composition factor of $M$.
2. Take as known [@serre1977, Part III] that $P_j$ lifts to a representation with a character $\Phi_j$ such that $\langle \Phi_j, \chi \rangle = \dim_k \operatorname{Hom}_{k[G]}(P_j, \bar\chi)$ for each $\chi$. Show that $\Phi_j = \sum_\chi d_{\chi j}\chi$.
3. Compare Brauer characters on the $p$-regular classes.
:::

::: exercise exr:modr-brauer-nesbitt {level=4 source=brauernesbitt1941}
Prove @thm:modr-brauer-nesbitt in three steps.

1. Show that $\operatorname{tr}_S(g) = \operatorname{tr}_S(g_{p'})$ for each $g$ and each module $S$.
2. Let $c_j \in R$ with $\sum_j c_j\varphi_j = 0$. Show that $\theta(c_j) = 0$ for all $j$.
3. Use that every nonzero element of $R$ is $u\pi^e$ with $u$ a unit and one fixed $\pi$, since $R$ is a discrete valuation ring [@serre1977, Part III], to finish.
:::

::: exercise exr:modr-specht {level=3 compute=true}
With the package `examples/A8/modular`, reduce the Specht modules of $S_4$ and $S_5$ modulo $2$ and $3$. The package builds them; Chapter 9 of this volume constructs them by hand. Find the composition factors, $D$, $C$ and $\det C$.
:::

::: exercise exr:modr-frobenius-lean {level=2 lean=true}
Mathlib proves $(x + y)^p = x^p + y^p$ in characteristic $p$ as `add_pow_char`, and $p = 0$ in $\mathbb{Z}/p$ as `ZMod.natCast_self`. Fill in the proofs.

```lean
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Data.ZMod.Basic

example {R : Type*} [CommRing R] (p : ℕ) [Fact p.Prime] [CharP R p] (x y : R) :
    (x + y) ^ p = x ^ p + y ^ p := by
  sorry

example (p : ℕ) [Fact p.Prime] (x y : ZMod p) : (x + y) ^ p = x ^ p + y ^ p := by
  sorry

example (p : ℕ) : (p : ZMod p) = 0 := by
  sorry
```
:::

::: lean exr:modr-frobenius-lean
:::
