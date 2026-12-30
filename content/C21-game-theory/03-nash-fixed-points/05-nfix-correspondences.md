---
title: Set-valued maps
---

In matching pennies the best mixed replies of the row player to the column mixture $q$ are $p = 1$ for $q > \frac12$, every $p \in [0, 1]$ for $q = \frac12$, and $p = 0$ for $q < \frac12$. At $q = \frac12$ there is a whole interval of best replies, and no continuous function picks one of them for each $q$. Nash's own proof works with the whole set of best replies. This section gives the language for such maps.

::: definition def:nfix-correspondence (Correspondence) {lean="none: no Lean tie is planned"}
Let $X \subseteq \mathbb{R}^d$ and $Y \subseteq \mathbb{R}^e$. A **correspondence** $F$ from $X$ to $Y$, written $F \colon X \rightrightarrows Y$, assigns to each $x \in X$ a set $F(x) \subseteq Y$. Its graph is $\operatorname{Gr} F = \{ (x, y) \in X \times Y : y \in F(x) \}$. A fixed point of $F \colon X \rightrightarrows X$ is a point $x$ with $x \in F(x)$.
:::

A correspondence is also called a set-valued map. A function $f$ gives the correspondence $x \mapsto \{ f(x) \}$, and a fixed point of $f$ is a fixed point of this correspondence.

::: definition def:nfix-closed-graph (Closed graph) {lean="none: no Lean tie is planned"}
A correspondence $F \colon X \rightrightarrows Y$ has a **closed graph** if for all sequences $x_k \to x$ in $X$ and $y_k \to y$ in $Y$ with $y_k \in F(x_k)$ for all $k$, we have $y \in F(x)$.
:::

::: definition def:nfix-hemicontinuous (Hemicontinuity) {lean="none: Mathlib defines UpperHemicontinuous with open sets"}
Let $F \colon X \rightrightarrows Y$ and $x \in X$.

1. $F$ is **upper hemicontinuous** at $x$ if for every sequence $x_k \to x$ in $X$ and all $y_k \in F(x_k)$, some subsequence of $(y_k)$ converges to a point of $F(x)$.
2. $F$ is **lower hemicontinuous** at $x$ if for every $y \in F(x)$ and every sequence $x_k \to x$ in $X$ there are points $y_k \in F(x_k)$, for all large $k$, with $y_k \to y$.

$F$ is upper or lower hemicontinuous if it is so at every point of $X$.
:::

Take the constant sequence $x_k = x$ in part 1. Then every sequence in $F(x)$ has a subsequence that converges in $F(x)$. So an upper hemicontinuous $F$ has compact values, by @thm:bolzano-weierstrass-rn and @thm:heine-borel. For a function, both kinds of hemicontinuity mean continuity. For instance, if $x \mapsto \{ f(x) \}$ is upper hemicontinuous and $x_k \to x$, then every subsequence of $(f(x_k))$ has a further subsequence that converges to $f(x)$, so $f(x_k) \to f(x)$.

The two correspondences of @fig:nfix-hemicontinuity show that the two notions are different. All values of $F_1$ lie in $[0, 1] = F_1(0)$, so $F_1$ is upper hemicontinuous at $0$, and near any $x \ne 0$ it is constant. But $1 \in F_1(0)$, and the points $x_k = 1/k$ have only $0 \in F_1(x_k)$, so $F_1$ is not lower hemicontinuous at $0$. For $F_2$, the point $0$ lies in every value, which gives lower hemicontinuity at the points $x \le 0$, and near any $x > 0$ it is constant. But $x_k = 1/k$ and $y_k = 1$ give the limit $1 \notin F_2(0)$, so $F_2$ is not upper hemicontinuous at $0$.

::: figure fig:nfix-hemicontinuity {fig=c21-nfix-hemicontinuity width=0.85}
Two correspondences of $[-1, 1]$ to $[0, 1]$, with their graphs in accent. Left: $F_1(x) = \{ 0 \}$ for $x \ne 0$ and $F_1(0) = [0, 1]$. The value jumps up at $0$; $F_1$ is upper hemicontinuous and not lower hemicontinuous. Right: $F_2(x) = \{ 0 \}$ for $x \le 0$ and $F_2(x) = [0, 1]$ for $x > 0$. The value jumps up at the points to the right of $0$; $F_2$ is lower hemicontinuous and not upper hemicontinuous.
:::

