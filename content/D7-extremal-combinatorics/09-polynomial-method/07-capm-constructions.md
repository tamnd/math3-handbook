---
title: Large cap sets
---

## Products

Now we look from below. We write a point of $\mathbb{F}_3^{m+n}$ as a pair $(x, y)$ with $x \in \mathbb{F}_3^m$ and $y \in \mathbb{F}_3^n$.

::: proposition prop:capm-product (Products of caps)
Let $A \subseteq \mathbb{F}_3^m$ and $B \subseteq \mathbb{F}_3^n$ be cap sets with $m, n \ge 1$. Then $A \times B \subseteq \mathbb{F}_3^{m+n}$ is a cap set. So $c(m + n) \ge c(m) \, c(n)$.
:::

::: proof
Let three points $(x, y), (x', y'), (x'', y'')$ of $A \times B$ have the sum 0. Then $x + x' + x'' = 0$ and $y + y' + y'' = 0$. By @eq:capm-all-equal for $A$ and for $B$ we have $x = x' = x''$ and $y = y' = y''$. So the three points are equal.
:::

Products give a limit for the rate, and they remove the factor 3 from the upper bound.

::: corollary cor:capm-limit (The limit of the rates)
The limit $\gamma = \lim_{n \to \infty} c(n)^{1/n}$ exists, and $c(n) \le \gamma^n \le 2.7552^n$ for all $n \ge 1$.
:::

::: proof
Let $\gamma$ be the supremum of all rates $c(n)^{1/n}$. It is at most 3. Let $\varepsilon > 0$, and choose an $m$ with $c(m)^{1/m} \ge \gamma - \varepsilon$. For $n \ge m$ write $n = qm + s$ with $0 \le s < m$. We use $q$ times @prop:capm-product, and for $s > 0$ also $c(s) \ge 1$. This gives $c(n) \ge c(m)^q$, so $c(n)^{1/n} \ge c(m)^{q/n}$. For $n \to \infty$ we have $\frac qn \to \frac 1m$. Hence $c(n)^{1/n} \ge \gamma - 2 \varepsilon$ for all large $n$, and the limit is $\gamma$.

By the definition of $\gamma$ we have $c(n) \le \gamma^n$ for each $n$. By @thm:capm-ellenberg-gijswijt $c(n)^{1/n} \le 3^{1/n} \cdot 2.7552$. For $n \to \infty$ this gives $\gamma \le 2.7552$.
:::

So each cap in any dimension gives a lower bound for $\gamma$: its rate. The exact values are known up to dimension 6.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $c(n)$ | 2 | 4 | 9 | 20 | 45 | 112 |
| rate $c(n)^{1/n}$ | 2 | 2 | 2.0801 | 2.1147 | 2.1411 | 2.1955 |

We prove the values for $n \le 4$ in this chapter (@ex:capm-plane, @prop:capm-small-caps, @exr:capm-dimension-four). The value 45 is due to Y. Edel, S. Ferret, I. Landjev and L. Storme [@edelferret2002], and 112 to A. Potechin [@potechin2008]. We do not prove that they are the largest sizes. Products of smaller caps give only $2 \cdot 20 = 40$ points in dimension 5 and $9 \cdot 9 = 81$ in dimension 6.

## A cap with 112 points

The next construction uses the *support* of a point $x$, the set of all $i$ with $x_i \ne 0$, and its [weight]{.idx}, the number of points of the support.

::: example ex:capm-dimension-six (112 points in dimension 6)
Let $\mathcal{B}$ be the family of the ten triples
$$ 123, \; 124, \; 135, \; 146, \; 156, \; 236, \; 245, \; 256, \; 345, \; 346 $$
in $[6]$. It is the largest family of triples in $[6]$ without a sunflower with three petals, from @exr:sunf-six-points. A look at the list shows two facts. Every two triples meet. And each of the 15 sets of four points contains exactly two of the triples.

Let $A_1 \subseteq \mathbb{F}_3^6$ consist of all points whose support is a triple of $\mathcal{B}$, and of all points of weight 6 with an even number of coordinates equal to 1. These are $10 \cdot 2^3 + 2^5 = 112$ points. We show that $A_1$ is a cap. Let $x, y, z \in A_1$ with $x + y + z = 0$. In each coordinate the three values are equal, or they are $0, 1, 2$ in some order. So no coordinate has exactly one nonzero value.

- *All three have weight 6.* Then no value is 0, so they are equal in each coordinate, and $x = y = z$.
- *Two have weight 6*, say $x$ and $y$, *and $z$ has weight 3.* On the support of $z$ we have $x_i = y_i$, and at the other three coordinates $x_i = -y_i$. There exactly one of $x_i, y_i$ is 1. So the numbers of ones of $x$ and of $y$ have the sum $3$ plus an even number. But both are even.
- *One has weight 6*, say $x$. In each coordinate $y$ or $z$ is not 0. So the two triples of $y$ and $z$ cover $[6]$ and are disjoint. But every two triples of $\mathcal{B}$ meet.
- *All three have weight 3.* No point of $[6]$ lies in exactly one of the three triples. If two of the triples are equal, then the third is equal to them too. Then all three values are nonzero on the triple, so $x = y = z$. If the triples are different, then the points of their union are counted $9$ times in all, and each at least twice. So the union has at most 4 points, and three triples of $\mathcal{B}$ lie in a set of four points. This is impossible.
:::

