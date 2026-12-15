---
title: Independent random variables
---

Roll a red die and a blue die. The number on the red die says nothing about the number on the blue die: each of the 36 pairs has the probability $\frac{1}{36} = \frac16 \cdot \frac16$. In the table of the joint pmf, each cell is the product of its two margins. Compare the coins of @sec:jd-joint-densities: there the cell $(0, 3)$ is empty, but both margins are positive. The number of heads in the first two tosses does tell us something about the total. This section turns "says nothing" into a definition.

## The definition

::: definition def:independent-random-variables (Independent random variables)
Random variables $X_1, \ldots, X_n$ on one probability space are **independent random variables** if
$$ \mathbb{P}(X_1 \in B_1, \ldots, X_n \in B_n) = \mathbb{P}(X_1 \in B_1) \cdots \mathbb{P}(X_n \in B_n) $$
for all Borel sets $B_1, \ldots, B_n \subseteq \mathbb{R}$. An infinite family of random variables is independent if each finite subfamily is independent.
:::

Take $B_i = \mathbb{R}$ for the indices outside a set $I$: the product formula then holds for the variables with indices in $I$. So the events $\{X_1 \in B_1\}, \ldots, \{X_n \in B_n\}$ are mutually independent in the sense of @def:mutually-independent, for each choice of the Borel sets. In words: each event about one of the variables is independent of the events about the others.

Chapter 3 used a weaker looking condition, with the half-lines $B_i = (-\infty, x_i]$ only. The next theorem shows that it is equivalent. One half of the proof needs a uniqueness theorem of N6.

::: theorem thm:jd-independence-criterion (Independence from distribution functions)
Random variables $X_1, \ldots, X_n$ are independent exactly when their joint distribution function is the product of the marginal ones:
$$ \mathbb{P}(X_1 \le x_1, \ldots, X_n \le x_n) = F_{X_1}(x_1) \cdots F_{X_n}(x_n) \qquad \text{for all } x_1, \ldots, x_n \in \mathbb{R} . $$
:::

::: proof
If the variables are independent, take $B_i = (-\infty, x_i]$. For the converse we give the proof for $n = 2$; the general case is the same with more indices. Assume $F_{X,Y}(x, y) = F_X(x) F_Y(y)$. The rectangle formula of @thm:jd-joint-cdf-properties gives
$$ \mathbb{P}(a < X \le b, c < Y \le d) = \big(F_X(b) - F_X(a)\big)\big(F_Y(d) - F_Y(c)\big) = \mathbb{P}(a < X \le b) \, \mathbb{P}(c < Y \le d) . $$
So the joint distribution $\mu_{X,Y}$ and the product of the two marginals agree on all rectangles. Both are probabilities on $\mathcal{B}(\mathbb{R}^2)$, and the uniqueness theorem of N6 behind @thm:jd-joint-cdf-determines shows that they agree on all Borel sets of the plane, in particular on $B_1 \times B_2$.
:::

Do independent variables with given laws exist? On the unit square with the area probability, the coordinates $U$ and $V$ of @ex:jd-min-max-cdf are independent and uniform, since $F_{U,V}(s, t) = st$. In general, for any laws $\mu_1, \ldots, \mu_n$ on the line there are independent $X_1, \ldots, X_n$ with these laws, and even an infinite sequence. The model of infinite coin tossing of Chapter 2 (@thm:cp-coin-tossing) gives the idea, and N6 gives the proof.

## Pmfs and densities that factor

For discrete variables and for variables with a joint density, independence is a property of the pmf or of the density. This gives the practical test.

::: theorem thm:independence-product-density (Independence and the product of marginals)
1. Discrete random variables $X$ and $Y$ are independent exactly when $p_{X,Y}(x, y) = p_X(x) \, p_Y(y)$ for all $x$ and $y$.
2. Let $X$ and $Y$ have the densities $f_X$ and $f_Y$. If $X$ and $Y$ are independent, then $f(x, y) = f_X(x) f_Y(y)$ is a joint density of $(X, Y)$. Conversely, if $(X, Y)$ has a joint density of the form $f(x, y) = g(x) h(y)$ with $g, h \ge 0$, then $X$ and $Y$ are independent, and $f_X = c g$, $f_Y = h / c$ for a constant $c > 0$.
:::

