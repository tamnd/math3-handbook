---
title: The principal specialization
---

Put $e^{-\alpha_i} = q$ for every $i$. The character becomes a power series in one variable, and the formula turns it into a product over the roots of the transpose matrix.

## Specializing a character

For $\beta = \sum_i k_i \alpha_i \in Q_+$ the height is $\operatorname{ht}\beta = \sum_i k_i$. Each height is reached by finitely many $\beta$. So for each family $(c_\beta)_{\beta \in Q_+}$ of integers we can put
$$ F\Big(\sum_{\beta \in Q_+} c_\beta e^{-\beta}\Big) = \sum_{\beta \in Q_+} c_\beta\, q^{\operatorname{ht}\beta} . $$
The coefficient of $q^k$ is the sum of the $c_\beta$ with $\operatorname{ht}\beta = k$, and this is a finite sum. So $F$ is defined on every such series, although infinitely many $\beta$ occur. Heights add, and a coefficient of a product is a finite sum (@sec:wkch-algebra), so $F$ is a ring homomorphism to $\mathbb{Z}[\![q]\!]$. For $\Lambda \in P_+$ the **principal specialization** of $\operatorname{ch} L(\Lambda)$ is
$$ F_\Lambda(q) = F\big(e^{-\Lambda} \operatorname{ch} L(\Lambda)\big) = \sum_{k \ge 0} \Big( \sum_{\operatorname{ht}\beta = k} \dim L(\Lambda)_{\Lambda - \beta} \Big) q^k . $$
The coefficient of $q^k$ is the dimension of the sum of the weight spaces of depth $k$. @fig:wkch-principal shows these sums for $\widehat{\mathfrak{sl}}_2$ and $\Lambda_0$.

::: figure fig:wkch-principal {fig=a20-wkch-principal width=0.6}
The dimensions of the weight spaces $L(\Lambda_0)_{\Lambda_0 - a\alpha_0 - b\alpha_1}$ of $\widehat{\mathfrak{sl}}_2$, at the points $(a, b)$. The drawn lines separate the diagonals $a + b = k$. The coloured number at the lower end of each diagonal is the sum of the dimensions on it, and this sum is the coefficient of $q^k$ in $F_{\Lambda_0}$: $1, 1, 1, 2, 2, 3, 4, 5, 6$ for $k \le 8$.
:::

## The transpose matrix

The matrix $A^T$ has the realization $(\mathfrak{h}^*, \Pi^\vee, \Pi)$: its simple roots are the $\alpha_i^\vee \in \mathfrak{h} = (\mathfrak{h}^*)^*$, and its simple coroots are the $\alpha_i$. The entries agree, since $\langle \alpha_j^\vee, \alpha_i \rangle = a_{ji}$. Let $\Delta^\vee_+$ be the set of positive roots of $\mathfrak{g}(A^T)$, with the multiplicities $\operatorname{mult}\gamma$. If $A = DB$ as in @def:gcmx-symmetrizable, then $A^T = D^{-1}(DBD)$, so $A^T$ is symmetrizable too.

The simple reflections of $A^T$ act on $\mathfrak{h}$ by $s_i(h) = h - \langle \alpha_i, h \rangle \alpha_i^\vee$. So $\langle r_i\lambda, h \rangle = \langle \lambda, s_i h \rangle$ for $\lambda \in \mathfrak{h}^*$ and $h \in \mathfrak{h}$. Hence $w \mapsto w^\vee$, the map with $\langle w\lambda, h \rangle = \langle \lambda, (w^\vee)^{-1} h \rangle$, is an isomorphism from $W$ onto the Weyl group of $A^T$. It sends the generators $r_i$ to the generators $s_i$, so it keeps lengths, and $\varepsilon(w^\vee) = \varepsilon(w)$.

Choose $\rho^\vee \in \mathfrak{h}$ with $\langle \alpha_i, \rho^\vee \rangle = 1$ for all $i$. It is a Weyl vector of $A^T$, and $\operatorname{ht}\beta = \langle \beta, \rho^\vee \rangle$ for $\beta \in Q$.

