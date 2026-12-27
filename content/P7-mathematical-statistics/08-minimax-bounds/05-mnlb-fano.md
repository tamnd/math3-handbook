---
title: Many hypotheses
---

Two densities with one bump differ at a point, but hardly in the integral of the squared difference. For the integrated error the bumps must be everywhere, and there are many ways to choose them.

## A finite form of Fano's inequality

The next lemma is a form of [[fano-inequality|Fano's inequality]]. Let $D(P \Vert Q)$ be the relative entropy.

::: lemma lem:mnlb-fano (Fano's bound for M laws) {lean="none: planned with InformationTheory.klDiv"}
Let $M \ge 2$, let $P_1, \ldots, P_M$ be laws on one space, and let $\psi$ be a measurable function on it with values in $\{1, \ldots, M\}$. Then
$$ \frac1M \sum_{i=1}^M P_i(\psi \ne i) \ge 1 - \frac{\frac{1}{M^2} \sum_{i, j} D(P_i \Vert P_j) + \ln 2}{\ln M} . $$ {#eq:mnlb-fano}
:::

::: proof
If one of the $D(P_i \Vert P_j)$ is infinite, the right side is $-\infty$. So let all be finite. By @thm:lsi-variational each bounded measurable $f$ satisfies $\int f \, dP_i \le D(P_i \Vert P_j) + \ln \int e^f \, dP_j$. Take $f = \ln M$ on the event $\{\psi = i\}$ and $f = 0$ elsewhere:
$$ \ln M \cdot P_i(\psi = i) \le D(P_i \Vert P_j) + \ln \big( 1 + (M - 1) P_j(\psi = i) \big) . $$ {#eq:mnlb-fano-pair}
Take the mean over all pairs $(i, j)$. The logarithm is concave, so the mean of the last terms is at most the logarithm of the mean. For each $j$ we have $\sum_i P_j(\psi = i) = 1$, so this mean is
$$ 1 + (M - 1) \frac{1}{M^2} \sum_{j=1}^M \sum_{i=1}^M P_j(\psi = i) = 1 + \frac{M - 1}{M} \le 2 . $$
Hence $\ln M \cdot \frac1M \sum_i P_i(\psi = i) \le \frac{1}{M^2} \sum_{i, j} D(P_i \Vert P_j) + \ln 2$. Divide by $\ln M$, and pass to the events $\{\psi \ne i\}$.
:::

As before, a random number in the rule changes nothing. A guess without data has the mean error $1 - \frac1M$. The lemma says that data help only if the mean relative entropy is comparable with $\ln M$. So many hypotheses allow laws that are further apart: with $M = 2^m$ the relative entropy may grow like $m$.

## Words that are far apart

To use many hypotheses we need many points with large distances. For functions with $m$ bumps, each bump is up or not. So a function is a word of $m$ bits (@fig:mnlb-packing), and the distance is the number of places where two words differ, the [[hamming-distance|Hamming distance]] $d_H$. The next lemma is the **Varshamov-Gilbert lemma**.

::: lemma lem:mnlb-varshamov-gilbert (Many words with large distances) {lean="none: planned with hammingDist"}
Let $m \ge 8$. There is a set of at least $2^{m/8}$ words in $\{0, 1\}^m$ such that any two of them differ in at least $\frac m8$ places.
:::

::: proof
Let $N$ be the least integer with $N \ge 2^{m/8}$. Draw $N$ independent words, each uniform on $\{0, 1\}^m$. For two of them the number $S$ of different places is a sum of $m$ independent variables with the values $0$ and $1$ and the mean $\frac12$. So by Hoeffding's inequality (@thm:hoeffding)
$$ P \Big( S < \frac m8 \Big) \le P \Big( S - \frac m2 \le - \frac{3m}{8} \Big) \le \exp \Big( - \frac{2}{m} \cdot \frac{9 m^2}{64} \Big) = e^{-9m/32} . $$ {#eq:mnlb-close-words}
Now we count the pairs. We have $N - 1 < 2^{m/8}$ and, since $2^{m/8} \ge 2$, also $N < 2^{m/8} + 1 \le \frac32 \cdot 2^{m/8}$. So there are $\frac12 N (N - 1) < \frac34 \cdot 2^{m/4}$ pairs. The chance that some pair has fewer than $\frac m8$ differences is less than
$$ \tfrac34 \exp \Big( \frac{m \ln 2}{4} - \frac{9m}{32} \Big) \le \tfrac34 , $$
because $\frac{\ln 2}{4} = 0.173$ and $\frac{9}{32} = 0.281$. So with a positive chance all pairs have at least $\frac m8$ differences. Then such a set exists.
:::

::: example ex:mnlb-words (256 words)
For $m = 64$ there are $256$ words with $64$ bits and distances of at least $8$. By @lem:mnlb-fano with $M = 256$ the mean error is at least $\frac12$ if the mean relative entropy is at most $\frac12 \ln 256 - \ln 2 = 3 \ln 2 = 2.079$.
:::

## The integrated error

::: figure fig:mnlb-packing {fig=p7-mnlb-packing width=0.9 panels=4}
Regression functions for four words of $8$ bits. Each of the $8$ cells has one bump if its bit is $1$, and none if its bit is $0$. Any two of the four words differ in four places. The words are (a) $11110000$, (b) $11001100$, (c) $10101010$ and (d) $10010110$.
:::

::: theorem thm:mnlb-l2-lower (Lower bound for the integrated error) {lean="none: planned, after the lemmas of this section"}
Let $\beta > 0$ and $L > 0$. There is a number $c > 0$ such that for all $n \ge 1$
$$ \inf_T \, \sup_{f \in \mathcal{P}(\beta, L)} E_f \int_0^1 (T - f)^2 \, dx \ge c \, n^{-2\beta/(2\beta + 1)} , $$ {#eq:mnlb-l2-lower}
and $c$ depends only on $\beta$ and $L$. The same holds for the regression model @eq:mnlb-regression with errors from $N(0, \sigma^2)$ and all $g \in \Sigma(\beta, L)$ on $[0, 1]$. There $c$ depends on $\beta$, $L$ and $\sigma$.
:::

::: proof
*The functions.* Take $\eta$ from the proof of @thm:mnlb-point-lower and $K(u) = \eta(4u - 1) - \eta(4u - 3)$. This function is infinitely differentiable and vanishes outside $[0, 1]$, with $\int K = 0$ and $\lvert K \rvert \le 1$. Let $\kappa = \int K^2 > 0$ and $K \in \Sigma(\beta, H)$. For $m \ge 1$ the interval $[0, 1]$ has the $m$ cells $\big[ \frac{k-1}{m}, \frac km \big]$. For a word $w \in \{0, 1\}^m$ let
$$ G_w(x) = L_1 m^{-\beta} \sum_{k=1}^m w_k K(mx - k + 1) , \qquad f_w = f_0 + G_w . $$ {#eq:mnlb-many-bumps}
Here $f_0 \in \mathcal{P}(\beta, \frac L2)$ is the normal density of @thm:mnlb-point-lower with $x_0 = \frac12$. Let $b > 0$ be its least value on $[0, 1]$, and $L_1 = \min \big( \frac{L}{4H}, \frac b2 \big)$.

*They are in the class.* Let $x < y$. If both points lie in one cell, then $\lvert G_w^{(l)}(x) - G_w^{(l)}(y) \rvert \le L_1 H \lvert x - y \rvert^{\beta - l}$. If not, there are cell ends $z \le z'$ between them, the next one after $x$ and the last one before $y$. The function $G_w^{(l)}$ vanishes at $z$ and at $z'$, so the difference is at most $2 L_1 H \lvert x - y \rvert^{\beta - l}$. Hence $G_w \in \Sigma(\beta, \frac L2)$ and $f_w \in \Sigma(\beta, L)$. Further $\int f_w = 1$ and $f_w \ge \frac b2$ on $[0, 1]$. So $f_w \in \mathcal{P}(\beta, L)$.

*Distances.* The cells do not overlap, so
$$ \int_0^1 (f_w - f_{w'})^2 \, dx = L_1^2 \kappa \, m^{-2\beta - 1} \, d_H(w, w') . $$ {#eq:mnlb-hamming-loss}
Let $m \ge 8$, and take only the words of @lem:mnlb-varshamov-gilbert. Then this is at least $(2s)^2 = \frac18 L_1^2 \kappa \, m^{-2\beta}$. As in @eq:mnlb-chi-bound the relative entropy of $n$ observations is at most
$$ n \int \frac{(f_w - f_{w'})^2}{f_{w'}} \, dx \le \frac{2n}{b} L_1^2 \kappa \, m^{-2\beta} = n C' m^{-2\beta} . $$

*Fano's bound.* We have $\ln M \ge \frac m8 \ln 2$. So the mean error is at least $1 - \frac{8 n C'}{\ln 2} m^{-2\beta - 1} - \frac8m$. Let $m$ be the least integer with $m \ge 32$ and $m^{2\beta + 1} \ge \frac{32 C' n}{\ln 2}$. Then the mean error is at least $\frac12$. By @lem:mnlb-reduction in $L^2[0, 1]$ the worst risk is at least $\frac{s^2}{2} = \frac{1}{64} L_1^2 \kappa \, m^{-2\beta}$. And $m \le C'' n^{1/(2\beta + 1)}$ for all $n \ge 1$, with a number $C''$ that depends on $\beta$ and $L$.

*Regression.* Take $g_w = G_w$. The relative entropy of two normal laws with the variance $\sigma^2$ is the squared difference of the means, divided by $2 \sigma^2$. So for the sample it is $\frac{1}{2\sigma^2} \sum_i (g_w - g_{w'})(x_i)^2 \le \frac{n}{2\sigma^2} L_1^2 m^{-2\beta}$. This has the form $n C' m^{-2\beta}$, and the rest of the proof does not change.
:::

By @thm:mnlb-kernel-upper and @thm:mnlb-local-polynomial the integrated error over $[0, 1]$ of a good method has the order $n^{-2\beta/(2\beta + 1)}$ uniformly over the class. So this is the minimax rate also here. The number of bumps is about $n^{1/(2\beta + 1)}$. It is the number of parameters that $n$ observations can estimate.

::: check chk:mnlb-fano
1. What does @lem:mnlb-fano say for $M = 2$? Is it useful?
2. In the proof of @thm:mnlb-l2-lower, how many bumps of width $\frac1m$ does the method of two points use, and which rate would follow for the integrated error?
3. Why do we not take all $2^m$ words as hypotheses?
:::
