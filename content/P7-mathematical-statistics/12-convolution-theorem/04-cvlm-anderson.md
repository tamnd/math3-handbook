---
title: Anderson's lemma
---

The convolution theorem says that every regular limit law is the normal law $N(0, \Sigma)$ with noise added. Does noise always make an error worse? For the variance yes. For other losses this needs a condition on the loss and a theorem on convex sets.

## Losses

Suppose that we pay $\ell(x)$ for the scaled error $x$. A loss should grow away from $0$, but it need not be convex.

::: definition def:cvlm-bowl (Bowl-shaped loss)
A function $\ell \colon \mathbb{R}^m \to [0, \infty)$ is **bowl-shaped** if for every $c \ge 0$ the set $\{x : \ell(x) \le c\}$ is closed, convex and symmetric about $0$. It may be empty.
:::

- The functions $\lvert x \rvert^2$, $\lvert x \rvert$ and $\mathbf{1}\{\lvert x \rvert > c\}$ are bowl-shaped, and so is $\min \{\ell, K\}$ for a bowl-shaped $\ell$ and $K > 0$. The last two are not convex.
- $\mathbf{1}\{\lvert x \rvert \ge c\}$ is not bowl-shaped, because $\{\lvert x \rvert < c\}$ is not closed.
- For $\ell(x) = \lvert x_1 \rvert$ on $\mathbb{R}^2$ the sets are strips. They are not bounded.

