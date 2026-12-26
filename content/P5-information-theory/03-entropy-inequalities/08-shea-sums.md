---
title: Entropy of sums
---

The third use of submodularity is about addition. Let $X$ and $Y$ be independent variables with values in an abelian group, for example whole numbers, or words of bits with addition modulo 2 at each place. How large is $H(X + Y)$, and how large is $H(X - Y)$?

Two bounds are immediate. The difference is a function of the pair, so $H(X - Y) \le H(X) + H(Y)$. Also, if $Y = y$ is known, then $X - Y$ has the same entropy as $X$, and $X$ is independent of $Y$. So
$$ H(X - Y) \ge H(X - Y \mid Y) = H(X) , $$ {#eq:shea-sum-below}
and in the same way $H(X - Y) \ge H(Y)$. Here $H(X \pm Y)$ is near the lower bound only if the values have a structure that addition respects, for example if they form a subgroup or a list of equal steps.

::: example ex:shea-intervals (Intervals)
Let $X$ and $Y$ be uniform on $\{0, 1, 2, 3\}$ and independent. The difference has the values $-3, \ldots, 3$ with the chances $\frac1{16}, \frac2{16}, \frac3{16}, \frac4{16}, \frac3{16}, \frac2{16}, \frac1{16}$. So $H(X - Y) = 2.656$, between the bounds 2 and 4. If $X$ and $Y$ are uniform on $\{0, 1, 10, 100\}$, all differences of two different values are different, and $H(X - Y) = 3.5$.
:::

For three variables there is an inequality of the form of a triangle, as in @fig:shea-ruzsa.

::: theorem thm:shea-ruzsa (Entropy of differences) {lean="none: not in Mathlib"}
Let $X$, $Y$ and $Z$ be independent variables with values in an abelian group, each with finitely many values. Then
$$ H(X - Z) + H(Y) \le H(X - Y) + H(Y - Z) . $$ {#eq:shea-ruzsa}
:::

::: figure fig:shea-ruzsa {fig=p5-shea-ruzsa width=0.8}
Three independent variables and their differences, for uniform laws on $\{0, 1, 2, 3\}$, $\{0, \ldots, 7\}$ and $\{0, 1, 2, 3\}$. The two upper differences have the sum $X - Z$. The entropy of $X - Z$ plus the entropy of $Y$ is at most the sum of the two upper entropies: $2.656 + 3 \le 3.328 + 3.328$.
:::

The proof uses submodularity in the following form. If a variable $W$ is a function of $U$ and also a function of $V$, then
$$ H(U) + H(V) \ge H(U, V) + H(W) . $$ {#eq:shea-common-part}
To see it, apply part 2 of @thm:shea-submodular to the variables $U, V, W$ and the sets that belong to $(U, W)$ and $(V, W)$. The union is $(U, V, W)$ and the intersection is $W$. Since $W$ is determined by $U$ and by $V$, we can leave it out of $(U, W)$, $(V, W)$ and $(U, V, W)$.

::: proof
Let $U = (X - Y, \, Y - Z)$, $V = (X, Z)$ and $W = X - Z$. The variable $W$ is the sum of the two entries of $U$, and it is the difference of the two entries of $V$. So @eq:shea-common-part applies. We compute its terms.

- Subadditivity gives $H(U) \le H(X - Y) + H(Y - Z)$.
- $X$ and $Z$ are independent, so $H(V) = H(X) + H(Z)$.
- The pair $(U, V)$ and the triple $(X, Y, Z)$ determine each other, because $Y = X - (X - Y)$. The three variables are independent, so $H(U, V) = H(X) + H(Y) + H(Z)$.

Then @eq:shea-common-part says $H(X - Y) + H(Y - Z) + H(X) + H(Z) \ge H(X) + H(Y) + H(Z) + H(X - Z)$. Subtract the finite number $H(X) + H(Z)$.
:::

## A distance for laws

::: definition def:shea-ruzsa-distance (Entropic Ruzsa distance) {lean="none: not in Mathlib"}
Let $X$ and $Y$ be variables with finitely many values in an abelian group. Take independent variables $X'$ and $Y'$ such that $X'$ has the law of $X$ and $Y'$ has the law of $Y$. The **entropic Ruzsa distance** of $X$ and $Y$ is
$$ d(X, Y) = H(X' - Y') - \tfrac12 H(X) - \tfrac12 H(Y) . $$ {#eq:shea-ruzsa-distance}
:::

It depends only on the two laws, and not on a joint law of $X$ and $Y$. For two uniform laws on $\{0, 1, 2, 3\}$ it is $2.656 - 2 = 0.656$. So a law can have a positive distance from itself. Also, two different laws can have the distance $0$, for example two constants. So $d$ is not a metric. But it is symmetric and never negative, and it satisfies the triangle inequality.

::: proposition prop:shea-ruzsa-distance (Rules for the distance) {lean="none: not in Mathlib"}
Let $X, Y, Z$ have finitely many values in an abelian group.

1. $d(X, Y) = d(Y, X) \ge \frac12 |H(X) - H(Y)| \ge 0$.
2. $d(X, Z) \le d(X, Y) + d(Y, Z)$.
3. $d(X, X) = 0$ holds exactly if $X$ is uniform on a coset of a finite subgroup.
:::

::: proof
We may assume that $X, Y, Z$ are independent, since $d$ depends only on the single laws.

*Part 1.* $Y - X = -(X - Y)$, and a change of the sign keeps the entropy. The bounds after @eq:shea-sum-below say that $H(X - Y)$ is at least the larger of $H(X)$ and $H(Y)$. Subtract half of their sum: half of $|H(X) - H(Y)|$ is left.

*Part 2.* Subtract $\frac12 H(X) + H(Y) + \frac12 H(Z)$ on both sides of @eq:shea-ruzsa.

*Part 3.* Let $X'$ and $X''$ be independent with the law $p$ of $X$. If $p$ is uniform on $g + K$ for a finite subgroup $K$, then for each value of $X''$ the difference $X' - X''$ is uniform on $K$. So $H(X' - X'') = \log |K| = H(X)$, and $d(X, X) = 0$.

Conversely, let $d(X, X) = 0$. Then equality holds in @eq:shea-sum-below: $H(X' - X'') = H(X' - X'' \mid X'')$. By part 1 of @thm:entr-conditioning, $X' - X''$ is independent of $X''$. If $X'' = y$, the difference has the value $s$ with the chance $p(s + y)$. So $p(s + y) = p(s + y')$ for all $s$ and all $y, y'$ in the support $S$ of $p$. Let $K$ be the set of all $k$ with $p(x + k) = p(x)$ for each $x$ in the group. $K$ is a subgroup: it contains 0, and with $k$ and $l$ also $k + l$ and $-k$. We have shown that $y - y' \in K$ for all $y, y' \in S$. Fix $y \in S$. Then $S \subseteq y + K$. By the definition of $K$, the law $p$ has the constant value $p(y) > 0$ on $y + K$. The total is 1, so $y + K$ is finite, and $p$ is the uniform law on it.
:::

For sets there is the older inequality of Ruzsa. Let $A$, $B$ and $C$ be finite sets that are not empty, in an abelian group, and let $A - B$ be the set of all differences $a - b$. Then
$$ |A - C| \, |B| \le |A - B| \, |B - C| . $$ {#eq:shea-ruzsa-sets}
With $\log |A|$ in place of an entropy this looks like @eq:shea-ruzsa, but neither one is a special case of the other. If $X$ and $Z$ are uniform on $A$ and $C$, then $X - Z$ is in general not uniform on $A - C$. The proof for sets is also short. For each $s \in A - C$ choose one pair $a_s \in A$, $c_s \in C$ with $a_s - c_s = s$. Send $(s, b)$ to $(a_s - b, \, b - c_s)$. The sum of the two entries is $s$. So the image determines $s$, then $a_s$, and then $b$. The map from $(A - C) \times B$ to $(A - B) \times (B - C)$ is injective.

## Marton's conjecture

By part 3 above, $d(X, X)$ is 0 only for cosets. What if $d(X, X)$ is small? For subsets of $\mathbb{F}_2^n$, the words of $n$ bits with addition modulo 2, a conjecture says that the set must be close to cosets, with a loss that is only a power. Katalin Marton proposed it. Timothy Gowers, Ben Green, Freddie Manners and Terence Tao proved it with entropy.

::: theorem thm:shea-marton (Marton's conjecture over two elements, stated) {lean="none: not in Mathlib"}
Let $A \subseteq \mathbb{F}_2^n$ be not empty, let $K \ge 1$ be a real number, and let $|A + A| \le K |A|$. Then $A$ is covered by at most $2 K^{12}$ cosets of a subgroup of $\mathbb{F}_2^n$ that has at most $|A|$ elements.
:::

The theorem is in [@gowers2025, Theorem 1.2]. The proof works with random variables and not with sets. It shows that for all $X$ and $Y$ with values in $\mathbb{F}_2^n$ there is a subgroup $H$ with the uniform law $U_H$ such that $d(X, U_H) + d(Y, U_H) \le 11 \, d(X, Y)$. The argument belongs to the volume on additive combinatorics, D8. Its tools include @thm:shea-ruzsa and more inequalities that follow from submodularity.

::: check chk:shea-sums
1. Let $X$ be uniform on $\{0, 4\}$ in the group of the numbers modulo 8. Find $d(X, X)$. What is it in the group of the whole numbers?
2. Find $d(X, Y)$ if $Y$ is constant.
3. In the proof of @thm:shea-ruzsa, which step uses that $Y$ is independent of the pair $(X, Z)$?
:::