Mathlib defines upper hemicontinuity with open sets: for each open $U \supseteq F(x)$, the values $F(x')$ lie in $U$ for all $x'$ near $x$. For compact values the two definitions agree (@exr:nfix-not-uhc, part 2). Mathlib uses the name `UpperHemicontinuous`, and `LowerHemicontinuous` for the other notion.

::: proposition prop:nfix-closed-graph (Closed graph and upper hemicontinuity) {lean="none: no Lean tie is planned"}
Let $F \colon X \rightrightarrows Y$. If $F$ is upper hemicontinuous, then it has a closed graph. If $Y$ is compact and $F$ has a closed graph, then $F$ is upper hemicontinuous.
:::

::: proof
Let $F$ be upper hemicontinuous, and let $x_k \to x$, $y_k \to y$ with $y_k \in F(x_k)$. A subsequence of $(y_k)$ converges to a point of $F(x)$. This point is the limit $y$, so $y \in F(x)$.

Let $Y$ be compact, let $F$ have a closed graph, and let $x_k \to x$ in $X$ with $y_k \in F(x_k)$. By @thm:bolzano-weierstrass-rn a subsequence of $(y_k)$ converges, and its limit $y$ lies in $Y$ since $Y$ is closed. The closed graph gives $y \in F(x)$.
:::

Without the compact $Y$ the converse fails (@exr:nfix-not-uhc).

## The maximum theorem

A player maximizes a payoff over a set of choices, and both may depend on a parameter. The **maximum theorem** says how the best choices depend on the parameter.

::: proposition prop:nfix-maximum (Maximum theorem) {lean="none: no Lean tie is planned"}
Let $\Theta \subseteq \mathbb{R}^p$ and $X \subseteq \mathbb{R}^d$, let $C \colon \Theta \rightrightarrows X$ be upper and lower hemicontinuous with nonempty values, and let $f \colon \Theta \times X \to \mathbb{R}$ be continuous. Put
$$ m(\theta) = \max_{x \in C(\theta)} f(\theta, x) , \qquad M(\theta) = \{ x \in C(\theta) : f(\theta, x) = m(\theta) \} . $$
Then $m$ is continuous, and $M \colon \Theta \rightrightarrows X$ is upper hemicontinuous with nonempty compact values.
:::

::: proof
Each $C(\theta)$ is compact and not empty, so the maximum exists by @thm:extreme-value-rn, and $M(\theta)$ is not empty. It is a closed subset of $C(\theta)$, so it is compact.

$M$ is upper hemicontinuous. Let $\theta_k \to \theta$ and $x_k \in M(\theta_k)$. By the upper hemicontinuity of $C$, a subsequence $x_{k_j}$ converges to some $x \in C(\theta)$. Let $x' \in C(\theta)$. By the lower hemicontinuity of $C$ there are $x'_k \in C(\theta_k)$ for all large $k$ with $x'_k \to x'$. Then $f(\theta_{k_j}, x_{k_j}) \ge f(\theta_{k_j}, x'_{k_j})$, and in the limit $f(\theta, x) \ge f(\theta, x')$. So $x \in M(\theta)$.

$m$ is continuous. If not, there are $\varepsilon > 0$ and $\theta_k \to \theta$ with $| m(\theta_k) - m(\theta) | \ge \varepsilon$ for all $k$. Choose $x_k \in M(\theta_k)$. Since $M$ is upper hemicontinuous, a subsequence $x_{k_j}$ converges to some $x \in M(\theta)$. Then $m(\theta_{k_j}) = f(\theta_{k_j}, x_{k_j}) \to f(\theta, x) = m(\theta)$, which is false.
:::

## Best responses

Let $G$ be a finite game. The **best-response correspondence** of player $i$ is
$$ B_i(\sigma_{-i}) = \{ \sigma_i \in \Delta(S_i) : u_i(\sigma_i, \sigma_{-i}) \ge u_i(\tau_i, \sigma_{-i}) \text{ for all } \tau_i \in \Delta(S_i) \} . $$
By @prop:sgam-multilinear, part 4, $B_i(\sigma_{-i})$ is the set of mixed strategies with support in $\mathrm{BR}_i(\sigma_{-i})$ of @def:sgam-best-response. It is the convex hull of these pure strategies, so it is nonempty, convex and compact. Apply @prop:nfix-maximum with $\Theta = \prod_{j \ne i} \Delta(S_j)$, the constant correspondence $C(\sigma_{-i}) = \Delta(S_i)$, which is upper and lower hemicontinuous, and $f = u_i$. So $B_i$ is upper hemicontinuous, and by @prop:nfix-closed-graph it has a closed graph.

Put $B(\sigma) = B_1(\sigma_{-1}) \times \dots \times B_n(\sigma_{-n})$. Then $B \colon \Sigma \rightrightarrows \Sigma$ has nonempty convex compact values and a closed graph, since a limit in the product is a limit in each factor. By @def:sgam-nash-equilibrium, a profile $\sigma$ is an equilibrium if and only if $\sigma \in B(\sigma)$. So the equilibria are the fixed points of $B$. In matching pennies, the graph of $B_1$ is the step of the first paragraph, with a vertical segment at $q = \frac12$. It is closed, and $B_1$ is not lower hemicontinuous at $q = \frac12$.

::: check chk:nfix-correspondences
1. Is $F(x) = [0, |x|]$ on $\mathbb{R}$ upper hemicontinuous? Lower hemicontinuous?
2. Why does @prop:nfix-maximum need the lower hemicontinuity of $C$? Try $C = F_1$ of @fig:nfix-hemicontinuity and $f(\theta, x) = x$.
:::
