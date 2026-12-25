---
title: Exercises
---

::: exercise exr:bpq-golden {level=1}
Show that $(1 + \sqrt 5)/2$ is an algebraic integer, and that $\frac12$ and $(1 + \sqrt 5)/4$ are not.
:::

::: exercise exr:bpq-order-15 {level=1}
Use the degrees to show that a group of order $15$ has $15$ linear characters, so that it is abelian.
:::

::: exercise exr:bpq-order-8 {level=1}
Find the degrees of the irreducible characters of a group of order $8$ that is not abelian with @cor:bpq-order-p2, and compare them with the tables of $D_4$ and $Q_8$ in Chapter 4.
:::

::: exercise exr:bpq-determinant {level=2}
Prove that part 3 of @prop:bpq-module-criterion implies part 1 without the theory of modules over $\mathbb{Z}$. Let $m_1, \dots, m_r$ generate $M$, write $\alpha m_i = \sum_j a_{ij}m_j$ with $a_{ij} \in \mathbb{Z}$, and use the determinant of $\alpha I - A$.
:::

::: exercise exr:bpq-rational-root {level=2}
Prove part 2 of @prop:bpq-rational directly. Write the rational root as $a/b$ in lowest terms and multiply the equation by $b^n$.
:::

::: exercise exr:bpq-order-p3 {level=2}
Let $G$ be a group of order $p^3$ that is not abelian. Show that $|Z(G)| = p$. Then show that $\chi(1)^2 \le [G : Z(G)]$ for each $\chi \in \operatorname{Irr}(G)$, and use @cor:bpq-center-degree to give a second proof that each degree is $1$ or $p$.
:::

::: exercise exr:bpq-mobius {level=2}
Prove that $r_n(1)$ of @prop:bpq-primitive-sums is $0$ if $p^2 \mid n$ for a prime $p$, and is $(-1)^r$ if $n$ is a product of $r$ distinct primes. Show first that $r_{ab}(1) = r_a(1)r_b(1)$ when $\gcd(a, b) = 1$.
:::

::: exercise exr:bpq-pq {level=2}
Let $p < q$ be primes with $p \nmid q - 1$. Show with characters that each group of order $pq$ is abelian, and so cyclic.
:::

::: exercise exr:bpq-half-sums {level=2}
Let $\varepsilon$ and $\eta$ be $n$th roots of unity. Show that $(\varepsilon + \eta)/2$ is an algebraic integer exactly when $\eta = \pm\varepsilon$. Write it as $\eta\beta$ with $\beta = (1 + \xi)/2$, and show that each companion of $\beta$ lies in $\mathbb{Z}[\beta]$.
:::

::: exercise exr:bpq-frobenius-count {level=2}
Let $G$ be a Frobenius group with complement $H$ and kernel $N$. Show that no element of $H$ other than $1$ commutes with an element of $N$ other than $1$. Deduce that $|H|$ divides $|N| - 1$, and check this for $S_3$, $A_4$ and $F_{20}$.
:::

::: exercise exr:bpq-compute {level=2 compute=true}
With the package `examples/A8/algint`, compute the central characters of $S_5$ and of $\mathrm{GL}_2(\mathbb{F}_3)$, and list the cells of their tables where @thm:bpq-class-lemma applies, without the class of $1$ and the linear characters. Check that the class sum of the $5$-cycles of $S_5$ acts as $4$ in the representation of degree $6$.
:::

::: exercise exr:bpq-lean {level=2 lean=true}
Mathlib proves @prop:bpq-character-values as `Representation.isIntegral_character`, and @thm:bpq-ring as `IsIntegral.add` and `IsIntegral.mul`. Show that $\chi(g)\chi(h) + \chi(gh)$ is an algebraic integer.

```lean
import Mathlib.RepresentationTheory.Character

example {k G V : Type*} [Field k] [Group G] [Finite G] [AddCommGroup V] [Module k V]
    [FiniteDimensional k V] (ρ : Representation k G V) (g h : G) :
    IsIntegral ℤ (ρ.character g * ρ.character h + ρ.character (g * h)) := by
  sorry
```
:::

::: lean exr:bpq-lean
:::

::: exercise exr:bpq-kronecker {level=3}
Let $\alpha = c(\zeta)$ with $c \in \mathbb{Q}[x]$ and $\zeta = e^{2\pi i/n}$, with $\alpha \ne 0$. Suppose that each $c(\zeta^j)$ with $j$ prime to $n$ is an algebraic integer of absolute value at most $1$. Show that $\alpha$ is a root of unity. Use the polynomials $\prod_j (x - c(\zeta^j)^m)$ for $m \ge 1$.
:::

::: exercise exr:bpq-class-center {level=3}
Let $\chi \in \operatorname{Irr}(G)$ with kernel $K$, and let $C$ be a class with $\gcd(|C|, \chi(1)) = 1$ and $\chi(g) \ne 0$ for $g \in C$. Show that $gK$ lies in the center of $G/K$. Deduce that in a simple group that is not abelian, $\chi(g) = 0$ whenever $\chi \ne 1$, $g \ne 1$ and $\gcd(|C|, \chi(1)) = 1$. Check this on the table of $A_5$.
:::

::: exercise exr:bpq-minimal-normal {level=3}
Let $G$ have order $p^aq^b$, and let $N$ be a minimal normal subgroup of $G$. Show that $N$ is abelian, that $N$ is a $p$-group or a $q$-group, and that each element of $N$ other than $1$ has prime order.
:::

::: exercise exr:bpq-frobenius-abelian {level=3}
Let $G$ be a Frobenius group with an abelian complement $H$ and kernel $N$. Show that each $\theta_\psi$ of @thm:bpq-frobenius-kernel is linear, that $\psi \mapsto \theta_\psi$ preserves products, and that $G/N \cong H$. Find the four $\theta_\psi$ for $F_{20}$.
:::

::: exercise exr:bpq-tate {level=4 source=serre1977}
Prove @cor:bpq-center-degree. Let $\rho$ have the character $\chi$ of degree $d$, and let $Z = Z(G)$. For $m \ge 1$, let $G^m$ act on $V^{\otimes m}$ by $\rho(g_1) \otimes \dots \otimes \rho(g_m)$. Show that this representation is irreducible, that the subgroup of the $(z_1, \dots, z_m) \in Z^m$ with $z_1 \cdots z_m = 1$ acts as the identity, and deduce that $d^m$ divides $[G : Z]^m|Z|$ for each $m$.
:::

::: exercise exr:bpq-matsuyama {level=4 source=matsuyama1973}
This exercise starts a proof of @thm:bpq-burnside without characters, as in [@goldschmidt1970] and [@matsuyama1973]. Let $G$ be a group of order $p^aq^b$ that is not solvable, of least order.

1. Show that each proper subgroup of $G$ is solvable, and that $G$ is simple, not abelian, with $a, b \ge 1$.
2. Let $P$ and $Q$ be a Sylow $p$-subgroup and a Sylow $q$-subgroup. Show that $G = PQ$ as a set.
3. Let $g \in Z(Q)$ with $g \ne 1$, with class $C$. Show that $|C| = p^k$ with $k \ge 1$, and that $P$ acts transitively on $C$ by conjugation.
4. Show that $G$ is generated by the conjugates $xgx^{-1}$ with $x \in P$, and that $C_G(g)$ is a proper solvable subgroup that contains $Q$.

The papers then show that such a group cannot exist.
:::
