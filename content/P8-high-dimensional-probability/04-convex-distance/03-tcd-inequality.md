---
title: Talagrand's inequality
---

A set $A$ with a probability of at least $\frac12$ has almost the whole product space within a bounded convex distance. This is true for each product and for each $n$. The theorem says more: it bounds an exponential moment, and it holds for sets of any probability.

::: theorem thm:tcd-talagrand (Talagrand's inequality) {lean="none: not in Mathlib; the induction needs measures on sections"}
Let $X = (X_1, \ldots, X_n)$ have independent coordinates with values in closed sets $S_i \subseteq \mathbb{R}^d$, and let $A \subseteq S$ be nonempty and compact. Then
$$ \mathbb{P}(A) \; \mathbb{E} \exp\Big( \frac{d_T(X, A)^2}4 \Big) \le 1 . $$ {#eq:tcd-talagrand}
:::

This is the **convex distance inequality**. By Markov's inequality it gives $\mathbb{P}(A) \, \mathbb{P}(d_T(X, A) \ge t) \le e^{-t^2/4}$ for $t \ge 0$.

The mean needs a measurable function. For this we take a compact set $A$.

::: lemma lem:tcd-measurable (Compact sets) {lean="none: it uses the convex distance"}
Let $A \subseteq S$ be nonempty and compact. Then $\{ x \in S : d_T(x, A) \le a \}$ is closed for each $a \ge 0$. In particular, $x \mapsto d_T(x, A)$ is a Borel function.
:::

A limit can only make coordinates equal, and it cannot make equal coordinates different. So $d_T$ can jump down in a limit, but not up. @exr:tcd-measurable has the steps.

## One inequality for numbers

The induction joins two bounds with weights $\lambda$ and $1 - \lambda$. The next lemma gives the best that we can get from this.

::: lemma lem:tcd-exponent (The best weight) {lean="none: a new tie, planned for this chapter"}
For each $r \in (0, 1]$ there is a $\lambda \in [0, 1]$ with
$$ r^{-\lambda} e^{(1 - \lambda)^2/4} \le 2 - r . $$ {#eq:tcd-exponent}
For $r \le e^{-1/2}$ we can take $\lambda = 0$, and for $r \ge e^{-1/2}$ we can take $\lambda = 1 + 2 \log r$.
:::

The two choices are the places where the left side is least. @exr:tcd-exponent proves the lemma, and @fig:tcd-exponent shows how close the two sides are.

::: figure fig:tcd-exponent {fig=p8-tcd-exponent width=0.62}
The least value of $r^{-\lambda} e^{(1-\lambda)^2/4}$ over $\lambda \in [0, 1]$ (solid) and the line $2 - r$ (dashed). For $r \le e^{-1/2} = 0.607$ the least value is $e^{1/4} = 1.284$. The two curves touch at $r = 1$.
:::

## The proof

The proof is an induction on $n$. Cut the set $A \subseteq S' \times S_{n+1}$ at the last coordinate $\omega$. The section $A_\omega$ can be small. The projection $B$ of $A$ to $S'$ is larger, but it costs one more change, in the last coordinate. We go to $A_\omega$ with the weight $\lambda$ and to $B$ with the weight $1 - \lambda$. @fig:tcd-induction shows the sets.

::: figure fig:tcd-induction {fig=p8-tcd-induction width=0.72}
A compact set $A$ (shaded) in a product $S' \times S_{n+1}$, its section $A_\omega$ at the height $\omega$ (thick) and its projection $B$ to $S'$ (thick, on the axis). From $(x, \omega)$ one can move at the height $\omega$ to $A_\omega$, or change the last coordinate and move to a point of $A$ over $B$.
:::

::: proof (Proof of @thm:tcd-talagrand)
If $\mathbb{P}(A) = 0$, there is nothing to prove, because $d_T^2 \le n$. Let $\mathbb{P}(A) > 0$.

*One coordinate.* For $n = 1$ the only price is $\alpha_1 = 1$, so $d_T(x, A)$ is $0$ on $A$ and $1$ outside. With $p = \mathbb{P}(A)$ and $e^{1/4} \le 2$ we get
$$ p \; \mathbb{E} \, e^{d_T(X, A)^2/4} = p \big( p + (1 - p) e^{1/4} \big) \le p (2 - p) \le 1 . $$

*Distances in a product with one more coordinate.* Suppose that the theorem holds for $n$ coordinates. Let $S' = S_1 \times \cdots \times S_n$, and let $A \subseteq S' \times S_{n+1}$ be compact. For $\omega \in S_{n+1}$ put
$$ A_\omega = \{ y \in S' : (y, \omega) \in A \} , \qquad B = \{ y \in S' : (y, \omega') \in A \text{ for some } \omega' \in S_{n+1} \} . $$
Both sets are compact, $B$ is nonempty, and $A_\omega \subseteq B$. We claim that for $x \in S'$, $\omega \in S_{n+1}$ and $0 \le \lambda \le 1$
$$ d_T((x, \omega), A)^2 \le (1 - \lambda)^2 + \lambda \, d_T(x, A_\omega)^2 + (1 - \lambda) \, d_T(x, B)^2 , $$ {#eq:tcd-step}
if $A_\omega \ne \emptyset$. If $A_\omega = \emptyset$, the claim is @eq:tcd-step for $\lambda = 0$ without the middle term.

Let $u \in V(x, A_\omega)$ and $w \in V(x, B)$ be the points nearest to $0$. A pattern of $(x, \omega)$ and $(y, \omega)$ with $y \in A_\omega$ is $(h(x, y), 0)$, so $(u, 0) \in V((x, \omega), A)$. For each $y \in B$ there is an $\omega'$ with $(y, \omega') \in A$, and the pattern is $(h(x, y), \mathbf{1}_{\omega \ne \omega'})$. Take the average with the weights of $w$. It is $(w, s) \in V((x, \omega), A)$ with some $s \in [0, 1]$. The hull is convex, so it contains $\lambda (u, 0) + (1 - \lambda)(w, s)$. By @prop:tcd-hull and the convexity of $\lvert \cdot \rvert^2$,
$$ d_T((x, \omega), A)^2 \le \lvert \lambda u + (1 - \lambda) w \rvert^2 + (1 - \lambda)^2 s^2 \le \lambda \lvert u \rvert^2 + (1 - \lambda) \lvert w \rvert^2 + (1 - \lambda)^2 . $$
This is the claim, and for $A_\omega = \emptyset$ we use only $(w, s)$.

*The mean over the first coordinates.* Let $X'$ be the first $n$ coordinates of $X$, and write $\mathbb{P}'$ for their law. Fix $\omega$, and put $q = \mathbb{P}'(B)$ and $p(\omega) = \mathbb{P}'(A_\omega)$. By @thm:fub-tonelli the function $p$ is measurable and $\mathbb{P}(A) = \mathbb{E} \, p(X_{n+1}) \le q$, so $q > 0$. We show that
$$ I(\omega) := \mathbb{E} \exp\Big( \frac{d_T((X', \omega), A)^2}4 \Big) \le \frac1q \Big( 2 - \frac{p(\omega)}q \Big) . $$ {#eq:tcd-section}
If $p(\omega) = 0$, then @eq:tcd-step with $\lambda = 0$ and the hypothesis for $B$ give $I(\omega) \le e^{1/4}/q \le 2/q$. Let $p(\omega) > 0$, and let $0 < \lambda < 1$. By @eq:tcd-step and Hölder's inequality (@thm:lsp-holder) with the exponents $\frac1\lambda$ and $\frac1{1-\lambda}$,
$$ I(\omega) \le e^{(1-\lambda)^2/4} \Big( \mathbb{E} \, e^{d_T(X', A_\omega)^2/4} \Big)^\lambda \Big( \mathbb{E} \, e^{d_T(X', B)^2/4} \Big)^{1-\lambda} \le e^{(1-\lambda)^2/4} \, p(\omega)^{-\lambda} \, q^{-(1-\lambda)} . $$
For $\lambda = 0$ and $\lambda = 1$ the same bound holds without Hölder's inequality. The right side is $\frac1q r^{-\lambda} e^{(1-\lambda)^2/4}$ with $r = p(\omega)/q \in (0, 1]$. Now @lem:tcd-exponent gives @eq:tcd-section.

*The mean over the last coordinate.* The variable $X_{n+1}$ is independent of $X'$. By @thm:fub-tonelli the mean of $I(X_{n+1})$ is the mean in the theorem. Put $r = \mathbb{P}(A)/q$. Then
$$ \mathbb{P}(A) \, \mathbb{E} \exp\Big( \frac{d_T(X, A)^2}4 \Big) \le \frac{\mathbb{P}(A)}q \Big( 2 - \frac{\mathbb{P}(A)}q \Big) = r(2 - r) \le 1 . $$
:::

## All Borel sets

For applications $A$ is often a set $\{ f \le a \}$, which need not be compact. The next form of the inequality avoids all questions about measurable distances.

::: corollary cor:tcd-borel (Two sets at a distance) {lean="none: rests on thm:tcd-talagrand"}
Let $A, B \subseteq S$ be Borel sets, let $A \ne \emptyset$, and let $t \ge 0$. If $d_T(x, A) \ge t$ for each $x \in B$, then
$$ \mathbb{P}(A) \, \mathbb{P}(B) \le e^{-t^2/4} . $$ {#eq:tcd-borel}
:::

::: proof
Let $\mathbb{P}(A) > 0$, and let $0 < \delta < \mathbb{P}(A)$. The law of $X$ is a Borel measure on $\mathbb{R}^{nd}$ with total mass $1$, so by @thm:rmk-regular there is a compact $K \subseteq A$ with $\mathbb{P}(K) \ge \mathbb{P}(A) - \delta$. For $x \in B$ we have $d_T(x, K) \ge d_T(x, A) \ge t$. So @thm:tcd-talagrand and Markov's inequality give $\mathbb{P}(K) \, \mathbb{P}(B) \le e^{-t^2/4}$. Let $\delta \to 0$.
:::

::: example ex:tcd-half (A set with half of the probability)
Let $\mathbb{P}(A) = \frac12$, and let $B$ be a Borel set in which $d_T(\cdot, A) \ge t$. Then $\mathbb{P}(B) \le 2e^{-t^2/4}$. This is below $1$ percent for $t \ge 4.61$, for each $n$ and each law of the coordinates. By @eq:tcd-compare we can take the points with $d_H(x, A) \ge t \sqrt n$ as $B$, if they are a Borel set. So the inequality contains a bound for the Hamming distance with a window of the order $\sqrt n$, as in @prop:cms-cube.
:::

::: remark rem:tcd-general (Other products)
Talagrand proved @eq:tcd-talagrand for arbitrary probability spaces in the place of the closed sets $S_i$, and for each set $A$ of the product [@talagrand1995, Section 4.1]. There $d_T(\cdot, A)$ need not be measurable, and an upper integral takes the place of the mean. For the uses in this chapter closed subsets of $\mathbb{R}^d$ are enough.
:::

::: check chk:tcd-inequality
1. Where does the proof use that the coordinates are independent?
2. What does @cor:tcd-borel say for $t = \sqrt n$ and $S = \{0, 1\}^n$ with $A = \{y\}$ and fair bits? Compare with the true value.
3. Why does the proof not take $\lambda = 1$ for each $\omega$, and why not $\lambda = 0$?
:::
