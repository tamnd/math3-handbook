---
title: The multiple access channel
---

In this chapter all alphabets are finite and not empty, unless a section says something else. A channel with two senders has a row of chances for each *pair* of letters.

::: definition def:mbch-mac (Multiple access channel, capacity region) {lean="none: not in Mathlib"}
A discrete memoryless **multiple access channel** is a table $W(y \mid x_1, x_2) \ge 0$ with $\sum_y W(y \mid x_1, x_2) = 1$ for all $x_1 \in \mathcal{X}_1$ and $x_2 \in \mathcal{X}_2$. Given two input words of the length $n$, the $n$ outputs are independent, and $Y_i$ has the law $W(\cdot \mid x_{1i}, x_{2i})$.

An $(n, M_1, M_2)$ code has a word $x_1^n(m_1)$ for each $m_1 \in \{1, \ldots, M_1\}$, a word $x_2^n(m_2)$ for each $m_2 \in \{1, \ldots, M_2\}$, and a decoder that maps each $y^n$ to a pair of numbers $(\hat m_1, \hat m_2)$. The decoder may also give up, and we write this as the pair $(0, 0)$. The messages $m_1$ and $m_2$ are independent and uniform. The *average error* of the code is
$$ e = \mathbb{P}\big( (\hat m_1, \hat m_2) \ne (m_1, m_2) \big) . $$ {#eq:mbch-average-error}

A pair $(R_1, R_2)$ with $R_1, R_2 \ge 0$ is *achievable* if for each $n \ge 1$ there is an $(n, M_1, M_2)$ code with $M_1 \ge 2^{n R_1}$ and $M_2 \ge 2^{n R_2}$, such that the average errors go to 0 for $n \to \infty$. The **capacity region** is the closure of the set of the achievable pairs.
:::

The numbers $M_1$, $M_2$ and the codes depend on $n$. Codes for all large $n$ are enough, since any code will do for finitely many $n$. The sender 1 does not know $m_2$, and the sender 2 does not know $m_1$. This is why each of the two lists of words has only one number as its index. The two inputs $x_1^n(m_1)$ and $x_2^n(m_2)$ are therefore independent random words. The whole chapter turns on this fact.

If $(R_1, R_2)$ is achievable, then so is each pair $(R_1', R_2')$ with $0 \le R_1' \le R_1$ and $0 \le R_2' \le R_2$, with the same codes. So with each point the region contains the whole rectangle between this point and the axes.

## The pentagon

Let $X_1$ and $X_2$ be independent with some laws $p_1$ and $p_2$, and let $Y$ be the output. Three numbers belong to them:
$$ a = I(X_1; Y \mid X_2) , \qquad b = I(X_2; Y \mid X_1) , \qquad c = I(X_1, X_2; Y) . $$ {#eq:mbch-three-bounds}
The number $a$ is what the output tells about $X_1$ when $X_2$ is known. So a friendly helper who shouts $X_2$ into the receiver's ear leaves $a$ bits for the sender 1. The number $c$ is what the output tells about both letters together. This suggests three bounds for the rates, and they cut a pentagon out of the plane.

::: lemma lem:mbch-pentagon (The pentagon) {lean="none: Mathlib has convexHull, but not this statement"}
1. For independent $X_1$ and $X_2$ the numbers of @eq:mbch-three-bounds satisfy
$$ \max(a, b) \le c \le a + b . $$ {#eq:mbch-three-order}
2. Let $a, b, c \ge 0$ be any numbers with @eq:mbch-three-order, and let $\mathcal{P}(a, b, c)$ be the set of all $(r_1, r_2)$ with
$$ 0 \le r_1 \le a , \qquad 0 \le r_2 \le b , \qquad r_1 + r_2 \le c . $$ {#eq:mbch-pentagon}
Then $\mathcal{P}(a, b, c)$ is the convex hull of the five points $(0, 0)$, $(a, 0)$, $(a, c - a)$, $(c - b, b)$ and $(0, b)$.
3. For $i = 1, \ldots, k$ let $a_i, b_i, c_i \ge 0$ satisfy @eq:mbch-three-order, and let $\lambda_i \ge 0$ have the sum 1. Then each point of $\mathcal{P}\big( \sum_i \lambda_i a_i, \sum_i \lambda_i b_i, \sum_i \lambda_i c_i \big)$ has the form $\sum_i \lambda_i q_i$ with points $q_i \in \mathcal{P}(a_i, b_i, c_i)$.
:::

::: proof
*Part 1.* By @thm:mutu-chain-rule in both orders
$$ c = I(X_2; Y) + a = I(X_1; Y) + b . $$ {#eq:mbch-corner-chain}
So $c \ge a$ and $c \ge b$. Since $X_1$ and $X_2$ are independent, @eq:mutu-independent-condition gives $I(X_2; Y) \le I(X_2; Y \mid X_1) = b$. Hence $c \le a + b$.

*Part 2.* The five points satisfy @eq:mbch-pentagon: use $0 \le c - a \le b$ and $0 \le c - b \le a$. The set is convex, so it contains their hull. Now take a point $(r_1, r_2)$ of the set. If $r_1 \le c - b$, it lies in the rectangle with the corners $(0, 0)$, $(c - b, 0)$, $(c - b, b)$ and $(0, b)$. The second corner lies between $(0, 0)$ and $(a, 0)$. If $r_1 > c - b$, then $0 \le r_2 \le c - r_1$, so the point lies between $(r_1, 0)$ and $(r_1, c - r_1)$. The first of these two points lies between $(0, 0)$ and $(a, 0)$. The second one has the sum $c$ and lies between $(c - b, b)$ and $(a, c - a)$.

*Part 3.* Let $a = \sum_i \lambda_i a_i$, and $b$ and $c$ in the same way. By part 2 a point $r$ of $\mathcal{P}(a, b, c)$ is a mean $\sum_{j=1}^5 t_j v_j$ of the five corners $v_j$, with weights $t_j \ge 0$ of the sum 1. Each corner depends linearly on $(a, b, c)$. So $v_j = \sum_i \lambda_i v_{ij}$, where $v_{ij}$ is the corner of $\mathcal{P}(a_i, b_i, c_i)$. Put $q_i = \sum_j t_j v_{ij}$. Then $q_i \in \mathcal{P}(a_i, b_i, c_i)$ and $\sum_i \lambda_i q_i = r$.
:::

By @eq:mbch-corner-chain the two upper corners are
$$ \big( I(X_1; Y \mid X_2), \; I(X_2; Y) \big) \qquad \text{and} \qquad \big( I(X_1; Y), \; I(X_2; Y \mid X_1) \big) . $$ {#eq:mbch-corners}
At the first corner the sender 2 has only the rate that it would have if $X_1$ were pure noise. The sender 1 has the full rate, as if $X_2$ were known. @fig:mbch-pentagon shows the two corners.

::: figure fig:mbch-pentagon {fig=p5-mbch-pentagon width=0.8}
The pentagon of the sum of two bits, for independent fair inputs. The three bounds are 1, 1 and 1.5. The two marked corners are $(1, \frac12)$ and $(\frac12, 1)$. The dashed line joins the ends of the two plans in which only one sender talks.
:::

::: example ex:mbch-adder (The adder)
For $Y = X_1 + X_2$ with independent fair bits, $a = H(Y \mid X_2) = H(X_1) = 1$, and $b = 1$ in the same way. And $c = H(Y) = 1.5$ by @ex:mutu-two-bits. The corners are $(1, \frac12)$ and $(\frac12, 1)$.

The corner $(1, \frac12)$ has a plain meaning. For Ben's bits, Anna's fair bits are noise. The sums 0 and 2 show Ben's bit, and the sum 1 hides it. So Ben has an erasure channel with the noise $\frac12$ and the capacity $\frac12$. When Ben's word is known, the receiver subtracts it, and it reads Anna's bits without any error.
:::

::: example ex:mbch-two-erasures (Two senders that do not meet)
Let the output be a pair $Y = (Y_1, Y_2)$, where $Y_1$ comes from $x_1$ through an erasure channel with the noise 0.3, and $Y_2$ comes from $x_2$ through another one with the noise 0.5. The two noises are independent. For fair bits the bounds are $a = 0.7$, $b = 0.5$ and $c = 1.2$. So $c = a + b$, the two upper corners are the same point $(0.7, 0.5)$, and the pentagon is a rectangle.
:::

## The region

One pair of input laws gives one pentagon. Other laws give other pentagons, and none of them needs to contain all others. If two points can be reached, then a mean of the two can be reached as well: use the first code on a part of the places and the second code on the rest. This is **time sharing**. So the following set is a natural candidate for the capacity region.

Let $\mathcal{R}$ be the convex hull of the union of all pentagons $\mathcal{P}(a, b, c)$ that belong to pairs of laws $(p_1, p_2)$ by @eq:mbch-three-bounds. @fig:mbch-hull shows what the hull adds.

::: figure fig:mbch-hull {fig=p5-mbch-hull width=0.75}
Two pentagons for the channel of @ex:mbch-clash, with the input chances $(0.5, 0.1)$ and $(0.1, 0.5)$ for the letter 1. The light part belongs to their convex hull and to neither of the two. The dashed line is $R_1 + R_2 = 1$.
:::

::: proposition prop:mbch-region-compact (The set is compact) {lean="none: Mathlib has the hull of a finite set as Set.Finite.isCompact_convexHull"}
The set $\mathcal{R}$ is compact, and each point of it is a mean of at most three points of the pentagons.
:::

::: proof
*Three points are enough.* Let $r = \sum_{i=1}^k t_i q_i$ with $k \ge 4$, all $t_i > 0$, the sum 1 and points $q_i$ of the plane. The three linear equations $\sum_i s_i = 0$ and $\sum_i s_i q_i = 0$ have $k$ unknowns, so there is a solution that is not 0. Some $s_i$ is positive. Let $\theta$ be the smallest quotient $\frac{t_i}{s_i}$ with $s_i > 0$. Then the weights $t_i - \theta s_i$ are at least 0, have the sum 1 and give the same point $r$, and one of them is 0. Repeat this until three points are left.

*The union $K$ of the pentagons is compact.* By part 2 of @lem:mbch-pentagon a point of $K$ is a mean of five corners. So $K$ is the image of the set of all $(p_1, p_2, t)$, where $t$ is a law on five letters. This set is closed and bounded in some $\mathbb{R}^m$, so it is compact by @thm:cpt-heine-borel. The numbers $a$, $b$ and $c$ are sums and differences of entropies of laws that depend continuously on $(p_1, p_2)$. So they are continuous, as in the proof of @prop:mutu-continuous, and the map is continuous. Then $K$ is compact by @thm:mcont-compact-image.

*The hull.* It is the image of the compact set of all $(t, q_1, q_2, q_3)$ with a law $t$ on three letters and $q_i \in K$ under the continuous map $\sum_i t_i q_i$.
:::

The next two sections prove that $\mathcal{R}$ is the capacity region. First we show that each point of $\mathcal{R}$ can be reached.

::: example ex:mbch-clash (A clash)
Two bits come in. The output is $\max(x_1, x_2)$, except for $x_1 = x_2 = 1$: then the two signals clash, and the output is a fair coin. Let $\alpha$ and $\beta$ be the chances of the letter 1. Then $c = H(Y) - \alpha \beta$. So $c \le 1$ always, and $c = 1$ needs $\alpha \beta = 0$. Then one sender is silent, and its rate is 0.

So no pentagon has a point with $r_1 + r_2 = 1$ and two positive rates. The points $(1, 0)$ and $(0, 1)$ do lie in pentagons, for $(\alpha, \beta) = (\frac12, 0)$ and $(0, \frac12)$. Hence $\mathcal{R}$ is the whole triangle $r_1 + r_2 \le 1$, and each point of its upper edge between the two ends needs time sharing.
:::

::: check chk:mbch-mac
1. In a code for the adder, the sender 2 has $M_2 = 1$. What is $R_2$, and how large can $R_1$ be?
2. Which of the three bounds in @eq:mbch-three-order needs that $X_1$ and $X_2$ are independent? Find it in the proof.
3. Let $a = 0.6$, $b = 0.4$ and $c = 0.7$. Write down the five corners.
4. Let $X_1 = X_2$ be one fair bit, and let $Y = X_1$. Compute $a$, $b$ and $c$. What goes wrong?
:::
