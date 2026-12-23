---
title: Points and variables
---

Let $g$ be a standard Gaussian vector in $\mathbb{R}^n$. Each point $t \in \mathbb{R}^n$ gives a Gaussian variable $\langle g, t \rangle$ with mean $0$ and variance $\lvert t \rvert^2$. For two points
$$ \lVert \langle g, s \rangle - \langle g, t \rangle \rVert_{L^2} = \lvert s - t \rvert . $$ {#eq:gcp-isometry}
So the distance of two variables in $L^2$ is the distance of the two points. A finite set $T$ of points gives a finite family of variables, and we ask for the mean of the largest one. For the $N$ points $e_1, \ldots, e_N$ of an orthonormal basis the variables are independent, and $\mathbb{E} \max_{i \le N} g_i$ is
$$ \frac{1}{\sqrt\pi} = 0.564 \ (N = 2), \qquad \frac{3}{2\sqrt\pi} = 0.846 \ (N = 3), \qquad 1.539 \ (N = 10) . $$ {#eq:gcp-small-maxima}

Every Gaussian family has this form. Let $X = (X_1, \ldots, X_N)$ be a [[gaussian-random-vector|centred Gaussian vector]], that is, a Gaussian vector (@def:lind-gaussian-vector) with mean $0$. Its covariance matrix is $\Sigma = A A^{\mathsf T}$ with $A = \Sigma^{1/2}$ (@thm:spec-square-root), and $X$ has the law of $Ag$ (@prop:lind-gaussian-linear). If $t_i$ is the row $i$ of $A$, then $X_i$ corresponds to $\langle g, t_i \rangle$.

::: definition def:gcp-canonical-metric (Canonical metric) {lean="none: Mathlib has Gaussian processes, but not this distance on the index set"}
Let $(X_t)_{t \in T}$ be a centred [[gaussian-process|Gaussian process]] (@def:brown-gaussian-process) on a nonempty set $T$. The function
$$ d(s, t) = \lVert X_s - X_t \rVert_{L^2} = \big( \mathbb{E} (X_s - X_t)^2 \big)^{1/2} $$ {#eq:gcp-canonical-metric}
on $T \times T$ is the **canonical metric** of the process.
:::

The triangle inequality of $L^2$ gives the triangle inequality of $d$. Two different indices can have $d(s, t) = 0$, and then $X_s = X_t$ almost surely. We still use the words metric, dense set and covering number for $d$.

The mean of the maximum depends only on $d$. For a fixed $t_0 \in T$ we have $\mathbb{E} \max_t X_t = \mathbb{E} \max_t (X_t - X_{t_0})$ since $\mathbb{E} X_{t_0} = 0$. The covariances of the differences are functions of $d$:
$$ \mathbb{E} (X_s - X_{t_0})(X_t - X_{t_0}) = \tfrac12 \big( d(s, t_0)^2 + d(t, t_0)^2 - d(s, t)^2 \big) . $$ {#eq:gcp-polar}
@fig:gcp-opening on the first page of the chapter shows the points and the variables for $N = 3$.

::: example ex:gcp-four-points (The same distances in another order)
The square with the corners $(\pm\frac12, \pm\frac12)$ has four distances $1$ and two distances $\sqrt2$. Here $\max_t \langle g, t \rangle = \frac12 ( \lvert g_1 \rvert + \lvert g_2 \rvert )$, and its mean is $\sqrt{2/\pi} = 0.798$.

The four points $0$, $e_1$, $\frac12 e_1 + \frac{\sqrt3}2 e_2$ and $e_3$ of $\mathbb{R}^3$ also have four distances $1$ and two distances $\sqrt2$. But a numerical integration gives $0.829$ for the mean of their maximum. So the list of the distances is not enough. We have to know which pair has which distance.
:::

## Suprema of infinite families {#sec:gcp-suprema}

If $T$ is infinite, then $\mathbb{E} \sup_{t \in T} X_t$ needs a word. An uncountable supremum of random variables need not be a random variable, and each $X_t$ is fixed only up to an event of probability $0$. For every centred Gaussian process we set
$$ \mathbb{E} \sup_{t \in T} X_t = \sup \big\{ \mathbb{E} \max_{t \in F} X_t : F \subseteq T \text{ finite and nonempty} \big\} \in [0, \infty] . $$ {#eq:gcp-sup-finite}
It is at least $0$ since a set $F$ with one point gives $0$.

::: proposition prop:gcp-suprema (The rule for suprema) {lean="none: Mathlib has no supremum of a Gaussian process over a dense set"}
Let $(X_t)_{t \in T}$ be a centred Gaussian process such that $T$ has a countable dense subset for $d$.

1. If $T_0$ and $T_1$ are countable dense subsets of $T$, then $\sup_{T_0} X_t = \sup_{T_1} X_t$ almost surely.
2. The mean of this random variable is the number in @eq:gcp-sup-finite.
:::

::: proof
1. Let $t \in T_1$. There are points $t_k \in T_0$ with $d(t_k, t) \to 0$. So $X_{t_k} \to X_t$ in $L^2$, and a subsequence converges almost surely (@thm:lsp-riesz-fischer). Hence $X_t \le \sup_{T_0} X$ almost surely. The set $T_1$ is countable, so this gives $\sup_{T_1} X \le \sup_{T_0} X$ almost surely. Exchange $T_0$ and $T_1$.
2. For a finite set $F \subseteq T$ the set $T_0 \cup F$ is countable and dense, so by part 1 $\max_F X \le \sup_{T_0} X$ almost surely. This gives one inequality. For the other, let $F_1 \subseteq F_2 \subseteq \cdots$ be finite sets with the union $T_0$ and let $t_0 \in F_1$. The variables $\max_{F_k} X - X_{t_0} \ge 0$ increase to $\sup_{T_0} X - X_{t_0}$. Monotone convergence (@thm:mct-monotone) gives $\mathbb{E} \max_{F_k} X \to \mathbb{E} \sup_{T_0} X$.
:::

From now on $\sup_{t \in T} X_t$ is the variable of part 1. For $T \subseteq \mathbb{R}^n$ and $X_t = \langle g, t \rangle$ it is the usual supremum, since $t \mapsto \langle g, t \rangle$ is continuous. For this process $d$ is the Euclidean distance by @eq:gcp-isometry.

We can now state the question of this chapter. Two processes on the same set have the canonical metrics $d_X$ and $d_Y$, and $d_X \le d_Y$ for all pairs. Is the supremum of $X$ smaller than the supremum of $Y$?

::: check chk:gcp-opening
1. What is $\mathbb{E} \max(X_1, X_2)$ for a centred Gaussian vector with $\lVert X_1 - X_2 \rVert_{L^2} = a$?
2. Let $T$ be one point $t \ne 0$ of $\mathbb{R}^n$. What are $\mathbb{E} \sup_T \langle g, t \rangle$ and $\mathbb{E} \sup_T \lvert \langle g, t \rangle \rvert$?
:::
