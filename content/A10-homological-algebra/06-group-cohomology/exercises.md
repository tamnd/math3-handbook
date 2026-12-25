---
title: Exercises
---

::: exercise exr:grco-order-five {level=1}
Find $H^n(C_5, \mathbb{Z})$, $H_n(C_5, \mathbb{Z})$ and $H^n(C_5, \mathbb{Q})$ for $n \leq 4$.
:::

::: exercise exr:grco-degree-one {level=1}
Let $\mathbb{Z}$ be the trivial $G$-module. Show that $H^1(G, \mathbb{Z}) = 0$ for a finite group $G$. Find an infinite group with $H^1(G, \mathbb{Z}) = 0$.
:::

::: exercise exr:grco-permutation {level=1}
Let $G$ act on a set $X$, and let $\mathbb{Z}[X]$ be the free abelian group on $X$ with this action. Find $\mathbb{Z}[X]_G$ and $\mathbb{Z}[X]^G$ in terms of the orbits.
:::

::: exercise exr:grco-one-value {level=1}
Let $f\colon C_n \to A$ be a crossed homomorphism, and let $s$ be a generator with $f(s) = a$.

1. Express $f(s^k)$ by $a$ for $k \geq 1$, and show that $Na = 0$.
2. Conversely, let $Na = 0$. Show that there is a crossed homomorphism with $f(s) = a$.
:::

::: exercise exr:grco-four-group {level=2}
Let $V = C_2 \times C_2$, and let $\mathbb{F}_2$ be the trivial $V$-module. For a normalized cocycle $f$ let $q(v) = f(v, v)$.

1. Show that $q$ depends only on the class of $f$, and that $q(v)$ is the square of each lift of $v$ in the extension of $f$.
2. Show that a class with $q = 0$ is $0$, and that $q$ can be each function on $V$ with $q(0) = 0$. So $H^2(V, \mathbb{F}_2)$ has eight elements.
3. Name the group of order $8$ for each class.
:::

::: exercise exr:grco-automorphisms {level=2}
Let $E$ be an extension of $A$ by $G$ with the projection $\pi$, where $A$ is a $G$-module.

1. Let $f\colon G \to A$ be a crossed homomorphism. Show that $\alpha_f(x) = f(\pi(x))x$ is an automorphism of $E$ that is the identity on $A$ and on $G$, and that every such automorphism has this form.
2. Which $\alpha_f$ are conjugations by an element of $A$?
3. Find an automorphism of $D_4$ that fixes every rotation and is not a conjugation by a rotation.
:::

::: exercise exr:grco-finite {level=2}
Let $G$ be finite, and let $A$ be a $G$-module that is finitely generated as an abelian group. Show that $H^n(G, A)$ is finite for all $n \geq 1$.
:::

::: exercise exr:grco-inner {level=2}
Let $g \in G$ and let $A$ be a $G$-module.

1. For a cochain $f \in C^n(G, A)$ let $(f^g)(x_1, \dots, x_n) = g^{-1}f(gx_1g^{-1}, \dots, gx_ng^{-1})$. Show that $f \mapsto f^g$ induces the identity on $H^n(G, A)$. (Hint: on $F_n$ this is $c \mapsto cg^{-1}$, multiplication of each entry from the right.)
2. Let $g$ be in the center of $G$, and let $g$ act on $A$ as multiplication by an integer $m$. Show that $(m - 1)H^n(G, A) = 0$ for all $n$.
3. Show that $H^n(\mathrm{GL}_2(\mathbb{F}_3), \mathbb{F}_3^2) = 0$ for all $n$.
:::

::: exercise exr:grco-normalized {level=2}
Let $D_n \subseteq F_n$ be spanned by the tuples $(g_0, \dots, g_n)$ with $g_i = g_{i+1}$ for some $i$.

1. Show that $D$ is a subcomplex, and that $F/D \to \mathbb{Z}$ is a free resolution.
2. Deduce that the normalized cochains compute $H^n(G, A)$.
:::

::: exercise exr:grco-rational {level=2}
Let $G$ be finite, with trivial action on $\mathbb{Q}$ and $\mathbb{Q}/\mathbb{Z}$.

1. Show that $H^n(G, \mathbb{Q}) = 0$ and $H^n(G, \mathbb{Q}/\mathbb{Z}) \cong H^{n+1}(G, \mathbb{Z})$ for $n \geq 1$.
2. Show that $H^2(G, \mathbb{Z})$ has as many elements as $G^{\mathrm{ab}}$. Find $H^2(S_3, \mathbb{Z})$.
:::

