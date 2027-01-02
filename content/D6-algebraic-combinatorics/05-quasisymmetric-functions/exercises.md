---
title: Exercises
---

::: exercise exr:qsym-f-in-m {level=1}
Write $F_{21}$ and $F_{12}$ in the basis $M_\alpha$, and $M_{21}$ in the basis $F_\alpha$.
:::

::: exercise exr:qsym-m1-m11 {level=1}
Compute $M_1 M_{11}$ with @eq:qsym-product. Then write the result in the basis $F_\alpha$, and check it with @eq:qsym-shuffle.
:::

::: exercise exr:qsym-not-symmetric {level=1}
Show that $M_{12}$ is not symmetric, but $M_{12} + M_{21}$ is.
:::

::: exercise exr:qsym-descents-221 {level=1}
Find the descent sets of the five standard tableaux of shape $(2, 2, 1)$. Write $s_{221}$ in the basis $F_\alpha$, and find $K_{221, 221}$ with @eq:qsym-kostka-descent.
:::

::: exercise exr:qsym-ribbon-121 {level=1}
Write $r_{121}$ in the basis $h_\lambda$. Use the result to count the permutations $w \in S_4$ with $\operatorname{Des}(w) = \{1, 3\}$, and list them.
:::

::: exercise exr:qsym-chain-antichain {level=2}
Find $\mathcal{L}(P, \theta)$ and $K_{P, \theta}$ when $P$ is a chain and when $P$ is an antichain (@def:mob-antichain), for any labeling $\theta$.
:::

::: exercise exr:qsym-square {level=2}
Find $X_G$ in the basis $e_\lambda$ for the cycle with four vertices. Check part 3 of @thm:qsym-chromatic.
:::

::: exercise exr:qsym-chromatic-polynomial {level=2}
Let $m \ge 1$. Put $x_1 = \dots = x_m = 1$ and $x_i = 0$ for $i > m$ in $X_G$. Show that the result is the number of proper colorings of $G$ with the colors $1, \dots, m$. Use @eq:qsym-chromatic-p to show that it is a polynomial in $m$, and find it for the path with three vertices.
:::

::: exercise exr:qsym-disjoint-union {level=2}
Let $G$ and $H$ be graphs with disjoint vertex sets, and let $G \sqcup H$ be their union with no edge between them. Show that $X_{G \sqcup H} = X_G X_H$.
:::

::: exercise exr:qsym-hooks {level=2}
Let $a \ge 1$, $b \ge 0$ and $n = a + b$. Show directly that the sum of $q^{\operatorname{maj}(T)}$ over the standard tableaux of the hook $(a, 1^b)$ is $q^{b(b+1)/2}$ times the Gaussian binomial $\binom{n-1}{b}_q$. Compare with @eq:qsym-major-hook.
:::

::: exercise exr:qsym-trees-compute {level=2 compute=true}
With the package `quasi`, check that two trees with at most $9$ vertices and the same $X_T$ are isomorphic. Why does it suffice to compare the expansions @eq:qsym-chromatic-p?
:::

::: exercise exr:qsym-lean-compositions {level=2}
In Lean with Mathlib, prove that there are $2^{n-1}$ compositions of $n$, with `composition_card`. Deduce the case $n = 4$.
:::

::: exercise exr:qsym-reverse-plane {level=3}
Let $\lambda \vdash n$. For $T \in \operatorname{SYT}(\lambda)$ let $c(T)$ be the sum of $n - j$ over the $j$ such that $j + 1$ lies in a higher row of $T$ than $j$. Show that the reverse plane partitions $\pi$ of shape $\lambda$ (@def:ptab-reverse-plane-partition) satisfy $\sum_\pi q^{\lvert \pi \rvert} = \sum_T q^{c(T)} / (q)_n$. Deduce from @thm:ptab-hillman-grassl that $\sum_T q^{c(T)} = [n]! / \prod_{c \in \lambda} [h(c)]$, and check it for $\lambda = (2, 2)$.
:::

::: exercise exr:qsym-reciprocity {level=3}
Let $\theta$ label a poset $P$ with $n \ge 1$ elements, and put $\bar\theta = n + 1 - \theta$. Let $\Omega_\theta(m)$ be the number of $(P, \theta)$-partitions with values at most $m$. Show that $F_{n, D}(1^m) = \binom{m + n - 1 - \lvert D \rvert}{n}$. Deduce that $\Omega_\theta$ is a polynomial and $\Omega_{\bar\theta}(m) = (-1)^n \Omega_\theta(-m)$. Check this for the poset $V$.
:::

::: exercise exr:qsym-path {level=3}
Let $P_n$ be the path with $n$ vertices, and put $X_{P_0} = 1$. Prove that
$$ \sum_{n \ge 0} X_{P_n} z^n = \frac{\sum_{i \ge 0} e_i z^i}{1 - \sum_{i \ge 1} (i - 1) e_i z^i} . $$
:::

::: exercise exr:qsym-omega {level=3}
Let $\psi \colon \operatorname{QSym} \to \operatorname{QSym}$ be the additive map with $\psi(F_{n, D}) = F_{n, D^c}$, where $D^c = \{1, \dots, n - 1\} \setminus D$. Prove that $\psi$ is a ring homomorphism, and that $\psi(f) = \omega(f)$ for $f \in \Lambda$.
:::

::: exercise exr:qsym-sinks {level=4}
Let $X_G = \sum_\lambda c_\lambda e_\lambda$. The following is a theorem of Stanley [@stanley1995, Theorem 3.3]. Prove that $\sum_{\ell(\lambda) = j} c_\lambda$ is the number of acyclic orientations of $G$ with exactly $j$ sinks, the vertices with no arc out. Hint: let $\varphi \colon \operatorname{QSym} \to \mathbb{Z}[t]$ be the additive map with $\varphi(F_{n, D}) = \sum_k (t - 1)^{n-k}$ over the $k \in \{0, \dots, n\}$ with $\{1, \dots, k - 1\} \subseteq D \subseteq \{1, \dots, k\}$. For $k = 0$ both outer sets are empty. Find $\varphi(K_{P, \theta})$ for a strict labeling $\theta$.
:::
