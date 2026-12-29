---
title: The fast transform and the uncertainty principle
---

The formula $\hat{f}(S) = \mathbb{E}[f \chi_S]$ needs $2^n$ terms for each of the $2^n$ sets, so about $4^n$ operations in all. A better order of the work needs only $n 2^n$. The second half of this section shows that a function and its coefficients cannot both have few nonzero entries.

## The fast transform

For a table of values $v(x)$, one for each point $x$, the *transform* is the table of the numbers $\sum_x v(x) \chi_S(x)$, one for each set $S$. For $v = f$ the transform is the table of the numbers $2^n \hat{f}(S)$.

::: proposition prop:wcub-fast-transform (The fast transform) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
From the $2^n$ values of $f \colon \{-1, 1\}^n \to \mathbb{R}$, a program can compute the $2^n$ numbers $2^n \hat{f}(S)$ with $n 2^{n-1}$ additions and $n 2^{n-1}$ subtractions, so with $n 2^n$ operations in all.
:::

::: proof
Plan: treat the coordinates one at a time. After round $j$, the first $j$ coordinates have become a set, and the other coordinates are still a point.

For $0 \le j \le n$, a set $S \subseteq [j]$ and a point $w \in \{-1, 1\}^{n-j}$, let

$$ a_j(S, w) = \sum_{u \in \{-1, 1\}^j} f(u, w) \, \chi_S(u) , $$

where $(u, w)$ is the point with the first $j$ coordinates $u$ and the last $n - j$ coordinates $w$. Then $a_0(\emptyset, w) = f(w)$ is the table of values, and $a_n(S) = \sum_x f(x) \chi_S(x) = 2^n \hat{f}(S)$ is the table that we want.

