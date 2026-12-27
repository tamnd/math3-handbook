---
title: Clauses with two literals
---

## A vector for "true"

Two switches $x$ and $y$ and two wishes: "$x$ or $y$" and "not $x$ or $y$". Turn $y$ on, and both wishes are satisfied. How can vectors express this? For the largest cut the two signs had the same rights. If we exchange the two sides, the cut stays the same. Truth values are different: "true" and "false" are not the same, and a clause wants "true".

We add one more vector $v_0$ that means "true". A variable $x_i$ is true if $v_i = v_0$ and false if $v_i = -v_0$. The negation $\neg x_i$ has the vector $-v_i$. For a literal with the vector $a$, the number $\frac12 (1 + v_0 \cdot a)$ is 1 for "true" and 0 for "false".

A clause with two literals $a$ and $b$ fails only if both are false. For signs this is the product of $\frac12 (1 - v_0 \cdot a)$ and $\frac12 (1 - v_0 \cdot b)$. A product of two inner products is not allowed in a vector program, but for signs $(v_0 \cdot a)(v_0 \cdot b) = a \cdot b$. So the clause counts
$$ 1 - \frac{1 - v_0 \cdot a - v_0 \cdot b + a \cdot b}{4} = \frac{3 + v_0 \cdot a + v_0 \cdot b - a \cdot b}{4} . $$ {#eq:sdpr-clause}
For the two wishes with the vectors $v_1$ of $x$ and $v_2$ of $y$, the literals $\neg x$ and $y$ have the vectors $-v_1$ and $v_2$. The sum is
$$ \frac{3 + v_0 \cdot v_1 + v_0 \cdot v_2 - v_1 \cdot v_2}{4} + \frac{3 - v_0 \cdot v_1 + v_0 \cdot v_2 + v_1 \cdot v_2}{4} = \frac{3 + v_0 \cdot v_2}{2} . $$
It is largest for $v_2 = v_0$, and then it is 2. The vector $v_1$ is free. The program has understood that $y$ must be true and that $x$ does not matter.

::: figure fig:sdpr-two-sat {fig=c7-sdpr-two-sat width=0.95}
The vector $v_0$ for "true" and the vectors $a$ and $b$ of two literals. (a) The shaded half circle shows the literals that become true: they are on the same side of the dashed random line as $v_0$. Here $a$ is true and $b$ is false. (b) If $a$ and $b$ have an angle of 60 degrees with $v_0$ on different sides, the clause "$a$ or $b$" counts $\frac98$, which is more than 1.
:::

## The program and its rounding

Let the clauses $C_1, \dots, C_m$ have one or two literals each and the weights $w_1, \dots, w_m \ge 0$. As in @def:lpro-max-sat, no variable occurs twice in a clause. Before we start, we replace "$x$ or $x$" by the clause $x$, and we delete "$x$ or $\neg x$" and count its weight, since it is always true. The vector program is
$$ \max \sum_{l=1}^{m} w_l \, p_l(v) \quad \text{subject to} \quad v_i \cdot v_i = 1 \quad \text{for } i = 0, 1, \dots, n , $$ {#eq:sdpr-sat-program}
where $p_l(v)$ is $\frac12 (1 + v_0 \cdot a)$ for a clause with one literal and @eq:sdpr-clause for a clause with two literals.

A value above 1 for one clause looks strange, see @fig:sdpr-two-sat. It is a loss in the bound and no error. We could add the inequality $v_0 \cdot a + v_0 \cdot b - a \cdot b \le 1$, which holds for all signs. The theorem does not need it.

*Rounding.* Choose a random vector $g$ as before. The variable $x_i$ becomes true if $g \cdot v_i$ and $g \cdot v_0$ have the same sign. It does not matter if $v_0$ is on the positive side, since only the comparison counts.

::: theorem thm:sdpr-max-2sat (Clauses with at most two literals) {lean="none: Mathlib has no optimization problem for formulas"}
Let $w \ge 0$, and let $v_0, \dots, v_n$ be unit vectors with the value $Z$ in @eq:sdpr-sat-program. Then the rounding gives truth values whose true clauses have an expected weight of at least $\alpha_{\mathrm{GW}} Z$. For an optimal solution of the program this is at least $\alpha_{\mathrm{GW}}$ times the largest possible weight.
:::

::: proof
*Two kinds of terms.* We write each $p_l$ as a sum of terms $\frac12 (1 + u \cdot v)$ and $\frac12 (1 - u \cdot v)$ with factors that are at least 0. For one literal it is $\frac12 (1 + v_0 \cdot a)$. For two literals it is
$$ \frac{3 + v_0 \cdot a + v_0 \cdot b - a \cdot b}{4} = \frac12 \cdot \frac{1 + v_0 \cdot a}{2} + \frac12 \cdot \frac{1 + v_0 \cdot b}{2} + \frac12 \cdot \frac{1 - a \cdot b}{2} . $$ {#eq:sdpr-split}

*Signs satisfy the same equation.* Let $\sigma(u) \in \{-1, 1\}$ be the sign of $g \cdot u$. With the probability 1 none of these numbers is 0, and $\sigma(-u) = -\sigma(u)$. After the rounding, a literal with the vector $a$ is true exactly if $\sigma(a) = \sigma(v_0)$. So the clause counts, 1 or 0, are given by @eq:sdpr-split with $\sigma(v_0) \sigma(a)$ in the place of $v_0 \cdot a$, and so on. This holds because @eq:sdpr-clause is right for signs.

*The two inequalities.* Let $u$ and $v$ have the angle $\theta$. The number $\frac12 (1 - \sigma(u)\sigma(v))$ is 1 if the plane separates the two vectors. Its expected value is
$$ \frac\theta\pi \ge \alpha_{\mathrm{GW}} \, \frac{1 - \cos\theta}{2} . $$
The number $\frac12 (1 + \sigma(u) \sigma(v))$ is 1 if the plane does not separate them. Its expected value is $1 - \frac\theta\pi = \frac{\pi - \theta}{\pi}$. Now use the first inequality for the angle $\pi - \theta$, which is the angle between $u$ and $-v$:
$$ 1 - \frac\theta\pi \ge \alpha_{\mathrm{GW}} \, \frac{1 - \cos(\pi - \theta)}{2} = \alpha_{\mathrm{GW}} \, \frac{1 + \cos\theta}{2} . $$ {#eq:sdpr-plus}

*The sum.* All factors in @eq:sdpr-split and all weights are at least 0. So the expected weight is at least $\alpha_{\mathrm{GW}} \sum_l w_l p_l(v) = \alpha_{\mathrm{GW}} Z$. The last sentence holds because truth values are a feasible solution of the program with $v_i = \pm v_0$. Clauses that are always true add the same weight on both sides, and $\alpha_{\mathrm{GW}} < 1$.
:::

The better of two coins in Section 10.4 reached $\frac34$ for all clauses (@thm:lpro-max-sat). For clauses with at most two literals we now have $0.878$. The largest cut is a special case. For an edge $ij$ take the two clauses "$x_i$ or $x_j$" and "$\neg x_i$ or $\neg x_j$". If the edge is cut, both are true, and otherwise exactly one of them.

::: example ex:sdpr-six-clauses (Six clauses)
Take three variables and for each two of them the two clauses of the last paragraph. These are the six clauses for the triangle. A cut with 2 edges satisfies $3 + 2 = 5$ of the six clauses, and this is the optimum. In the program the terms with $v_0$ cancel, and two clauses of a pair count $\frac12 (3 - v_i \cdot v_j)$. With angles of 120 degrees the sum is $3 \cdot \frac74 = \frac{21}{4} = 5.25$. The rounding gets $3 + 3 \cdot \frac23 = 5$ in the mean.
:::

::: check chk:sdpr-two-sat
1. Write the clause "$\neg x$ or $\neg y$" with $v_0, v_1, v_2$. Check the four cases with $v_i = \pm v_0$.
2. The formula has only the clauses $x$ and $\neg x$, both with the weight 1. Find the optimum, the value of the program, and the expected weight after rounding.
3. A formula has only clauses with two literals and all weights 1, and the program has the value $m$, the number of clauses. How many clauses are true in the mean after the rounding, at least? Compare with a fair coin.
:::
