---
title: Exercises
---

::: exercise exr:ytab-small-shapes {level=1}
List the standard tableaux of the shapes $(2, 2)$ and $(3, 1, 1)$. Compare their numbers with @thm:ytab-hook-length.
:::

::: exercise exr:ytab-hook-lengths {level=1}
Find the hook lengths of $(3, 3)$ and of $(4, 2, 1)$, and compute $f^{(3, 3)}$ and $f^{(4, 2, 1)}$.
:::

::: exercise exr:ytab-polytabloid-21 {level=1}
Let $t = 31|2$. Write $e_t$ as a combination of tabloids, and then in the basis $e_{12|3}, e_{13|2}$.
:::

::: exercise exr:ytab-kostka-four {level=1}
Compute $K_{\lambda\mu}$ for all partitions $\lambda$ and $\mu$ of $4$. Use Young's rule to decompose each $\xi^\mu$, and compare with @sec:symr-tables.
:::

::: exercise exr:ytab-lean-transpose {level=1 lean=true}
Mathlib has Young diagrams as `YoungDiagram`, with the conjugate `μ.transpose`, and the lemma `YoungDiagram.transpose_transpose` says that `μ.transpose.transpose = μ`. Use it to show that two diagrams with the same conjugate are equal.

```lean
import Mathlib.Combinatorics.Young.YoungDiagram

example (μ ν : YoungDiagram) (h : μ.transpose = ν.transpose) : μ = ν := by
  sorry
```
:::

::: lean exr:ytab-lean-transpose
:::

::: exercise exr:ytab-n-cycle-mn {level=2}
Prove @prop:ytab-n-cycle again with @thm:ytab-murnaghan-nakayama. Show that $\lambda$ has a border strip of size $n$ only if $\lambda$ is a hook $(n - k, 1^k)$, and find its height.
:::

::: exercise exr:ytab-sum-squares-lattice {level=2}
Let $\mu \vdash n$. Use @thm:ytab-branching and @thm:indr-frobenius-reciprocity to show that $\operatorname{Ind}_{S_n}^{S_{n + 1}}\chi^\mu = \sum_\lambda \chi^\lambda$ over the $\lambda \vdash n + 1$ that cover $\mu$. Deduce $\sum_\lambda f^\lambda = (n + 1)f^\mu$, and then @prop:ytab-sum-squares by induction on $n$ from the recurrence of @sec:symr-lattice.
:::

::: exercise exr:ytab-standard-rep {level=2}
Show that the standard polytabloids of $S^{(n - 1, 1)}$ are the $b_k = v_k - v_1$ for $k = 2, \dots, n$, in the notation of @sec:ytab-specht. Find the matrix of the $n$-cycle $(1\ 2\ \cdots\ n)$ in this basis, and check that its trace is $\chi^{(n - 1, 1)}$ at an $n$-cycle.
:::

::: exercise exr:ytab-straighten {level=2}
Straighten $e_{123|54}$ with Garnir relations. Show that $e_{123|54} = e_{123|45} - e_{134|25} + e_{135|24}$.
:::

::: exercise exr:ytab-conjugate {level=2}
Prove $f^{\lambda'} = f^\lambda$ in two ways: by reflecting the standard tableaux in the diagonal, and by @thm:ytab-hook-length. Explain why this agrees with $\chi^{\lambda'} = \varepsilon\chi^\lambda$ of @prop:symr-conjugate.
:::

::: exercise exr:ytab-dominance-tabloids {level=2}
1. Let $t$ be the tableau of shape $(2, 1)$ with the rows $1\ 3$ and $2$. Apply part 1 of @lem:ytab-dominance-tabloids with $k = 2$ and $l = 3$, and check the claim on the numbers $m_{ir}$.
2. Show that part 2 of @lem:ytab-dominance-tabloids needs $t$ to be standard. Find a tableau $t$ of shape $(2, 1)$ and $q \in C_t$ with $\{qt\} \triangleright \{t\}$.
:::

::: exercise exr:ytab-hooks-ten {level=2 compute=true}
Use @alg:ytab-hook to compute $f^\lambda$ for the $42$ partitions $\lambda$ of $10$. Check that $\sum_\lambda (f^\lambda)^2 = 10!$, and find the largest $f^\lambda$.
:::

::: exercise exr:ytab-submodule-field {level=3}
Over the field $\mathbb{F}_2$ with two elements, define $M^\lambda$, $e_t$ and $S^\lambda$ as in the chapter, with the bilinear form for which the tabloids are orthonormal. Take $n = 2$ and $\lambda = (1, 1)$.

