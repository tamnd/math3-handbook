---
title: The portmanteau theorem
---

Weak convergence is defined through functions. This section translates it into statements on sets. The translation has five equivalent forms, collected in one theorem known as the **portmanteau theorem**. A portmanteau is a travelling bag, and the theorem holds many statements in one. Before the theorem, two examples show what can go wrong with sets.

## Two examples

::: example ex:wconv-shrinking-normal (A normal law that shrinks to a point)
Let $\mu_s$ be the normal law $N(0, s^2)$. As $s \to 0$, $\mu_s \Rightarrow \delta_0$, the point mass at $0$: for $f \in C_b(\mathbb{R})$ and $Z$ standard normal, $\int f \, d\mu_s = \mathbb{E}[f(sZ)] \to f(0)$ by dominated convergence.

Take the closed set $F = [0, 1]$ and the open set $G = (0, 1)$. Both get the mass $\mu_s(F) = \mu_s(G) = \Phi(1/s) - \frac12$. This is $0.4772$ for $s = 0.5$, and it rounds to $0.5000$ for $s = 0.2$ and $s = 0.08$. The limit gives $F$ the mass $1$ and $G$ the mass $0$. So
$$ \lim_{s \to 0} \mu_s(F) = \tfrac12 < 1 = \delta_0(F) , \qquad \lim_{s \to 0} \mu_s(G) = \tfrac12 > 0 = \delta_0(G) . $$
:::

@fig:wconv-portmanteau draws the densities of $\mu_s$ together with the sets $F$ and $G$.

::: figure fig:wconv-portmanteau {fig=p3-wconv-portmanteau width=1.0 panels=2}
The densities of $N(0, s^2)$ for $s = 0.5$, $0.2$ and $0.08$, clipped at the height $2$. The limit $\delta_0$ sits at $0$. (a) The closed set $F = [0, 1]$, with filled end points, contains $0$: its mass jumps up in the limit. (b) The open set $G = (0, 1)$, with hollow end points, misses $0$: its mass drops in the limit.
:::

::: example ex:wconv-point-masses (Point masses that move)
Let $x_n \to x$ in a metric space. Then $\delta_{x_n} \Rightarrow \delta_x$, since $\int f \, d\delta_{x_n} = f(x_n) \to f(x)$ for each bounded continuous $f$. Take $x_n = 1/n$ and $x = 0$ on the line, and the set $A = (0, 1]$. Then $\delta_{1/n}(A) = 1$ for each $n$, but $\delta_0(A) = 0$. The boundary of $A$ is $\{0, 1\}$, and the limit puts its whole mass on it.
:::

@fig:wconv-boundary draws the point masses, the set $A$ and the values $\delta_{1/n}(A)$.

::: figure fig:wconv-boundary {fig=p3-wconv-boundary width=1.0 panels=2}
(a) The atoms $1/n$ of the laws $\delta_{1/n}$, the set $A = (0, 1]$, open at $0$, and the atom of the limit $\delta_0$ at the boundary point $0$. (b) The values $\delta_{1/n}(A) = 1$ (filled), which do not tend to $\delta_0(A) = 0$ (dashed), and the values $f(1/n)$ of the continuous function $f(x) = \max(0, 1 - 2x)$ (hollow), which tend to $f(0) = 1$.
:::

In both examples the trouble sits on the boundary of the set. The mass of the limit on a closed set is at least as large as the limit of the masses, and on an open set it is at most as large. Sets with no limit mass on their boundary behave well.

::: definition def:wconv-continuity-set (Continuity set)
Let $\mu$ be a law on a metric space $S$. A Borel set $A \subseteq S$ is a **continuity set** of $\mu$ if its boundary $\partial A = \overline{A} \setminus A^\circ$ has $\mu(\partial A) = 0$.
:::

::: lean def:wconv-continuity-set
:::

For a law on $\mathbb{R}$ with the distribution function $F$, the interval $(a, b]$ is a continuity set exactly when $F$ is continuous at $a$ and at $b$. For a law with a density, each interval is a continuity set, and so is each ball in $\mathbb{R}^d$ for a law with a density on $\mathbb{R}^d$.

## The theorem

