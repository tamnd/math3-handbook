---
title: Exercises
---

::: exercise exr:lwit-add-three {level=1}
Compute $(1, 0) + (1, 0)$ in $W_2(\mathbb{F}_3)$ with $S_1$. Which number in $\mathbb{Z}/9$ is this vector? Test your answer.
:::

::: exercise exr:lwit-ghost-teichmuller {level=1}
Let $A$ be a ring and $a \in A$. Find the ghost components of $[a]$ and of $[a] + [-a]$. Then compute the first two components of $[1] + [-1]$ in $W(\mathbb{Z})$ for $p = 2$.
:::

::: exercise exr:lwit-z-four {level=1}
Write down the addition table of $W_2(\mathbb{F}_2)$. Read off an isomorphism to $\mathbb{Z}/4$.
:::

::: exercise exr:lwit-two {level=1}
Let $x = 2 \in W(\mathbb{F}_2) = \mathbb{Z}_2$. Find the components of $F(x)$, $V(x)$ and $V(x) + 1$. Which $2$-adic numbers are they?
:::

::: exercise exr:lwit-product-one {level=2}
Compute $P_1$ for each prime $p$. Let $pA = 0$ and let $a \in A$ be a unit. Find the inverse of $(a, b)$ in $W_2(A)$.
:::

::: exercise exr:lwit-s-two {level=2}
Let $p = 2$. Compute $S_2$ from $S_0$ and $S_1$. Check @eq:lwit-s-two-short, and use $S_2$ for $(1, 1, 1) + (1, 0, 0)$ in $W_3(\mathbb{F}_2)$.
:::

::: exercise exr:lwit-p-invertible {level=2}
Let $p$ be invertible in $A$. Show that the ghost map is an isomorphism $W(A) \to A^{\mathbb{N}}$. Which maps of $A^{\mathbb{N}}$ correspond to $F$ and $V$? Is $W(\mathbb{Q})$ an integral domain?
:::

::: exercise exr:lwit-torsion {level=2}
Let $A = \mathbb{F}_2[x]/(x^2)$. Find a nonzero $y \in W(A)$ with $2y = 0$. Then let $A$ be any ring with $pA = 0$. Show that $W(A)$ has a nonzero element $y$ with $py = 0$ if and only if $A$ has a nonzero nilpotent element.
:::

::: exercise exr:lwit-units {level=2}
Let $pA = 0$.

1. Show that $V^iW(A) \cdot V^jW(A) \subseteq V^{i + j}W(A)$.
2. Show that $x \in W(A)$ is a unit if and only if $x_0$ is a unit of $A$.
3. How many units does $W_n(\mathbb{F}_q)$ have?
:::

::: exercise exr:lwit-v-additive {level=2}
Use the ghost map to show that $V$ is additive. Conclude that
$$ S_n(0, X_0, \dots, X_{n - 1}; \, 0, Y_0, \dots, Y_{n - 1}) = S_{n - 1}(X_0, \dots, X_{n - 1}; \, Y_0, \dots, Y_{n - 1}) , \qquad n \geq 1 . $$
Is there such a rule for $P_n$ in place of $S_n$?
:::

::: exercise exr:lwit-f-minus-one {level=2}
Show that $F - 1$ maps $W(\bar{\mathbb{F}}_p)$ onto itself, and that its kernel is $\mathbb{Z}_p$. What is $F - 1$ on $W(\mathbb{F}_p)$?
:::

::: exercise exr:lwit-domain {level=3}
Let $A$ be an integral domain of characteristic $p$. Show that $W(A)$ is an integral domain of characteristic $0$. Do not assume that $A$ is perfect.
:::

::: exercise exr:lwit-section {level=3}
Let $\mathcal{O}$ be the ring of integers of the unramified extension $K_f$ of $\mathbb{Q}_p$, with the residue field $k$ and the automorphism $\varphi$ of @cor:lwit-unramified.

