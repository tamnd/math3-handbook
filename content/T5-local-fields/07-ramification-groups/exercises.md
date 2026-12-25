---
title: Exercises
---

::: exercise exr:lrmg-zeta-five {level=1}
Find the ramification groups of $\mathbb{Q}_5(\zeta_5)$ over $\mathbb{Q}_5$ and the Herbrand function. Do the same for $\mathbb{Q}_p(\zeta_p)$ with any prime $p$.
:::

::: exercise exr:lrmg-sqrt-three {level=1}
Find the break of $\mathbb{Q}_3(\sqrt3)$ over $\mathbb{Q}_3$. Then show that $0$ is the break of each ramified quadratic extension of $\mathbb{Q}_p$ with $p$ odd.
:::

::: exercise exr:lrmg-phi-nine {level=1}
Compute $\varphi_{L/K}(u)$ for $L = \mathbb{Q}_3(\zeta_9)$, $K = \mathbb{Q}_3$ and $u = 0, 1, 2, 3$. Compute $\psi_{L/K}(v)$ for $v = 1, 2$. Draw the graph.
:::

::: exercise exr:lrmg-norms-unramified {level=1}
Find the norm group of $\mathbb{Q}_2(\sqrt5)$ as a union of square classes. Is $2$ a norm? Give an element with the norm $-1$.
:::

::: exercise exr:lrmg-subgroup-upper {level=2}
Let $G$ be the group of $\mathbb{Q}_3(\zeta_9)$ over $\mathbb{Q}_3$, and let $H$ be its subgroup of order $3$. Find $H^v$ and $H \cap G^v$ for all $v \geq -1$. For which $v$ are they different? Then find the break of the cubic subfield of $\mathbb{Q}_3(\zeta_9)$.
:::

::: exercise exr:lrmg-biquadratic {level=2}
1. Find the upper and the lower breaks of $\mathbb{Q}_2(\sqrt2, \sqrt3)$ from its quadratic subfields.
2. Do the same for $\mathbb{Q}_2(\sqrt2, \sqrt5)$.
3. Let $L/K$ have the group $\mathbb{Z}/2 \times \mathbb{Z}/2$. Show that the two largest of the breaks of the three quadratic extensions of $K$ in $L$ are equal.
:::

::: exercise exr:lrmg-tame {level=2}
Show that $L/K$ is tame if and only if $G_1 = 1$. Then show that $L^{G_1}$ is a tame extension of $K$ and contains each tame extension of $K$ in $L$.
:::

::: exercise exr:lrmg-artin-schreier {level=2}
Let $K = \mathbb{F}_p((t))$ and $L = K(y)$ with $y^p - y = t^{-1}$. By @prop:kumm-artin-schreier the automorphisms of $L/K$ map $y$ to $y + a$ with $a \in \mathbb{F}_p$. Show that $L/K$ is totally ramified of degree $p$, that $\frac1y$ is a uniformizer, and that the break is $1$. Then replace $t^{-1}$ by $t^{-m}$ with a number $m \geq 1$ that is prime to $p$, and show that the break is $m$.
:::

::: exercise exr:lrmg-a5-s4 {level=2}
1. Show that $A_5$ is not the Galois group of a polynomial over a local field.
2. Let $S_4$ be the Galois group of an extension of $\mathbb{Q}_p$. Show that $p = 2$, and find $G_0$ and $G_1$.
3. Show that $x^4 + 2x + 2$ has the group $S_4$ over $\mathbb{Q}_2$. Use the numbers $y = x_1x_2 + x_3x_4$ for the roots $x_1, \dots, x_4$. They are the roots of $y^3 - 8y - 4$, and the discriminant of both polynomials is $1616 = 16 \cdot 101$.
:::

::: exercise exr:lrmg-psi-whole {level=2}
Show that $\psi_{L/K}(v)$ is a whole number if $v \geq -1$ is one. Give an example in which $\varphi_{L/K}(u)$ is not a whole number for a whole number $u$. Show that $\psi_{L/K}$ is convex.
:::

::: exercise exr:lrmg-norm-squares {level=2}
Show that the norm group of a quadratic extension $L/K$ contains $K^{\times2}$, and that it contains $-d$ for $L = K(\sqrt d)$, if the characteristic of $K$ is not $2$. Find the norm group of $\mathbb{Q}_2(i)$. Which odd whole numbers are sums of two squares in $\mathbb{Q}_2$?
:::

