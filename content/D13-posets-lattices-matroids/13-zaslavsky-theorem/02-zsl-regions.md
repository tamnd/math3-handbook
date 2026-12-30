---
title: Regions
---

From now on the field is $\mathbb{R}$. Let $\mathcal{A}$ be an arrangement in $\mathbb{R}^n$ with $n \ge 0$, with the fixed equations $a_H \cdot x = b_H$ of @def:har-arrangement. Put
$$ f_H(x) = a_H \cdot x - b_H \qquad (x \in \mathbb{R}^n) , $$
so that $H = \{ x : f_H(x) = 0 \}$. Let $\bigcup \mathcal{A}$ be the union of the hyperplanes of $\mathcal{A}$, with $\bigcup \emptyset = \emptyset$. This section cuts the complement $\mathbb{R}^n \setminus \bigcup \mathcal{A}$ into regions.

## Segments and sign vectors

The *segment* between $x$ and $y$ in $\mathbb{R}^n$ is the set $[x, y]$ of the points $(1 - \lambda) x + \lambda y$ with $0 \le \lambda \le 1$. A set $S \subseteq \mathbb{R}^n$ is *convex* if $[x, y] \subseteq S$ for all $x, y \in S$. Since $f_H$ is affine,
$$ f_H\bigl((1 - \lambda) x + \lambda y\bigr) = (1 - \lambda) f_H(x) + \lambda f_H(y) . $$ {#eq:zsl-affine}

For $x \in \mathbb{R}^n \setminus \bigcup \mathcal{A}$, the *sign vector* $\sigma(x)$ assigns to each $H \in \mathcal{A}$ the sign $\sigma_H(x) \in \{+, -\}$ of the number $f_H(x)$. Let $x, y \in \mathbb{R}^n \setminus \bigcup \mathcal{A}$ and $H \in \mathcal{A}$. If $f_H(x)$ and $f_H(y)$ have the same sign, then by @eq:zsl-affine each point of $[x, y]$ gives a value of this sign, so $[x, y]$ misses $H$. If the signs differ, then $\lambda = f_H(x) / (f_H(x) - f_H(y))$ lies strictly between $0$ and $1$, and @eq:zsl-affine gives the value $0$ at this point of $[x, y]$. So
$$ [x, y] \cap \textstyle\bigcup \mathcal{A} = \emptyset \iff \sigma(x) = \sigma(y) . $$ {#eq:zsl-same-sign}
The right side is an equivalence relation on $\mathbb{R}^n \setminus \bigcup \mathcal{A}$, so the left side is one too.

::: definition def:zsl-region (Region) {lean="none: Mathlib has `segment` and `SignType` but no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{R}^n$. Two points $x, y \in \mathbb{R}^n \setminus \bigcup \mathcal{A}$ lie in the same region if no hyperplane of $\mathcal{A}$ meets $[x, y]$. A **region of an arrangement** $\mathcal{A}$ is a class of this equivalence relation. The number of regions is $R(\mathcal{A})$.
:::

By @eq:zsl-same-sign, the regions are the nonempty sets $\{ x \in \mathbb{R}^n \setminus \bigcup \mathcal{A} : \sigma(x) = \sigma \}$ for $\sigma \in \{+, -\}^{\mathcal{A}}$. So each region $C$ has one sign vector $\sigma(C)$, different regions have different sign vectors, and $R(\mathcal{A}) \le 2^{\lvert \mathcal{A} \rvert}$. The empty arrangement has the one region $\mathbb{R}^n$, also for $n = 0$, where $\mathbb{R}^0 = \{0\}$. So $R(\emptyset) = 1$.

::: proposition prop:zsl-convex (Regions are open and convex) {lean="none: Mathlib has `Convex` and `IsOpen` but no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $C$ be a region of an arrangement $\mathcal{A}$ in $\mathbb{R}^n$. Then $C$ is convex. It is also open: for each $x \in C$ there is $\varepsilon > 0$ such that each $z \in \mathbb{R}^n$ with $\lvert z_i - x_i \rvert < \varepsilon$ for all $i$ lies in $C$.
:::

::: proof
Let $x, y \in C$. Then $\sigma(x) = \sigma(y)$, and the first argument for @eq:zsl-same-sign shows that each point $z$ of $[x, y]$ lies off $\bigcup \mathcal{A}$ with $\sigma(z) = \sigma(x)$. So $[x, y] \subseteq C$.

If $\mathcal{A} = \emptyset$, then $C = \mathbb{R}^n$ and each $\varepsilon$ works. Otherwise let $\delta = \min_H \lvert f_H(x) \rvert > 0$ and $s = \max_H \sum_i \lvert (a_H)_i \rvert > 0$, and put $\varepsilon = \delta / s$. If $\lvert z_i - x_i \rvert < \varepsilon$ for all $i$, then for each $H$
$$ \lvert f_H(z) - f_H(x) \rvert = \lvert a_H \cdot (z - x) \rvert \le \sum_i \lvert (a_H)_i \rvert \, \lvert z_i - x_i \rvert < s \varepsilon = \delta . $$
So $f_H(z)$ has the sign of $f_H(x)$, and $z \in C$.
:::

## Bounded regions

A set $S \subseteq \mathbb{R}^n$ is *bounded* if there is a number $N$ with $\lvert x_i \rvert \le N$ for all $x \in S$ and all $i$. In case 4 of @sec:har-opening no region is bounded, but two of the strips are bounded across the lines. The next definition measures only in the directions that the hyperplanes see.

::: definition def:zsl-bounded (Relatively bounded region) {lean="none: Mathlib has `Bornology.IsBounded` but no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{R}^n$. A **relatively bounded region** of $\mathcal{A}$ is a region $C$ such that each function $f_H$ with $H \in \mathcal{A}$ is bounded on $C$. That is, there is a number $N$ with $\lvert f_H(x) \rvert \le N$ for all $x \in C$ and all $H \in \mathcal{A}$. A **bounded region of an arrangement** is a region that is a bounded set. The number of relatively bounded regions is $B(\mathcal{A})$.
:::

Another equation of $H$ multiplies $f_H$ by a number $c \neq 0$ (@lem:har-same-hyperplane), so the definition does not depend on the chosen equations. The region $\mathbb{R}^n$ of the empty arrangement is relatively bounded, since there is no function to bound, so $B(\emptyset) = 1$. In case 4 the two middle strips are relatively bounded and the two outer strips are not, so $B(\mathcal{A}) = 2$.

::: proposition prop:zsl-essential (Bounded in the essential form) {lean="none: Mathlib has `Bornology.IsBounded` and `IsCompl` but no arrangements; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{R}^n$ of rank $r$.

1. Each bounded region is relatively bounded. If $\mathcal{A}$ is essential, then a region is relatively bounded exactly when it is bounded.
2. Take $W$, $U$, $\varphi$ and $\mathcal{A}^{e}$ as in @prop:har-essential. Then $C \mapsto \varphi^{-1}(C \cap U)$ is a bijection from the regions of $\mathcal{A}$ onto the regions of $\mathcal{A}^{e}$, and $C$ is relatively bounded exactly when $\varphi^{-1}(C \cap U)$ is bounded. So $R(\mathcal{A}) = R(\mathcal{A}^{e})$, and $B(\mathcal{A})$ is the number of bounded regions of $\mathcal{A}^{e}$.
:::

::: proof
1. If $\lvert x_i \rvert \le N$ for all $x \in C$ and all $i$, then $\lvert f_H(x) \rvert \le N \sum_i \lvert (a_H)_i \rvert + \lvert b_H \rvert$ on $C$. Now let $\mathcal{A}$ be essential and $C$ relatively bounded, with the bound $N$. The vectors $a_H$ span $\mathbb{R}^n$, so each unit vector is a combination $e_i = \sum_H c_{iH} a_H$. Then $x_i = \sum_H c_{iH} (f_H(x) + b_H)$, and $\lvert x_i \rvert \le \sum_H \lvert c_{iH} \rvert (N + \lvert b_H \rvert)$ for $x \in C$.
2. Each $x \in \mathbb{R}^n$ is $u + w$ with $u \in U$ and $w \in W$. Then $f_H(x) = f_H(u)$, since $a_H \cdot w = 0$. For $y \in \mathbb{R}^r$ put $g_H(y) = f_H(\varphi(y))$. This is an affine function of $y$ with zero set $H^{e}$. It is not constant, since $H^{e}$ is a hyperplane by @prop:har-essential, part 1. So $g_H(y) = 0$ is an equation of $H^{e}$, and the sign vector of $y$ for $\mathcal{A}^{e}$ is $\sigma(\varphi(y))$. Hence a sign vector occurs for $\mathcal{A}^{e}$ exactly when it occurs at a point of $U$, and by $f_H(u + w) = f_H(u)$ exactly when it occurs for $\mathcal{A}$. The regions correspond through their sign vectors, and the region of $\mathcal{A}^{e}$ with the sign vector $\sigma(C)$ is $\varphi^{-1}(C \cap U)$. Again by $f_H(u + w) = f_H(u)$, the set of values of $f_H$ on $C$ is the set of values of $g_H$ on $\varphi^{-1}(C \cap U)$. So $C$ is relatively bounded for $\mathcal{A}$ exactly when $\varphi^{-1}(C \cap U)$ is relatively bounded for $\mathcal{A}^{e}$. By part 1 for the essential arrangement $\mathcal{A}^{e}$, this means bounded.
:::

::: example ex:zsl-line (Points on a line)
Let $\mathcal{A}$ be $m \ge 1$ points $p_1 < \dots < p_m$ of $\mathbb{R}$. The regions are the $m + 1$ open intervals between and beyond the points, and the $m - 1$ intervals $(p_k, p_{k+1})$ are bounded. So $R(\mathcal{A}) = m + 1$ and $B(\mathcal{A}) = m - 1$. The coordinate hyperplanes $x_i = 0$ in $\mathbb{R}^n$ give the $2^n$ open orthants, one for each sign vector, and for $n \ge 1$ none is bounded.
:::

::: check chk:zsl-regions

1. Find the sign vectors of the regions of the three lines $x = 0$, $y = 0$, $x + y = 1$ in $\mathbb{R}^2$. Which sign vector does not occur?
2. Let $\mathcal{A}$ be the two lines $x = 0$ and $x = 1$ in $\mathbb{R}^2$. Find its essential form and its relatively bounded region.
:::
