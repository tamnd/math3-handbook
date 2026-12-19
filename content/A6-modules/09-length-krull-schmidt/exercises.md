---
title: Exercises
---

::: exercise exr:flen-z360 {level=1}
Find the length of $\mathbb{Z}/360$, its composition factors, and one composition series.
:::

::: exercise exr:flen-kx3 {level=1}
Let $k$ be a field. Find a composition series of $k[x]/(x^3)$ as a $k[x]$-module, and show that it is the only one. Then find two composition series of $\mathbb{Q}[x]/(x^3 - x)$.
:::

::: exercise exr:flen-prufer-fg {level=1}
Show that $\mathbb{Z}(p^\infty)$ is not finitely generated. Use that each finite subset lies in some $H_k$.
:::

::: exercise exr:flen-which-finite {level=1}
Which of the $\mathbb{Z}$-modules $\mathbb{Z}/8 \oplus \mathbb{Z}/9$, $\mathbb{Q}$, $\mathbb{Z}(2^\infty) \oplus \mathbb{Z}/2$ and $\mathbb{Q}/\mathbb{Z}$ have finite length? Give the length when it is finite.
:::

::: exercise exr:flen-matrix-length {level=2}
Let $k$ be a field and $R = M_2(k)$.

1. Show that the matrices with second column $0$ form a left ideal $C_1$, and that $C_1$ is simple.
2. Find $\ell({}_R R)$. For $k = \mathbb{F}_q$, show that $R$ has exactly $q + 1$ composition series as a left module.
:::

::: exercise exr:flen-z8 {level=2}
1. Show that each endomorphism of $\mathbb{Z}/8$ is nilpotent or invertible, and find the nilpotent ones.
2. Find an endomorphism of $\mathbb{Z}/12$ that is neither, and explain the difference with @cor:flen-nilpotent-or-unit.
:::

::: exercise exr:flen-fitting-matrix {level=2}
Let $A = \begin{bmatrix} 1 & 1 & 0 \\ -1 & -1 & 0 \\ 0 & 1 & 3 \end{bmatrix}$ over $\mathbb{Q}$. Find the ranks of $A$, $A^2$ and $A^3$, the $n$ of @thm:flen-fitting, and bases of $\ker A^n$ and $A^n(\mathbb{Q}^3)$. Write the matrix of $A$ in a basis made of the two bases.
:::

::: exercise exr:flen-t2-ideals {level=2}
Let $k$ be a field and $T_2(k)$ the upper triangular $2 \times 2$ matrices.

1. Find all left ideals of $T_2(k)$ of dimension $1$ over $k$.
2. Which of them are also right ideals?
:::

::: exercise exr:flen-local-examples {level=2}
Decide which rings are local, and find $\mathfrak{m}$ for those that are: $\mathbb{Z}/27$, $\mathbb{Z}/12$, $\mathbb{R}[x]/(x^2 + 1)$, $\mathbb{R}[x]/(x^2 - 1)$, $\mathbb{Q}[[x]]$, and the ring $M_2(k)$.
:::

::: exercise exr:flen-length-lattice {level=3}
Let $N$ and $K$ be submodules of a module $M$ of finite length.

1. By the second isomorphism theorem, $(N + K)/K \cong N/(N \cap K)$. Deduce
$$ \ell(N + K) + \ell(N \cap K) = \ell(N) + \ell(K) . $$
2. Check the formula for $M = \mathbb{Z}/60$, $N = (4)$ and $K = (6)$.
:::

::: exercise exr:flen-noetherian-onto {level=3}
1. Let $M$ be Noetherian and $f : M \to M$ onto. Show that $f$ is injective. Use the chain $\ker f^k$.
2. Let $M$ be Artinian and $f : M \to M$ injective. Show that $f$ is onto. Use the chain $f^k(M)$.
3. Give examples that show that the two hypotheses cannot be exchanged.
:::