::: proposition prop:wkch-principal (Principal specialization) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Let $A$ be symmetrizable and $\Lambda \in P_+$. Then
$$ F_\Lambda(q) = \prod_{\gamma \in \Delta^\vee_+} \left( \frac{1 - q^{\langle \Lambda + \rho, \gamma \rangle}}{1 - q^{\langle \rho, \gamma \rangle}} \right)^{\operatorname{mult}\gamma} . $$ {#eq:wkch-principal}
:::

::: proof
*Finiteness.* Write $\gamma = \sum_i k_i \alpha_i^\vee$. Then $\langle \rho, \gamma \rangle = \sum_i k_i$, the height of $\gamma$, and $\langle \Lambda + \rho, \gamma \rangle = \sum_i k_i (m_i + 1) \ge \langle \rho, \gamma \rangle$ with $m_i = \langle \Lambda, \alpha_i^\vee \rangle \ge 0$. There are finitely many $\gamma$ of each height, so the product is defined in $\mathbb{Z}[\![q]\!]$.

*A sum over $W$.* For $\lambda = \Lambda + \rho$ apply $F$ to $e^{-\lambda}\sum_w \varepsilon(w) e^{w\lambda}$. The term of $w$ becomes
$$ q^{\langle \lambda - w\lambda, \rho^\vee \rangle} = q^{\langle \lambda, \rho^\vee - (w^\vee)^{-1}\rho^\vee \rangle} . $$
Now use @thm:wkch-denominator for $A^T$, in the variables $e^{-\alpha_i^\vee}$. The map $e^{-\alpha_i^\vee} \mapsto q^{\langle \lambda, \alpha_i^\vee \rangle}$ is a ring homomorphism to $\mathbb{Z}[\![q]\!]$, since all $\langle \lambda, \alpha_i^\vee \rangle = m_i + 1$ are positive. As in the first step, each power of $q$ comes from finitely many $\gamma$. It sends $e^{-\gamma}$ to $q^{\langle \lambda, \gamma \rangle}$. So
$$ \sum_{w \in W} \varepsilon(w)\, q^{\langle \lambda, \rho^\vee - (w^\vee)^{-1}\rho^\vee \rangle} = \prod_{\gamma \in \Delta^\vee_+} \big(1 - q^{\langle \lambda, \gamma \rangle}\big)^{\operatorname{mult}\gamma} . $$

*End.* Multiply @eq:wkch-character-formula by $e^{-\lambda}$. This gives $\big(e^{-\Lambda}\operatorname{ch} L(\Lambda)\big) \cdot R = e^{-\lambda} \sum_w \varepsilon(w) e^{w\lambda}$. Apply $F$. The right side gives the product above. The factor $R$ is the case $\Lambda = 0$, by @thm:wkch-denominator; it gives the same product with $\rho$ in the place of $\lambda$. Its constant term is $1$, so it is invertible in $\mathbb{Z}[\![q]\!]$. Divide.
:::

The hypothesis $\Lambda \in P_+$ is used twice. The formula needs $L(\Lambda)$ to be integrable, and the substitution needs all $\langle \Lambda + \rho, \alpha_i^\vee \rangle > 0$.

The transpose comes in at one point only. After $F$, the sum over $W$ is a sum of powers $q^{\langle \lambda, \gamma \rangle}$ with $\gamma \in \mathfrak{h}$. So it is a denominator identity in the variables $e^{-\alpha_i^\vee}$, which is the identity for $A^T$, with the roots and multiplicities of $A^T$. For $\mathfrak{sl}_3$ and $\widehat{\mathfrak{sl}}_2$ the matrix is symmetric, and $\Delta^\vee_+$ is $\Delta_+$ with $\alpha_i^\vee$ for $\alpha_i$. For $G_2$ with $a_{12} = -1$ and $a_{21} = -3$ this is false: $r_2\alpha_1 = \alpha_1 + 3\alpha_2$ is a root of $A$, but $\alpha_1^\vee + 3\alpha_2^\vee$ is not a root of $A^T$; there $3\alpha_1^\vee + \alpha_2^\vee$ is a root. The test `TestPrincipal` of `examples/A20/character` compares both sides of @eq:wkch-principal up to $q^{14}$ for $\widehat{\mathfrak{sl}}_2$, up to $q^{12}$ for $G_2$ and the twisted affine matrix $A_2^{(2)}$, up to $q^{10}$ for $a_{12} = a_{21} = -3$, and up to $q^9$ for $A_2^{(1)}$.

## The basic module of $\widehat{\mathfrak{sl}}_2$

Take $\widehat{\mathfrak{sl}}_2$ and $\Lambda = \Lambda_0$, so $\langle \Lambda_0 + \rho, \alpha_0^\vee \rangle = 2$ and $\langle \Lambda_0 + \rho, \alpha_1^\vee \rangle = 1$. With $\delta = \alpha_0 + \alpha_1$, the positive roots are $n\delta + \alpha_1$ for $n \ge 0$, $n\delta - \alpha_1$ for $n \ge 1$, and $n\delta$ for $n \ge 1$, all of multiplicity $1$ (Chapter 5). The table gives their heights and the exponents $\langle \Lambda_0 + \rho, \gamma \rangle$.

| Root $\gamma$ | $\langle \rho, \gamma \rangle$ | $\langle \Lambda_0 + \rho, \gamma \rangle$ |
|---|---|---|
| $n\delta + \alpha_1$, $n \ge 0$ | $2n + 1$ | $3n + 1$ |
| $n\delta - \alpha_1$, $n \ge 1$ | $2n - 1$ | $3n - 1$ |
| $n\delta$, $n \ge 1$ | $2n$ | $3n$ |

The third column takes every value $k \ge 1$ once. So the numerator of @eq:wkch-principal is $\prod_{k \ge 1}(1 - q^k)$. The second column takes every odd value twice and every even value once. So the denominator is $\prod_{k \ge 1}(1 - q^k) \prod_{n \ge 1}(1 - q^{2n - 1})$, and
$$ F_{\Lambda_0}(q) = \prod_{n \ge 1} \frac{1}{1 - q^{2n - 1}} = 1 + q + q^2 + 2q^3 + 2q^4 + 3q^5 + 4q^6 + \cdots . $$ {#eq:wkch-odd-parts}
The coefficient of $q^k$ is the number of partitions of $k$ into odd parts. The sums in @fig:wkch-principal agree with it, and the program checks it up to $q^{14}$, where the coefficient is $22$. By the symmetry of the diagram, $F_{\Lambda_1} = F_{\Lambda_0}$ as well. @exr:wkch-principal-level-three treats $2\Lambda_0 + \Lambda_1$.

::: check chk:wkch-principal

1. Let $A = (2)$ and $\langle \Lambda, \alpha_1^\vee \rangle = m$. Find $F_\Lambda$ from @eq:wkch-principal, and check that $F_\Lambda(1) = \dim L(\Lambda)$.
2. Find the coefficient of $q^5$ in @eq:wkch-odd-parts, and compare it with the coloured sum of the diagonal $a + b = 5$ in @fig:wkch-principal.
:::
