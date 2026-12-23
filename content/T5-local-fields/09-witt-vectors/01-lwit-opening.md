---
title: What is the carry?
---

Let $K$ be complete for a discrete valuation, of characteristic $0$, with a [[perfect-field|perfect]] residue field $k$ of characteristic $p$. In this section we also assume that $p$ is a uniformizer, as in $\mathbb{Q}_p$. By @eq:lcdv-teichmuller-digits each $x \in \mathcal{O}_K$ is a series $\sum [a_i]p^i$ with exactly one sequence of $a_i \in k$. The product of two digits is a digit, since $[a][b] = [ab]$. The sum of two digits is
$$ [a] + [b] = [a + b] + p[c] + p^2[d] + \cdots $$ {#eq:lwit-first-carry}
with $c, d, \ldots \in k$. What is $c$?

::: proposition prop:lwit-carry (The first carry) {lean="none: the statement uses the first carry of the opening, which this library has not stated yet"}
Let $\alpha, \beta \in k$ be the $p$-th roots of $a$ and $b$. Then the element $c$ in @eq:lwit-first-carry is
$$ c = - \sum_{i = 1}^{p - 1} \frac1p\binom pi\, \alpha^i\beta^{p - i} . $$ {#eq:lwit-carry}
:::

::: proof
The numbers $\frac1p\binom pi$ with $1 \leq i \leq p - 1$ are integers. The elements $[\alpha + \beta]$ and $[\alpha] + [\beta]$ are congruent modulo $p$. By @lem:lcdv-congruence their $p$-th powers are congruent modulo $p^2$. Hence
$$ [a + b] = [\alpha + \beta]^p \equiv ([\alpha] + [\beta])^p = [a] + [b] + p\sum_{i = 1}^{p - 1} \frac1p\binom pi\, [\alpha]^i[\beta]^{p - i} \pmod{p^2} . $$
We subtract, divide by $p$ and reduce modulo $p$.
:::

For $p = 2$ the formula says $c = -\alpha\beta = \alpha\beta$, the square root of $ab$. For $p = 3$ it says $c = -(\alpha^2\beta + \alpha\beta^2)$ with the cube roots $\alpha$ and $\beta$.

::: example ex:lwit-first-carries (Three carries)
In $\mathbb{Z}_3$ take $a = b = 2$. Each element of $\mathbb{F}_3$ is its own cube root, so $c = -(8 + 8) = -16$, and this is $2$ in $\mathbb{F}_3$. This is the first carry in the right part of @fig:lwit-opening: $-2 = 1 + 3 \cdot (-1)$.

In $\mathbb{Z}_5$ take $a = b = 1$. The sum in @eq:lwit-carry is $\frac15(2^5 - 2) = 6$, so $c = -6 = 4$. Indeed $2 = [2] + [4]5 + \cdots$ by @ex:lcdv-digits-of-two.

Let $\omega$ be a root of $x^2 + x + 1$ and $\mathcal{O} = \mathbb{Z}_2[\omega]$, with the residue field $\mathbb{F}_4$. We also write $\omega$ for its class. Since $\omega^3 = 1$, we have $[\omega] = \omega$ and $[\omega^2] = \omega^2$. Take $a = 1$ and $b = \omega$. The square roots are $\alpha = 1$ and $\beta = \omega^2$, so $c = \omega^2$. As a test, $1 + \omega = -\omega^2$ in $\mathcal{O}$, and $-\omega^2 - [\omega^2] = -2\omega^2 = 2(1 + \omega)$ has the class $1 + \omega = \omega^2$ after division by $2$.
:::

@fig:lwit-carry has the values of $c$ for all pairs in $\mathbb{F}_5$. The ordinary carry for the digits $0, \dots, 4$ would have only the values $0$ and $1$.

::: figure fig:lwit-carry {fig=t5-lwit-carry width=0.7}
The first carry $c$ of $[a] + [b]$ in $\mathbb{Z}_5$, for the row $a$ and the column $b$ in $\mathbb{F}_5$. The table is symmetric. The carry is $0$ if $a = 0$, $b = 0$ or $a + b = 0$. It is $4$ for $(1, 1), (1, 3)$, it is $3$ for $(1, 2), (2, 2)$, it is $2$ for $(3, 3), (3, 4)$, and it is $1$ for $(2, 4), (4, 4)$.
:::

The roots in @eq:lwit-carry are a sign that we use the wrong coordinates. The $p$-th power of $c$ is
$$ c^p = - \sum_{i = 1}^{p - 1} \frac1p\binom pi\, a^ib^{p - i} , $$ {#eq:lwit-carry-power}
since the integers $\frac1p\binom pi$ are fixed by the Frobenius map in $k$. This has no roots. So let us describe $x = \sum [a_i]p^i$ by the sequence $x_i = a_i^{p^i}$ in place of the $a_i$. Then
$$ x = [x_0] + [x_1^{1/p}]p + [x_2^{1/p^2}]p^2 + \cdots $$ {#eq:lwit-coordinates}

How do we find the rule for all coordinates of a sum? Fix $n$, and let $y_i = x_i^{1/p^n} \in k$. Then $x_i^{1/p^i} = y_i^{p^{n - i}}$, and
$$ x \equiv \sum_{i = 0}^{n} p^i\,[y_i]^{p^{n - i}} \pmod{p^{n + 1}} . $$ {#eq:lwit-why-ghost}
Here the lift $[y_i]$ may be replaced by any other lift of $y_i$. This follows from @lem:lcdv-congruence: the power $p^{n - i}$ improves a congruence modulo $p$ to one modulo $p^{n - i + 1}$, and the factor $p^i$ does the rest. So the class of $x$ modulo $p^{n + 1}$ is the value of the fixed polynomial $\sum p^iX_i^{p^{n - i}}$ at any lifts of the $y_i$. These polynomials are the subject of the next section. In them the elements $x$ add and multiply as numbers do, and this will force the rule for the coordinates.

::: check chk:lwit-opening
1. Compute the carry $c$ for $[3] + [3]$ in $\mathbb{Z}_5$ from @eq:lwit-carry, and compare with @fig:lwit-carry.
2. Show from @eq:lwit-carry that $c = 0$ for $b = -a$ if $p$ is odd. What happens for $p = 2$?
3. In $\mathbb{Z}_3$ the digits are $-1, 0, 1$. Write $7$ and $10$ with them, and add.
:::
