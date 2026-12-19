---
title: Subtraction and division
---

Addition and multiplication are not commutative, so subtraction and division have two sides. On the left they work as for the natural numbers. On the right they fail. This section proves the left forms, which the normal form of the next section needs.

## Left subtraction and division

::: theorem thm:oar-division (Subtraction and division)
Let $\alpha$ and $\gamma$ be ordinals.

1. If $\alpha \le \gamma$, there is exactly one ordinal $\beta$ with $\alpha + \beta = \gamma$.
2. If $\beta > 0$, there are exactly one ordinal $q$ and one ordinal $r$ with

$$
\alpha = \beta \cdot q + r \quad \text{and} \quad r < \beta .
$$ {#eq:oar-division}
:::

::: proof
1. Let $D = \{\xi : \alpha \le \xi < \gamma\}$ with the order of $\gamma$, and let $\beta = \operatorname{type}(D)$. The set $\gamma$ is $\alpha$ followed by $D$, so it is isomorphic to $\alpha \oplus D$, and $\gamma = \alpha + \beta$ by @prop:oar-add-type. If also $\alpha + \beta' = \gamma$, then $\beta' = \beta$ by left cancellation, part 4 of @prop:oar-add-laws.
2. Let $S = \{\xi : \beta \cdot \xi \le \alpha\}$. It contains $0$. As $\beta \ge 1$, part 6 of @prop:oar-mul-laws gives $\xi = 1 \cdot \xi \le \beta \cdot \xi$, so each element of $S$ is at most $\alpha$, and $S$ is a set. Let $q = \sup S$. By part 8 of @prop:oar-mul-laws, $\beta \cdot q = \sup \{\beta \cdot \xi : \xi \in S\} \le \alpha$, so $q \in S$ and $q$ is the greatest element of $S$. By part 1 there is an $r$ with $\beta \cdot q + r = \alpha$. If $r \ge \beta$, then $\alpha \ge \beta \cdot q + \beta = \beta \cdot (q + 1)$, and $q + 1 \in S$, which is false. So $r < \beta$.

For uniqueness, let $\beta \cdot q + r = \beta \cdot q' + r'$ with $r, r' < \beta$, and suppose $q < q'$. Then $q + 1 \le q'$, and

$$
\beta \cdot q' + r' \ge \beta \cdot (q + 1) = \beta \cdot q + \beta > \beta \cdot q + r ,
$$

by parts 3 and 4 of @prop:oar-mul-laws and parts 3 and 6 of @prop:oar-add-laws. This is a contradiction. So $q = q'$, and then $r = r'$ by left cancellation.
:::

::: lean thm:oar-division
:::

We write $\gamma - \alpha$ for the $\beta$ of part 1, and call $q$ and $r$ the quotient and the remainder of $\alpha$ by $\beta$. Mathlib writes them $\alpha / \beta$ and $\alpha \mathbin{\%} \beta$.

::: example ex:oar-division (Division)
1. Divide $\alpha = \omega^2 + \omega \cdot 3 + 5$ by $\omega$. By left distributivity $\omega \cdot (\omega + 3) = \omega^2 + \omega \cdot 3$, so $\alpha = \omega \cdot (\omega + 3) + 5$, with quotient $\omega + 3$ and remainder $5 < \omega$.
2. Divide $\omega^2 + 5$ by $\omega \cdot 2$. Here $\omega \cdot 2 \cdot \omega = \omega \cdot (2 \cdot \omega) = \omega^2$, so the quotient is $\omega$ and the remainder is $5$.
3. Subtract on the left: $\omega \cdot 2 - \omega = \omega$, and $(\omega + 5) - 3 = \omega + 5$, since $3 + (\omega + 5) = \omega + 5$.
:::

## The right side fails

Right subtraction asks for $\xi$ with $\xi + \alpha = \gamma$. It has no solution for $\alpha = 1$ and $\gamma = \omega$: an ordinal $\xi + 1$ is a successor, and $\omega$ is a limit. Right division asks for $\xi$ with $\xi \cdot \beta = \alpha$. For $\beta = 2$ and $\alpha = \omega$ there is none: $\xi \cdot 2 = \xi + \xi$ is a natural number when $\xi$ is one, and at least $\omega \cdot 2$ when $\xi \ge \omega$. Part 3 of the example shows one more difference from the natural numbers: $(\omega + 5) - 3$ is not smaller than $\omega + 5$.

::: check chk:oar-division
1. Find the quotient and remainder of $\omega \cdot 7 + 4$ by $\omega \cdot 2$, and of $\omega^3$ by $\omega + 1$.
2. Compute $\omega^2 - \omega$ and $(\omega^2 + \omega) - \omega^2$.
3. Is there an ordinal $\xi$ with $\xi + \omega = \omega^2$? Is there one with $\xi + 1 = \omega^2$?
:::
