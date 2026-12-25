---
title: Pairs of roots
---

The integrality axiom looks weak. For two roots it leaves only seven angles.

## Seven angles

Let $\alpha, \beta \in \Phi$ with the angle $\theta$ between them. By the definition of the angle, $(\alpha, \beta)^2 = (\alpha, \alpha)(\beta, \beta)\cos^2\theta$. So
$$ \langle\alpha, \beta\rangle\langle\beta, \alpha\rangle = \frac{4(\alpha, \beta)^2}{(\alpha, \alpha)(\beta, \beta)} = 4\cos^2\theta . $$ {#eq:rsys-four-cos}

::: proposition prop:rsys-pairs (Angles and lengths of two roots)
Let $\alpha$ and $\beta$ be roots of a root system with $\beta \neq \pm\alpha$ and $(\alpha, \alpha) \leq (\beta, \beta)$. Then $\langle\alpha, \beta\rangle\langle\beta, \alpha\rangle \in \{0, 1, 2, 3\}$, and the pair is in one row of the table.

| $\langle\alpha, \beta\rangle$ | $\langle\beta, \alpha\rangle$ | Angle $\theta$ | $(\beta, \beta)/(\alpha, \alpha)$ |
| --- | --- | --- | --- |
| $0$ | $0$ | $90^\circ$ | not determined |
| $1$ | $1$ | $60^\circ$ | $1$ |
| $-1$ | $-1$ | $120^\circ$ | $1$ |
| $1$ | $2$ | $45^\circ$ | $2$ |
| $-1$ | $-2$ | $135^\circ$ | $2$ |
| $1$ | $3$ | $30^\circ$ | $3$ |
| $-1$ | $-3$ | $150^\circ$ | $3$ |
:::

::: proof
By (R4) both factors in @eq:rsys-four-cos are integers. By (R2) the roots are not proportional, so $\cos^2\theta < 1$. So the product is an integer from $0$ to $3$.

Suppose first that $(\alpha, \beta) = 0$. Then both integers are $0$ and $\theta = 90^\circ$. The integers say nothing about the lengths.

Suppose now that $(\alpha, \beta) \neq 0$. Then the two integers are not $0$, and both have the sign of $(\alpha, \beta)$. Their quotient is
$$ \frac{\langle\beta, \alpha\rangle}{\langle\alpha, \beta\rangle} = \frac{(\beta, \beta)}{(\alpha, \alpha)} \geq 1 . $$ {#eq:rsys-length-ratio}
So $\langle\alpha, \beta\rangle$ is the factor of smaller absolute value. The product is $p \in \{1, 2, 3\}$. These numbers have only the factorization $1 \cdot p$ into positive integers. So $\langle\alpha, \beta\rangle = \pm1$ and $\langle\beta, \alpha\rangle = \pm p$ with the same sign, and the ratio is $p$. From $\cos\theta = \pm\tfrac12\sqrt p$ we get the angles $60^\circ$, $45^\circ$, $30^\circ$ for the sign $+$ and $120^\circ$, $135^\circ$, $150^\circ$ for the sign $-$.
:::

::: lean prop:rsys-pairs
:::

@fig:rsys-angles draws the seven rows. For orthogonal roots each ratio of lengths needs its own look. In $A_1 \times A_1$ it can be any positive number. In $B_2$ two orthogonal roots have equal lengths. Now take the root system of $\mathfrak{so}_7$, with the roots $\pm\varepsilon_i$ and $\pm\varepsilon_i \pm \varepsilon_j$ in $\mathbb{R}^3$ (called $B_3$ in Section 7.9). There the roots $\varepsilon_1$ and $\varepsilon_2 + \varepsilon_3$ are orthogonal with the ratio $\sqrt2$ of the lengths.

::: figure fig:rsys-angles {fig=a9-rsys-angles width=1}
The seven positions of two roots, with $\alpha$ not longer than $\beta$. Under each pair stand the angle and the ratio of the length of $\beta$ to the length of $\alpha$. For the right angle the ratio is not determined.
:::

## Sums and differences

::: corollary cor:rsys-difference (Differences and sums of roots)
Let $\alpha, \beta \in \Phi$ with $\beta \neq \pm\alpha$.

1. If $(\alpha, \beta) > 0$, then $\alpha - \beta \in \Phi$.
2. If $(\alpha, \beta) < 0$, then $\alpha + \beta \in \Phi$.
:::

::: proof
1. The product of the positive integers $\langle\alpha, \beta\rangle$ and $\langle\beta, \alpha\rangle$ is at most $3$, so one of them is $1$. If $\langle\alpha, \beta\rangle = 1$, then $s_\beta(\alpha) = \alpha - \beta$ is a root by (R3). If $\langle\beta, \alpha\rangle = 1$, then $s_\alpha(\beta) = \beta - \alpha$ is a root, and so is its negative.

2. Apply part 1 to $\alpha$ and $-\beta$.
:::

::: lean cor:rsys-difference
:::

The converse of part 1 is false. In $B_2$ the roots $\varepsilon_1$ and $\varepsilon_2$ are orthogonal, and both $\varepsilon_1 - \varepsilon_2$ and $\varepsilon_1 + \varepsilon_2$ are roots.

In Chapter 6 the representations of $\mathfrak{sl}_2$ showed that root strings have no gaps. Now we get this from the axioms.

::: proposition prop:rsys-strings (Root strings in a root system)
Let $\alpha, \beta \in \Phi$ with $\beta \neq \pm\alpha$. The integers $i$ with $\beta + i\alpha \in \Phi$ are those with $-r \leq i \leq q$, for some integers $r, q \geq 0$ with $r - q = \langle\beta, \alpha\rangle$. The string has $r + q + 1 \leq 4$ roots.
:::

::: proof
No vector $\beta + i\alpha$ is a multiple of $\alpha$. Let $q$ and $-r$ be the largest and the smallest $i$ with $\beta + i\alpha \in \Phi$. They exist since $\Phi$ is finite, and $-r \leq 0 \leq q$ since $\beta$ is a root. Suppose that some number between them is missing. Then there are integers $a < b$ with $\beta + a\alpha$ and $\beta + b\alpha$ in $\Phi$, and with $\beta + (a + 1)\alpha$ and $\beta + (b - 1)\alpha$ not in $\Phi$. By @cor:rsys-difference, $(\beta + a\alpha, \alpha) \geq 0$ and $(\beta + b\alpha, \alpha) \leq 0$. But $(\beta + b\alpha, \alpha) - (\beta + a\alpha, \alpha) = (b - a)(\alpha, \alpha) > 0$, a contradiction.

The reflection $s_\alpha$ sends $\beta + i\alpha$ to $\beta - (\langle\beta, \alpha\rangle + i)\alpha$. It maps the string to itself and reverses the order, so it sends the end $i = q$ to the end $i = -r$. This gives $\langle\beta, \alpha\rangle + q = r$. For the length, let $\gamma = \beta - r\alpha$ be the first root of the string. The string of $\gamma$ is the same set and starts at $\gamma$, so $\langle\gamma, \alpha\rangle = 0 - (r + q)$. By @prop:rsys-pairs this integer is at least $-3$.
:::

::: lean prop:rsys-strings
:::

The value $3$ occurs in $G_2$, and @fig:rtsp-g2-strings shows a string of four roots.

::: example ex:rsys-strings-only (Reading roots from integers)
Let $\alpha$ and $\beta$ be roots with $\langle\alpha, \beta\rangle = -1$ and $\langle\beta, \alpha\rangle = -2$. The table gives $\theta = 135^\circ$, and $\beta$ is longer by the factor $\sqrt2$. In the string of $\beta$ along $\alpha$, $r - q = -2$ and $r + q \leq 3$. So $(r, q)$ is $(0, 2)$, since $r = 1$ would need $q = 3$. So $\beta + \alpha$ and $\beta + 2\alpha$ are roots, and $\beta - \alpha$ is not.
:::

::: check chk:rsys-pairs
1. Two roots have $\langle\alpha, \beta\rangle = 1$ and $\langle\beta, \alpha\rangle = 3$. Find four roots other than $\pm\alpha$ and $\pm\beta$.
2. Can a root system contain two roots with the ratio $\sqrt5$ of lengths and an angle different from $90^\circ$?
3. Let $\alpha$ and $\beta$ be roots with $\alpha + \beta \in \Phi$ and $\alpha - \beta \notin \Phi$. What is the sign of $(\alpha, \beta)$?
:::
