---
title: Two more products
---

The same method works for every affine matrix. The twisted matrix $A_2^{(2)}$ gives a product with five factors, and the principal specialization at level $3$ gives the products of Rogers and Ramanujan.

## The quintuple product

::: proposition prop:macd-quintuple (Quintuple product) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
In $\mathbb{Z}[z, z^{-1}][\![q]\!]$,
$$ \begin{aligned} &\prod_{n \ge 1} (1 - q^n)(1 - zq^{n-1})(1 - z^{-1}q^n)(1 - z^2q^{2n-1})(1 - z^{-2}q^{2n-1}) \\ &\qquad = \sum_{k \in \mathbb{Z}} q^{k(3k-1)/2} \big( z^{3k} - z^{1-3k} \big) . \end{aligned} $$ {#eq:macd-quintuple}
:::

This is one form of the **quintuple product identity**. The term of $k = 0$ on the right is $1 - z$, the factor of $n = 1$ in the second family on the left. We prove it as the denominator identity of $A_2^{(2)}$, along the four steps of @thm:macd-triple.

Take $A = (2, -4; -1, 2)$ of type $A_2^{(2)}$, in the numbering of Kac, with the indices $0, 1$. It is affine, so it is symmetrizable (@thm:gcmx-form). Write $(x, y) = x\alpha_0 + y\alpha_1$. The null root is $\delta = 2\alpha_0 + \alpha_1 = (2, 1)$. By @prop:afla-a22 the positive roots are
$$ \alpha_0 + n\delta \ (n \ge 0), \quad -\alpha_0 + n\delta \ (n \ge 1), \quad \pm 2\alpha_0 + n\delta \ (n \ge 1 \text{ odd}), \quad n\delta \ (n \ge 1) , $$ {#eq:macd-a22-roots}
all of multiplicity $1$. @fig:macd-quintuple draws them in the coordinates $(m, n)$ of $m\alpha_0 + n\delta$. Each of the five columns is one family of factors.

::: figure fig:macd-quintuple {fig=a20-macd-quintuple width=0.8}
The positive roots $m\alpha_0 + n\delta$ of $A_2^{(2)}$ with $n \le 7$, at the points $(m, n)$. The roots of the columns $m = \pm 1$ have squared length $1$, those of $m = \pm 2$ have squared length $4$, and the column $m = 0$ holds the imaginary roots $n\delta$. Below each column is its family of factors on the left of @eq:macd-quintuple. The two simple roots $\alpha_0 = (1, 0)$ and $\alpha_1 = (-2, 1)$ are drawn larger.
:::

Let $u = e^{-\alpha_0}$ and $v = e^{-\alpha_1}$, so the formal sums of @sec:wkch-opening are the series of $\mathbb{Z}[\![u, v]\!]$, as in @sec:macd-triple. Put
$$ z^m q^b = e^{-(m\alpha_0 + b\delta)} = u^{m + 2b} v^b . $$
This is a monomial of $\mathbb{Z}[\![u, v]\!]$ whenever $m + 2b \ge 0$ and $b \ge 0$. It holds for every factor and every term of @eq:macd-quintuple: for instance $z^{1-3k}q^{k(3k-1)/2} = u^{(3k - 1)(k - 1)} v^{k(3k-1)/2}$.

The plan of the proof has four lines.

1. The denominator identity is @eq:macd-quintuple with a sum over $W$ on the right.
2. A step from $w$ to $r_iw$ moves $\rho - w\rho = m\alpha_0 + b\delta$ by an affine map of $m$.
3. The points $\rho - w\rho$ are the points $m\alpha_0 + \frac{m(m-1)}{6}\delta$ with $m \equiv 0, 1 \pmod 3$, and the sign is $+$ exactly for $m \equiv 0$.
4. Different elements of $W$ give different points, and the identity moves to $\mathbb{Z}[z, z^{-1}][\![q]\!]$.

::: proof
*Step 1.* The roots @eq:macd-a22-roots give the five families of factors $1 - e^{-\gamma}$. By @thm:wkch-denominator, in $\mathbb{Z}[\![u, v]\!]$ the left side of @eq:macd-quintuple is
$$ \sum_{w \in W} \varepsilon(w)\, e^{-(\rho - w\rho)} , \qquad \varepsilon(w) = (-1)^{\ell(w)} \text{ (@lem:wkch-sign)} . $$
*Step 2.* As in Step 2 of @thm:macd-triple, $\rho - r_iw\rho = \alpha_i + r_i(\rho - w\rho)$. By the proof of @prop:rirt-affine-real, $r_0(x, y) = (4y - x, y)$ and $r_1(x, y) = (x, x - y)$. Let $\rho - w\rho = m\alpha_0 + b\delta = (m + 2b, b)$. Then
$$ \rho - r_0w\rho = (1 - m + 2b,\ b), \qquad \rho - r_1w\rho = (m + 2b,\ 1 + m + b) . $$
In the form $m'\alpha_0 + b'\delta$ these are $m' = 1 - m$, $b' = b$, and $m' = -m - 2$, $b' = b + m + 1$.

*Step 3.* Let $S$ be the set of integers $m \equiv 0, 1 \pmod 3$. For $m \in S$ the number $b(m) = m(m - 1)/6$ is an integer. Put $\sigma_0(m) = 1 - m$ and $\sigma_1(m) = -m - 2$. Both maps send $S$ to $S$ and exchange the classes of $0$ and $1$. A short computation gives
$$ b(\sigma_0(m)) = b(m), \qquad b(\sigma_1(m)) = \frac{(m + 2)(m + 3)}{6} = b(m) + m + 1 . $$
The point $\rho - 1\rho = 0$ has $m = 0$. By induction on the length of a product of generators, $\rho - w\rho = m(w)\alpha_0 + b(m(w))\delta$ for one $m(w) \in S$, with $m(r_iw) = \sigma_i(m(w))$. Each step changes the class of $m$ and the sign of $\varepsilon$, so $\varepsilon(w) = 1$ exactly when $m(w) \equiv 0 \pmod 3$. Every $m \in S$ occurs, since $\sigma_0\sigma_1(m) = m + 3$, $\sigma_1\sigma_0(m) = m - 3$, $m(1) = 0$ and $m(r_0) = 1$.

*Step 4.* If $m(w) = m(w')$, then $w\rho = w'\rho$. The argument of Step 4 of the proof of @thm:macd-triple uses only @eq:ivbf-rho and @lem:rirt-chamber, which hold for every symmetrizable matrix. So it gives $w = w'$ here too. So $w \mapsto m(w)$ is a bijection from $W$ onto $S$. The values $m = 3k$ and $m = 1 - 3k$ with $k \in \mathbb{Z}$ run once through $S$. Both have $b(m) = k(3k - 1)/2$, the first with the sign $+$ and the second with $-$. This is the right side of @eq:macd-quintuple.

*The ring.* The map $u^xv^y \mapsto z^{x-2y}q^y$ is injective on monomials and multiplicative. So each coefficient of a series in $u$ and $v$ becomes one coefficient in $z$ and $q$, and equal series stay equal. The factors with $q$-degree $0$ are only $1 - z$. Modulo the terms of $q$-degree above $N$, the product is the finite product of the factors of $q$-degree at most $N$, which is a polynomial in $q$, $z$ and $z^{-1}$. On the right only finitely many $k$ have $k(3k - 1)/2 \le N$. So both sides lie in $\mathbb{Z}[z, z^{-1}][\![q]\!]$, and they agree there.
:::

The exponents $k(3k - 1)/2$ are the pentagonal numbers of @cor:macd-euler. For $k = 0, 1, -1$ the terms are $1 - z$, then $q(z^3 - z^{-2})$, then $q^2(z^{-3} - z^4)$. The function `QuintupleProduct` multiplies the factors, and `QuintupleSum` adds the terms.

```go file=examples/A20/macdonald/macdonald.go region=quintuple
// QuintupleProduct returns Π_{n>=1} (1-q^n)(1-z q^{n-1})(1-z^{-1} q^n)(1-z^2 q^{2n-1})(1-z^{-2} q^{2n-1}) up to
// q^N. At q^k only the powers z^m with -2k <= m <= 2k+1 occur.
func QuintupleProduct(n int) *Laurent {
    l := newLaurent(n, 2*n+2)
    l.addAt(0, 0, 1)
    for k := 1; k <= n+1; k++ {
        l.mulBinom(0, k)
        l.mulBinom(1, k-1)
        l.mulBinom(-1, k)
        l.mulBinom(2, 2*k-1)
        l.mulBinom(-2, 2*k-1)
    }
    return l
}

// QuintupleSum returns Σ_{k in Z} q^{k(3k-1)/2} (z^{3k} - z^{1-3k}) up to q^N.
func QuintupleSum(n int) *Laurent {
    l := newLaurent(n, 2*n+2)
    for k := -n; k <= n; k++ {
        if e := k * (3*k - 1) / 2; e <= n {
            l.addAt(e, 3*k, 1)
            l.addAt(e, 1-3*k, -1)
        }
    }
    return l
}

```

The test `TestQuintuple` checks @eq:macd-quintuple up to $q^{60}$. It also lists the points $\rho - w\rho$ of height at most $60$ by reflections, with the program of Chapter 7, and checks Step 3 for each of them.

## The products of Rogers and Ramanujan

In this part $A = (2, -2; -2, 2)$ and $\mathfrak{g}(A) = \widehat{\mathfrak{sl}}_2$, and $q$ is the variable of the principal specialization $F$ of @sec:wkch-principal, with $e^{-\alpha_0} = e^{-\alpha_1} = q$. So here $e^{-\delta}$ becomes $q^2$. The comarks are $1, 1$, so the level of $m_0\Lambda_0 + m_1\Lambda_1$ is $m_0 + m_1$. At level $1$, @eq:wkch-odd-parts gives $F_{\Lambda_0} = F_{\Lambda_1} = \prod_{n \ge 1} (1 - q^{2n-1})^{-1}$.

At level $3$ there are four weights, $3\Lambda_0$, $2\Lambda_0 + \Lambda_1$, $\Lambda_0 + 2\Lambda_1$ and $3\Lambda_1$. The symmetry of the diagram exchanges the indices $0$ and $1$, so it is enough to take the first two.

::: proposition prop:macd-level-three (Level three) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
For $\widehat{\mathfrak{sl}}_2$,
$$ \begin{aligned} \frac{F_{2\Lambda_0 + \Lambda_1}(q)}{F_{\Lambda_0}(q)} &= \prod_{n \ge 1} \frac{1}{(1 - q^{5n-4})(1 - q^{5n-1})} , \\ \frac{F_{3\Lambda_0}(q)}{F_{\Lambda_0}(q)} &= \prod_{n \ge 1} \frac{1}{(1 - q^{5n-3})(1 - q^{5n-2})} . \end{aligned} $$ {#eq:macd-level-three}
:::

So $2\Lambda_0 + \Lambda_1$ gives the parts $\equiv \pm 1 \pmod 5$, with the residues $1$ and $4$. The weight $3\Lambda_0$ gives the parts $\equiv \pm 2 \pmod 5$, with the residues $2$ and $3$. @fig:macd-rogers shows the two sets of residues.

::: proof
We use @prop:wkch-principal. The matrix is symmetric, so $A^T = A$, and the positive roots $\gamma$ of $A^T$ are $(n, n - 1)$, $(n - 1, n)$ and $(n, n)$ for $n \ge 1$, read as $a\alpha_0^\vee + b\alpha_1^\vee$, all of multiplicity $1$.

*The weight $3\Lambda_0$.* The weight $3\Lambda_0 + \rho$ has the values $4$ and $1$ at $\alpha_0^\vee$ and $\alpha_1^\vee$. So the exponents $\langle 3\Lambda_0 + \rho, \gamma \rangle$ of the numerator are
$$ 4n + (n - 1) = 5n - 1, \qquad 4(n - 1) + n = 5n - 4, \qquad 5n \qquad (n \ge 1) . $$
These are the integers $k \ge 1$ with $k \equiv 0, 1, 4 \pmod 5$, each once. The denominator is the one for $\Lambda_0$ in @sec:wkch-principal, namely $\prod_{k \ge 1} (1 - q^k) \prod_{n \ge 1} (1 - q^{2n-1})$. So
$$ F_{3\Lambda_0}(q) = \frac{\prod_{k \equiv 0, 1, 4} (1 - q^k)}{\prod_{k \ge 1} (1 - q^k)} \cdot F_{\Lambda_0}(q) = \prod_{k \equiv 2, 3} \frac{1}{1 - q^k} \cdot F_{\Lambda_0}(q) , $$
where $k$ runs over the integers $k \ge 1$ in the given classes modulo $5$. Divide by $F_{\Lambda_0}$.

*The weight $2\Lambda_0 + \Lambda_1$.* Here the values are $3$ and $2$, and the same count gives the exponents $5n - 2$, $5n - 3$ and $5n$. This is @exr:wkch-principal-level-three, which is solved in Chapter 7. Its formula, divided by @eq:wkch-odd-parts, is the first identity.
:::

::: figure fig:macd-rogers {fig=a20-macd-rogers width=0.8}
The integers $1$ to $35$ in rows of five, so that each column is one class modulo $5$. The filled points, in the columns of the residues $1$ and $4$, are the parts of the first product of @eq:macd-level-three, from $2\Lambda_0 + \Lambda_1$. The hollow points, in the columns of the residues $2$ and $3$, are the parts of the second product, from $3\Lambda_0$. The small points, in the last column, are the multiples of $5$, which are in neither product.
:::

Call the two products $G(q)$ and $H(q)$. The coefficient of $q^k$ in each of them is the number of partitions of $k$ into parts of its two classes modulo $5$. The table lists the coefficients of $q^k$ for $k \le 9$.

| $k$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $G$ | $1$ | $1$ | $1$ | $1$ | $2$ | $2$ | $3$ | $3$ | $4$ | $5$ |
| $H$ | $1$ | $0$ | $1$ | $1$ | $1$ | $1$ | $2$ | $2$ | $3$ | $3$ |

For example, the coefficient $5$ of $q^9$ in $G$ counts the partitions $9$, $6 + 1 + 1 + 1$, $4 + 4 + 1$, $4 + 1 + \dots + 1$ and $1 + \dots + 1$.

These are the product sides of the Rogers-Ramanujan identities. In the form of Lepowsky and Wilson [@lepowskywilson1984, Corollary 10.5, p. 284], the identities are
$$ G(q) = \sum_{n \ge 0} \frac{q^{n^2}}{(1 - q)(1 - q^2) \cdots (1 - q^n)} , \qquad H(q) = \sum_{n \ge 0} \frac{q^{n(n + 1)}}{(1 - q)(1 - q^2) \cdots (1 - q^n)} . $$ {#eq:macd-rogers-ramanujan}
This chapter does not prove the sum sides. Lepowsky and Wilson prove them with the modules of level $3$ themselves: the first for $L(2\Lambda_0 + \Lambda_1)$, the second for $L(3\Lambda_0)$ [@lepowskywilson1984, p. 284]. In words, the first identity compares two kinds of partitions of a number $j$. Those into parts $\equiv \pm 1 \pmod 5$ are as many as those whose parts differ by at least $2$ [@lepowskywilson1984, p. 200].

We can still compare one degree by hand. For the coefficient of $q^9$ on the right of @eq:macd-rogers-ramanujan, the term of $n$ contributes the number of partitions of $9 - n^2$, or of $9 - n^2 - n$, into parts at most $n$. For $G$ the terms $n = 1, 2, 3$ give $1 + 3 + 1 = 5$. For $H$ the terms $n = 1, 2$ give $1 + 2 = 3$. Both agree with the table.

The test `TestLevelThree` computes the characters of $L(2\Lambda_0 + \Lambda_1)$ and $L(3\Lambda_0)$ up to $q^{30}$ with the program of Chapter 7. It specializes them, divides by $F_{\Lambda_0}$ and compares with the products. It also checks the table, and the sum sides of @eq:macd-rogers-ramanujan against the products up to $q^{60}$.

::: check chk:macd-more
1. Find the coefficient of $q^3$ on both sides of @eq:macd-quintuple, as a Laurent polynomial in $z$.
2. Which weight of level $3$ gives the parts $7$ and $8$? Find the coefficient of $q^8$ in $H$ by listing the partitions.
:::
