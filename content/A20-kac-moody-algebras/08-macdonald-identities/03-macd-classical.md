---
title: Euler, Jacobi, Gauss
---

Put powers of one variable $q$ in the place of $u$ and $v$. The triple product then gives Euler's pentagonal numbers, Jacobi's two identities and a theta series of Gauss.

## Substitutions

Each substitution below, except one in the proof of @cor:macd-jacobi, sends $u$ and $v$ to series without a constant term. Such a substitution is a ring homomorphism, and it commutes with the infinite product of @eq:macd-triple.

::: lemma lem:macd-substitution (Substitution) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Let $S$ be a commutative ring and let $a, b \in qS[\![q]\!]$. For $f = \sum c_{ij} u^i v^j$ in $\mathbb{Z}[\![u, v]\!]$ put
$$ f(a, b) = \sum_{i, j \ge 0} c_{ij}\, a^i b^j \in S[\![q]\!] . $$
This sum is defined, and $f \mapsto f(a, b)$ is a ring homomorphism. It maps the left side of @eq:macd-triple to the infinite product of the images of the factors, and the right side to the sum of the images of the terms.
:::

::: proof
The term $a^i b^j$ lies in $q^{i+j}S[\![q]\!]$. So the coefficient of $q^N$ in $f(a, b)$ involves only the finitely many terms with $i + j \le N$, and the sum is defined. Modulo $q^{N+1}$, $f(a, b)$ is the value at $(a, b)$ of the polynomial $f_N$, the sum of the terms of $f$ of total degree at most $N$. Since $(fg)_N$ and $f_N g_N$ differ only in terms of total degree above $N$, the map keeps products modulo $q^{N+1}$ for every $N$, so it keeps products. Each factor of @eq:macd-triple is $1 - m$ with a monomial $m$ of total degree $2n - 1$ or $2n$. Modulo the terms of total degree above $N$, the product is the finite product of the factors with $2n - 1 \le N$. Their images agree modulo $q^{N+1}$ with the infinite product of the images, since the other images are $1$ modulo $q^{N+1}$. The same argument works for the sum.
:::

The same proof works for the ring $\mathbb{Z}[v][\![u]\!]$ and a substitution $u \mapsto a \in qS[\![q]\!]$, $v \mapsto c \in S$: a term $c_i(v) u^i$ goes to $c_i(c) a^i \in q^iS[\![q]\!]$. Besides $S = \mathbb{Z}$ we use the ring $S = \mathbb{Z}[x, x^{-1}]$ of Laurent polynomials in a variable $x$.

## Euler's pentagonal numbers

