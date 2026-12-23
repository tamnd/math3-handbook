---
title: Classes of functions
---

A class of functions with more than two values has no growth function. But @thm:vcu-symmetrization holds for it, and we can bound $R_N(\mathcal{F})$ directly. Two facts are enough for linear rules of decision: one for the linear functions, and one for what we do with their values.

::: proposition prop:vcu-linear-functions (Linear functions) {lean="none: Mathlib has no Rademacher complexity"}
Let $B, R > 0$, let $P$ be a law on $\mathbb{R}^n$ with $\lvert X_1 \rvert \le R$ almost surely, and let $\mathcal{F}$ hold the functions $x \mapsto \langle w, x \rangle$ with $\lvert w \rvert \le B$. Then
$$ R_N(\mathcal{F}) \le \frac{BR}{\sqrt N} . $$ {#eq:vcu-linear-functions}
:::

::: proof
Put $v = \sum_i \varepsilon_i X_i$. The supremum of $\langle w, v \rangle$ over $\lvert w \rvert \le B$ is $B \lvert v \rvert$, and $w = Bv/\lvert v \rvert$ reaches it if $v \ne 0$. For a fixed sample the signs are independent with the mean $0$, so $\mathbb{E} \lvert v \rvert^2 = \sum_i \lvert X_i \rvert^2 \le NR^2$. By the Cauchy-Schwarz inequality $\mathbb{E} \lvert v \rvert \le R \sqrt N$. Hence $R_N(\mathcal{F}) = \frac BN \mathbb{E} \lvert v \rvert \le BR/\sqrt N$.
:::

The dimension $n$ is not in the bound. The half-spaces $\{\langle w, x \rangle > 0\}$ have the VC dimension $n$, and for $n \ge N$ @thm:vcu-uniform says nothing about them. A bound on the length of $w$ is a different way to say that a class is small.

A decision uses a function of $\langle w, x \rangle$, for example its sign or a cost. If this function is Lipschitz, the signed sums do not grow. The vectors $t$ below are the values of the functions at the sample points.

::: theorem thm:vcu-contraction (Contraction principle) {lean="none: not in Mathlib"}
Let $T \subset \mathbb{R}^N$ be bounded and nonempty, and let $\varphi_1, \ldots, \varphi_N \colon \mathbb{R} \to \mathbb{R}$ satisfy $\lvert \varphi_i(u) - \varphi_i(v) \rvert \le \ell \lvert u - v \rvert$ for all $u, v$, with one $\ell > 0$.

1. Always
$$ \mathbb{E} \sup_{t \in T} \sum_{i=1}^N \varepsilon_i \varphi_i(t_i) \le \ell \; \mathbb{E} \sup_{t \in T} \sum_{i=1}^N \varepsilon_i t_i . $$ {#eq:vcu-contraction}
2. If $\varphi_i(0) = 0$ for all $i$, then
$$ \mathbb{E} \sup_{t \in T} \Big\lvert \sum_{i=1}^N \varepsilon_i \varphi_i(t_i) \Big\rvert \le 2 \ell \; \mathbb{E} \sup_{t \in T} \Big\lvert \sum_{i=1}^N \varepsilon_i t_i \Big\rvert . $$ {#eq:vcu-contraction-two}
:::

This is the **contraction principle for Rademacher averages**. The proof changes one coordinate at a time (@fig:vcu-contraction). A mean over one sign is a supremum over two points $s, t \in T$, and there the Lipschitz condition applies.

::: figure fig:vcu-contraction {fig=p8-vcu-contraction width=0.9 panels=2}
(a) A set $T$ of nine points of the plane. (b) The set $\varphi(T)$ of the points $(\varphi(t_1), \varphi(t_2))$ for $\varphi(u) = \lvert u \rvert$. The dashed lines show the largest values of $\pm t_1 \pm t_2$ over each set. Their means over the four choices of signs are $1.725$ and $0.85$.
:::

::: proof
Divide by $\ell$, so that we can take $\ell = 1$.

*Part 1.* Fix all signs except $\varepsilon_1$, and let $a(t)$ be the sum of the other terms, a bounded function on $T$. Then the mean over $\varepsilon_1$ is
$$ \mathbb{E} \sup_{t \in T} \big( a(t) + \varepsilon_1 \varphi_1(t_1) \big) = \frac12 \sup_{s, t \in T} \big( a(s) + a(t) + \varphi_1(s_1) - \varphi_1(t_1) \big) \le \frac12 \sup_{s, t \in T} \big( a(s) + a(t) + \lvert s_1 - t_1 \rvert \big) . $$
The last expression does not change if we exchange $s$ and $t$. So we can leave out the absolute value, and it is equal to $\mathbb{E} \sup_{t \in T} ( a(t) + \varepsilon_1 t_1 )$. Take the mean over the other signs. This replaces $\varphi_1(t_1)$ by $t_1$. In the same way replace the coordinates $2, \ldots, N$, one after the other.

*Part 2.* Let $T_0 = T \cup \{0\}$. Since $\varphi_i(0) = 0$, the supremum over $T_0$ of $\sum_i \varepsilon_i \varphi_i(t_i)$ is not negative, and the same holds for $\sum_i (-\varepsilon_i) \varphi_i(t_i)$. So the supremum of the absolute value over $T$ is at most the sum of these two. They have the same mean. By part 1 for $T_0$ the left side of @eq:vcu-contraction-two is at most $2 \, \mathbb{E} \sup_{t \in T_0} \sum_i \varepsilon_i t_i$, and this is at most the right side.
:::

In part 2 the condition at $0$ is needed. For $T = \{0\}$ and $\varphi_i = 1$ the right side is $0$ and the left side is not. For a class $\mathcal{F}$ and an $\ell$-Lipschitz function $\varphi$, part 1 for each sample gives $R_N(\varphi \circ \mathcal{F}) \le \ell R_N(\mathcal{F})$.

::: example ex:vcu-margin (A decision with a margin)
The data are pairs $(X_i, Y_i)$ with $\lvert X_i \rvert \le 1$ and $Y_i = \pm 1$. The rule for a vector $w$ with $\lvert w \rvert \le 1$ says $+1$ if $\langle w, x \rangle > 0$ and $-1$ otherwise. If the rule is wrong at $(x, y)$, then $y \langle w, x \rangle \le 0$. For a margin $\gamma > 0$ let $\varphi(u) = 1$ for $u \le 0$, $\varphi(u) = 1 - u/\gamma$ for $0 \le u \le \gamma$, and $\varphi(u) = 0$ for $u \ge \gamma$. This function is $\frac1\gamma$-Lipschitz, and $\mathbf{1}_{u \le 0} \le \varphi(u) \le \mathbf{1}_{u < \gamma}$ (@fig:vcu-margin).

For fixed data the variables $\varepsilon_i Y_i$ are independent random signs, so the functions $(x, y) \mapsto y \langle w, x \rangle$ have the Rademacher complexity of @prop:vcu-linear-functions. With @eq:vcu-contraction and @thm:vcu-symmetrization
$$ \mathbb{E} \sup_{\lvert w \rvert \le 1} \Big( \mathbb{P}\big( Y \langle w, X \rangle \le 0 \big) - \frac1N \#\big\{ i : Y_i \langle w, X_i \rangle < \gamma \big\} \Big) \le \frac{2}{\gamma \sqrt N} , $$ {#eq:vcu-margin}
where $(X, Y)$ is a new pair, and $\mathbb{P}$ is its law for fixed $w$. For $\gamma = 0.1$ and $N = 40{,}000$ the right side is $0.1$, in every dimension. A rule that has few points of the sample with $Y_i \langle w, X_i \rangle < 0.1$ is then, in the mean, wrong for few new points.
:::

::: figure fig:vcu-margin {fig=p8-vcu-margin width=0.9 panels=2}
(a) Points with $Y_i = 1$ (full dots) and $Y_i = -1$ (open dots) in the unit disc, the line $\langle w, x \rangle = 0$ (thick) and the lines $\langle w, x \rangle = \pm \gamma$ (dashed) for $\gamma = 0.2$. (b) The function $\varphi$ (thick) between the indicators of $u \le 0$ and $u < \gamma$ (thin).
:::

::: check chk:vcu-functions
1. Show with $N = 1$, $T = \{-1, 1\}$ and $\varphi(u) = \lvert u \rvert$ that the two sides of @eq:vcu-contraction can be different.
2. Let $\mathcal{F}$ hold the functions $\langle w, x \rangle + b$ with $\lvert w \rvert \le B$ and $\lvert b \rvert \le b_0$. Bound $R_N(\mathcal{F})$.
3. In @eq:vcu-margin, what happens for $\gamma \to 0$?
:::