::: exercise exr:flen-cancel {level=3}
Let $M$, $N$ and $N'$ have finite length, with $M \oplus N \cong M \oplus N'$. Use @thm:flen-krull-schmidt to show that $N \cong N'$. Show that the cancellation fails for the $\mathbb{Z}$-modules $M = \mathbb{Z}^{(\mathbb{N})}$, the direct sum of countably many copies of $\mathbb{Z}$, $N = \mathbb{Z}$ and $N' = 0$.
:::

::: exercise exr:flen-local-one-minus {level=3}
Let $R \neq 0$ be a ring.

1. Show that $R$ is local exactly when, for each $x \in R$, $x$ or $1 - x$ is a unit.
2. Show that $R$ is local exactly when $R$ has exactly one maximal left ideal.
:::

::: exercise exr:flen-length-two {level=3}
Let $p$ be a prime. Find all $\mathbb{Z}$-modules of length $2$ whose two composition factors are $\mathbb{Z}/p$, up to isomorphism. Which of them are indecomposable? Do the same for $k[x]$-modules with both factors $k[x]/(x)$.
:::

::: exercise exr:flen-remak1911 {level=4 source=remak1911}
Remak proved that the indecomposable factors of a finite group, as a direct product, are unique up to isomorphism [@remak1911]. Krull proved the same for abelian groups with operators and chain conditions, which are modules of finite length [@krull1925].

1. Show that $\mathbb{Z}/4 \oplus \mathbb{Z}/2$ is the direct sum of an indecomposable subgroup of order $4$ and one of order $2$ in exactly four ways.
2. Show that the summands of order $2$ in part 1 are not all the same subgroup, but are all isomorphic.
3. Deduce Remak's theorem for finite abelian groups from @thm:flen-krull-schmidt.
:::

::: exercise exr:flen-lam2001 {level=4 source=lam2001}
Lam shows that the exchange argument needs local endomorphism rings [@lam2001]. Let $R$ be a commutative domain with field of fractions $F$, and $I \neq 0$ an ideal.

1. Show that each $R$-linear map $f : I \to I$ is multiplication by an element $q \in F$, with $qI \subseteq I$. Deduce that $\operatorname{End}_R(I) \cong R$ when $I$ is principal.
2. Show that $\operatorname{End}_R(I)$ is not local for $R = \mathbb{Z}$ and $I = 6\mathbb{Z}$, and for $R = \mathbb{Z}[\sqrt{-5}]$ and $I = (2, 1 + \sqrt{-5})$.
3. Let $M = \mathbb{Z} \oplus \mathbb{Z} = M_1 \oplus M'$ with $M_1 = \mathbb{Z} \oplus 0$ and $M' = 0 \oplus \mathbb{Z}$. Also $M = N_1 \oplus N_2$ with $N_1 = \mathbb{Z}(2, 1)$ and $N_2 = \mathbb{Z}(3, 2)$. Show that neither $N_1 \oplus M'$ nor $N_2 \oplus M'$ is $M$, so the conclusion of @lem:flen-exchange fails.
:::

::: exercise exr:flen-compute {level=2 compute=true}
Use `Factors` and `PolyLength` of `examples/A6/length`, or a program of your own that follows @alg:flen-length.

1. List the abelian groups of order $n \leq 200$ by their invariant factors, with the length and the composition factors of each.
2. Check that the length and the factors depend only on $n$. Which $n \leq 200$ has the most groups?
3. Find $\ell(\mathbb{F}_2[x]/(x^{15} - 1))$ and $\ell(\mathbb{F}_3[x]/(x^{8} - 1))$.
:::

::: exercise exr:flen-lean {level=2 lean=true}
In Mathlib, `IsNilpotent x` means that $x^n = 0$ for some $n$. Prove that $2$ is nilpotent in $\mathbb{Z}/8$. Give the exponent, and let `decide` check the power.

```lean
example : IsNilpotent (2 : ZMod 8) := by
  sorry
```
:::