Now let $j \ge 1$, $S \subseteq [j-1]$ and $w \in \{-1, 1\}^{n-j}$. Split $u \in \{-1, 1\}^j$ as $(u', b)$ with $u' \in \{-1, 1\}^{j-1}$ and $b = u_j$. Then $\chi_S(u) = \chi_S(u')$ and $\chi_{S \cup \{j\}}(u) = \chi_S(u') \, b$. Sum first over $u'$ and then over $b \in \{1, -1\}$:

$$ \begin{aligned} a_j(S, w) &= a_{j-1}\big(S, (1, w)\big) + a_{j-1}\big(S, (-1, w)\big) , \\ a_j(S \cup \{j\}, w) &= a_{j-1}\big(S, (1, w)\big) - a_{j-1}\big(S, (-1, w)\big) . \end{aligned} $$

So round $j$ makes one addition and one subtraction for each pair $(S, w)$ with $S \subseteq [j-1]$ and $w \in \{-1, 1\}^{n-j}$. There are $2^{j-1} \cdot 2^{n-j} = 2^{n-1}$ such pairs. The $n$ rounds make $n 2^{n-1}$ additions and $n 2^{n-1}$ subtractions.
:::

Integer values give integer entries in every round, and only the final division by $2^n$ makes fractions. The transform is also its own inverse up to the factor $2^n$. In the code of @sec:wcub-restrictions a point and a set are both numbers from $0$ to $2^n - 1$, and $\chi_S(x)$ is $-1$ to the power of the number of common bits. So $S$ and $x$ can change places, and the transform of the table $2^n \hat{f}(S)$ is the table $2^n f(x)$.

The program in examples/D9/walsh does the rounds in place. In round $r$, with step `h` $= 2^{r-1}$, the entries `v[j]` and `v[j+h]` have indices that differ only in bit $r - 1$. Before the round this bit is the coordinate $x_r$, with the bit 0 for $x_r = 1$. After the round it says whether $r$ is in the set.

```go file=examples/D9/walsh/walsh.go region=transform
for h := 1; h < len(v); h *= 2 {
    for i := 0; i < len(v); i += 2 * h {
        for j := i; j < i+h; j++ {
            a, b := v[j], v[j+h]
            v[j], v[j+h] = a+b, a-b
        }
    }
}
```

::: example ex:wcub-transform-majority (The fast transform of the majority of three)
Number the points of $\{-1, 1\}^3$ from $0$ to $7$, with bit $j$ of the number equal to 1 when $x_{j+1} = -1$. The values of $\mathrm{Maj}_3$ in this order are in the first row of the table. Each round adds and subtracts the pairs of entries whose numbers differ in one bit. This is bit 0 in round 1, bit 1 in round 2 and bit 2 in round 3.

| Entry | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
|---|---|---|---|---|---|---|---|---|
| Values | $1$ | $1$ | $1$ | $-1$ | $1$ | $-1$ | $-1$ | $-1$ |
| Round 1 | $2$ | $0$ | $0$ | $2$ | $0$ | $2$ | $-2$ | $0$ |
| Round 2 | $2$ | $2$ | $2$ | $-2$ | $-2$ | $2$ | $2$ | $2$ |
| Round 3 | $0$ | $4$ | $4$ | $0$ | $4$ | $0$ | $0$ | $-4$ |

For example, round 1 takes the pair $(1, -1)$ at the entries $2$ and $3$ to $(0, 2)$. After round 3, entry $s$ holds $8 \hat{f}(S)$ for the set $S$ with the number $s$. The entries $1$, $2$ and $4$ are the sets $\{1\}$, $\{2\}$ and $\{3\}$, with $\frac{4}{8}$, and the entry $7$ is $\{1, 2, 3\}$, with $-\frac{4}{8}$. This is @eq:wcub-maj3 again, after $3 \cdot 8 = 24$ operations. @fig:wcub-butterfly draws the three rounds.
:::

::: figure fig:wcub-butterfly {fig=d9-wcub-butterfly width=0.95}
The fast transform of @ex:wcub-transform-majority as a network. Each column holds the eight entries after a round, and two level lines and two crossing lines join each pair: the upper entry becomes $a + b$ and the lower entry $a - b$. The pairs of round $j$ differ in bit $j - 1$. The small numbers on the left are the numbers of the entries, and the last column holds $8 \hat{f}(S)$.
:::

## The uncertainty principle

The *support* of $f$ is the set $\operatorname{supp} f$ of the points where $f$ is not $0$. The support of $\hat{f}$ is the set $\operatorname{supp} \hat{f}$ of the sets $S$ with $\hat{f}(S) \ne 0$. A character has one set in the support of its coefficients and all $2^n$ points in the support of its values. The indicator of one point has the opposite shape: one point, and by @eq:wcub-point all $2^n$ sets. The next theorem says that the product of the two sizes is never smaller than $2^n$.

::: theorem thm:wcub-uncertainty (Uncertainty principle on the cube) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$ be a function that is not $0$. Then

$$ |\operatorname{supp} f| \cdot |\operatorname{supp} \hat{f}| \ge 2^n . $$
:::

This inequality is the **uncertainty principle on the cube**. It is a discrete form of a law of the Fourier transform on the line: a function and its transform cannot both live on small sets.

::: proof
Let $M = \max_x |f(x)|$. Since $f \ne 0$, we have $M > 0$. We bound $M$ from above with the coefficients, and $\lVert f \rVert_2$ from above with $M$.

At a point $x$ with $|f(x)| = M$, @thm:wcub-expansion and $|\chi_S(x)| = 1$ give

$$ M = \Big| \sum_{S \in \operatorname{supp} \hat{f}} \hat{f}(S) \chi_S(x) \Big| \le \sum_{S \in \operatorname{supp} \hat{f}} |\hat{f}(S)| \le |\operatorname{supp} \hat{f}|^{1/2} \Big( \sum_S \hat{f}(S)^2 \Big)^{1/2} = |\operatorname{supp} \hat{f}|^{1/2} \, \lVert f \rVert_2 . $$

The second inequality is the inequality of Cauchy and Schwarz for the two lists $(|\hat{f}(S)|)$ and $(1)$ over the support, and the last step is @thm:wcub-parseval. Next, $f^2$ is $0$ outside the support of $f$ and at most $M^2$ on it, so

$$ \lVert f \rVert_2^2 = 2^{-n} \sum_{x \in \operatorname{supp} f} f(x)^2 \le \frac{|\operatorname{supp} f|}{2^n} \, M^2 . $$

Square the first bound and insert the second: $M^2 \le |\operatorname{supp} \hat{f}| \cdot |\operatorname{supp} f| \cdot 2^{-n} M^2$. Divide by $M^2 > 0$.
:::

## When equality holds

A *subcube* is a set of the form $C = \{x : x_i = a_i \text{ for } i \in I\}$, with $I \subseteq [n]$ and fixed signs $a_i$. It has $2^{n - |I|}$ points. Its indicator is the product of the indicators of the conditions $x_i = a_i$:

$$ 1_C(x) = \prod_{i \in I} \frac{1 + a_i x_i}{2} = 2^{-|I|} \sum_{S \subseteq I} \Big( \prod_{i \in S} a_i \Big) \chi_S(x) . $$

So $\operatorname{supp} \widehat{1_C}$ is the set of all $2^{|I|}$ subsets of $I$, and $|\operatorname{supp} 1_C| \cdot |\operatorname{supp} \widehat{1_C}| = 2^{n - |I|} \cdot 2^{|I|} = 2^n$. Each subcube reaches equality.

A character times the indicator of a subcube reaches equality too. The product $\chi_T 1_C$ has the same support as $1_C$, and its coefficients are those of $1_C$ moved from $S$ to $S \triangle T$. @sec:wcub-group shows that the indicator of each subspace reaches equality, once we see the cube as a group. The exercises find all the cases of equality.

The theorem says nothing about a Boolean function, whose support is the whole cube. But a function that is $0$ on most of the cube must have many nonzero coefficients.

::: check chk:wcub-transform

1. How many additions and subtractions does the fast transform make for $n = 10$? How many additions does the formula $\sum_x f(x) \chi_S(x)$ need, if each of the $2^{10}$ sums is computed by itself?
2. Apply the two rounds of the fast transform to the values of $\mathrm{AND}_2$, in the order of the points $0$, $1$, $2$, $3$. Compare with @ex:wcub-and-two.
3. Let $C = \{x \in \{-1, 1\}^4 : x_1 = 1, x_2 = -1\}$. Find $|\operatorname{supp} 1_C|$ and $|\operatorname{supp} \widehat{1_C}|$.
:::
