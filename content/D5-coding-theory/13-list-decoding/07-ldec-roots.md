---
title: Finding the factors
---

Step 4 of the algorithm needs all $f$ of degree less than $k$ for which $y - f(x)$ divides $Q(x, y)$. By @thm:pring-division this means $Q(x, f(x)) = 0$. Roth and Ruckenstein find the coefficients of $f$ one after another, beginning with the constant term.

Let $f = c_0 + c_1 x + \dots + c_{k-1}x^{k-1}$ and $Q(x, f(x)) = 0$. Put $x = 0$. Then $Q(0, c_0) = 0$, so $c_0$ is a root of the polynomial $Q(0, y)$ in one variable. This helps only if $Q(0, y) \ne 0$. So we first divide $Q$ by the highest power of $x$ that divides it. Then we write $f = c_0 + x f_1$ and search for $f_1$ in the same way, in the polynomial $Q(x, xy + c_0)$.

::: algorithm alg:ldec-roth-ruckenstein (Roth and Ruckenstein)
1. input: a polynomial $Q \ne 0$ in $\mathbb{F}_q[x, y]$ and $k \ge 1$; run $\operatorname{visit}(Q; \;)$ with no coefficients
2. $\operatorname{visit}(P; c_0, \dots, c_{s-1})$:
3. if $s = k$: output $c_0 + \dots + c_{k-1}x^{k-1}$ if $P(x, 0) = 0$; return
4. divide $P$ by the highest power of $x$ that divides it
5. for each $\gamma \in \mathbb{F}_q$ with $P(0, \gamma) = 0$: run $\operatorname{visit}(P(x, xy + \gamma); c_0, \dots, c_{s-1}, \gamma)$
:::

```go file=examples/D5/listdecode/listdecode.go region=roots
var visit func(p Poly2, g gf.Poly)
visit = func(p Poly2, g gf.Poly) {
    nodes[len(g)]++
    if len(g) == k {
        if p[0].Deg() < 0 { // p(x, 0) = 0
            list = append(list, g)
        }
        return
    }
    p = divideX(p)
    for _, c := range f.Roots(atZero(p)) {
        visit(substitute(f, p, c), append(slices.Clone(g), c))
    }
}
visit(q, nil)
```

Here `divideX` is step 4, `atZero` returns $P(0, y)$, `substitute` returns $P(x, xy + \gamma)$, and `nodes` counts the calls.

::: theorem thm:ldec-roth-ruckenstein (Roth and Ruckenstein) {lean="none: needs an invariant of the recursion over the coefficients of the roots and a count of its calls; the proof is long"}
Let $Q \in \mathbb{F}_q[x, y]$ with $Q \ne 0$, and let $k \ge 1$. @alg:ldec-roth-ruckenstein returns exactly the polynomials $f$ with $\deg f < k$ for which $y - f(x)$ divides $Q$, each once. For each $s$ with $1 \le s \le k$ there are at most $\deg_y Q$ calls with $s$ coefficients.
:::