::: exercise exr:grco-coprime {level=3}
Let $E$ be a finite group with a normal subgroup $N$ whose order and index are coprime. Use the abelian case, @thm:grco-schur-zassenhaus, and induction on $\lvert E \rvert$.

1. Suppose that a Sylow subgroup $P$ of $N$ is not normal in $E$. Use $E = N \cdot N_E(P)$ (@prop:syl-frattini) to find a complement of $N$.
2. Suppose that all Sylow subgroups of $N$ are normal in $E$. Use the center of one of them to find a complement.
3. Let $N$ be solvable. Show that all complements of $N$ are conjugate.
:::

::: exercise exr:grco-periodic {level=3}
A finite group $G$ has *periodic cohomology* if there is $d > 0$ such that $H^n(G, A) \cong H^{n+d}(G, A)$ for all $n \geq 1$ and all $A$.

1. Show that every subgroup of such a group has periodic cohomology.
2. Show that $\dim H^n(C_p \times C_p, \mathbb{F}_p) = n + 1$. (Hint: take the tensor product of two copies of @eq:grco-periodic.)
3. Deduce that a group with periodic cohomology has no subgroup $C_p \times C_p$. Which groups of order $8$ remain?
:::

::: exercise exr:grco-gaussian {level=3}
Let $G$ be the Galois group of $\mathbb{Q}(i)/\mathbb{Q}$.

1. Show that $H^2(G, \mathbb{Q}(i)^\times)$ is a vector space over $\mathbb{F}_2$ with the classes of $-1$ and of the primes $p \equiv 3 \pmod 4$ as a basis.
2. Find a central division algebra of dimension $4$ over $\mathbb{Q}$ that contains $\mathbb{Q}(i)$ and is not isomorphic to the quaternion algebra with $i^2 = j^2 = -1$ and $ij = -ji$.
:::

::: exercise exr:grco-koszul {level=3}
Let $G = \mathbb{Z}^2$ with the generators $s$ and $t$.

1. Show that $0 \to \mathbb{Z}[G] \to \mathbb{Z}[G]^2 \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ is a free resolution, where the maps are $z \mapsto (-(t-1)z, (s-1)z)$ and $(x, y) \mapsto (s-1)x + (t-1)y$.
2. Find $H^n(G, \mathbb{Z})$ for all $n$.
3. Show that $f((a, b), (a', b')) = ab'$ is a cocycle whose class generates $H^2(G, \mathbb{Z})$. Describe the group $E_{mf}$ for $m \in \mathbb{Z}$.
:::

::: exercise exr:grco-dimension-one {level=4 source=stallings1968}
A group $G$ has *cohomological dimension at most $1$* if $H^n(G, A) = 0$ for all $n \geq 2$ and all $A$.

1. Show that this holds exactly when $I_G$ is a projective module.
2. Show that every subgroup of such a group has the same property, and that the group has no element of finite order except $1$.
3. Project. Stallings proves that a finitely generated group of this kind is free, and Swan removes the condition on the generators [@swan1969]. Read the proof of Stallings. Where does it use that the group has more than one end?
:::

::: exercise exr:grco-quillen {level=4 source=quillen1971}
1. Show that $H^\ast(C_2, \mathbb{F}_2) = \mathbb{F}_2[x]$ with $x$ of degree $1$.
2. Let $E = C_2^r$. Show that $\dim H^n(E, \mathbb{F}_2) = \binom{n + r - 1}{r - 1}$.
3. Project. Quillen proves that the Krull dimension of the ring $H^\ast(G, \mathbb{F}_p)$ of a finite group is the largest $r$ such that $G$ has a subgroup $C_p^r$ (for odd $p$ take the elements of even degree). Read how he compares the ring of $G$ with the rings of these subgroups. Compare the result with the growth of $\dim H^n(G, \mathbb{F}_2)$ for $G = Q_8$ and $G = D_4$.
:::

::: exercise exr:grco-compute-eight {level=2 compute=true}
Use @alg:grco-cochains to find the dimension of $H^n(G, \mathbb{F}_2)$ for the five groups of order $8$ and $n \leq 3$. Check the values for $n = 1$ by hand.
:::

::: exercise exr:grco-lean-hilbert {level=2 lean=true}
Prove Hilbert's Theorem 90 in the form of Noether with the lemma of Mathlib. Its name begins with `groupCohomology.isMulCoboundary₁`.

```lean
import Mathlib

example {K L : Type*} [Field K] [Field L] [Algebra K L]
    [FiniteDimensional K L] (f : Gal(L/K) → Lˣ)
    (hf : ∀ g h, f (g * h) = g • f h * f g) :
    ∃ b : Lˣ, ∀ g, g • b / b = f g := by
  sorry
```
:::

::: lean exr:grco-lean-hilbert
:::