1. Show that there is exactly one map $s: \mathcal{O} \to W(\mathcal{O})$ with $w_n(s(x)) = \varphi^n(x)$ for all $x$ and $n$, and that $s$ is an injective ring homomorphism.
2. Show that $\mathcal{O} \to W(\mathcal{O}) \to W(k)$ is an isomorphism, the inverse of the one in @cor:lwit-unramified.
3. Find the first two components of $s(p)$.
:::

::: exercise exr:lwit-not-noetherian {level=3}
Let $k$ be a field of characteristic $p$ that is not perfect, and let $\mathfrak{a} = VW(k)$.

1. Show that $\mathfrak{a}^2 = V(pW(k))$.
2. For $n \geq 1$ let $M_n \subseteq \mathfrak{a}/\mathfrak{a}^2$ be the image of $V^nW(k)$. Show that $M_{n + 1} \neq M_n$ for $n \geq 2$. Use an element $b \in k$ that is not a $p$-th power.
3. Conclude that $\mathfrak{a}$ is not finitely generated. So $W(k)$ is not Noetherian.
:::

::: exercise exr:lwit-fixed-vectors {level=3}
Let $W = W(\bar{\mathbb{F}}_p)$, and let $M$ be a free $W$-module of rank $2$. Let $\Phi: M \to M$ be additive and bijective with $\Phi(xm) = F(x)\Phi(m)$ for $x \in W$, $m \in M$.

1. Find a basis of $M/pM$ that consists of fixed vectors of $\Phi$. Begin with one nonzero fixed vector.
2. Lift it to a basis of $M$ of fixed vectors of $\Phi$.
3. Show that the fixed vectors of $\Phi$ form a free $\mathbb{Z}_p$-module of rank $2$.
:::

::: exercise exr:lwit-upper-breaks {level=4 source=thomas2005}
Let $K = \mathbb{F}_p((t))$ and $a = (a_0, a_1) \in W_2(K)$. Assume that $a_0$ and $a_1$ are polynomials in $t^{-1}$ in which only exponents prime to $p$ occur. Let $m_0$ be the degree of $a_0$ in $t^{-1}$, and assume $a_0 \neq 0$. Let $m_1$ be the degree of $a_1$, and $m_1 = 0$ if $a_1 = 0$. Let $\wp(y) = a$. Show that $K(y)/K$ is totally ramified of degree $p^2$ and that its breaks in the upper numbering of @def:lrmg-upper are
$$ m_0 \qquad \text{and} \qquad \max(p\,m_0, m_1) . $$

1. Treat the lower step $K_1 = K(y_0)$.
2. For $a_1 = 0$ find the valuation of $y_1^p - y_1$ in $K_1$, then the lower break of $K(y)/K_1$ and the second upper break.
3. Use $a = [a_0] + V[a_1]$ for the general case.
:::

::: exercise exr:lwit-compute {level=2 compute=true}
Compute $S_0, \dots, S_4$ for $p = 2$. Count the terms and find the largest absolute value of a coefficient. Then regard $S_n$ as a function on $\mathbb{F}_2$: reduce the coefficients modulo $2$ and replace each power $x^m$, $m \geq 1$, by $x$. How many terms remain? Explain this number.
:::

::: exercise exr:lwit-lean {level=2 lean=true}
In Lean with Mathlib, state that `WittVector p (ZMod p)` and `ℤ_[p]` are isomorphic rings, and prove it with `WittVector.equiv`. Then prove that this isomorphism takes `verschiebung x` to `p` times the image of `x`.
:::

::: lean exr:lwit-lean
:::

## Talk about it

- *Teach it.* Explain to a friend who knows the ordinary carry why the carry of $[a] + [b]$ is a polynomial. Use $\mathbb{Z}_5$ and @fig:lwit-carry.
- Where do the proofs of this chapter use that $k$ is perfect? What is left of each result without it?
- Project: write a program that colors the table of the first carry $c(a, b)$ for the primes up to $31$. Which symmetries do you see, and which of them can you prove from @eq:lwit-carry?
