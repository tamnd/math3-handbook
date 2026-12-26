---
title: Exercises
---

::: exercise exr:acmp-roots {level=1}
Find all solutions of $x^2 \equiv -1$ modulo $5$, $25$ and $125$, and draw them as a tree. Why are there two at every level?
:::

::: exercise exr:acmp-geometric {level=1}
Show that $1 - x$ is a unit of $k[[x]]$, and give its inverse. Then find the inverse of $1 - 2x$.
:::

::: exercise exr:acmp-six {level=1}
Show that $\bigcap_{n \ge 0} (6)^n = 0$ in $\mathbb{Z}$, first by the size of the numbers and then by @thm:acmp-krull-intersection.
:::

::: exercise exr:acmp-kx {level=2}
Prove @prop:acmp-power-series for $k[x]$ at $(x)$ in full: give the map $k[[x]] \to \varprojlim k[x]/(x^n)$, and show that it is a bijective ring homomorphism. Show that the elements outside $(x)$ are units, and that every nonzero ideal is $(x^n)$ for some $n$.
:::

::: exercise exr:acmp-rees-noetherian {level=2}
1. Prove @prop:acmp-rees-noetherian without looking at the text.
2. Let $A = k[x, y]$ and $I = (x, y)$. Show that $A[It] \cong k[x, y, u, v]/(xv - yu)$, with $u \mapsto xt$ and $v \mapsto yt$.
:::

::: exercise exr:acmp-z-six {level=2}
Show that the completion of $\mathbb{Z}$ at $(6)$ is $\mathbb{Z}_2 \times \mathbb{Z}_3$. Find the first two digits, in base $6$, of an element $e \neq 0, 1$ with $e^2 = e$.
:::

::: exercise exr:acmp-nilpotent {level=2}
Let $I$ be a nilpotent ideal of $A$. Show that $\hat{M} = M$ for every $A$-module $M$. Deduce that every Artinian local ring is a complete local ring.
:::

::: exercise exr:acmp-local {level=2}
1. Prove @prop:acmp-local, and show that $A \to \hat{A}$ induces an isomorphism $A/\mathfrak{m} \to \hat{A}/\hat{\mathfrak{m}}$ of residue fields, where $\hat{\mathfrak{m}}$ is the maximal ideal of $\hat{A}$.
2. Show that $\mathbb{Z}$ and $\mathbb{Z}_{(p)}$ have the same completion at $p$.
:::

::: exercise exr:acmp-radical {level=2}
Let $A$ be $I$-adically complete.

1. Show that $1 + a$ is a unit for every $a \in I$. Deduce that $I$ lies in the Jacobson radical of $A$.
2. Show that $a \in A$ is a unit exactly when its class in $A/I$ is a unit.
3. Find the inverse of $1 + 5$ in $\mathbb{Z}_5$ as a series, and its first three digits.
:::

::: exercise exr:acmp-zp-power-series {level=2}
Consider the ring homomorphism $\varphi : \mathbb{Z}[[x]] \to \mathbb{Z}_p$ with $x \mapsto p$.

1. Show that $\varphi$ is onto.
2. Let $f = \sum a_nx^n$ with $\varphi(f) = 0$. Show that $p^{n+1}$ divides $a_0 + a_1p + \dots + a_np^n$, and deduce that $f$ is a multiple of $x - p$. So $\mathbb{Z}_p \cong \mathbb{Z}[[x]]/(x - p)$.
:::

::: exercise exr:acmp-artin-rees {level=3}
Prove @thm:acmp-artin-rees in steps.

1. Show that $M^* = \bigoplus I^nM\,t^n$ is generated over $A[It]$ by generators of $M$.
2. Show that $N^* = \bigoplus (N \cap I^nM)\,t^n$ is a finitely generated $A[It]$-module with homogeneous generators.
3. Let $c$ be the largest degree of these generators. Prove @eq:acmp-artin-rees.
4. Find the least $c$ for $M = A = k[x, y]$, $I = (x)$, and $N = (y)$, $N = (xy)$, $N = (x^2, y)$.
:::

