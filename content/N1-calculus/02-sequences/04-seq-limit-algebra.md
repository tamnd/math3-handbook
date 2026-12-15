---
title: The algebra of limits
---

Proving every limit from the definition is slow. The rules of this section build new limits from known ones, so that $\varepsilon$ and $N$ appear once, in the proofs of the rules.

::: theorem thm:limit-algebra (The algebra of limits)
Let $a_n \to a$ and $b_n \to b$, and let $c \in \mathbb{R}$. Then

1. $a_n + b_n \to a + b$;
2. $c\, a_n \to c\, a$;
3. $a_n b_n \to a b$;
4. if $b \neq 0$ and $b_n \neq 0$ for all $n$, then $a_n / b_n \to a / b$.
:::

::: proof
1. Let $\varepsilon > 0$. Choose $N_1$ with $\lvert a_n - a \rvert < \varepsilon/2$ for $n \ge N_1$, and $N_2$ with $\lvert b_n - b \rvert < \varepsilon/2$ for $n \ge N_2$. For $n \ge \max(N_1, N_2)$,
$$ \lvert (a_n + b_n) - (a + b) \rvert \le \lvert a_n - a \rvert + \lvert b_n - b \rvert < \varepsilon . $$

2. If $c = 0$ the sequence is constant 0. Otherwise choose $N$ with $\lvert a_n - a \rvert < \varepsilon / \lvert c \rvert$ for $n \ge N$; then $\lvert c a_n - c a \rvert = \lvert c \rvert \lvert a_n - a \rvert < \varepsilon$.

3. Write
$$ a_n b_n - a b = a_n (b_n - b) + b (a_n - a) . $$ {#eq:seq-product-split}
By @prop:convergent-bounded some $M > 0$ has $\lvert a_n \rvert \le M$ for all $n$. Let $\varepsilon > 0$. Choose $N_1$ with $\lvert b_n - b \rvert < \varepsilon / (2M)$ for $n \ge N_1$, and $N_2$ with $\lvert a_n - a \rvert < \varepsilon / (2 \lvert b \rvert + 1)$ for $n \ge N_2$. For $n \ge \max(N_1, N_2)$,
$$ \lvert a_n b_n - a b \rvert \le M \lvert b_n - b \rvert + \lvert b \rvert \lvert a_n - a \rvert < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon . $$

4. By part 3 it is enough to show $1/b_n \to 1/b$. Take $\varepsilon = \lvert b \rvert / 2$ in the definition: some $N_1$ gives $\lvert b_n - b \rvert < \lvert b \rvert / 2$ for $n \ge N_1$, and then $\lvert b_n \rvert \ge \lvert b \rvert - \lvert b - b_n \rvert > \lvert b \rvert / 2$. For these $n$,
$$ \left\lvert \frac{1}{b_n} - \frac{1}{b} \right\rvert = \frac{\lvert b - b_n \rvert}{\lvert b_n \rvert \lvert b \rvert} < \frac{2}{\lvert b \rvert^2} \lvert b_n - b \rvert . $$
Given $\varepsilon > 0$, choose $N_2$ with $\lvert b_n - b \rvert < \varepsilon \lvert b \rvert^2 / 2$ for $n \ge N_2$. For $n \ge \max(N_1, N_2)$ the left side is less than $\varepsilon$.
:::

::: lean thm:limit-algebra
:::

The proof of part 3 splits the error of the product into two pieces, each a bounded factor times a small one. @fig:seq-limit-product draws @eq:seq-product-split as areas.

::: figure fig:seq-limit-product {fig=n1-limit-product width=0.62}
The split @eq:seq-product-split as areas, for $a = 2$, $b = 1.5$, $a_n = 2.3$, $b_n = 1.7$. The difference $a_n b_n - a b = 0.91$ is the strip $a_n (b_n - b) = 0.46$ along the top plus the strip $b (a_n - a) = 0.45$ on the right. When $a_n$ is near $a$ and $b_n$ near $b$, both strips are thin.
:::

By induction on $k$, part 3 gives $a_n^k \to a^k$ for each $k \ge 1$. With parts 1 and 2, $p(a_n) \to p(a)$ for each polynomial $p$, and with part 4 the same holds for quotients of polynomials whose denominator is not 0 at $a$.

::: example ex:seq-rational-limit (A quotient of polynomials in $n$)
Let $a_n = (3n^2 + n)/(n^2 + 5)$. Neither the numerator nor the denominator converges, so part 4 does not apply as it stands. Divide both by $n^2$:
$$ a_n = \frac{3 + 1/n}{1 + 5/n^2} . $$
Now $1/n \to 0$, so $1/n^2 = (1/n)(1/n) \to 0$ by part 3, the numerator tends to 3 and the denominator to $1 \neq 0$. By part 4, $a_n \to 3$. The terms show it: $a_{10} = 310/105 \approx 2.952$ and $a_{100} = 30100/10005 \approx 3.0085$.
:::

The same trick works for each quotient of polynomials in $n$: divide by the largest power of $n$ in the denominator. The limit is the quotient of the leading coefficients when the degrees are equal, and 0 when the numerator has the smaller degree.

::: pitfall pit:seq-algebra-needs-limits
The rules need the limits to exist. The sequences $a_n = (-1)^n$ and $b_n = -(-1)^n$ both diverge, but $a_n + b_n = 0$ converges; so you cannot read convergence of $a_n$ back from convergence of a sum. The rules say nothing when a sequence is unbounded: $n \cdot (1/n) = 1$, $n \cdot (1/n^2) \to 0$ and $n^2 \cdot (1/n) = n$ diverges, so a "product of $\infty$ and 0" has no fixed value. Part 4 needs $b \neq 0$: with $a_n = 1/n$ and $b_n = 1/n^2$ both limits are 0, and $a_n/b_n = n$ diverges.
:::

::: check chk:seq-limit-algebra
1. Find $\lim (2n^3 - n)/(5n^3 + 4n^2 + 1)$ and $\lim (n + 7)/(n^2 - 3)$.
2. Let $a_n \to 2$ with $a_n > 0$ for all $n$. Find the limit of $(a_n^2 + 1)/(a_n + 1)$, and name the parts of @thm:limit-algebra that you use.
3. Find sequences $a_n$ and $b_n$ that diverge while $a_n b_n \to 1$.
:::
