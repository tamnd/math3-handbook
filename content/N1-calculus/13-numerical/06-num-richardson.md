---
title: Richardson extrapolation and Romberg's method
---

In the table of @sec:num-quadrature each trapezoidal error is close to a quarter of the one before. An error that follows a known law can be estimated and removed.

::: proposition prop:num-trapezoid-expansion (The leading term of the trapezoidal error)
Let $f$ have four derivatives on $[a, b]$, with $\lvert f^{(4)}(x) \rvert \le M_4$ for all $x$. Then
$$ \Bigl\lvert T_n(f) - \int_a^b f - \frac{h^2}{12} \bigl( f'(b) - f'(a) \bigr) \Bigr\rvert \le \frac{(b - a) h^4}{288} M_4 . $$ {#eq:num-trapezoid-expansion}
:::

::: proof
Take one panel $[c, d]$ with midpoint $\bar t$, and let $w$ be the weight of @lem:num-trapezoid-panel. Put $v = -w - h^2/12$. Then $\int_c^d v = h^3/12 - h^3/12 = 0$, and the lemma gives
$$ \frac{h}{2} \bigl( f(c) + f(d) \bigr) - \int_c^d f = -\int_c^d w f'' = \frac{h^2}{12} \int_c^d f'' + \int_c^d v f'' . $$
With $s = t - \bar t$ we have $v = h^2/24 - s^2/2$, so $v$ is even in $s$ and $\lvert v \rvert \le h^2/12$ on the panel. By @thm:taylor-lagrange applied to $f''$, $f''(t) = f''(\bar t) + f'''(\bar t) s + R(t)$ with $\lvert R(t) \rvert \le M_4 s^2/2$. The constant term gives $f''(\bar t) \int v = 0$, and the term $f'''(\bar t) s$ gives 0 because $v s$ is odd in $s$. So
$$ \Bigl\lvert \int_c^d v f'' \Bigr\rvert = \Bigl\lvert \int_c^d v R \Bigr\rvert \le \frac{h^2}{12} \cdot \frac{M_4}{2} \int_{-h/2}^{h/2} s^2\,ds = \frac{M_4 h^5}{288} . $$
Add over the $n$ panels. The terms $\tfrac{h^2}{12} \int f''$ add up to $\tfrac{h^2}{12} \int_a^b f'' = \tfrac{h^2}{12} (f'(b) - f'(a))$ by @thm:ftc-second, and the remainders to at most $n M_4 h^5/288 = (b - a) h^4 M_4/288$.
:::

::: lean prop:num-trapezoid-expansion
:::

So $T_n(f) = \int_a^b f + c h^2 + O(h^4)$ with the constant $c = (f'(b) - f'(a))/12$, which does not depend on $n$. For $1/x$ on $[1, 2]$, $c = (-\tfrac14 + 1)/12 = \tfrac1{16}$. The differences $T_n - \ln 2 - h^2/16$ are $-4.4 \cdot 10^{-4}$, $-3.0 \cdot 10^{-5}$, $-1.9 \cdot 10^{-6}$ for $n = 2, 4, 8$. The corrected rule $T_n - h^2 (f'(b) - f'(a))/12$ has the error $O(h^4)$, but it needs $f'$.

A second way to remove the $h^2$ term needs no derivative. Write $I = \int_a^b f$. Since $T_n = I + c h^2 + O(h^4)$ and $T_{2n} = I + c h^2/4 + O(h^4)$, the combination
$$ \frac{4 T_{2n} - T_n}{3} = I + O(h^4) $$ {#eq:num-richardson-trapezoid}
removes $c$ without knowing it. This is **Richardson extrapolation**. The general rule: if a quantity $A(h)$ computed with a step $h$ satisfies $A(h) = A + c h^p + O(h^q)$ with $q > p$, then
$$ \frac{2^p A(h/2) - A(h)}{2^p - 1} = A + O(h^q) . $$ {#eq:num-richardson}
We compute at two values of $h$ and extrapolate to the limit $h = 0$ along the known law.

For the trapezoidal rule @eq:num-richardson-trapezoid gives a known rule. With $2n$ panels of width $h' = h/2$,
$$ 4 T_{2n} - T_n = h' \bigl( 2 f_0 + 4 f_1 + 4 f_2 + \cdots + 2 f_{2n} \bigr) - h' \bigl( f_0 + 2 f_2 + 2 f_4 + \cdots + f_{2n} \bigr) , $$
and after division by 3 this is $S_{2n}$ of @eq:num-simpson. Simpson's rule is the Richardson extrapolation of the trapezoidal rule.

For a smooth $f$ the error of $T_n$ has more terms of the same kind: $T_n = I + c_1 h^2 + c_2 h^4 + c_3 h^6 + \cdots$, with $c_j$ that do not depend on $n$. This is the Euler-Maclaurin formula [@suli2003], and @prop:num-trapezoid-expansion is its first step. Each Richardson step removes one more term. Arranged as a table, the steps give **Romberg's method**:
$$ R(k, 0) = T_{2^k}(f) , \qquad R(k, j) = R(k, j-1) + \frac{R(k, j-1) - R(k-1, j-1)}{4^j - 1} \quad (1 \le j \le k) . $$ {#eq:num-romberg}
Column $j = 1$ is Simpson's rule, and column $j$ removes the term $c_j h^{2j}$.

::: algorithm alg:romberg (Romberg's method)
1. given $f$, an interval $[a, b]$ and a number $m$ of rows
2. set $h = b - a$ and $R(0, 0) = h (f(a) + f(b))/2$
3. for $k = 1, \ldots, m$
4. | set $h = h/2$ and $R(k, 0) = R(k-1, 0)/2 + h \sum f(a + ih)$ over odd $i$ with $0 < i < 2^k$
5. | for $j = 1, \ldots, k$
6. | | set $R(k, j) = R(k, j-1) + (R(k, j-1) - R(k-1, j-1))/(4^j - 1)$
7. return the table $R$
:::

::: lean alg:romberg
:::

Line 4 uses the values of $T_{2^{k-1}}$ again, so each row costs only the new values of $f$ at the midpoints.

```go file=examples/N1/quadrature/quadrature.go region=romberg
R := make([][]float64, m+1)
h := b - a
R[0] = []float64{h * (f(a) + f(b)) / 2}
for k := 1; k <= m; k++ {
    h /= 2
    mid := 0.0 // the new points a + h, a + 3h, ..., b - h
    for i := 1; i < 1<<k; i += 2 {
        mid += f(a + float64(i)*h)
    }
    R[k] = make([]float64, k+1)
    R[k][0] = R[k-1][0]/2 + h*mid // T_{2n} = T_n/2 + h * (new values)
    p := 1.0
    for j := 1; j <= k; j++ {
        p *= 4
        R[k][j] = R[k][j-1] + (R[k][j-1]-R[k-1][j-1])/(p-1)
    }
}
return R
```

For $\int_1^2 dx/x$ the test prints the rows $k = 0$ to 4:

```text
0  0.7500000000
1  0.7083333333  0.6944444444
2  0.6970238095  0.6932539683  0.6931746032
3  0.6941218504  0.6931545307  0.6931479015  0.6931474776
4  0.6933912022  0.6931476528  0.6931471943  0.6931471831  0.6931471819
```

The last entry has the error $1.3 \cdot 10^{-9}$, from the 17 values of $f$ that $T_{16}$ uses, with the error $2.4 \cdot 10^{-4}$. @fig:num-romberg shows one more row.

::: figure fig:num-romberg {fig=n1-romberg-table width=0.75}
The Romberg table for $\int_1^2 dx/x$, rows $k = 0$ to 5, with the number of correct decimal digits in each entry; darker cells have more digits. The first column is the trapezoidal rule, with $1.2$ digits for $T_1$ and $4.2$ for $T_{32}$. The second column is Simpson's rule. The last entry $R(5, 5)$ has $11.6$ digits from 33 values of $f$.
:::

Along a row the gain shrinks: in row 5 the digits are $4.2, 7.5, 9.6, 10.9, 11.4, 11.6$. The later columns use the early rows, such as $T_1$ with $h = 1$, where the terms $c_j h^{2j}$ are not small.

::: pitfall pit:num-extrapolation (Extrapolation needs the law of the error)
@eq:num-richardson removes the term $c h^p$ only if the error has this form. For $\int_0^1 \sqrt x\,dx$ the error of $T_n$ behaves like $h^{1.5}$, and the step with the factor 4 removes the wrong term. A check helps: if the ratios $(A(h) - A(h/2))/(A(h/2) - A(h/4))$ are close to $2^p$, the law holds with the power $p$; if they are not, do not extrapolate with $p$.
:::

::: check chk:num-richardson
1. From $T_1 = 0.75$ and $T_2 = 17/24$ for $\int_1^2 dx/x$, compute $(4T_2 - T_1)/3$ as a fraction and compare it with $S_2$.
2. A method has $A(h) = A + c h + O(h^2)$. Which combination of $A(h)$ and $A(h/2)$ has the error $O(h^2)$?
3. Use @eq:num-trapezoid-expansion to compute the corrected value $T_2 - h^2/16$ for $\int_1^2 dx/x$, and its error.
:::