::: proof
*The invariant.* In each call with $s$ coefficients there is a number $a \ge 0$ with
$$ x^a P(x, y) = Q(x, \, c_0 + c_1 x + \dots + c_{s-1}x^{s-1} + x^s y) . $$ {#eq:ldec-invariant}
For $s = 0$ this holds with $a = 0$. Step 4 changes $P$ by a power of $x$, which goes into $a$. Then replacing $y$ by $xy + \gamma$ on both sides gives the equation for the next call. Also $P \ne 0$: replacing $y$ by $g(x) + x^s y$ multiplies the leading coefficient in $y$ by a power of $x$.

*Only right answers.* For $s = k$ put $y = 0$ in @eq:ldec-invariant. So $P(x, 0) = 0$ if and only if $Q(x, g(x)) = 0$ for $g = c_0 + \dots + c_{k-1}x^{k-1}$. This means that $y - g$ divides $Q$. Different calls with $k$ coefficients have different polynomials $g$.

*All answers.* Let $Q(x, f(x)) = 0$ with $f = c_0 + \dots + c_{k-1}x^{k-1}$. We show by induction on $s$ that the call with $c_0, \dots, c_{s-1}$ is made. This is true for $s = 0$. If it is made for $s < k$, put $y = f_s(x) = c_s + c_{s+1}x + \dots + c_{k-1}x^{k-1-s}$ in @eq:ldec-invariant. The right side is $Q(x, f(x)) = 0$, so $P(x, f_s(x)) = 0$, and this remains true after step 4. At $x = 0$ we get $P(0, c_s) = 0$. So step 5 tries $\gamma = c_s$.

*The number of calls.* Let $P$ be the polynomial after step 4, and let $\gamma$ have multiplicity $m$ as a root of $P(0, y)$. Write $P(x, y + \gamma) = \sum_j p_j(x) y^j$. Then $p_j(0) = 0$ for $j < m$, and $p_m(0) \ne 0$. The next call gets $P(x, xy + \gamma) = \sum_j x^j p_j(x) y^j$. The term with $j = m$ shows that at most $x^m$ can be divided out. The terms with $j > m$ are divisible by $x^{m+1}$. So after step 4 of the next call, the polynomial at $x = 0$ has degree at most $m$ in $y$.

For fixed $s < k$ let $\sigma_s$ be the sum of the degrees of $P(0, y)$ after step 4 over all calls with $s$ coefficients. The multiplicities of the roots of a polynomial add up to at most its degree. So there are at most $\sigma_s$ calls with $s + 1$ coefficients, and $\sigma_{s+1} \le \sigma_s$ if $s + 1 < k$. Since $\sigma_0 \le \deg_y Q$, the claim follows.
:::

@fig:ldec-roots shows an example.

::: figure fig:ldec-roots {fig=d5-ldec-roots width=0.85}
The search for $k = 3$ over $\mathbb{F}_7$ in $Q = (y - 1 - 2x - 3x^2)(y - 1 - 2x)(y - 4 - x^2)(y - 5 - x^3)(y^2 - x)$. Each node shows the coefficient that is added. Three leaves give factors.
:::

::: example ex:ldec-roots (The tree)
In @fig:ldec-roots, $Q(0, y) = (y - 1)^2(y - 4)(y - 5)y^2$ has the roots 1, 4, 5 and 0. For $\gamma = 0$ the factor $y^2 - x$ becomes $x^2 y^2 - x$, and $x y^2 - 1$ after division by $x$. So the next polynomial has no root at $x = 0$, and the branch ends. The branch 5 follows $5 + x^3$, whose degree is too large, and the last test removes it. The list is $1 + 2x$, $1 + 2x + 3x^2$ and $4 + x^2$.
:::

## The cost

::: proposition prop:ldec-cost (The cost of the Guruswami-Sudan algorithm) {lean="none: the count of the operations of the algorithm; the module has no model of its cost"}
Let $2 \le k \le n \le q$, let $r \ge 1$, let $D$ be the number from @alg:ldec-parameters and $\ell = \lfloor D/(k - 1) \rfloor$. The algorithm needs $O(n^3 r^6)$ operations in $\mathbb{F}_q$ for the interpolation, $O(k\ell^2(\ell D + q))$ for the search for factors and $O(\ell n k)$ for the last test. Here $D < rn$, so for $r \le n(k - 1)$ the sum is at most a polynomial in $n$ and $q$.
:::

::: proof
*Interpolation.* There are $N = nr(r + 1)/2$ equations. The elimination needs only $N + 1$ of the unknowns, since a homogeneous system with more unknowns than equations has a nonzero solution. It takes $O(N^3) = O(n^3 r^6)$ operations.

*Factors.* In @eq:ldec-invariant the monomial $x^i y^j$ of $Q$ gives terms with $y^v$, $v \le j$, whose degree in $x$ is at most $i + (k - 1)(j - v) + sv \le D + v$, as $s \le k$. So $P$ has degree at most $\ell$ in $y$ and at most $D + \ell \le 2D$ in $x$. The substitution $y \to xy + \gamma$ adds $O(\ell^2)$ multiples of polynomials in $x$, which costs $O(\ell^2 D)$. To find the roots of $P(0, y)$, we try all $q$ elements, which costs $O(q\ell)$. By @thm:ldec-roth-ruckenstein there are at most $1 + k\ell$ calls.

*Test.* At most $\ell$ polynomials are evaluated at $n$ points, with $O(k)$ operations each. For $r \le n(k - 1)$ the numbers $D < rn$ and $\ell \le D$ are at most polynomials in $n$.
:::

For codes with $n = q$ or $n = q - 1$ this is a polynomial in $n$. The interpolation costs most. Faster methods use the structure of the equations [@rothruckenstein2000]. There are also algorithms that factor every polynomial in two variables, but we need only factors $y - f(x)$.

::: check chk:ldec-roots
1. Run @alg:ldec-roth-ruckenstein with $k = 2$ on $Q = y^2 - x^2$ over $\mathbb{F}_5$. How many calls are there for each $s$?
2. Run it with $k = 1$ on $Q = xy - x$. What happens without step 4?
3. For $\operatorname{RS}_{32}[32, 4]$ and $r = 3$ we have $D = 32$. How many calls with $s = 2$ are possible at most?
:::
