---
title: The Ascoli theorem
---

N3 found the compact sets of $C(K)$ for a compact metric space $K$: they are the closed sets that are bounded and equicontinuous (@thm:asc-arzela-ascoli). Here $X$ is a space with no metric, and $C(X, \mathbb{R}^n)$ has the compact-open topology. We use the norm $|\cdot|$ of $\mathbb{R}^n$. The definition of [[equicontinuous-family|equicontinuity]] at a point needs a neighbourhood in place of a $\delta$.

A family $\mathcal{F} \subseteq C(X, \mathbb{R}^n)$ is *equicontinuous at* $x \in X$ when for each $\varepsilon > 0$ there is a neighbourhood $N$ of $x$ with $|f(y) - f(x)| < \varepsilon$ for all $f \in \mathcal{F}$ and $y \in N$. It is equicontinuous when it is equicontinuous at each point. It is [[pointwise-bounded|pointwise bounded]] when $\{ f(x) : f \in \mathcal{F} \}$ is bounded for each $x$. For a metric space $X$ these are the definitions of N3 (@def:asc-equicontinuous-at, @def:asc-pointwise-bounded). The proof rests on one lemma.

::: lemma lem:fsp-equicontinuous-topologies (Two topologies agree)
On an equicontinuous family $\mathcal{G} \subseteq C(X, \mathbb{R}^n)$, the pointwise topology and the compact-open topology are equal.
:::

::: proof
The compact-open topology is finer. Conversely, let $f \in \mathcal{G}$, let $K$ be compact and $\varepsilon > 0$. By @thm:fsp-compact-open-metric it is enough to find a pointwise neighbourhood of $f$ whose points in $\mathcal{G}$ lie in $B_K(f, \varepsilon)$. Each $x \in K$ has a neighbourhood $N_x$ with $|g(y) - g(x)| < \varepsilon/4$ for all $g \in \mathcal{G}$ and $y \in N_x$. Finitely many of them, $N_{x_1}, \dots, N_{x_m}$, cover $K$. Let $g \in \mathcal{G}$ with $|g(x_i) - f(x_i)| < \varepsilon/4$ for each $i$. For $y \in K$, take $i$ with $y \in N_{x_i}$. Then
$$ |g(y) - f(y)| \le |g(y) - g(x_i)| + |g(x_i) - f(x_i)| + |f(x_i) - f(y)| < \tfrac34 \varepsilon . $$
So $\sup_K |g - f| < \varepsilon$.
:::

::: theorem thm:fsp-ascoli (Ascoli's theorem)
Let $X$ be a locally compact Hausdorff space and $\mathcal{F} \subseteq C(X, \mathbb{R}^n)$. The closure of $\mathcal{F}$ in the compact-open topology is compact exactly when $\mathcal{F}$ is equicontinuous and pointwise bounded.
:::

::: proof
Let $\mathcal{F}$ be equicontinuous and pointwise bounded. Let $\mathcal{H}$ be the closure of $\mathcal{F}$ in $(\mathbb{R}^n)^X$ with the pointwise topology. Let $x \in X$ and $\varepsilon > 0$, with $N$ as in the definition for $\varepsilon/2$. The inequality $|h(y) - h(x)| \le \varepsilon/2$ is a closed condition on $h$ in the pointwise topology, so it holds for each $h \in \mathcal{H}$ and $y \in N$. So $\mathcal{H}$ is equicontinuous, and its members are continuous. For each $x$ let $C_x$ be the closure of $\{ f(x) : f \in \mathcal{F} \}$, a compact set of $\mathbb{R}^n$. The product $\prod_x C_x$ is compact by @thm:tych-tychonoff, and it is closed in $(\mathbb{R}^n)^X$. It contains $\mathcal{F}$, so it contains $\mathcal{H}$, and $\mathcal{H}$ is compact in the pointwise topology. By @lem:fsp-equicontinuous-topologies, $\mathcal{H}$ is compact in $C(X, \mathbb{R}^n)$. Compact sets of the Hausdorff space $C(X, \mathbb{R}^n)$ are closed (@prop:fsp-hausdorff, @thm:tcpt-compact-closed). So the closure of $\mathcal{F}$ lies in $\mathcal{H}$, and as a closed subset of a compact set it is compact.

Conversely, let $\mathcal{K}$ be the closure of $\mathcal{F}$, and let it be compact. The map $f \mapsto f(x)$ is continuous, so $\{ f(x) : f \in \mathcal{K} \}$ is compact, and $\mathcal{F}$ is pointwise bounded. Let $x \in X$ and $\varepsilon > 0$. Take a compact $K$ and an open $U$ with $x \in U \subseteq K$. The sets $B_K(f, \varepsilon/3)$ with $f \in \mathcal{K}$ are open by @thm:fsp-compact-open-metric, and finitely many of them cover $\mathcal{K}$, say for $f_1, \dots, f_m$. Each $f_i$ is continuous at $x$, so there is a neighbourhood $N \subseteq U$ of $x$ with $|f_i(y) - f_i(x)| < \varepsilon/3$ for all $i$ and $y \in N$. For $f \in \mathcal{F}$ take $i$ with $\sup_K |f - f_i| < \varepsilon/3$. For $y \in N$,
$$ |f(y) - f(x)| \le |f(y) - f_i(y)| + |f_i(y) - f_i(x)| + |f_i(x) - f(x)| < \varepsilon . $$
So $\mathcal{F}$ is equicontinuous at $x$.
:::

The first half of the proof uses no condition on $X$. Local compactness enters the second half, through the compact set $K$ around $x$. When $X$ is a compact metric space, the compact-open topology is the topology of the sup norm (@prop:fsp-comparison), and a pointwise bounded equicontinuous family is bounded (@prop:asc-uniform-bound). So @thm:fsp-ascoli gives @thm:asc-arzela-ascoli of N3. Without compactness the condition changes. The maps $f_n(x) = \sin(n x)$ on $\mathbb{R}$ are bounded by $1$ and are not equicontinuous at $0$, so their closure is not compact. Each map $x \mapsto t x$ with $0 < t \le 1$ is unbounded on $\mathbb{R}$, and yet the family of these maps with $t \in [0, 1]$ has a compact closure.

::: check chk:fsp-ascoli
1. Is the family $\{ x \mapsto x + c : c \in [0, 1] \}$ of $C(\mathbb{R}, \mathbb{R})$ equicontinuous? Is its closure compact?
2. Is the family of the constant maps $x \mapsto c$, $c \in \mathbb{R}$, pointwise bounded?
3. Why does a convergent sequence in $C(X, \mathbb{R}^n)$, with its limit, form a compact set? Is it equicontinuous?
:::