1. Show that $S^{(1, 1)} \subseteq (S^{(1, 1)})^\perp$.
2. Show that $S^{(1, 1)}$ has no complement in $M^{(1, 1)}$ that is a submodule.
3. Which step of the proof of @thm:ytab-irreducible fails?
:::

::: exercise exr:ytab-branching-young {level=3}
Prove the branching rule from Young's rule. Let $\mu \vdash n - 1$, and let $(\mu, 1)$ be $\mu$ with a part $1$ added.

1. Show $K_{\lambda(\mu, 1)} = \sum_\nu K_{\nu\mu}$ over the $\nu$ that $\lambda$ covers. Hint: where does the largest entry lie?
2. Show $\xi^{(\mu, 1)} = \operatorname{Ind}_{S_{n - 1}}^{S_n}\xi^\mu$ with @prop:indr-transitivity.
3. Deduce $\operatorname{Ind}\chi^\nu = \sum_\lambda \chi^\lambda$ over the $\lambda$ that cover $\nu$, and then @thm:ytab-branching.
:::

::: exercise exr:ytab-hook-frobenius {level=3}
Let $\lambda$ have $k$ parts, and put $l_i = \lambda_i + k - i$. Show that the hook lengths in row $i$ are the numbers $1, \dots, l_i$ without the $l_i - l_j$ for $j > i$. Deduce
$$ f^\lambda = \frac{n!}{l_1! \cdots l_k!}\prod_{i < j}(l_i - l_j) . $$
:::

::: exercise exr:ytab-basis-count {level=3}
Give a second proof of @prop:ytab-sum-squares from the lattice. Let $U$ and $D$ be the linear maps on the space with the basis of all partitions with $U\mu = \sum_{\lambda \text{ covers } \mu}\lambda$ and $D\lambda = \sum_{\lambda \text{ covers } \mu}\mu$.

1. Show that each diagram has one more box that can be added than boxes that can be removed. Deduce $DU - UD = 1$.
2. Show $U^n\emptyset = \sum_{\lambda \vdash n} f^\lambda\lambda$, and $D^nU^n\emptyset = n!\,\emptyset$.
3. Deduce $\sum_\lambda (f^\lambda)^2 = n!$. Then show that the independence part of @thm:ytab-standard-basis, with @cor:chor-sum-squares, implies the spanning part.
:::

::: exercise exr:ytab-mn-proof {level=4 source=sagan2001}
Prove @thm:ytab-murnaghan-nakayama. Let $\lambda$ have at most $k$ parts, put $l_i = \lambda_i + k - i$, and let $L = \{l_1, \dots, l_k\}$.

1. Show that the border strips of size $r$ of $\lambda$ correspond to the $l \in L$ with $l - r \ge 0$ and $l - r \notin L$. Removing the strip replaces $l$ by $l - r$, and the height is the number of elements of $L$ between $l - r$ and $l$.
2. Use @exr:symr-frobenius-formula, with the fact of Frobenius that $\omega_\lambda = \chi^\lambda$, to show that $\chi^\lambda$ at the cycle type $\rho$ is the coefficient of $x_1^{l_1} \cdots x_k^{l_k}$ in $\prod_{i < j}(x_i - x_j)\prod_m (x_1^{\rho_m} + \dots + x_k^{\rho_m})$.
3. Multiply by $x_1^{\rho_1} + \dots + x_k^{\rho_1}$ last, and use 1 to deduce the rule.
:::

::: exercise exr:ytab-jucys-murphy {level=4 source=okounkovvershik1996}
For $k = 2, \dots, n$, the Jucys-Murphy element is $X_k = \sum_{i < k}(i\ k)$ in $\mathbb{C}[S_n]$. The content of the box $(i, j)$ is $j - i$.

1. Show that the $X_k$ commute, and that $T_k = X_2 + \dots + X_k$ is the sum of the transpositions of $S_k$, which is central in $\mathbb{C}[S_k]$.
2. Let $t$ be standard. Show that the coefficient of $\{t\}$ in $e_{\tau t}$, for a transposition $\tau$, is $1$ if $\tau$ swaps two numbers of a row of $t$, $-1$ if they share a column, and $0$ otherwise. Deduce that $T_n$ acts on $S^\lambda$ as the sum of the contents of the boxes of $\lambda$.
3. The branching rule splits $S^\lambda$ into lines, one for each standard tableau $t$, by restriction to $S_{n - 1}, S_{n - 2}, \dots, S_1$. Show that $X_k$ acts on the line of $t$ as the content of the box of $k$.
:::
