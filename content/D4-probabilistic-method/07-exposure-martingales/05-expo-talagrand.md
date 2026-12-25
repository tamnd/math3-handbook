---
title: Talagrand's inequality
---

The bounded differences inequality gives windows of the size $\sqrt{N}$ for $N$ variables. Talagrand's inequality puts weights on the coordinates, and for certifiable functions it gives windows of the size of the square root of the value.

## The convex distance

Let $\Omega = \Omega_1 \times \cdots \times \Omega_N$ with finite sets $\Omega_i$. For $x, y \in \Omega$ let $u(x, y) \in \{0, 1\}^N$ be the vector with $u(x, y)_i = 1$ when $x_i \ne y_i$ and $u(x, y)_i = 0$ when $x_i = y_i$. We write $|v|$ for the Euclidean length of $v \in \mathbb{R}^N$.

::: definition def:expo-convex-distance (Convex distance)
Let $A \subseteq \Omega$ be nonempty and $x \in \Omega$. Let $U_A(x) = \{u(x, y) : y \in A\}$, and let $V_A(x)$ be the set of the convex combinations of the vectors of $U_A(x)$. The **convex distance** from $x$ to $A$ is
$$ d_T(x, A) = \min\{ |v| : v \in V_A(x) \} . $$
:::

::: lean def:expo-convex-distance
:::

The set $V_A(x)$ is compact, so the minimum exists. It is also called **Talagrand's convex distance**. If $x \in A$, then $0 \in U_A(x)$ and $d_T(x, A) = 0$. Each vector of $V_A(x)$ lies in $[0, 1]^N$, so $d_T(x, A) \le \sqrt{N}$.

::: example ex:expo-convex-two (A point and three points in a grid)
Let $\Omega = \{1, \dots, 5\}^2$, $A = \{(1, 3), (3, 1), (5, 5)\}$ and $x = (3, 3)$. The points of $A$ give the vectors $(1, 0)$, $(0, 1)$ and $(1, 1)$. The closest point of their convex hull to 0 is $(1/2, 1/2)$, so $d_T(x, A) = 1/\sqrt{2}$, while $d_H(x, A) = 1$. @fig:expo-convex-distance shows both pictures.
:::

::: figure fig:expo-convex-distance {fig=d4-expo-convex-distance width=1}
(a) The product of two spaces with 5 points each, the set $A = \{(1, 3), (3, 1), (5, 5)\}$ and the point $x = (3, 3)$. (b) The vectors $(1, 0)$, $(0, 1)$, $(1, 1)$ of the coordinates in which the points of $A$ differ from $x$, their convex hull, and the shortest segment from 0 to it, of length $1/\sqrt{2} \approx 0.7071$. The Hamming distance from $x$ to $A$ is 1.
:::

The convex distance is large exactly when some choice of weights on the coordinates, a vector of length 1, leaves $x$ far from $A$. The next lemma proves one direction of this.

::: lemma lem:expo-weights (Weights give lower bounds) {lean="none: Cauchy-Schwarz on the convex hull; the proof is long with the API of Mathlib"}
Let $A \subseteq \Omega$ be nonempty, $x \in \Omega$, and let $a \in \mathbb{R}^N$ have $a_i \ge 0$ for each $i$ and $|a| = 1$. Then
$$ d_T(x, A) \ge \min_{y \in A} \sum_{i : x_i \ne y_i} a_i . $$
:::

::: proof
Let $v = \sum_{y \in A} \mu_y u(x, y)$ with $\mu_y \ge 0$ and $\sum_y \mu_y = 1$. The inner product of $a$ and $u(x, y)$ is $\sum_{i : x_i \ne y_i} a_i$, so the inner product of $a$ and $v$ is at least the right side $r$ of the lemma. By the Cauchy-Schwarz inequality, $|v| = |a| \, |v| \ge r$. This holds for each $v \in V_A(x)$.
:::

## The inequality

Let $\xi = (\xi_1, \dots, \xi_N)$ be a random point of $\Omega$ with independent coordinates. For $A \subseteq \Omega$ we write $\mathbb{P}(A)$ for $\mathbb{P}(\xi \in A)$. The next theorem is **Talagrand's inequality**.