A set $\{\ell \le c\}$ that is not empty contains $x$, $-x$ and so $0$. Hence $\ell(0)$ is the least value. Since the sets are closed, $\ell$ is *lower semicontinuous*: if $x_n \to x$, then $\liminf \ell(x_n) \ge \ell(x)$. For such a loss a limit in law gives one inequality without further conditions:
$$ Y_n \Rightarrow Y \quad \text{implies} \quad \liminf_{n \to \infty} E \, \ell(Y_n) \ge E \, \ell(Y) . $$ {#eq:cvlm-lsc}
Indeed $E \, \ell(Y_n) = \int_0^\infty P(\ell(Y_n) > c) \, dc$. The set $\{\ell > c\}$ is open, so $\liminf P(\ell(Y_n) > c) \ge P(\ell(Y) > c)$ (@thm:wconv-portmanteau). Now use Fatou's lemma. Means may be $\infty$ here and below.

## An inequality for integrals

Hölder's inequality bounds $\int f^{1 - \lambda} g^\lambda$ from above. The next lemma goes the other way: it takes the value at the point between $x$ and $y$.

::: lemma lem:cvlm-prekopa-leindler (Prékopa and Leindler) {lean="none: not in Mathlib"}
Let $0 < \lambda < 1$, and let $f, g, q \colon \mathbb{R}^d \to [0, \infty]$ be Borel functions with
$$ q \big( (1 - \lambda) x + \lambda y \big) \ge f(x)^{1 - \lambda} g(y)^\lambda \qquad \text{for all } x, y . $$ {#eq:cvlm-pl-condition}
Then
$$ \int q \, dx \ge \Big( \int f \, dx \Big)^{1 - \lambda} \Big( \int g \, dx \Big)^\lambda . $$ {#eq:cvlm-pl}
Here $0 \cdot \infty = 0$.
:::

::: proof
We write $\lvert C \rvert$ for the Lebesgue measure of a set $C$.

*Sets on the line.* Let $C, D \subset \mathbb{R}$ be compact and not empty. Then $\lvert C + D \rvert \ge \lvert C \rvert + \lvert D \rvert$. Shifts of $C$ and $D$ do not change the measures, so let $\max C = 0 = \min D$. Then $C + D$ contains $C$ and $D$, and these two sets have only the point $0$ in common.

*Dimension 1, bounded functions.* If $\int f$ or $\int g$ is $0$, there is nothing to prove. Otherwise let $F$ and $G$ be the suprema of $f$ and $g$, and let $F, G < \infty$. We divide $f$ by $F$, $g$ by $G$ and $q$ by $F^{1 - \lambda} G^\lambda$. Then @eq:cvlm-pl-condition still holds, and both sides of @eq:cvlm-pl have the same factor. So let $F = G = 1$. For $0 < t < 1$ the sets $\{f > t\}$ and $\{g > t\}$ are not empty. If $f(x) > t$ and $g(y) > t$, then $q((1 - \lambda) x + \lambda y) > t$. So for all compact sets $C \subseteq \{f > t\}$ and $D \subseteq \{g > t\}$ that are not empty
$$ \lvert \{q > t\} \rvert \ge \lvert (1 - \lambda) C + \lambda D \rvert \ge (1 - \lambda) \lvert C \rvert + \lambda \lvert D \rvert . $$
The Lebesgue measure of a Borel set is the supremum over its compact subsets. So $\lvert \{q > t\} \rvert \ge (1 - \lambda) \lvert \{f > t\} \rvert + \lambda \lvert \{g > t\} \rvert$. We integrate over $t \in (0, 1)$. Since $f, g \le 1$,
$$ \int q \ge (1 - \lambda) \int f + \lambda \int g \ge \Big( \int f \Big)^{1 - \lambda} \Big( \int g \Big)^\lambda , $$
where the last step is the inequality between the weighted arithmetic and geometric means.

*Dimension 1, all functions.* The functions $\min \{f, K\}$ and $\min \{g, K\}$ satisfy @eq:cvlm-pl-condition with the same $q$. Let $K \to \infty$ and use monotone convergence.

*Higher dimensions.* Let the lemma hold in dimension $d - 1$, and write points of $\mathbb{R}^d$ as $(x, r)$ with $r \in \mathbb{R}$. Let $\bar f(r) = \int f(x, r) \, dx$, and define $\bar g$ and $\bar q$ in the same way. These are Borel functions (@thm:fub-tonelli). Fix $r_0, r_1$ and $r = (1 - \lambda) r_0 + \lambda r_1$. The functions $f(\cdot, r_0)$, $g(\cdot, r_1)$ and $q(\cdot, r)$ satisfy the condition in dimension $d - 1$, so $\bar q(r) \ge \bar f(r_0)^{1 - \lambda} \bar g(r_1)^\lambda$. This is the condition for $\bar f, \bar g, \bar q$ on the line. The case of dimension 1 gives @eq:cvlm-pl.
:::

::: figure fig:cvlm-prekopa {fig=p7-cvlm-prekopa width=0.8}
Two densities $f$ (solid) and $g$ (dashed) on the line, and the smallest function $q$ (thick, colored) that satisfies @eq:cvlm-pl-condition for $\lambda = \frac12$. At the point $z$ it has the largest value of $\sqrt{f(x) g(y)}$ over all pairs with $\frac{x + y}{2} = z$. The area under $q$ is $1.17$, and the lemma says that it is at least $1$.
:::

## The lemma

The next result is **Anderson's lemma**.

::: lemma lem:cvlm-anderson (Anderson) {lean="none: not in Mathlib"}
Let $Z$ have the law $N(0, \Sigma)$ on $\mathbb{R}^m$, where $\Sigma$ may be singular.

1. Let $C \subseteq \mathbb{R}^m$ be closed, convex and symmetric about $0$. Then for every $\theta \in \mathbb{R}^m$
$$ P(Z + \theta \in C) \le P(Z \in C) . $$ {#eq:cvlm-anderson}
2. Let $\ell$ be bowl-shaped, and let $W$ be a random vector that is independent of $Z$. Then
$$ E \, \ell(Z + W) \ge E \, \ell(Z) . $$ {#eq:cvlm-noise}
:::

::: proof
*Part 1.* Write $Z = A U$ with $U$ standard normal on $\mathbb{R}^m$ and $A A^{\mathsf T} = \Sigma$. Let $p(x)$ be the density of $U$, a constant times $e^{-\lvert x \rvert^2/2}$, and let
$$ \begin{aligned} f(x) &= p(x) \mathbf{1} \{A x + \theta \in C\} , \\ g(x) &= p(x) \mathbf{1} \{A x - \theta \in C\} , \\ q(x) &= p(x) \mathbf{1} \{A x \in C\} . \end{aligned} $$
We check @eq:cvlm-pl-condition for $\lambda = \frac12$. If $f(x) g(y) \ne 0$, then $A x + \theta$ and $A y - \theta$ lie in $C$, and so does the point in the middle, $A \frac{x + y}{2}$. Also $\lvert \frac{x + y}{2} \rvert^2 \le \frac12 \lvert x \rvert^2 + \frac12 \lvert y \rvert^2$, so $p(\frac{x + y}{2}) \ge \sqrt{p(x) p(y)}$. The condition holds, and @eq:cvlm-pl gives
$$ P(Z \in C) \ge \sqrt{P(Z + \theta \in C) \, P(Z - \theta \in C)} . $$
The set $C$ is symmetric and $- Z$ has the law of $Z$, so the two chances on the right are equal.

*Part 2.* For each $c \ge 0$ apply part 1 to the set $\{\ell \le c\}$ and a fixed value of $W$, and take the mean over $W$. This gives $P(\ell(Z + W) > c) \ge P(\ell(Z) > c)$. Integrate over $c \in (0, \infty)$.
:::

On the line $C$ is an interval $[-c, c]$, and one can compare the two integrals directly (@exr:cvlm-interval-lean).

::: example ex:cvlm-interval (An interval and three losses)
Let $Z \sim N(0, 1)$ and $C = [-1, 1]$. The mass of $C$ under $N(\theta, 1)$ is $\Phi(1 - \theta) - \Phi(-1 - \theta)$. For $\theta = 0, 1, 2$ it is $0.683$, $0.477$ and $0.157$. @fig:cvlm-anderson shows a set in the plane.

For the losses $x^2$, $\lvert x \rvert$ and $\mathbf{1}\{\lvert x \rvert > 1\}$ the mean loss of $Z$ is $1$, $\sqrt{2/\pi} = 0.798$ and $0.317$. No regular estimator of a normal mean with variance 1 has a smaller mean loss in the limit.
:::

::: figure fig:cvlm-anderson {fig=p7-cvlm-anderson width=0.98 panels=2}
Level curves of a normal density in the plane, and a convex symmetric set $C$. (a) The set at its place has the mass $0.578$. (b) The set moved by the vector $- \theta$. Its mass, $0.227$, is the chance of $Z + \theta \in C$.
:::

Here is the general statement. Let $T_n$ be regular as in @thm:cvlm-convolution, so its limit law $L$ is the law of $Z + R$ with $Z \sim N(0, \Sigma)$ and an independent $R$. By @eq:cvlm-lsc and @eq:cvlm-noise, for every bowl-shaped $\ell$ and every $h$,
$$ \liminf_{n \to \infty} E_{n,h} \, \ell \big( \sqrt n \, ( T_n - \psi(\theta_0 + \tfrac{h}{\sqrt n}) ) \big) \ge E \, \ell(Z) . $$ {#eq:cvlm-regular-loss}
For regular estimators the question is answered: $N(0, \Sigma)$ is the best limit law for all bowl-shaped losses at once.

::: check chk:cvlm-anderson
1. Is $\ell(x) = \lvert x_1 \rvert + \mathbf{1}\{x_2 \ne 0\}$ bowl-shaped on $\mathbb{R}^2$?
2. Let $Z \sim N(0, 1)$ and $W = \pm 1$ with chances $\frac12$. Compare $P(\lvert Z + W \rvert \le 1)$ and $P(\lvert Z \rvert \le 1)$.
3. Which step of the proof of part 1 fails for $C = [0, 2]$?
:::
