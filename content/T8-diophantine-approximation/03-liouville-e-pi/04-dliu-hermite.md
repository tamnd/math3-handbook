---
title: Hermite's integral
---

We want integers $q, p_1, \dots, p_m$ for which all the numbers $qe^k - p_k$ are small. Repeated integration by parts produces them.

For a polynomial $f$ with complex coefficients let
$$ F(z) = f(z) + f'(z) + f''(z) + \dots $$ {#eq:dliu-sum-derivatives}
The sum is finite. The definition gives $F - F' = f$.

::: lemma lem:dliu-hermite-identity (Hermite's identity) {lean="none: exercise exr:dliu-lean proves the real case"}
Let $f \in \mathbb{C}[x]$ and $t \in \mathbb{C}$. Integrate along the segment from $0$ to $t$. Then
$$ I(t) = \int_0^te^{t-u}f(u)\,du = e^tF(0) - F(t) . $$ {#eq:dliu-hermite-identity}
If $\lvert f(u)\rvert \leq M$ on the segment, then $\lvert I(t)\rvert \leq \lvert t\rvert e^{\lvert t\rvert}M$.
:::

::: proof
Let $G(u) = -e^{t-u}F(u)$. Then $G'(u) = e^{t-u}(F(u) - F'(u)) = e^{t-u}f(u)$. So $G$ is a primitive of the integrand on $\mathbb{C}$, and by @thm:cint-primitive-integral $I(t) = G(t) - G(0) = -F(t) + e^tF(0)$. On the segment $\lvert t - u\rvert \leq \lvert t\rvert$, so $\lvert e^{t-u}\rvert \leq e^{\lvert t\rvert}$. The length estimate (@thm:cint-estimate) gives the bound.
:::

The left side of @eq:dliu-hermite-identity can be small, and the right side has the form $qe^t - p$. If $f$ has integer coefficients and $t$ is an integer, then $q = F(0)$ and $p = F(t)$ are integers. How do we make the integral small? We may divide by a common factor of $F(0)$ and $F(t)$. A zero of high order of $f$ produces such a factor.

::: lemma lem:dliu-factorials (Zeros give factorials) {lean="none: Mathlib has it inside LindemannWeierstrass.exp_polynomial_approx"}
Let $f \in \mathbb{Z}[x]$ and $k \in \mathbb{Z}$.

1. If $f(x + k) = \sum_jc_jx^j$, then $F(k) = \sum_jj!\,c_j$.
2. If $(x - k)^s$ divides $f$ in $\mathbb{Z}[x]$, then $s!$ divides $F(k)$.
:::

::: proof
(1) By Taylor's formula for polynomials, $f^{(j)}(k) = j!\,c_j$. Add these numbers. (2) Under this condition $c_j = 0$ for $j < s$. For $j \geq s$ the number $s!$ divides $j!$.
:::

## The fractions for the powers of $e$

Let $m \geq 1$ and $s \geq 1$. We choose a polynomial that has a zero of order $s$ at each of $1, \dots, m$ and a zero of order $s - 1$ at $0$:
$$ f(x) = x^{s-1}(x-1)^s(x-2)^s \cdots (x-m)^s . $$ {#eq:dliu-hermite-function}
@fig:dliu-hermite-function shows one case. The function is flat near its zeros and small between them.

::: figure fig:dliu-hermite-function {fig=t8-dliu-hermite-function width=0.8}
The polynomial $f(x) = x^2(x-1)^3(x-2)^3$, the case $m = 2$, $s = 3$. The shaded area is $I(1)$ before the factor $e^{1-u}$ is applied.
:::

::: proposition prop:dliu-hermite-fractions (Hermite's fractions) {lean="none: Mathlib has the version LindemannWeierstrass.exp_polynomial_approx"}
Let $f$ be as in @eq:dliu-hermite-function, and let
$$ Q = \frac{F(0)}{(s-1)!}, \qquad P_k = \frac{F(k)}{(s-1)!} \qquad (1 \leq k \leq m) . $$

1. $Q$ and $P_1, \dots, P_m$ are integers, and $s$ divides each $P_k$.
2. $Q \equiv \bigl((-1)^mm!\bigr)^s$ modulo $s$.
3. $\displaystyle\lvert Qe^k - P_k\rvert \leq ke^k\frac{m^{(m+1)s-1}}{(s-1)!}$, and for fixed $m$ this tends to $0$ for $s \to \infty$.
:::

::: proof
(1) By @lem:dliu-factorials, $(s-1)!$ divides $F(0)$ and $s!$ divides $F(k)$ for $1 \leq k \leq m$. (2) Write $f = \sum_jc_jx^j$. Then $F(0) = \sum_{j \geq s-1}j!\,c_j$. The terms with $j \geq s$ are divisible by $s!$. The first coefficient is the value of $\prod_k(x-k)^s$ at $0$, so $c_{s-1} = ((-1)^mm!)^s$. Divide by $(s-1)!$.

(3) By @lem:dliu-hermite-identity the left side is $\lvert I(k)\rvert/(s-1)!$. On $[0, m]$ each of the $(m+1)s - 1$ linear factors of $f$ is at most $m$ in absolute value. So $\lvert f\rvert \leq m^{(m+1)s-1}$ there. The factorial grows faster than each power $C^s$.
:::

The integers have a common denominator $Q$, as @prop:dliu-criterion wants. Part 2 will give the nonzero integer.

::: example ex:dliu-first-fractions (The first fractions for $e$)
Let $m = 1$. For $s = 2$ we have $f(x) = x(x-1)^2 = x^3 - 2x^2 + x$ and
$$ F(x) = (x^3 - 2x^2 + x) + (3x^2 - 4x + 1) + (6x - 4) + 6 = x^3 + x^2 + 3x + 3 . $$
So $Q = F(0) = 3$, $P_1 = F(1) = 8$ and $3e - 8 = 0.1548\ldots$

For $s = 3$ we have $f(x) = x^2(x-1)^3 = x^5 - 3x^4 + 3x^3 - x^2$. By @lem:dliu-factorials, $F(0) = 120 - 72 + 18 - 2 = 64$. For $F(1)$ use $f(x+1) = (x+1)^2x^3 = x^5 + 2x^4 + x^3$, so $F(1) = 120 + 48 + 6 = 174$. Division by $2! = 2$ gives $Q = 32$, $P_1 = 87$ and $32e - 87 = -0.0149\ldots$ The fractions $\frac83$ and $\frac{87}{32}$ are convergents of $e$.
:::

::: example ex:dliu-hermite-two (Fractions for $e$ and $e^2$)
Let $m = 2$ and $s = 5$. Then
$$ Q = 1214222672, \qquad P_1 = 3300599425, \qquad P_2 = 8971959440 , $$
and the two forms $Qe - P_1$ and $Qe^2 - P_2$ are about $0.00059$ and $0.0015$. Both numerators end in $0$ or $5$, as part 1 says.
:::

The numbers come from a short program. It works with the coefficients of $f(x+k)$, as in @lem:dliu-factorials.

```go file=examples/T8/hermite/dliu_fractions.go region=values
// DerivativeSum returns F(k) = f(k) + f'(k) + ... for the coefficients c of f.
func DerivativeSum(c []*big.Int, k int64) *big.Int {
    c, x := append([]*big.Int(nil), c...), big.NewInt(k)
    sum, fact := new(big.Int), big.NewInt(1)
    for i := range c {
        for j := len(c) - 2; j >= i; j-- {
            c[j] = new(big.Int).Add(c[j], new(big.Int).Mul(x, c[j+1]))
        }
        sum.Add(sum, new(big.Int).Mul(fact, c[i])) // c[i] belongs to x^i in f(x+k)
        fact.Mul(fact, big.NewInt(int64(i+1)))
    }
    return sum
}
```

## The four steps

Hermite's proof has a form that comes back in Chapters 4 to 9. Each proof of transcendence there has four steps, shown in @fig:dliu-four-steps.

1. Suppose that a relation holds. Choose an **auxiliary function**, a polynomial or an analytic function with many zeros of high order.
2. Analysis shows that a certain number built from it is small.
3. Arithmetic or algebra shows that this number is not zero.
4. A nonzero integer is at least $1$ in absolute value, and a nonzero algebraic number has a similar lower bound. This contradicts step 2.

::: figure fig:dliu-four-steps {fig=t8-dliu-four-steps width=0.95}
The four steps for a number $N$. The bounds in steps 2 and 4 contradict each other.
:::

Here the auxiliary function is $f$ in @eq:dliu-hermite-function, and it is written down. In Chapters 5 to 9 nobody can write it down. There the pigeonhole principle or a determinant shows that it exists, and step 3 becomes the hardest step.

::: check chk:dliu-hermite
1. Compute $F$ and $I(t)$ for $f(x) = x^2$.
2. Let $m = 1$ and $s = 1$. What are $Q$ and $P_1$, and what is $Qe - P_1$?
3. Part 2 of @prop:dliu-hermite-fractions gives $Q$ modulo $s$. For which $s$ does it show that $s \nmid Q$, if $m = 2$?
:::