::: corollary cor:macd-euler (Euler's pentagonal number theorem) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
In $\mathbb{Z}[\![q]\!]$,
$$ \varphi(q) = \prod_{n \ge 1} (1 - q^n) = \sum_{j \in \mathbb{Z}} (-1)^j q^{j(3j-1)/2} . $$ {#eq:macd-euler}
:::

::: proof
Put $u = q$ and $v = q^2$ in @eq:macd-triple; @lem:macd-substitution allows this. The three factors become $1 - q^{3n-2}$, $1 - q^{3n-1}$ and $1 - q^{3n}$. As $n$ runs over $n \ge 1$, the exponents $3n - 2$, $3n - 1$, $3n$ run over every integer $m \ge 1$ once. So the product is $\varphi(q)$. The term of $j$ becomes $(-1)^j q^{e}$ with
$$ e = T_j + 2T_{j-1} = \frac{j(j + 1)}{2} + j(j - 1) = \frac{j(3j - 1)}{2} . $$
:::

The exponents $g(j) = j(3j - 1)/2$ are distinct: $g(j) = g(k)$ gives $(j - k)(3j + 3k - 1) = 0$, and $3j + 3k \ne 1$. So the coefficients of $\varphi$ are $0$ and $\pm 1$, and the coefficient of $q^{g(j)}$ is $(-1)^j$. The numbers $g(j)$ for $j \ge 1$ are the pentagonal numbers $1, 5, 12, 22, \dots$, and $g(-j) = j(3j + 1)/2 = g(j) + j$. This gives the pairs of @eq:macd-euler-expansion: $g(j)$ and $g(-j)$ differ by $j$, and both have the sign $(-1)^j$. @fig:macd-pentagonal shows the exponents on their parabola.

::: figure fig:macd-pentagonal {fig=a20-macd-pentagonal width=0.8}
The exponents $g(j) = j(3j - 1)/2$ of @eq:macd-euler for $|j| \le 5$, as points $(j, g(j))$ on the parabola $y = x(3x - 1)/2$. Filled points have the sign $+$, hollow points the sign $-$. The points with $j$ and $-j$ have heights that differ by $j$.
:::

## Jacobi's two identities

::: corollary cor:macd-jacobi (Jacobi's identities) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
1. In $\mathbb{Z}[x, x^{-1}][\![q]\!]$,
$$ \prod_{n \ge 1} (1 - q^{2n})(1 - xq^{2n-1})(1 - x^{-1}q^{2n-1}) = \sum_{j \in \mathbb{Z}} (-1)^j x^j q^{j^2} . $$ {#eq:macd-jacobi-form}
2. In $\mathbb{Z}[\![q]\!]$,
$$ \varphi(q)^3 = \sum_{j \ge 0} (-1)^j (2j + 1)\, q^{j(j+1)/2} . $$ {#eq:macd-cube}
:::

::: proof
*Part 1.* Put $u = qx$ and $v = q/x$. The monomial $u^i v^j$ goes to $q^{i+j} x^{i-j}$, so @lem:macd-substitution applies with $S = \mathbb{Z}[x, x^{-1}]$. The factors become $1 - xq^{2n-1}$, $1 - x^{-1}q^{2n-1}$ and $1 - q^{2n}$. The term of $j$ becomes $(-1)^j q^{T_j + T_{j-1}} x^{T_j - T_{j-1}} = (-1)^j q^{j^2} x^j$.

*Part 2.* We cannot put $v = 1$ in $\mathbb{Z}[\![u, v]\!]$: the series $\sum_j v^j$, for example, has no value there. So we work in the subring $\mathbb{Z}[v][\![u]\!]$ of @thm:macd-triple. This ring is an integral domain, since $\mathbb{Z}[v]$ is one.

First sort the sum. The map $j \mapsto -1 - j$ is a bijection from $\{j \ge 0\}$ onto $\{j \le -1\}$, with $T_{-1-j} = T_j$ and $T_{-2-j} = T_{j+1} = T_{j-1} + 2j + 1$. So the terms of $j$ and $-1 - j$ add up to
$$ (-1)^j u^{T_j} v^{T_{j-1}} \big(1 - v^{2j+1}\big) = (1 - v) \cdot (-1)^j u^{T_j} v^{T_{j-1}} \big(1 + v + \dots + v^{2j}\big) . $$
Next sort the product. Its factor with $n = 1$ in the middle family is $1 - v$. Let $G$ be the product of all the other factors:
$$ G = \prod_{n \ge 1} (1 - u^n v^{n-1})(1 - u^n v^{n+1})(1 - u^n v^n) . $$
Every factor of $G$ has the $u$-degree $n \ge 1$, so $G$ is defined in $\mathbb{Z}[v][\![u]\!]$. Now @eq:macd-triple reads $(1 - v)G = (1 - v)H$ with
$$ H = \sum_{j \ge 0} (-1)^j u^{T_j} v^{T_{j-1}} \big(1 + v + \dots + v^{2j}\big) . $$
Since $1 - v \ne 0$ in the domain $\mathbb{Z}[v][\![u]\!]$, we get $G = H$.

Now put $v = 1$. The map $\mathbb{Z}[v][\![u]\!] \to \mathbb{Z}[\![u]\!]$ that puts $v = 1$ in each coefficient is a ring homomorphism. It maps $G$ to the product of the images of its factors, since modulo $u^{N+1}$ only the factors with $n \le N$ count. So $G$ goes to $\varphi(u)^3$, and $H$ goes to $\sum_{j \ge 0} (-1)^j (2j + 1) u^{T_j}$. Rename $u$ as $q$.
:::

Part 1 is the form of the triple product in Jacobi's book [@jacobi1829, §64, p. 180], where it has the trigonometric form with $x = e^{2i\xi}$:
$$ \begin{aligned} \prod_{n \ge 1} \big(1 - 2q^{2n-1}\cos 2\xi + q^{4n-2}\big) &= \frac{1 - 2q\cos 2\xi + 2q^4\cos 4\xi - 2q^9\cos 6\xi + \cdots}{(1 - q^2)(1 - q^4)(1 - q^6)\cdots} . \end{aligned} $$
With $x = -z$, part 1 is the identity that is usually called the Jacobi triple product. Part 2 explains the cube in @eq:macd-cube-expansion: the exponents are the triangular numbers, and the odd number $2j + 1$ counts the $2j + 1$ terms $v^{T_{j-1}}, \dots, v^{T_{j-1} + 2j}$ that become equal at $v = 1$. The exponents $T_j$ are distinct for $j \ge 0$, so the coefficient of $q^n$ in $\varphi^3$ is not $0$ exactly when $n$ is triangular (@exr:macd-triangular).

Part 2 needs the order of the steps: first divide by $1 - v$, then put $v = 1$. At $v = 1$ both sides of @eq:macd-triple are $0$, since the left side has the factor $1 - v$ and the terms of $j$ and $-1 - j$ cancel. The information sits in the quotient. The function `TripleQuotient` multiplies the factors of $G$, and `QuotientSum` adds the terms of $H$.

```go file=examples/A20/macdonald/macdonald.go region=quotient
// TripleQuotient returns the triple product divided by its factor 1 - v, in Z[v][[u]] up to u^N. Every other
// factor has u-degree at least 1, so the coefficient of u^a is a finite product of polynomials in v.
func TripleQuotient(n int) UV {
    s := make(UV, n+1)
    s[0] = []int64{1}
    f := func(p, r int) { // multiply by 1 - u^p v^r with p >= 1
        for a := n; a >= p; a-- {
            c := s[a-p]
            if len(s[a]) < len(c)+r {
                s[a] = append(s[a], make([]int64, len(c)+r-len(s[a]))...)
            }
            for b, x := range c {
                s[a][b+r] = add(s[a][b+r], -x)
            }
        }
    }
    for k := 1; k <= n; k++ {
        f(k, k)
        f(k, k-1)
        f(k, k+1)
    }
    return s
}

// QuotientSum returns Σ_{j>=0} (-1)^j u^{j(j+1)/2} v^{j(j-1)/2} (1 + v + ... + v^{2j}) up to u^N.
func QuotientSum(n int) UV {
    s := make(UV, n+1)
    for j := 0; j*(j+1)/2 <= n; j++ {
        a, b := j*(j+1)/2, j*(j-1)/2
        if len(s[a]) < b+2*j+1 {
            s[a] = append(s[a], make([]int64, b+2*j+1-len(s[a]))...)
        }
        for i := 0; i <= 2*j; i++ {
            s[a][b+i] = add(s[a][b+i], sign(j))
        }
    }
    return s
}

// AtOne puts v = 1 and returns the series in u.
func (s UV) AtOne() Series {
    out := make(Series, len(s))
    for a, c := range s {
        for _, x := range c {
            out[a] = add(out[a], x)
        }
    }
    return out
}

```

The test `TestJacobi` checks $G = H$ in $\mathbb{Z}[v][\![u]\!]$ up to $u^{60}$. It also checks that $G$ at $v = 1$ and the right side of @eq:macd-cube both equal the cube of $\varphi$ up to $q^{60}$.

## A theta series of Gauss

::: corollary cor:macd-gauss (Gauss) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
In $\mathbb{Z}[\![q]\!]$,
$$ \sum_{j \in \mathbb{Z}} (-1)^j q^{j^2} = \prod_{n \ge 1} \frac{1 - q^n}{1 + q^n} . $$ {#eq:macd-gauss}
:::

::: proof
Put $u = v = q$ in @eq:macd-triple. The term of $j$ becomes $(-1)^j q^{T_j + T_{j-1}} = (-1)^j q^{j^2}$. The product becomes
$$ \prod_{n \ge 1} (1 - q^{2n-1})^2 (1 - q^{2n}) = \varphi(q) \prod_{n \ge 1} (1 - q^{2n-1}) , $$
since the factors $1 - q^{2n-1}$ and $1 - q^{2n}$ together run over all factors of $\varphi$. It remains to show that $\prod_{n \ge 1}(1 - q^{2n-1}) \prod_{n \ge 1}(1 + q^n) = 1$. Modulo $q^{N+1}$ we may cut both products at $N$. Then $1 + q^n = (1 - q^{2n})/(1 - q^n)$ gives
$$ \prod_{n \le N} (1 + q^n) = \frac{\prod_{n \le N} (1 - q^{2n})}{\prod_{n \le N} (1 - q^n)} \equiv \frac{1}{\prod_{m \le N,\ m \text{ odd}} (1 - q^m)} \pmod{q^{N+1}} , $$
because the factors $1 - q^{2n}$ with $2n \le N$ cancel the even factors below, and the others are $1$ modulo $q^{N+1}$.
:::

The test `TestClassical` checks @eq:macd-euler and @eq:macd-gauss up to $q^{60}$. It also computes the numbers $p(n)$ of partitions from $\varphi(q) \sum_n p(n) q^n = 1$, and gets $p(60) = 966467$.

::: check chk:macd-classical
1. Which substitution for $u$ and $v$ gives $\sum_j (-1)^j q^{j(5j-3)/2}$ on the right of @eq:macd-triple? Write the product.
2. Why does @lem:macd-substitution not allow $u = v = 1$?
:::