::: exercise exr:acmp-exact {level=3}
Prove @thm:acmp-exact in steps.

1. Derive the sequences @eq:acmp-level-n, and prove @lem:acmp-limit.
2. Use @thm:acmp-artin-rees to finish the proof.
3. The sequences $0 \to p^n\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/p^n \to 0$ form towers. Compute the three limits. Which condition of @lem:acmp-limit fails?
:::

::: exercise exr:acmp-krull {level=3}
Prove @thm:acmp-krull-intersection in steps.

1. Use @thm:acmp-artin-rees to show that $N = \bigcap I^nM$ satisfies $IN = N$.
2. Prove parts 1 to 3 of the theorem.
3. Let $A = k[x]/(x^2 - x)$ and $I = (x)$. Find $N$ for $M = A$, an $r$ as in part 1, and $\hat{A}$.
:::

::: exercise exr:acmp-hensel {level=3}
1. Prove @eq:acmp-taylor for a polynomial over any commutative ring.
2. Prove @prop:acmp-hensel, with uniqueness.
3. Find the root of $x^2 - 2$ modulo $7^3$ that is $3$ modulo $7$, by hand.
4. Let $p$ be odd and $a \in \mathbb{Z}$ prime to $p$. Show that $a$ is a square in $\mathbb{Z}_p$ exactly when it is a square modulo $p$. Show that $5$ is a square modulo $2$ and modulo $4$, but not in $\mathbb{Z}_2$.
:::

::: exercise exr:acmp-cohen {level=4 source=cohen1946}
Let $A$ be a complete Noetherian local ring whose residue field $k$ has characteristic $0$. Prove that $A \cong k[[x_1, \dots, x_n]]/J$, where $\mathfrak{m} = (a_1, \dots, a_n)$.

1. Show that $A$ contains $\mathbb{Q}$, and that it has a maximal subfield $K$ by Zorn's lemma.
2. Show that $k$ is algebraic over the image of $K$. Lift a transcendental element.
3. Show that $K \to k$ is onto. Lift the root of a minimal polynomial with @prop:acmp-hensel.
4. Show that $x_i \mapsto a_i$ defines a surjective ring homomorphism $K[[x_1, \dots, x_n]] \to A$.
:::

::: exercise exr:acmp-rees {level=4 source=rees1956}
Rees proved the lemma and the intersection theorem through a larger ring. Let $A$ be Noetherian, $I$ an ideal, $u = t^{-1}$, and $S = A[It, u] \subseteq A[t, t^{-1}]$.

1. Show that $S$ is Noetherian, that $u$ is not a zero divisor in $S$, and that $u^nS \cap A = I^n$ for $n \ge 0$.
2. Let $u$ be a nonzerodivisor of a Noetherian ring $S$ and $r \in \bigcap u^nS$. Write $r = u^ns_n$, and show that the ideals $(s_1) \subseteq (s_2) \subseteq \cdots$ form a chain. Deduce that $r = bur$ for some $b \in S$.
3. Deduce for $r \in \bigcap I^n$ that $r = ar$ with some $a \in I$.
4. Let $J$ be an ideal of $A$. Apply the basis theorem to $JA[t, t^{-1}] \cap S$, and prove @eq:acmp-artin-rees for $M = A$ and $N = J$.
:::

::: exercise exr:acmp-compute {level=2 compute=true}
Run @alg:acmp-newton on $f = x^2 + 1$, $p = 5$ and $a = 2$ for $n = 2, \dots, 6$. Then compute the first six digits of the root with @alg:acmp-digits (with $b = 1$), and compare. How many evaluations of $f$ does the case $n = 1000$ need?
:::

::: exercise exr:acmp-lean {level=2 lean=true}
Prove the Krull intersection theorem for a Noetherian local ring with Mathlib.

```lean
import Mathlib

example (R : Type*) [CommRing R] [IsNoetherianRing R] [IsLocalRing R]
    (I : Ideal R) (h : I ≠ ⊤) : ⨅ n : ℕ, I ^ n = ⊥ := by
  sorry
```
:::

::: lean exr:acmp-lean
:::