::: theorem thm:expo-talagrand (Talagrand's inequality) {lean="none: Talagrand's inequality is not in Mathlib; the induction is long"}
Let $A \subseteq \Omega$ with $\mathbb{P}(A) > 0$. Then
$$ \mathbb{E}\big[ e^{d_T(\xi, A)^2/4} \big] \le \frac{1}{\mathbb{P}(A)} , $$ {#eq:expo-talagrand-moment}
and for each $t \ge 0$,
$$ \mathbb{P}(A) \, \mathbb{P}\big( d_T(\xi, A) \ge t \big) \le e^{-t^2/4} . $$ {#eq:expo-talagrand}
:::

The proof needs one fact from calculus.

::: lemma lem:expo-exponent (A bound for the induction) {lean="none: a real inequality whose proof is a case study of a function; the proof is long"}
For $0 \le r \le 1$ there is a $\lambda \in [0, 1]$ with $r^{-\lambda} e^{(1 - \lambda)^2/4} \le 2 - r$, where $r^{-0} = 1$ also for $r = 0$.
:::

::: proof
If $r \le e^{-1/2}$, take $\lambda = 0$. Then $e^{1/4} \approx 1.2840$ and $2 - r \ge 2 - e^{-1/2} \approx 1.3935$. If $e^{-1/2} < r \le 1$, write $r = e^{-y}$ with $0 \le y < 1/2$ and take $\lambda = 1 - 2y$. Then $r^{-\lambda} e^{(1 - \lambda)^2/4} = e^{y - 2y^2 + y^2} = e^{y - y^2}$, and we must show $h(y) = \ln(2 - e^{-y}) - y + y^2 \ge 0$. Here $h(0) = 0$ and $h'(y) = e^{-y}/(2 - e^{-y}) - 1 + 2y$, so $h'(0) = 0$. With $w = e^{-y} \in (0, 1]$,
$$ h''(y) = 2 - \frac{2w}{(2 - w)^2} = \frac{2 \big( (2 - w)^2 - w \big)}{(2 - w)^2} = \frac{2 (1 - w)(4 - w)}{(2 - w)^2} \ge 0 . $$
So $h'$ increases from $h'(0) = 0$, and $h \ge h(0) = 0$ for $y \ge 0$.
:::

::: proof
We prove @eq:expo-talagrand-moment by induction on $N$. Markov's inequality then gives @eq:expo-talagrand, since
$$ \mathbb{P}\big( d_T(\xi, A) \ge t \big) = \mathbb{P}\big( e^{d_T(\xi, A)^2/4} \ge e^{t^2/4} \big) \le e^{-t^2/4} \, \mathbb{E}\big[ e^{d_T(\xi, A)^2/4} \big] . $$

Let $N = 1$ and $q = \mathbb{P}(A)$. Then $d_T(x, A)$ is 0 for $x \in A$ and 1 for $x \notin A$. Since $e^{1/4} \le 2$ and $(1 - q)^2 \ge 0$,
$$ \mathbb{E}\big[ e^{d_T(\xi, A)^2/4} \big] = q + (1 - q) e^{1/4} \le 2 - q \le \frac{1}{q} . $$

Let $N \ge 1$, suppose that the claim holds for $N$, and let $\Omega = \Omega' \times \Omega_{N+1}$ with $\Omega' = \Omega_1 \times \cdots \times \Omega_N$. Write $x = (x', \omega)$ and $\xi = (\xi', \xi_{N+1})$, and let $\mathbb{P}'$ be the law of $\xi'$. For $\omega \in \Omega_{N+1}$ let $A_\omega = \{y' : (y', \omega) \in A\}$, and let $B = \bigcup_\omega A_\omega$, the projection of $A$ onto $\Omega'$.

First we compare the distances. Let $y' \in B$, with $(y', \omega'') \in A$. Then $u(x, (y', \omega''))$ equals $u(x', y')$ followed by 0 or 1, so each coordinate is at most that of $(u(x', y'), 1)$. If $y' \in A_\omega$, then $u(x, (y', \omega)) = (u(x', y'), 0)$. Let $s \in V_B(x')$ and, if $A_\omega \ne \emptyset$, let $t \in V_{A_\omega}(x')$, and let $0 \le \lambda \le 1$. Taking convex combinations, $V_A(x)$ holds a vector $v$ with $0 \le v_i \le w_i$ for each coordinate, where $w = ((1 - \lambda) s + \lambda t, \, 1 - \lambda)$. Since $|\cdot|^2$ is convex,
$$ d_T(x, A)^2 \le |w|^2 \le (1 - \lambda)^2 + (1 - \lambda) |s|^2 + \lambda |t|^2 . $$
With the best $s$ and $t$,
$$ d_T(x, A)^2 \le (1 - \lambda)^2 + (1 - \lambda) \, d_T(x', B)^2 + \lambda \, d_T(x', A_\omega)^2 , $$ {#eq:expo-talagrand-step}
and for $\lambda = 0$ this holds also when $A_\omega = \emptyset$.

Now fix $\omega$ and let $r = \mathbb{P}'(A_\omega)/\mathbb{P}'(B)$, which lies in $[0, 1]$ since $A_\omega \subseteq B$ and $\mathbb{P}'(B) \ge \mathbb{P}(A) > 0$. Choose $\lambda$ by @lem:expo-exponent, with $\lambda = 0$ when $r = 0$. Take the exponential of @eq:expo-talagrand-step over 4 and the mean over $\xi'$. For $0 < \lambda < 1$, Hölder's inequality (N6, @thm:lsp-holder) with the exponents $1/(1 - \lambda)$ and $1/\lambda$ gives
$$ \mathbb{E}\big[ e^{d_T((\xi', \omega), A)^2/4} \big] \le e^{(1 - \lambda)^2/4} \, \mathbb{E}\big[ e^{d_T(\xi', B)^2/4} \big]^{1 - \lambda} \, \mathbb{E}\big[ e^{d_T(\xi', A_\omega)^2/4} \big]^{\lambda} , $$
and the same holds for $\lambda = 0$ and $\lambda = 1$ without Hölder's inequality. By the claim for $N$, the right side is at most
$$ e^{(1 - \lambda)^2/4} \, \mathbb{P}'(B)^{-(1 - \lambda)} \, \mathbb{P}'(A_\omega)^{-\lambda} = \frac{r^{-\lambda} e^{(1 - \lambda)^2/4}}{\mathbb{P}'(B)} \le \frac{1}{\mathbb{P}'(B)} \Big( 2 - \frac{\mathbb{P}'(A_\omega)}{\mathbb{P}'(B)} \Big) . $$
The coordinate $\xi_{N+1}$ is independent of $\xi'$, and $\mathbb{P}(A) = \sum_\omega \mathbb{P}(\xi_{N+1} = \omega) \, \mathbb{P}'(A_\omega)$. So the mean over $\omega$ gives
$$ \mathbb{E}\big[ e^{d_T(\xi, A)^2/4} \big] \le \frac{1}{\mathbb{P}'(B)} \Big( 2 - \frac{\mathbb{P}(A)}{\mathbb{P}'(B)} \Big) = \frac{q (2 - q)}{\mathbb{P}(A)} \le \frac{1}{\mathbb{P}(A)} , $$
with $q = \mathbb{P}(A)/\mathbb{P}'(B) \in (0, 1]$, since $q (2 - q) = 1 - (1 - q)^2$.
:::

The inequality says that a set of probability $1/2$ has almost everything within a bounded convex distance: $\mathbb{P}(d_T(\xi, A) \ge t) \le 2 e^{-t^2/4}$. There is no $N$ in the bound. The Hamming distance needs the radius $\sqrt{N}$ for the same statement (@thm:expo-cube).

## Certifiable functions

The convex distance pays off for functions whose large values have small witnesses.

::: definition def:expo-certifiable (Certifiable function)
A function $f \colon \Omega \to \{0, 1, 2, \dots\}$ is a **certifiable function** if for every $y \in \Omega$ and every integer $s \ge 1$ with $f(y) \ge s$ there is a set $I \subseteq [N]$ with $|I| \le s$ such that $f(z) \ge s$ for every $z \in \Omega$ with $z_i = y_i$ for all $i \in I$.
:::

::: lean def:expo-certifiable
:::

The coordinates of $y$ in $I$ certify that $f \ge s$, whatever the other coordinates are. The length of a longest increasing subsequence is certifiable: the $s$ terms of an increasing subsequence certify that the length is at least $s$. The number of edges of $G(n, p)$ is certifiable, with the $s$ pairs of $s$ edges as the certificate.

::: theorem thm:expo-certifiable (Concentration of certifiable functions) {lean="none: rests on thm:expo-talagrand"}
Let $f$ be certifiable, with $|f(x) - f(x')| \le 1$ whenever $x$ and $x'$ differ in one coordinate, and let $X = f(\xi)$. For each integer $b \ge 1$ and each $t > 0$,
$$ \mathbb{P}\big( X \le b - t\sqrt{b} \big) \, \mathbb{P}(X \ge b) \le e^{-t^2/4} . $$ {#eq:expo-certifiable}
:::

::: proof
Let $A = \{x : f(x) \le b - t\sqrt{b}\}$. If $\mathbb{P}(A) = 0$ there is nothing to prove, so let $\mathbb{P}(A) > 0$. We show that $f(y) \ge b$ implies $d_T(y, A) \ge t$. Then $\mathbb{P}(X \ge b) \le \mathbb{P}(d_T(\xi, A) \ge t)$, and @thm:expo-talagrand gives @eq:expo-certifiable.

Let $f(y) \ge b$, and let $I$ be a certificate for $s = b$. If $I = \emptyset$, then $f \ge b$ everywhere and $A = \emptyset$, which is false. So $I \ne \emptyset$. Let $a_i = 1/\sqrt{|I|}$ for $i \in I$ and $a_i = 0$ for $i \notin I$, so that $|a| = 1$. Let $z \in A$, and let $z'$ agree with $y$ on $I$ and with $z$ off $I$. Then $f(z') \ge b$. The points $z'$ and $z$ differ in the $k$ coordinates $i \in I$ with $y_i \ne z_i$, so $f(z') \le f(z) + k$. Hence $k \ge b - f(z) \ge t\sqrt{b}$, and
$$ \sum_{i : y_i \ne z_i} a_i = \frac{k}{\sqrt{|I|}} \ge \frac{t \sqrt{b}}{\sqrt{b}} = t , $$
since $|I| \le b$. This holds for each $z \in A$, so @lem:expo-weights gives $d_T(y, A) \ge t$.
:::

Recall that a [[median|median]] of $X$ is a number $m$ with $\mathbb{P}(X \le m) \ge 1/2$ and $\mathbb{P}(X \ge m) \ge 1/2$. An integer valued $X$ has an integer median: the least integer $m$ with $\mathbb{P}(X \le m) \ge 1/2$, for which $\mathbb{P}(X \ge m) = 1 - \mathbb{P}(X \le m - 1) > 1/2$.

::: corollary cor:expo-median (Concentration around the median) {lean="none: rests on thm:expo-certifiable"}
Let $f$ and $X$ be as in @thm:expo-certifiable, let $m$ be an integer median of $X$, and let $t > 0$.

1. If $m \ge 1$, then $\mathbb{P}(X \le m - t\sqrt{m}) \le 2 e^{-t^2/4}$.
2. If $b \ge 1$ is an integer with $b - t\sqrt{b} \ge m$, then $\mathbb{P}(X \ge b) \le 2 e^{-t^2/4}$.
:::

::: proof
1. Take $b = m$ in @eq:expo-certifiable and divide by $\mathbb{P}(X \ge m) \ge 1/2$.
2. Here $\mathbb{P}(X \le b - t\sqrt{b}) \ge \mathbb{P}(X \le m) \ge 1/2$. Divide @eq:expo-certifiable by it.
:::

Both tails have the scale $\sqrt{m}$, not $\sqrt{N}$. The window is not symmetric: part 2 with $b = m + u$ needs $u \ge t\sqrt{m + u}$, so the upper tail has the scale $\sqrt{m + u}$.

::: check chk:expo-talagrand
1. Let $A = \{y\}$ be one point. Show that $d_T(x, A) = \sqrt{d_H(x, y)}$.
2. Is the number of isolated vertices of $G(n, p)$, as a function of the $N$ pair indicators, a certifiable function?
3. Let $X$ be the number of heads in $N$ tosses of a fair coin, as a function of the tosses. Is it certifiable, and what does @cor:expo-median give for it?
:::
