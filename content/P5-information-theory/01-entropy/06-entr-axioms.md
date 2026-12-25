---
title: Why this formula
---

There are other numbers that are small for a sure law and large for a uniform one: the number of letters in the support, or $1 - \max p(x)$, or $1 - \sum p(x)^2$. Why do we measure uncertainty by $\sum p(x) \log(1/p(x))$? Shannon gave an answer in his paper of 1948. He wrote down what a measure should satisfy, and proved that only the entropy does so. The main demand is about a choice that is made in two steps.

## Choices in two steps

Let $p$ be a law on $\mathcal{X}$, and cut $\mathcal{X}$ into disjoint nonempty groups $G_1, \ldots, G_k$. Let $P_j = \sum_{x \in G_j} p(x)$ be the total of the group $j$. Then $P = (P_1, \ldots, P_k)$ is a law on $k$ letters. If $P_j > 0$, then $p_j(x) = p(x)/P_j$ is a law on $G_j$. So the choice of $x$ can be made in two steps: first the group by $P$, then a letter in the group by $p_j$. The **grouping rule for entropy** says that the entropy counts both steps.

::: proposition prop:entr-grouping (Grouping rule) {lean="none: planned"}
With this notation, for each law on a finite alphabet and each cut into groups,
$$ H(p) = H(P) + \sum_{j : P_j > 0} P_j \, H(p_j) . $$
A group with the total 0 adds nothing.
:::

::: proof
Let $X$ have the law $p$, and let $J$ be the number of the group of $X$. Then $H(X, J) = H(X)$, since the pairs $(x, j)$ with positive chance are the letters $x$ of the support, each with its own group. The chain rule (@thm:entr-chain-rule) gives $H(X) = H(J) + H(X \mid J)$. The law of $J$ is $P$, and the conditional law of $X$ given $J = j$ is $p_j$ for $P_j > 0$.
:::