A function $f : S \to \mathbb{R}$ is *Lipschitz* if $|f(x) - f(y)| \le L \, d(x, y)$ for a constant $L$ and all $x, y$. For a closed set $F$ and $k \ge 1$, the function
$$ f_k(x) = \max\big(0, \; 1 - k \, d(x, F)\big) $$ {#eq:wconv-fk}
is Lipschitz with $L = k$, takes values in $[0, 1]$, equals $1$ on $F$ and $0$ at the distance $1/k$ or more from $F$. Since $F$ is closed, $d(x, F) > 0$ for $x \notin F$, so $f_k$ decreases to $\mathbf{1}_F$ as $k \to \infty$.

::: theorem thm:wconv-portmanteau (Portmanteau theorem)
Let $\mu_n$ and $\mu$ be laws on a metric space $S$. The following are equivalent.

1. $\mu_n \Rightarrow \mu$.
2. $\int f \, d\mu_n \to \int f \, d\mu$ for each bounded Lipschitz function $f$.
3. $\limsup_n \mu_n(F) \le \mu(F)$ for each closed set $F$.
4. $\liminf_n \mu_n(G) \ge \mu(G)$ for each open set $G$.
5. $\mu_n(A) \to \mu(A)$ for each continuity set $A$ of $\mu$.
:::

::: proof
(1) ⇒ (2). A bounded Lipschitz function is bounded and continuous.

(2) ⇒ (3). Let $F$ be closed and $f_k$ as in @eq:wconv-fk. Since $\mathbf{1}_F \le f_k$,
$$ \limsup_n \mu_n(F) \le \lim_n \int f_k \, d\mu_n = \int f_k \, d\mu . $$
As $k \to \infty$, $\int f_k \, d\mu \to \mu(F)$ by dominated convergence.

(3) ⇔ (4). The complement of an open set is closed, and $\mu_n(G) = 1 - \mu_n(G^c)$.

(3) and (4) ⇒ (5). Let $A$ be a continuity set. Then $\mu(\overline{A}) = \mu(A^\circ) = \mu(A)$, since the three sets differ by subsets of $\partial A$. So
$$ \limsup_n \mu_n(A) \le \limsup_n \mu_n(\overline{A}) \le \mu(\overline{A}) = \mu(A) = \mu(A^\circ) \le \liminf_n \mu_n(A^\circ) \le \liminf_n \mu_n(A) . $$

(5) ⇒ (1). Let $f \in C_b(S)$. After the change $f \mapsto af + b$ with constants $a > 0$ and $b$, we may assume $0 < f < 1$. For $t \in (0, 1)$, the set $\{f > t\}$ is open and its closure lies in the closed set $\{f \ge t\}$, so $\partial \{f > t\} \subseteq \{f = t\}$. The sets $\{f = t\}$ are disjoint for different $t$, so at most countably many of them have positive mass under $\mu$. For all other $t$, $\{f > t\}$ is a continuity set and $\mu_n(f > t) \to \mu(f > t)$. By the tail formula (@prop:fub-tail-formula),
$$ \int f \, d\mu_n = \int_0^1 \mu_n(f > t) \, dt \to \int_0^1 \mu(f > t) \, dt = \int f \, d\mu , $$
by dominated convergence on $[0, 1]$: the integrands are bounded by $1$ and converge outside a countable set of $t$, which has the length $0$.
:::

::: lean thm:wconv-portmanteau
:::

In @ex:wconv-shrinking-normal the inequalities (3) and (4) are strict for $F = [0, 1]$ and $G = (0, 1)$. In @ex:wconv-point-masses, $A = (0, 1]$ is not a continuity set of $\delta_0$, and (5) fails for it. The form (2) is useful in proofs, since Lipschitz functions are easy to estimate. Form (5) on the line, with $A = (-\infty, x]$, is the half of @prop:wconv-cdf that we proved first.

## Many continuity sets

In the proofs of this chapter we need enough continuity sets. Balls provide them. Let $x \in S$. The boundary of the open ball $B(x, r) = \{y : d(x, y) < r\}$ lies in the sphere $\{y : d(x, y) = r\}$. The spheres for different $r$ are disjoint, so at most countably many of them have positive mass under $\mu$. So for each $x$, the ball $B(x, r)$ is a continuity set of $\mu$ for all but countably many $r > 0$. In the same way, if $f$ is continuous, then $\{f > t\}$ is a continuity set for all but countably many $t$, as in the last step of the proof.

The continuity sets of $\mu$ form an algebra: $\partial(A^c) = \partial A$ and $\partial(A \cup B) \subseteq \partial A \cup \partial B$.

::: example ex:wconv-binomial-interval (An interval under binomial laws)
Let $X_n$ be the standardized binomial count of @sec:wconv-histograms with $p = 0.3$, and $Z$ standard normal. The interval $[-1, 1]$ is a continuity set of the normal law, so $\mathbb{P}(|X_n| \le 1) \to \mathbb{P}(|Z| \le 1) = 0.6827$. The Go program gives $0.7004$, $0.6740$ and $0.6830$ for $n = 10$, $100$ and $1000$. The set $A$ of @prop:wconv-lattice has the boundary $\mathbb{R}$, since both $A$ and its complement are dense, so it is not a continuity set.
:::

::: check chk:wconv-portmanteau
1. For the laws $\mu_s = N(0, s^2)$ of @ex:wconv-shrinking-normal, find a closed set $F$ with $\lim_s \mu_s(F) = 0$ and $\delta_0(F) = 1$.
2. Which intervals $(a, b]$ are continuity sets of the Poisson law with the mean $2$?
3. In the step (2) ⇒ (3) of the proof, why must $F$ be closed?
:::