::: proof
1. If $X$ and $Y$ are independent, take $B_1 = \{x\}$ and $B_2 = \{y\}$. Conversely, assume that the pmf factors, and let $X$ take its values in $S_1$, $Y$ in $S_2$. For Borel sets $B_1$, $B_2$, the event $\{X \in B_1, Y \in B_2\}$ is the disjoint union of the events $\{X = x, Y = y\}$ with $x \in B_1 \cap S_1$ and $y \in B_2 \cap S_2$. A double sum of nonnegative terms can be computed in either order, so
$$ \mathbb{P}(X \in B_1, Y \in B_2) = \sum_{x \in B_1 \cap S_1} \sum_{y \in B_2 \cap S_2} p_X(x) \, p_Y(y) = \mathbb{P}(X \in B_1) \, \mathbb{P}(Y \in B_2) . $$

2. Assume independence. For a rectangle, the iterated integral of a product splits into a product of two integrals:
$$ \int_a^b \!\! \int_c^d f_X(x) f_Y(y) \, dy \, dx = \int_a^b f_X \cdot \int_c^d f_Y = \mathbb{P}(a < X \le b) \, \mathbb{P}(c < Y \le d) = \mathbb{P}(a < X \le b, c < Y \le d) . $$
So $f_X(x) f_Y(y)$ satisfies @def:joint-density. Conversely, let $f = g(x) h(y)$ be a joint density, and put $c = \int h$. The total volume is $\int g \cdot \int h = 1$, so $\int g = 1/c$. By @prop:jd-marginal-density, $f_X(x) = g(x) \int h = c\,g(x)$ and $f_Y(y) = h(y) / c$. Then
$$ F_{X,Y}(x, y) = \int_{-\infty}^x g \cdot \int_{-\infty}^y h = \int_{-\infty}^x f_X \cdot \int_{-\infty}^y f_Y = F_X(x) F_Y(y) , $$
and @thm:jd-independence-criterion gives independence.
:::

::: example ex:jd-independence-tests (Three densities)
1. $f(x, y) = 4xy$ on $[0, 1]^2$: this is $(2x)(2y)$, so $X$ and $Y$ are independent, each with the density $2t$ on $[0, 1]$.
2. $f(x, y) = x + y$ on $[0, 1]^2$ (@ex:jd-x-plus-y): the product of the marginals is $(x + \frac12)(y + \frac12)$, which differs from $x + y$ at $(0, 0)$ and in a neighbourhood of it. So $X$ and $Y$ are dependent.
3. $f(x, y) = 2$ on the triangle $0 \le x \le y \le 1$ (@ex:jd-min-max-density): the marginals are $2(1 - x)$ and $2y$, and their product is positive at $(0.9, 0.1)$, where $f = 0$. So the smaller and the larger value are dependent.
:::

The third case is a trap. The formula "2" looks like a product of constants, but the density is $2 \cdot \mathbf{1}\{x \le y\}$, and the indicator of the triangle does not factor. @fig:jd-independent-dependent shows the difference.

::: figure fig:jd-independent-dependent {fig=p1-independent-dependent width=1}
(a) 300 independent uniform points $(U, V)$ of the unit square: they fill the square evenly, and a vertical strip looks like each other strip. (b) The same points with their coordinates sorted, $(\min, \max)$: all points are above the diagonal. Knowing that $X = \min(U, V)$ is near 0.8 forces $Y = \max(U, V)$ to be above 0.8.
:::

## Functions of independent variables

If $X$ and $Y$ are independent, so are $X^2$ and $e^Y$: an event about $X^2$ is an event about $X$.