::: exercise exr:lrmg-commutator {level=3}
Let $\sigma \in G_i$ and $\tau \in G_j$ with $i, j \geq 1$. Show that $\sigma\tau\sigma^{-1}\tau^{-1} \in G_{i + j}$. Show more precisely that for a fixed uniformizer
$$ \theta_{i + j}(\sigma\tau\sigma^{-1}\tau^{-1}) = (j - i)\,\theta_i(\sigma)\theta_j(\tau) . $$
Hint: write $\sigma(\Pi) = \Pi(1 + a)$ and $\tau(\Pi) = \Pi(1 + b)$, and compare $\sigma\tau(\Pi)$ with $\tau\sigma(\Pi)$.
:::

::: exercise exr:lrmg-breaks-congruent {level=3}
Let $k$ have the characteristic $p > 0$. Show that any two breaks $i, j \geq 1$ in the lower numbering are congruent modulo $p$. Check this for $\mathbb{Q}_p(\zeta_{p^n})$. Hint: take the largest break for $j$, and use @exr:lrmg-commutator.
:::

::: exercise exr:lrmg-quaternion {level=3}
Let $L/K$ be a totally ramified Galois extension whose group is the quaternion group $\{\pm1, \pm i, \pm j, \pm k\}$. Suppose that $G_1 = G$, $G_2 = G_3 = \{\pm1\}$ and $G_4 = 1$.

1. Compute the upper breaks. Why is there no contradiction to @thm:lrmg-hasse-arf?
2. Find the breaks of the fields between $K$ and $L$ that are Galois over $K$.
3. Show that the residue field of $K$ has at least $4$ elements.
:::

::: exercise exr:lrmg-norm-tame {level=3}
Let $L/K$ be a cyclic extension of local fields that is totally ramified and tame of degree $e$, and let $q$ be the number of elements of $k$. Describe the norm $U_L \to U_K$ level by level, as in @lem:lrmg-norm-filtration. Conclude that $[K^\times : N_{L/K}(L^\times)] = e$.
:::

::: exercise exr:lrmg-hasse-arf {level=4 source=hasse1930}
Let $L/K$ be a Galois extension with an abelian group $G$, let $p > 0$ be the characteristic of $k$, and let $m = \lvert G_0/G_1 \rvert$.

1. Let $t \geq 1$ be a break in the lower numbering. Show that $m$ divides $t$. Hint: compute $\theta_t(\sigma\tau\sigma^{-1})$ for $\sigma \in G_0$ and $\tau \in G_t$.
2. Show that all upper breaks are whole numbers if the order of $G_1$ divides $p^2$.
3. Where does the argument stop if $G_1$ is cyclic of order $p^3$?
:::

::: exercise exr:lrmg-small-degrees {level=2 compute=true}
Compute the breaks of all quadratic and of all cubic Galois extensions of $\mathbb{Q}_2$ and of $\mathbb{Q}_3$. For the ramified cubic extensions of $\mathbb{Q}_3$ go through the Eisenstein polynomials $x^3 + ax^2 + bx + c$ with coefficients from $0$ to $26$, and keep those with a square as discriminant. Then prove from @eq:lrmg-polygon-points what you see.
:::

::: exercise exr:lrmg-lean-inertia {level=1 lean=true}
In Mathlib `A.decompositionSubgroup K` is the group of the automorphisms of `L` over `K` that map the valuation ring `A` to itself, and `A.inertiaSubgroup K` is the inertia group in it. Prove that the inertia group is a normal subgroup.

```lean
import Mathlib.RingTheory.Valuation.RamificationGroup

example (K : Type*) {L : Type*} [Field K] [Field L] [Algebra K L]
    (A : ValuationSubring L) : (A.inertiaSubgroup K).Normal := by
  sorry
```

For the higher groups prove the main step: if $g$ is trivial modulo an ideal $I$ that the group maps to itself, then so is each conjugate of $g$.

```lean
import Mathlib.RingTheory.Valuation.RamificationGroup

example {G R : Type*} [Group G] [CommRing R] [MulSemiringAction G R] (I : Ideal R)
    (hI : ∀ g : G, ∀ x ∈ I, g • x ∈ I) (g h : G) (hg : ∀ x : R, g • x - x ∈ I) (x : R) :
    (h * g * h⁻¹) • x - x ∈ I := by
  sorry
```
:::

::: lean exr:lrmg-lean-inertia
:::

## Talk about it

- Two extensions can have the same group, the same $e$ and the same $f$, and still different breaks. What does a break tell you about the arithmetic of a field that the group does not?
- Lower numbers are right for subgroups and upper numbers for quotients. Is there a numbering that is right for both? Try to find a reason with $\mathbb{Q}_2(\zeta_8)$.
- Teach it: explain to a friend, with the four roots of $x^4 + 1$ in @fig:lrmg-opening, what it means that one automorphism is nearer to the identity than another.
- Project: choose five Eisenstein polynomials of degree $4$ over $\mathbb{Q}_2$. Draw their ramification polygons with a program. Which of them can belong to a Galois extension?