::: example ex:entr-grouping (Shannon's example)
A choice has the chances $\frac12$, $\frac13$ and $\frac16$. Group the last two: their total is $\frac12$, and inside the group they have the chances $\frac23$ and $\frac13$. The rule gives
$$ H\big(\tfrac12, \tfrac13, \tfrac16\big) = H\big(\tfrac12, \tfrac12\big) + \tfrac12 H\big(\tfrac23, \tfrac13\big) = 1 + \tfrac12 \cdot 0.918 = 1.459 . $$
The factor $\frac12$ stands there because the second choice is needed only half of the time. @fig:entr-grouping shows the two ways.
:::

::: figure fig:entr-grouping {fig=p5-entr-grouping width=0.9}
One choice with the chances $\frac12$, $\frac13$, $\frac16$ (left), and the same choice in two steps (right). The products along the paths on the right are the chances on the left. This picture is in Shannon's paper.
:::

Other measures fail this test. For example, $R(p) = \log \big(1/\sum p(x)^2\big)$ also has the value $\log m$ for the uniform law on $m$ letters. For the law $(\frac12, \frac14, \frac14)$ we get $R = \log \frac83 = 1.415$. But with the last two letters as a group, the two steps give $R(\frac12, \frac12) + \frac12 R(\frac12, \frac12) = 1.5$.

## Shannon's theorem

::: theorem thm:entr-uniqueness (Shannon's characterization) {lean="none: planned"}
Let $F$ give a real number $F(p)$ to each law $p$ on each nonempty finite set. Assume:

1. (Names) If $\sigma : \mathcal{X} \to \mathcal{X}'$ is one-to-one and onto, and $p'(\sigma(x)) = p(x)$ for each $x$, then $F(p') = F(p)$.
2. (Continuity) For each $m \ge 1$, $F(p_1, \ldots, p_m)$ is a continuous function on the set of all $(p_1, \ldots, p_m)$ with $p_i \ge 0$ and $p_1 + \cdots + p_m = 1$.
3. (More choices) Let $A(m)$ be the value of $F$ for the uniform law on $m$ letters. Then $A(m) < A(m + 1)$ for each $m \ge 1$.
4. (Grouping) $F(p) = F(P) + \displaystyle\sum_{j : P_j > 0} P_j F(p_j)$ for each cut into nonempty groups, with the notation above.

Then $F(p) = c \, H(p)$ for each law $p$, with the constant $c = A(2) > 0$.
:::

By condition 1 the value depends only on the list of the chances, so the notation $F(p_1, \ldots, p_m)$ in condition 2 makes sense. Conversely, $c H$ with $c > 0$ satisfies all four conditions: it is continuous by @eq:entr-small, and $A(m) = c \log m$ increases.

The idea of the proof is to begin with uniform laws. A uniform law on a product $mn$ is a uniform choice in two steps, so $A$ turns products into sums, as a logarithm does. Then each law with rational chances comes from grouping a uniform law.

::: proof
*Step 1: uniform laws.* Cut a set with $mn$ letters into $m$ groups of $n$ letters. For the uniform law, each group has the total $\frac1m$, and inside a group the law is uniform. By condition 4,
$$ A(mn) = A(m) + A(n) . $$
For $m = n = 1$ this gives $A(1) = 0$, and by induction $A(m^a) = a A(m)$ for $a \ge 0$. By condition 3, $A(2) > A(1) = 0$.

Fix $n \ge 2$. For each $a \ge 1$ there is a whole number $b \ge 0$ with $2^b \le n^a < 2^{b+1}$. The function $A$ increases, so $b A(2) \le a A(n) < (b + 1) A(2)$. The logarithm increases too, so $b \le a \log n < b + 1$. Divide the first chain by $a A(2)$ and the second by $a$. Both $A(n)/A(2)$ and $\log n$ lie in the interval from $\frac ba$ to $\frac{b+1}a$, and so
$$ \Big| \frac{A(n)}{A(2)} - \log n \Big| \le \frac1a . $$
This holds for each $a$, so $A(n) = c \log n$ with $c = A(2)$. For $n = 1$ both sides are 0.

*Step 2: rational chances above 0.* Let $p = (m_1/M, \ldots, m_k/M)$ with whole numbers $m_i \ge 1$ and $m_1 + \cdots + m_k = M$. Take the uniform law on $M$ letters, and cut the letters into groups of the sizes $m_1, \ldots, m_k$. The totals of the groups are the numbers $m_i/M$, and inside the groups the laws are uniform. So $A(M) = F(p) + \sum_i \frac{m_i}{M} A(m_i)$, and by step 1
$$ F(p) = c \sum_{i=1}^k \frac{m_i}M \big( \log M - \log m_i \big) = c \sum_{i=1}^k p_i \log \frac1{p_i} = c \, H(p) . $$

*Step 3: all laws.* Let $p = (p_1, \ldots, p_k)$ be a law, where some of the chances can be 0. For $n \ge 1$ let $m_i = \lfloor n p_i \rfloor + 1$, and let $M = m_1 + \cdots + m_k$. Then $n p_i < m_i \le n p_i + 1$, and by adding, $n < M \le n + k$. So $m_i / M \to p_i$ as $n \to \infty$, for each $i$. By step 2, $F = c H$ at the laws $(m_1/M, \ldots, m_k/M)$. Both $F$ and $H$ are continuous at $p$, by condition 2 and by @eq:entr-small. So $F(p) = c \, H(p)$.
:::

The constant $c$ is the choice of the unit. The condition $c = 1$ says that one fair flip has one bit. Shannon himself did not rest his theory on this theorem. He wrote that the conditions are not necessary for the theory, and that the real justification of the definitions lies in what follows from them. For us this begins in @sec:entr-coins, where the entropy is the answer to a question that does not mention a logarithm.

::: check chk:entr-axioms
1. Use the grouping rule to compute the entropy of a law that has the chance $\frac12$ on one letter and is uniform with the total $\frac12$ on eight others.
2. Use condition 4 with one group for the sure law on one letter. What do you get for $F$ of this law?
3. Let $F(p)$ be the logarithm of the number of letters in the support. Which conditions fail?
:::