The rate $112^{1/6} = 2.1955$ is better than the rate of every smaller dimension. Products of this cap with itself have the same rate. But a union of products can be larger.

::: proposition prop:capm-union (A union of products)
Let $A_0, A_1, A_2 \subseteq \mathbb{F}_3^n$ be cap sets such that $x + y + z \ne 0$ in the following two cases:

1. $x, y \in A_0$ and $z \in A_1 \cup A_2$;
2. $x \in A_0$, $y \in A_1$ and $z \in A_2$.

Let $m \ge 1$. For $1 \le i \le m$ let $U_i = A_1^{\,i-1} \times A_0 \times A_2^{\,m-i} \subseteq \mathbb{F}_3^{mn}$. (A factor with the exponent 0 is left out.) Then the sets $U_1, \dots, U_m$ are pairwise disjoint, and their union is a cap set.
:::

::: proof
We write a point of $\mathbb{F}_3^{mn}$ as a word of $m$ letters in $\mathbb{F}_3^n$. Condition 1 with $x = y = z$ shows that $A_0$ is disjoint from $A_1 \cup A_2$, since $3x = 0$. For $i < j$ the $i$-th letter is in $A_0$ for words of $U_i$ and in $A_1$ for words of $U_j$. So $U_i \cap U_j = \emptyset$.

Let $x \in U_i$, $y \in U_j$ and $z \in U_k$ with $x + y + z = 0$ and $i \le j \le k$.

- If $i = j = k$, then for each place the three letters are in the same cap and have the sum 0. So they are equal, and $x = y = z$.
- If $i = j < k$, then the letters at the place $i$ are in $A_0$, $A_0$ and $A_1$. Their sum is not 0 by condition 1.
- If $i < j = k$, then the letters at the place $j$ are in $A_2$, $A_0$ and $A_0$. This contradicts condition 1.
- If $i < j < k$, then the letters at the place $j$ are in $A_2$, $A_0$ and $A_1$. This contradicts condition 2.

So the union is a cap by @eq:capm-all-equal.
:::

::: example ex:capm-dimension-150 (A better rate in dimension 150)
Take $A_1$ from @ex:capm-dimension-six. Let $A_2$ be the set of all points whose support is one of the ten triples not in $\mathcal{B}$, and of the same 32 points of weight 6. Let $A_0$ be the set of the 12 points of weight 1.

The other ten triples are the complements of the triples in $\mathcal{B}$, since every two triples of $\mathcal{B}$ meet. So no two of them are complements of each other, and every two meet. Each set of four points contains four triples, so it contains two of these. Hence the proof for $A_1$ works for $A_2$ as well. The set $A_0$ is a cap: a sum of three points of weight 1 is 0 only if they are equal.

*Condition 1.* The sum of two points of weight 1 has weight at most 2. So it is not $-z$ for a point $z$ of weight 3 or 6.

*Condition 2.* Let $y \in A_1$ and $z \in A_2$. We show that $y + z$ does not have weight 1. If one of them has weight 6 and the other weight 3, then $y + z$ is not 0 at three coordinates or more. If both have weight 3, then their triples are different, and $y + z$ is not 0 at the points in only one of them, at least two points. Let both have weight 6, and suppose that $y_i = -z_i$ for all $i$ but one. At five coordinates exactly one of $y_i, z_i$ is 1, and at the last one both or none. So the two numbers of ones have an odd sum, but both are even.

By @prop:capm-union the union of the $m$ products has $m \cdot 12 \cdot 112^{m-1}$ points in dimension $6m$. For $m = 1$ and $m = 2$ this is worse than $112^m$. For $m = 9$ the rate is $2.1940$, for $m = 10$ it is $2.1980$, better than $2.1955$. The best choice is $m = 25$: in dimension $150$ the rate is
$$ \big( 25 \cdot 12 \cdot 112^{24} \big)^{1/150} = 2.2099\ldots $$
:::

Y. Edel used three sets like these, and a better way to choose the products, and reached the rate $2.2173$ in 2004 [@edel2004]. This stayed the record for almost twenty years. F. Tyrrell improved it to $2.2180$ in 2023 [@tyrrell2023]. In 2024 B. Romera-Paredes and others published $2.2202$ [@romeraparedes2024]. They let a computer search for a program that builds the sets, and the search was guided by a language model. We state these three rates without proof.

::: pitfall pit:capm-rate-not-size (A better rate needs a high dimension)
The rate 2.2099 does not say that a cap with $2.2099^6 = 116$ points exists in dimension 6. It says that caps with at least $2.2099^n$ points exist for the multiples $n$ of 150. The largest cap in dimension 6 has 112 points. For small $n$ the number $c(n)$ can be much smaller than $\gamma^n$.
:::

::: check chk:capm-constructions
1. Which lower bound for $c(7)$ and for $c(10)$ do products give from the table?
2. Find the ten triples of $[6]$ that are not in $\mathcal{B}$.
3. Why is condition 1 in @prop:capm-union asked for $A_1$ and for $A_2$? Where is each of them used?
:::