::: proposition prop:jd-functions-independent (Functions of independent variables)
Let $X_1, \ldots, X_n$ be independent, and let $g_1, \ldots, g_n : \mathbb{R} \to \mathbb{R}$ be functions such that each $g_i^{-1}(B)$ is a Borel set when $B$ is, as for continuous or monotone $g_i$. Then $g_1(X_1), \ldots, g_n(X_n)$ are independent. If the variables are discrete, then also, for $1 \le k < n$, any function of $(X_1, \ldots, X_k)$ is independent of any function of $(X_{k+1}, \ldots, X_n)$.
:::

::: proof
For Borel sets $B_i$, $\{g_i(X_i) \in B_i\} = \{X_i \in g_i^{-1}(B_i)\}$, and the sets $g_i^{-1}(B_i)$ are Borel. So the product formula for the $g_i(X_i)$ is the product formula for the $X_i$ with other sets. For the second claim let $V = (X_1, \ldots, X_k)$ and $W = (X_{k+1}, \ldots, X_n)$. The product formula with one-point sets gives $\mathbb{P}(V = v, W = w) = \mathbb{P}(V = v) \, \mathbb{P}(W = w)$ for all values $v$ and $w$. So $V$ and $W$ are independent discrete random vectors, and the proof of part 1 of @thm:independence-product-density, with the points $v$ and $w$ in place of $x$ and $y$, gives $\mathbb{P}(G(V) \in B, H(W) \in C) = \mathbb{P}(G(V) \in B) \, \mathbb{P}(H(W) \in C)$ for any functions $G$ and $H$.
:::

The grouping claim holds without the word "discrete" too: $X_1 + X_2$ is independent of $X_3$ whenever $X_1, X_2, X_3$ are independent. N6 proves this with the same uniqueness theorem as above. We use it only for discrete variables and for variables with a density, where it follows from the factored joint density.

::: example ex:jd-geometric-gaps (A worked example: the waits between successes)
In Chapter 5 the trial $N_r$ of the $r$-th success in independent trials with the success probability $p$ was written as $N_r = G_1 + \cdots + G_r$, where $G_i$ is the number of trials after the success number $i - 1$ up to the success number $i$ (@prop:dl-negative-binomial-sum). We show that $G_1, \ldots, G_r$ are independent. For whole numbers $g_1, \ldots, g_r \ge 1$, the event $\{G_1 = g_1, \ldots, G_r = g_r\}$ fixes the results of the first $g_1 + \cdots + g_r$ trials: in each block of $g_i$ trials, $g_i - 1$ failures and then one success. So
$$ \mathbb{P}(G_1 = g_1, \ldots, G_r = g_r) = \prod_{i=1}^r (1 - p)^{g_i - 1} p . $$
Sum over all $g_j$ with $j \ne i$: each factor $(1 - p)^{g_j - 1} p$ sums to 1, so $\mathbb{P}(G_i = g_i) = (1 - p)^{g_i - 1} p$, the geometric law. The joint pmf is the product of these marginals, so the waits are independent, by part 1 of @thm:independence-product-density with $r$ variables.
:::

::: pitfall pit:jd-region-not-product (A density that looks like a product)
A joint density factors only if it is a product on the whole plane, with the indicator of its region included. If the region where $f > 0$ is not a rectangle (or a product of two sets), the variables are dependent, whatever the formula on the region looks like: there is a point outside the region where both marginals are positive.
:::

::: check chk:jd-independence
1. In the coin table of @fig:jd-joint-pmf-table, find a cell that shows that $X$ and $Y$ are dependent.
2. Are $X$ and $Y$ independent when $f(x, y) = 6 e^{-2x - 3y}$ for $x, y > 0$? Find the marginal densities.
3. Let $X$, $Y$ be independent and uniform on $[0, 1]$. Are $X + Y$ and $X - Y$ independent? Look at the points where $X + Y$ is near 2.
:::
