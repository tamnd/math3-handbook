---
title: Loss and risk
---

An estimate names a number, and a test names one of two hypotheses. In both cases a person sees data and then does something, and the cost depends on the true law. The following definition covers both.

## The problem and its rules

::: definition def:dcsn-problem (Decision problem and decision rule)
A **statistical decision problem** has three parts:

1. a [[statistical-model|model]] $\{P_\theta : \theta \in \Theta\}$ on a Borel subset $\mathcal{X}$ of a Euclidean space;
2. a nonempty Borel subset $A$ of a Euclidean space, the *set of actions*;
3. a [[loss-function|loss]] $L \colon \Theta \times A \to [0, \infty)$ such that $a \mapsto L(\theta, a)$ is measurable for each $\theta$.

A **decision rule** is a measurable map $\delta \colon \mathcal{X} \to A$. A **randomized decision rule** is a [[probability-kernel|probability kernel]] $\delta(x, da)$ from $\mathcal{X}$ to $A$.
:::

A person with a randomized rule sees $x$ and then draws an action from the law $\delta(x, \cdot)$. A decision rule is the special case in which $\delta(x, \cdot)$ is the unit mass at $\delta(x)$. The word "rule" covers both kinds, and a rule without random draws is called *nonrandomized*.

::: definition def:dcsn-risk (Risk function)
The **risk function** of a rule $\delta$ is
$$ R(\theta, \delta) = E_\theta L(\theta, \delta(X)) = \int_{\mathcal{X}} \int_A L(\theta, a) \, \delta(x, da) \, P_\theta(dx) , \qquad \theta \in \Theta , $$ {#eq:dcsn-risk}
with values in $[0, \infty]$.
:::

To estimate a parameter in $\mathbb{R}^k$ take $A = \mathbb{R}^k$. For the squared loss $L(\theta, a) = \lvert a - \theta \rvert^2$ the risk is the [[mean-squared-error|mean squared error]]. For a test of $\Theta_0$ against $\Theta_1 = \Theta \setminus \Theta_0$ take $A = \{0, 1\}$, where $1$ means that we reject $\Theta_0$, and let the loss be $1$ for a wrong decision and $0$ for a right one. A rule is then a function $\phi(x) = \delta(x, \{1\})$, the chance that we reject after we saw $x$. This is a [[randomized-test|randomized test]], and
$$ R(\theta, \phi) = E_\theta \, \phi(X) \ \text{ for } \theta \in \Theta_0 , \qquad R(\theta, \phi) = 1 - E_\theta \, \phi(X) \ \text{ for } \theta \in \Theta_1 . $$ {#eq:dcsn-test-risk}
So the risk function holds both chances of an error.

::: definition def:dcsn-admissible (Better rules and admissible rules)
A rule $\delta'$ is *better* than a rule $\delta$ if $R(\theta, \delta') \le R(\theta, \delta)$ for all $\theta \in \Theta$, with a strict inequality for at least one $\theta$. An **admissible rule** is a rule for which no rule, randomized or not, is better. The other rules are called *inadmissible*.
:::

An admissible rule can be useless. Let $X$ have the law $N(\theta, 1)$ with $\theta \in \mathbb{R}$, and let the loss be the squared error. The constant rule $\delta = 3$ ignores the data. Suppose that a rule $\delta'$ has $R(\theta, \delta') \le R(\theta, 3)$ for all $\theta$. At $\theta = 3$ this gives $R(3, \delta') = 0$, so $\delta'(X) = 3$ almost surely under $P_3$. All laws $N(\theta, 1)$ have the same null sets. Hence $\delta'(X) = 3$ almost surely under each $P_\theta$, and $\delta'$ is not better. The constant $3$ is admissible because it is perfect at one point. Admissibility removes bad rules, but it does not choose a good one.

## Convex losses need no random draws

For real variables, P2 proves that the conditional mean given a sufficient statistic is at least as good as the estimator itself, for the squared loss (@thm:pest-rao-blackwell). The same holds for vectors and for every convex loss. The reason is Jensen's inequality. We need it for a convex function that is defined only on a convex set.

::: lemma lem:dcsn-jensen (Jensen's inequality for vectors) {lean="none: Mathlib has ConvexOn.map_integral_le, for a continuous function on a closed convex set"}
Let $A \subseteq \mathbb{R}^k$ be a convex Borel set, and let $Z$ be a random vector with values in $A$ and $\mathbb{E} \lvert Z \rvert < \infty$.

1. The mean $m = \mathbb{E} Z$ lies in $A$.
2. If $\phi \colon A \to [0, \infty)$ is measurable and convex, then $\phi(m) \le \mathbb{E} \, \phi(Z)$.
3. If $\phi$ is strictly convex and $\phi(m) = \mathbb{E} \, \phi(Z) < \infty$, then $Z = m$ almost surely.
:::

::: proof
Let $V$ be an affine subspace of $\mathbb{R}^k$ of the smallest dimension with $\mathbb{P}(Z \in V) = 1$. A linear equation that holds for $Z$ almost surely holds for its mean, so $m \in V$. If $V$ is one point, then $Z = m$ almost surely, and all three statements hold. Let $\dim V = r \ge 1$. The set $C = A \cap V$ is convex, and $\mathbb{P}(Z \in C) = 1$. By the choice of $V$ no smaller affine subspace contains $C$. So $C$ contains $r + 1$ points that span $V$, and with them a simplex. Hence the interior $C^\circ$ of $C$ in $V$ is not empty.

*The mean is in $C^\circ$.* Suppose not. The sets $C^\circ$ and $\{m\}$ are convex and disjoint, and $C^\circ$ is open in $V$. By @thm:hahn-separation-open there is a linear function $\ell$ on the space $V - m$ with $\ell(z - m) < 0$ for all $z \in C^\circ$. Every point $z \in C$ is a limit of points of $C^\circ$, on the segment from $z$ to a point of $C^\circ$. So $\ell(z - m) \le 0$ on $C$. The variable $\ell(Z - m)$ is at most $0$ and has the mean $0$, so it is $0$ almost surely. Then $Z$ lies in the smaller subspace $\{z \in V : \ell(z - m) = 0\}$ almost surely, against the choice of $V$. This proves $m \in C^\circ \subseteq A$.

*An affine function below $\phi$.* Consider the convex set $G = \{(z, s) : z \in C, \, s \ge \phi(z)\}$ in $V \times \mathbb{R}$. On the simplex above $\phi$ is at most the largest value $M$ at the corners. So $G$ contains an open set, the points $(z, s)$ with $z$ in the interior of the simplex and $s > M$. The point $(m, \phi(m))$ is not in the interior of $G$, since $(m, s) \notin G$ for $s < \phi(m)$. As before, @thm:hahn-separation-open gives a linear $\ell$ on $V - m$ and a number $b$, not both $0$, with
$$ \ell(z - m) + b \, (s - \phi(m)) \le 0 \qquad \text{for all } (z, s) \in G . $$
Here $s$ can be arbitrarily large, so $b \le 0$. If $b = 0$, then $\ell(z - m) \le 0$ on $C$, which contains a ball of $V$ around $m$, so $\ell = 0$ too. This is excluded, so $b < 0$. Divide by $\lvert b \rvert$ and take $s = \phi(z)$. With $\ell' = \ell/\lvert b \rvert$
$$ \phi(z) \ge \phi(m) + \ell'(z - m) \qquad \text{for all } z \in C . $$ {#eq:dcsn-support}
Put $z = Z$ and take the mean: $\mathbb{E} \, \phi(Z) \ge \phi(m)$.

*Equality.* Let $\phi$ be strictly convex, and let $z \in C$ with $z \ne m$. By @eq:dcsn-support at the midpoint, $\phi(m) + \frac12 \ell'(z - m) \le \phi(\frac{z + m}{2}) < \frac12 \phi(z) + \frac12 \phi(m)$. So the inequality in @eq:dcsn-support is strict for $z \ne m$. If both sides have the same finite mean for $z = Z$, then $Z = m$ almost surely.
:::

The lemma does not ask that $A$ is closed or that $\phi$ is continuous. The next theorem uses it for the set of actions.

::: theorem thm:dcsn-rao-blackwell (Rao-Blackwell theorem for convex losses) {lean="none: Mathlib has no decision rule that is the mean of a kernel"}
Let the set of actions $A \subseteq \mathbb{R}^k$ be convex, and let $a \mapsto L(\theta, a)$ be convex for each $\theta$.

1. Let $\delta$ be a randomized rule with $\int \int \lvert a \rvert \, \delta(x, da) \, P_\theta(dx) < \infty$ for each $\theta$. Fix $a_0 \in A$. Let $\bar\delta(x) = \int a \, \delta(x, da)$ where $\int \lvert a \rvert \, \delta(x, da) < \infty$, and $\bar\delta(x) = a_0$ elsewhere. Then $\bar\delta$ is a nonrandomized rule, and $R(\theta, \bar\delta) \le R(\theta, \delta)$ for all $\theta$.
2. Let $T$ be a [[sufficient-statistic|sufficient statistic]], and let $\delta$ be a nonrandomized rule with $E_\theta \lvert \delta(X) \rvert < \infty$ for each $\theta$. Then there is a measurable $\eta \colon \mathcal{T} \to A$ with $\eta(T) = E_\theta(\delta(X) \mid T)$ $P_\theta$-almost surely for every $\theta$, and $R(\theta, \eta(T)) \le R(\theta, \delta)$ for all $\theta$.
3. In part 2 let $L(\theta, \cdot)$ be strictly convex and $R(\theta, \delta) < \infty$ at one $\theta$. If $R(\theta, \eta(T)) = R(\theta, \delta)$, then $\delta(X) = \eta(T)$ $P_\theta$-almost surely.
:::

::: proof
*Part 1.* The function $x \mapsto \int \lvert a \rvert \, \delta(x, da)$ is measurable, and so is $\bar\delta$. By @lem:dcsn-jensen $\bar\delta(x) \in A$ for every $x$. The set where $\bar\delta(x) = a_0$ was put by hand is a null set for each $P_\theta$. For all other $x$ the lemma gives $L(\theta, \bar\delta(x)) \le \int L(\theta, a) \, \delta(x, da)$. Integrate with respect to $P_\theta$.

*Part 2.* Let $\kappa$ be the kernel of @def:smod-sufficient, which is the same for all $\theta$. Put $\kappa_\delta(t, B) = \kappa(t, \delta^{-1}(B))$. This is a regular conditional law of $\delta(X)$ given $T$ under every $P_\theta$. By @thm:cexp-disintegration for the functions $\lvert a \rvert$ and $L(\theta, a)$ of $a = \delta(X)$
$$ E_\theta \lvert \delta(X) \rvert = \int \int \lvert a \rvert \, \kappa_\delta(t, da) \, P_\theta^T(dt) , \qquad R(\theta, \delta) = \int \int L(\theta, a) \, \kappa_\delta(t, da) \, P_\theta^T(dt) . $$ {#eq:dcsn-rb-proof}
So $\kappa_\delta$ is a randomized rule for the problem with the data $T$, and it has the same risk as $\delta$. Let $\eta$ be its mean as in part 1, whose proof works for data in any measurable space. This gives the inequality for the risks. For each coordinate, @thm:cexp-disintegration says that $\eta(T)$ is a version of $E_\theta(\delta(X) \mid T)$.

*Part 3.* If the two risks are equal and finite, then $\int L(\theta, a) \, \kappa_\delta(t, da) - L(\theta, \eta(t))$ is a function of $t$ that is $\ge 0$ and has the integral $0$ with respect to $P_\theta^T$. So it is $0$ for almost every $t$. By part 3 of the lemma $\kappa_\delta(t, \cdot)$ is the unit mass at $\eta(t)$ for these $t$. Then $P_\theta(\delta(X) \ne \eta(T)) = \int \kappa_\delta(t, A \setminus \{\eta(t)\}) \, P_\theta^T(dt) = 0$.
:::

This is the **Rao-Blackwell theorem** in its general form. If the risk of $\delta$ is finite at $\theta$ and $\delta(X)$ is not almost surely a function of $T$ under $P_\theta$, then $\eta(T)$ is strictly better at this $\theta$.

::: example ex:dcsn-absolute-loss (One observation or the mean)
Let $X_1, \ldots, X_n$ be a sample from $N(\theta, 1)$ with $n \ge 2$, and let $\delta = X_1$. The sum is sufficient, and by symmetry $E_\theta(X_i \mid \sum_j X_j)$ is the same for all $i$, so it is $\bar X$. The theorem says that $\bar X$ is at least as good as $X_1$ for each loss $\phi(a - \theta)$ with a convex $\phi \ge 0$, all at one time. For the absolute loss the risks are $E \lvert Z \rvert = \sqrt{2/\pi} = 0.798$ and $0.798/\sqrt n$, where $Z$ has the law $N(0, 1)$ and $\pi$ is the number.
:::

Convexity is needed. Let the model have one law, under which $X = \pm 1$ with the chance $\frac12$ each, and let the loss of the action $a \in \mathbb{R}$ be $0$ for $\lvert a \rvert \ge 1$ and $1$ for $\lvert a \rvert < 1$. The rule $\delta = X$ has the risk $0$. A constant statistic is sufficient here, and the conditional mean $\eta = 0$ has the risk $1$.

## Every loss: sufficiency is enough

For a loss that is not convex a sufficient statistic still loses nothing, if random draws are allowed.

::: proposition prop:dcsn-sufficient-rules (Rules that use only $T$) {lean="none: Mathlib has no sufficient statistics"}
Let $T$ be a sufficient statistic with the kernel $\kappa$, and let $\delta$ be a rule for an arbitrary loss. Then
$$ \delta'(t, B) = \int_{\mathcal{X}} \delta(x, B) \, \kappa(t, dx) $$ {#eq:dcsn-delta-prime}
is a randomized rule that uses only $t = T(x)$, and $R(\theta, \delta') = R(\theta, \delta)$ for every $\theta \in \Theta$.
:::

::: proof
For each $B$ the function $t \mapsto \delta'(t, B)$ is measurable, and $\delta'(t, \cdot)$ is a probability on $A$. So $\delta'$ is a kernel. For an indicator, and then for each measurable $f \ge 0$ on $A$, @eq:dcsn-delta-prime gives $\int f(a) \, \delta'(t, da) = \int \int f(a) \, \delta(x, da) \, \kappa(t, dx)$. Take $f = L(\theta, \cdot)$ and integrate over $t$. By @thm:cexp-disintegration
$$ R(\theta, \delta') = \int \int \Big( \int L(\theta, a) \, \delta(x, da) \Big) \kappa(t, dx) \, P_\theta^T(dt) = R(\theta, \delta) . $$
:::

A person can carry out $\delta'$ with @prop:smod-simulate: from $T(X)$ and one random number make new data $X'$, and then apply $\delta$ to $X'$. Since $X'$ has the law $P_\theta$, the risk is the same. So in every decision problem we may replace the data by a sufficient statistic.

::: check chk:dcsn-risk
1. Let $X$ be the number of heads in $n$ tosses, and let a test of $p \le \frac12$ against $p > \frac12$ reject when $X = n$. Write down its risk function for the loss $0$ or $1$.
2. For $n$ tosses let $\delta$ be the result of the first toss, $1$ or $0$, as an estimate of $p$. Which rule does part 2 of @thm:dcsn-rao-blackwell give for $T = X$, the number of heads? Compare the risks for the squared loss.
3. A rule for the squared loss has a finite risk for all $\theta$. Why does @thm:dcsn-rao-blackwell, part 1, apply to it?
:::
