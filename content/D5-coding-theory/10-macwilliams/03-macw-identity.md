---
title: The MacWilliams identity
---

The simplex code of length 7 has the weight enumerator $x^7 + 7x^3y^4$, and its dual, the Hamming code, has $x^7 + 7x^4y^3 + 7x^3y^4 + y^7$. By the next theorem the first polynomial determines the second one.

::: theorem thm:macw-identity (MacWilliams identity)
Let $C$ be a linear code of length $n$ over $\mathbb{F}_q$. Then
$$ W_{C^{\perp}}(x, y) = \frac{1}{|C|} \, W_C\bigl( x + (q - 1)y, \; x - y \bigr) . $$ {#eq:macw-identity}
This is the **MacWilliams identity**.
:::

::: proof
Let $\chi$ be a nontrivial additive character of $\mathbb{F}_q$, and put $f(v) = x^{n - \operatorname{wt}(v)} y^{\operatorname{wt}(v)}$ for $v \in \mathbb{F}_q^n$. We compute
$$ S = \sum_{u \in C} \sum_{v \in \mathbb{F}_q^n} \chi(u \cdot v) \, f(v) $$ {#eq:macw-double-sum}
in two ways. First sum over $u$. By @prop:macw-code-sum only the words $v \in C^{\perp}$ remain, each with the factor $|C|$. So $S = |C| \, W_{C^{\perp}}(x, y)$.

Now fix $u$ and sum over $v$. Let $g(0) = x$ and $g(b) = y$ for $b \ne 0$. Then $f(v) = \prod_j g(v_j)$ and $\chi(u \cdot v) = \prod_j \chi(u_j v_j)$, so
$$ \sum_{v \in \mathbb{F}_q^n} \chi(u \cdot v) f(v) = \prod_{j=1}^{n} \Bigl( \sum_{b \in \mathbb{F}_q} \chi(u_j b) \, g(b) \Bigr) = \bigl( x + (q - 1)y \bigr)^{n - \operatorname{wt}(u)} (x - y)^{\operatorname{wt}(u)} . $$ {#eq:macw-word-transform}
Here the factor is $x + (q - 1)y$ if $u_j = 0$. If $u_j \ne 0$, then $u_j b$ runs through $\mathbb{F}_q$ with $b$. By @prop:macw-character-sum the values $\chi(u_j b)$ with $b \ne 0$ have the sum $-1$, and the factor is $x - y$. The sum over $u \in C$ is $W_C(x + (q - 1)y, x - y)$.
:::

::: lean thm:macw-identity
:::

For $C = \{0\}$ the formula gives $(x + (q - 1)y)^n$, the weight enumerator of the whole space. The substitution applied twice gives $(qx, qy)$, and $W_C(qx, qy) = q^n W_C(x, y)$. This agrees with $(C^{\perp})^{\perp} = C$ and $|C| \, |C^{\perp}| = q^n$.

::: example ex:macw-hamming (The Hamming codes)
Every nonzero word of the simplex code of dimension $r$ over $\mathbb{F}_q$ has weight $q^{r-1}$ (@thm:hgol-simplex-weights). So the weight enumerator of $\operatorname{Ham}(r, q)$ is
$$ \frac{1}{q^r} \Bigl[ \bigl( x + (q-1)y \bigr)^n + (q^r - 1) \bigl( x + (q-1)y \bigr)^{n - q^{r-1}} (x - y)^{q^{r-1}} \Bigr] . $$ {#eq:macw-hamming}
For $q = 2$ and $r = 3$, put $x = 1$. The coefficient of $y^3$ in $(1 + y)^7$ is 35, and in $(1 + y)^3 (1 - y)^4 = (1 - y^2)^3 (1 - y)$ it is 3. So $A_3 = (35 + 7 \cdot 3)/8 = 7$. @fig:macw-dual-pair shows the case $r = 4$. For $r = 7$ we find $A_3 = 2667$ without a list of the $2^{120}$ words.
:::

::: figure fig:macw-dual-pair {fig=d5-macw-dual-pair width=1}
Left: the simplex code of length 15 has 15 words of weight 8 and the word 0. Right: its dual, the Hamming code $[15, 11, 3]$, has 2048 words.
:::

## The weights of the Golay codes

For a self-dual code the identity is a condition on $W_C$ itself. For the extended Golay codes it leaves one possibility, which Sections 3.5 and 3.6 found by a computer.

::: proposition prop:macw-golay-weights (The weights of the extended Golay codes)
The nonzero numbers of the weight distributions are as follows.

1. For $\mathcal{G}_{24}$: $A_0 = A_{24} = 1$, $A_8 = A_{16} = 759$ and $A_{12} = 2576$.
2. For $\mathcal{G}_{12}$: $A_0 = 1$, $A_6 = 264$, $A_9 = 440$ and $A_{12} = 24$.
:::

::: proof
1. By @thm:hgol-golay24 the code is self-dual, and its weights are among $0, 8, 12, 16, 24$. All weights are even, so the word $11\dots1$ is orthogonal to all codewords, and it lies in $\mathcal{G}_{24}$. Adding it maps the words of weight $i$ to those of weight $24 - i$. So $A_{24} = 1$, and with $a = A_8 = A_{16}$ we have $A_{12} = 4094 - 2a$. Put $x = 1$ in the identity, and compare the coefficients of $y^2$. In $(1 + y)^{24-i} (1 - y)^i$ this coefficient is $\frac{1}{2}((24 - 2i)^2 - 24)$, that is $276, 20, -12, 20, 276$ for $i = 0, 8, 12, 16, 24$. The code has no word of weight 2. So $0 = 2 \cdot 276 + 2 \cdot 20a - 12(4094 - 2a) = 64a - 48576$, and $a = 759$.

2. By @prop:hgol-ternary-self-dual and @thm:hgol-ternary-perfect the code is self-dual, with weights among $0, 6, 9, 12$. It has $3^6 = 729$ words and no words of weight 1 or 2. The coefficients of $y$ and $y^2$ in $(1 + 2y)^{12-i} (1 - y)^i$ are $24, 6, -3, -12$ and $264, 3, -6, 66$ for $i = 0, 6, 9, 12$. So
$$ \begin{aligned} A_6 + A_9 + A_{12} &= 728 , \\ 24 + 6A_6 - 3A_9 - 12A_{12} &= 0 , \\ 264 + 3A_6 - 6A_9 + 66A_{12} &= 0 . \end{aligned} $$ {#eq:macw-g12}
The determinant of this system is $-729$, so it has one solution, and the numbers above solve it.
:::

::: lean prop:macw-golay-weights
:::

@exr:macw-golay-punctured finds the weights of $\mathcal{G}_{23}$ and $\mathcal{G}_{11}$ in the same way.

::: check chk:macw-identity
1. Let $C$ be the binary repetition code of length $n$. What does the identity say about $C^{\perp}$, and which code is it?
2. A binary linear code $C$ has $W_C = x^4 + 2x^2y^2 + y^4$. Compute $W_{C^{\perp}}$. Must $C$ be self-dual?
3. Where does the proof of @thm:macw-identity use that $C$ is linear?
:::
