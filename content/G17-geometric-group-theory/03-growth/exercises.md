---
title: Exercises
---

::: exercise exr:grow-line-dihedral {level=1}
Find $b(n)$ for $\mathbb{Z}$ with $S = \{ \pm 1 \}$ and for the free product $\mathbb{Z}/2 * \mathbb{Z}/2$ with its two generators of order $2$.
:::

::: exercise exr:grow-free-times-z {level=1}
Compute $b(n)$ and the rate for $F_2 \times \mathbb{Z}$ with the generators $x^{\pm 1}, y^{\pm 1}, z^{\pm 1}$.
:::

::: exercise exr:grow-short-ball {level=1}
Show that a finitely generated group with $b(n) \leq n$ for one $n \geq 1$ is finite.
:::

::: exercise exr:grow-harmonic-line {level=1}
Find all harmonic functions on $\mathbb{Z}$ for $S = \{ \pm 1 \}$ and for $S = \{ \pm 1, \pm 2 \}$. Which of them are Lipschitz?
:::

::: exercise exr:grow-z3-spheres {level=2}
Show that the sphere of radius $n \geq 1$ in $\mathbb{Z}^3$ has $4n^2 + 2$ elements, and that $b(n) = \frac13 (2n + 1)(2n^2 + 2n + 3)$.
:::

::: exercise exr:grow-free-subgroup {level=2}
Let $x, y \in G$ be such that two different words in $x$ and $y$, without inverses, always name different elements. Show that $G$ has exponential growth, and give a lower bound for $\omega$. Show that a finitely generated group with a free subgroup of rank $2$ has exponential growth.
:::

::: exercise exr:grow-bs {level=2}
Find $2^{n+1}$ different elements of length at most $2n + 2$ in $BS(1, 2)$. Use the maps of @prop:wmet-bs-normal.
:::

::: exercise exr:grow-bounded-harmonic {level=2}
Show that a bounded harmonic function $f$ on $\mathbb{Z}^2$ is constant. Let $M$ be the supremum of $f(x + s) - f(x)$ for a fixed $s \in S$. Take a limit of translates of $f$ for which this supremum is a value.
:::

::: exercise exr:grow-one-sequence {level=3}
Let $G$ be finitely generated, with $b(n) \leq Cn^d$ for infinitely many $n$. Show that $G$ is virtually nilpotent. Go through the proof of @thm:grow-gromov and say which steps change.
:::

::: exercise exr:grow-square-root {level=3}
Let $\sigma$ replace the letters $a, b, c, d$ of a word by $aca, d, b, c$. Show that the second part of $\sigma(w)$ is $w$, and that its first part lies in a group with $8$ elements. Conclude that $b(n)^2 \leq 64 \, b(4n + 4)$ for $\mathfrak{G}$, and that $b(n) \geq 2^{c\sqrt n}$ for some $c > 0$ and all large $n$.
:::

::: exercise exr:grow-abac {level=3}
Find the orders of $abac$, $abad$ and $acad$ in $\mathfrak{G}$ from their two parts.
:::

::: exercise exr:grow-linear {level=4 source=wilkievandendries1984}
Let $G$ be infinite, and let $b(n) \leq Cn$ for one $n \geq 8C^2$, where $C \geq 1$. Show without analysis that $G$ has an infinite cyclic subgroup of index at most $4C^2$. First find an infinite word whose finite parts are shortest words and whose parts of some length $k$ are at most $k$ in number.
:::

::: exercise exr:grow-harmonic-dimension {level=2 compute=true}
Let $\mathcal{H}_n$ be the space of the functions on $B(n)$ that are harmonic at the points of $B(n - 1)$, up to constants. Let $E_n(f)$ be the sum of $|f(xs) - f(x)|^2$ over the edges of $B(n)$, divided by $b(n)$. How large can $\sum_{|x| \leq 2} (f(x) - f(1))^2$ be if $E_n(f) = 1$? Find the symmetric matrix whose eigenvalues answer this, and compute them for $\mathbb{Z}^2$ and $H(\mathbb{Z})$ with $n = 3, 5, 9$. What do they say about the harmonic Lipschitz functions?
:::

::: exercise exr:grow-lean-submultiplicative {level=2 lean=true}
Prove in Lean: if $b \colon \mathbb{N} \to \mathbb{N}$ satisfies $b(0) = 1$, $b(1) = 2k + 1$ and $b(m + n) \leq b(m) \, b(n)$ for all $m, n$, then $b(n) \leq (2k + 1)^n$ for all $n$.
:::

## Talk about it

1. Explain to a friend why a ball in the Heisenberg group has about $n^4$ elements, although a matrix has three free entries. Which path uses few steps to change the corner by much?
2. A small project: choose five words in $a, b, c, d$ of length $10$. Find the order of each one in $\mathfrak{G}$ by hand with the parts, and compare the work for words with and without the letter $d$.
