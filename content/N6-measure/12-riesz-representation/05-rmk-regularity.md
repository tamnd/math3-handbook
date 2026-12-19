---
title: Regularity and approximation
---

On $\mathbb{R}^n$ we need not check the regularity of a measure. A set is $\sigma$-compact if it is a countable union of compact sets.

::: theorem thm:rmk-regular (Measures that are finite on compact sets)
Let every open set of $X$ be $\sigma$-compact, and let $\mu$ be a Borel measure on $X$ with $\mu(K) < \infty$ for every compact $K$. Then $\mu$ is a Radon measure, and it is inner regular on every Borel set.
:::

::: proof
By example 4 of @ex:rmk-functionals, $\Lambda f = \int f \, d\mu$ is a positive functional on $C_c(X)$. Let $\nu$ be its Radon measure from @thm:rmk-riesz.

First, $\mu(U) = \nu(U)$ for every open $U$. Write $U$ as the union of compact sets $K_1 \subseteq K_2 \subseteq \dots$; unions of finitely many compact sets are compact. By @thm:rmk-urysohn-lch there are $f_n$ with $K_n \cup \operatorname{supp} f_{n-1} \prec f_n \prec U$, where $\operatorname{supp} f_0 = \varnothing$. Then $f_n \le f_{n+1}$, and $f_n \to \mathbf{1}_U$ pointwise, as in @fig:rmk-regular. By the monotone convergence theorem (@thm:mct-monotone) for $\mu$ and for $\nu$,
$$ \mu(U) = \lim_n \int f_n \, d\mu = \lim_n \Lambda f_n = \lim_n \int f_n \, d\nu = \nu(U) . $$

Next, let $E$ be a Borel set and $\varepsilon > 0$. We find an open $U \supseteq E$ and a closed $F \subseteq E$ with $\nu(U \setminus F) < \varepsilon$. Write $X = \bigcup_j K_j$ with compact $K_j$. Since $\nu(E \cap K_j) < \infty$, outer regularity gives open sets $U_j \supseteq E \cap K_j$ with $\nu(U_j \setminus (E \cap K_j)) < \varepsilon 2^{-j-1}$. Then $U = \bigcup_j U_j$ is open, $U \supseteq E$, and $\nu(U \setminus E) < \varepsilon/2$. The same for $X \setminus E$ gives an open $W \supseteq X \setminus E$ with $\nu(W \cap E) < \varepsilon/2$. Let $F = X \setminus W$.

Now $U \setminus F$ is open, so $\mu(U \setminus F) = \nu(U \setminus F) < \varepsilon$. This gives $\mu(U) < \mu(E) + \varepsilon$ and $\mu(F) > \mu(E) - \varepsilon$ when $\mu(E) < \infty$, and $\mu(F) = \infty$ when $\mu(E) = \infty$. The closed set $F$ is the union of the compact sets $F \cap (K_1 \cup \dots \cup K_j)$, so their measures tend to $\mu(F)$ by @thm:salg-continuity. So $\mu$ is outer and inner regular on $E$.
:::

::: figure fig:rmk-regular {fig=n6-rmk-regular width=0.95}
Functions that increase to the indicator of $U = (0, 4)$ (shaded). The compact sets $L_n = [2^{-n}, 4 - 2^{-n}]$ increase to $U$. The function $f_n$ is $1$ on $L_n$ and $0$ outside $L_{n+1}$, so $L_n \prec f_n \prec U$, and $f_{n+1} = 1$ on the support of $f_n$. Drawn for $n = 1, \dots, 4$, with $\int f_n \, dx = 4 - 3 \cdot 2^{-n-1}$.
:::

In $\mathbb{R}^n$ every open set $U \ne \mathbb{R}^n$ is the union of the compact sets of the points $x \in U$ with $|x| \le k$ and $d(x, \mathbb{R}^n \setminus U) \ge 1/k$. So every Borel measure on $\mathbb{R}^n$ that is finite on compact sets is a Radon measure. This holds for Lebesgue measure, for the Lebesgue-Stieltjes measures of @def:omeas-stieltjes, and for $\mu(E) = \int_E g \, dm_n$ with $g \ge 0$ integrable on every bounded set. It holds also on every open or closed subset of $\mathbb{R}^n$.

## Approximation by continuous functions

::: theorem thm:rmk-cc-dense (Density of continuous functions)
Let $\mu$ be a Radon measure on $X$ and $1 \le p < \infty$. Then $C_c(X)$ is dense in $L^p(\mu)$.
:::

::: proof
A function $f \in C_c(X)$ has $|f|^p \le \lVert f \rVert_X^p \mathbf{1}_{\operatorname{supp} f}$, so $f \in L^p(\mu)$. By part 1 of @thm:lsp-dense and Minkowski's inequality, it is enough to approximate $\mathbf{1}_E$ for a Borel set $E$ with $\mu(E) < \infty$. Let $\varepsilon > 0$. @prop:rmk-inner-finite gives a compact $K \subseteq E$ with $\mu(E \setminus K) < \varepsilon$, and outer regularity gives an open $U \supseteq E$ with $\mu(U \setminus E) < \varepsilon$. Take $g$ with $K \prec g \prec U$. Then $|g - \mathbf{1}_E| \le \mathbf{1}_{U \setminus K}$, so $\lVert g - \mathbf{1}_E \rVert_p^p \le \mu(U \setminus K) < 2 \varepsilon$.
:::

For $p = \infty$ the theorem fails (@exr:rmk-cc-not-dense-linf). A function in $L^p$ is close to a continuous function in norm. Lusin's theorem says more: a measurable function is continuous once we remove a set of small measure.

::: proposition prop:rmk-lusin (Lusin's theorem)
Let $\mu$ be a Radon measure on $X$, and let $f : X \to \mathbb{R}$ be Borel measurable with $f = 0$ outside a set of finite measure. For every $\varepsilon > 0$ there is a $g \in C_c(X)$ with $\mu(\{f \ne g\}) < \varepsilon$.
:::

The proof is @exr:rmk-lusin. On $[0, 1]$ with Lebesgue measure, the indicator of the rationals agrees with $g = 0$ outside a null set, but it is continuous at no point.

::: check chk:rmk-regularity
1. Write $U = (0, 1)$ as a union of increasing compact sets.
2. Every open set of $\mathbb{R}$ is $\sigma$-compact. Why is $\mu = \sum_{k \ge 1} \delta_{1/k}$ not a Radon measure on $\mathbb{R}$?
3. Where does the proof of @thm:rmk-cc-dense fail for $p = \infty$?
:::
