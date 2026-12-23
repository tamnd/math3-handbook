---
title: Composite rules and the Euler-Maclaurin formula
---

The composite trapezoidal rule $T_n$ of N1 has the error $c_1 h^{2} + O(h^{4})$ (@prop:num-trapezoid-expansion), and Romberg's method assumed that the error goes on as $c_1 h^{2} + c_2 h^{4} + c_3 h^{6} + \cdots$. Chapter 5 found the opposite extreme: for a periodic analytic function over a full period, the error of the same rule falls geometrically (@prop:tgi-trapezoid-periodic). Both facts come from one formula, which L. Euler and C. Maclaurin found in the 1730s and 1740s. It needs a family of polynomials.

## Bernoulli polynomials

::: definition def:qdr-bernoulli (Bernoulli polynomials and numbers)
The **Bernoulli polynomials** $B_0, B_1, B_2, \dots$ are defined by $B_0(x) = 1$ and, for $k \ge 1$,
$$ B_k'(x) = k \, B_{k - 1}(x) , \qquad \int_0^1 B_k(x) \, dx = 0 . $$
The **Bernoulli numbers** are $B_k = B_k(0)$.
:::

::: lean def:qdr-bernoulli
:::

The first condition fixes $B_k$ up to a constant, and the second fixes the constant. Starting from $B_0 = 1$:
$$ B_1(x) = x - \tfrac{1}{2} , \quad B_2(x) = x^{2} - x + \tfrac{1}{6} , \quad B_3(x) = x^{3} - \tfrac{3}{2} x^{2} + \tfrac{1}{2} x , \quad B_4(x) = x^{4} - 2x^{3} + x^{2} - \tfrac{1}{30} . $$
@fig:qdr-bernoulli draws them. Three properties are used below.

1. $B_k(1) = B_k(0)$ for $k \ge 2$, since $B_k(1) - B_k(0) = \int_0^1 B_k' = k \int_0^1 B_{k - 1} = 0$.
2. $B_k(1 - x) = (-1)^{k} B_k(x)$. The polynomials $(-1)^{k} B_k(1 - x)$ satisfy the two conditions of the definition, so they are the $B_k$.
3. $B_{2k + 1} = 0$ for $k \ge 1$. By property 2 with $x = 0$, $B_{2k + 1}(1) = -B_{2k + 1}(0)$, and by property 1 the two values are equal.

By induction from the definition, $B_k(x) = \sum_{j = 0}^{k} \binom{k}{j} B_j \, x^{k - j}$. With property 1 at $x = 1$ this gives the recurrence
$$ \sum_{j = 0}^{k} \binom{k + 1}{j} B_j = 0 , \qquad k \ge 1 , $$ {#eq:qdr-bernoulli-recurrence}
which computes $B_1 = -\frac{1}{2}, B_2 = \frac{1}{6}, B_4 = -\frac{1}{30}, B_6 = \frac{1}{42}, B_8 = -\frac{1}{30}, B_{10} = \frac{5}{66}, B_{12} = -\frac{691}{2730}$. The Go function runs it in exact fractions:

```go file=examples/C1/quad/quad.go region=euler-maclaurin
B := make([]*big.Rat, m+1)
B[0] = big.NewRat(1, 1)
for k := 1; k <= m; k++ {
    s := new(big.Rat)
    for j := 0; j < k; j++ {
        c := new(big.Rat).SetInt(new(big.Int).Binomial(int64(k+1), int64(j)))
        s.Add(s, c.Mul(c, B[j]))
    }
    B[k] = s.Quo(s.Neg(s), big.NewRat(int64(k+1), 1)) // C(k+1, k) = k + 1
}
return B
```

::: figure fig:qdr-bernoulli {fig=c1-qdr-bernoulli width=0.85}
The Bernoulli polynomials $B_1$ to $B_4$ on $[0, 1]$. $B_1$ and $B_3$ (dashed) are odd about $x = \frac{1}{2}$, and $B_2$ and $B_4$ (accent) are even, as property 2 says. Each has integral 0 over $[0, 1]$. The even ones take the same value $B_{2k}$ at both ends, and $B_3$ is 0 at both ends.
:::

## The formula

::: theorem thm:qdr-euler-maclaurin (Euler-Maclaurin formula) {lean="none: Mathlib has the Bernoulli polynomials, but not the Euler-Maclaurin formula"}
Let $f \in C^{2m}[a, b]$ with $m \ge 1$, let $h = (b - a)/n$, and let $\tilde{B}_{2m}$ be the function of period 1 that equals $B_{2m}$ on $[0, 1)$. Then
$$ T_n(f) - \int_a^b f = \sum_{k = 1}^{m} \frac{B_{2k}}{(2k)!} \, h^{2k} \bigl( f^{(2k - 1)}(b) - f^{(2k - 1)}(a) \bigr) + R_m , $$ {#eq:qdr-euler-maclaurin}
with
$$ R_m = -\frac{h^{2m}}{(2m)!} \int_a^b \tilde{B}_{2m}\Bigl( \frac{x - a}{h} \Bigr) f^{(2m)}(x) \, dx , \qquad \lvert R_m \rvert \le C_m \, (b - a) \, h^{2m} \max_{[a, b]} \lvert f^{(2m)} \rvert , $$
where $C_m = \max_{[0, 1]} \lvert B_{2m} \rvert/(2m)!$.
:::

::: proof
First let $g \in C^{2m}[0, 1]$, $n = 1$ and $h = 1$. Since $B_1' = 1$ and $B_1(1) = -B_1(0) = \frac{1}{2}$, integration by parts gives
$$ \int_0^1 g = \int_0^1 B_1' g = \frac{g(0) + g(1)}{2} - \int_0^1 B_1 g' . $$
So the trapezoidal error is $\int_0^1 B_1 g'$. Integrate by parts again with $B_1 = B_2'/2$, and then with $B_2/2 = B_3'/3!$, and so on. Each step has the form
$$ \int_0^1 \frac{B_{j}}{j!} g^{(j)} = \Bigl[ \frac{B_{j + 1}}{(j + 1)!} g^{(j)} \Bigr]_0^1 - \int_0^1 \frac{B_{j + 1}}{(j + 1)!} g^{(j + 1)} . $$
By property 1 the bracket is $\frac{B_{j + 1}}{(j + 1)!} (g^{(j)}(1) - g^{(j)}(0))$, and by property 3 it vanishes when $j + 1$ is odd. The signs of the steps alternate, so the brackets that remain, those with even $j + 1$, all enter with the sign $+$. After $2m - 1$ steps,
$$ \frac{g(0) + g(1)}{2} - \int_0^1 g = \sum_{k = 1}^{m} \frac{B_{2k}}{(2k)!} \bigl( g^{(2k - 1)}(1) - g^{(2k - 1)}(0) \bigr) - \int_0^1 \frac{B_{2m}}{(2m)!} g^{(2m)} . $$
Now take the panel $[x_i, x_i + h]$ and $g(s) = f(x_i + sh)$, so that $g^{(j)}(s) = h^{j} f^{(j)}(x_i + sh)$. Multiply the identity by $h$. The left side becomes the trapezoidal error on the panel, the bracket terms become $\frac{B_{2k}}{(2k)!} h^{2k} (f^{(2k - 1)}(x_{i + 1}) - f^{(2k - 1)}(x_i))$, and the last integral becomes $\frac{h^{2m}}{(2m)!} \int_{x_i}^{x_{i + 1}} \tilde{B}_{2m}((x - a)/h) f^{(2m)}(x) \, dx$. Add over the $n$ panels. The bracket terms telescope to the values at $b$ and $a$, and the integrals join into $R_m$. The bound on $R_m$ follows from $\lvert \tilde{B}_{2m} \rvert \le (2m)! \, C_m$.
:::

The identity @eq:qdr-euler-maclaurin is the **Euler-Maclaurin formula**. For $m = 1$ the first term is $\frac{B_2}{2} h^{2} (f'(b) - f'(a)) = \frac{h^{2}}{12} (f'(b) - f'(a))$, the term of @prop:num-trapezoid-expansion. The next ones are $-\frac{h^{4}}{720} (f'''(b) - f'''(a))$ and $\frac{h^{6}}{30240} (f^{(5)}(b) - f^{(5)}(a))$.

## Three consequences

*Romberg's method.* @eq:qdr-euler-maclaurin shows that $T_n(f) = I + c_1 h^{2} + c_2 h^{4} + \dots + c_{m - 1} h^{2m - 2} + O(h^{2m})$ with constants $c_k$ that do not depend on $h$. This is the assumption behind @alg:romberg: column $j$ of the table removes the term $c_j h^{2j}$. @fig:qdr-romberg shows the result for $\int_0^1 e^{x} \, dx$. Each column falls faster than the one before, and the corner of the table reaches $2.2 \cdot 10^{-16}$ with 33 values of $f$.

::: figure fig:qdr-romberg {fig=c1-qdr-romberg width=0.95}
The errors of the Romberg table $R(k, j)$ for $\int_0^1 e^{x} \, dx$ against the row $k$, which uses $2^{k} + 1$ values of $f$. Column $j = 0$ is the trapezoidal rule, with error falling by 4 per row; column $j = 1$ (accent) is Simpson's rule, falling by 16 per row. Column $j$ falls by $4^{j + 1}$ per row until it meets the rounding level. The short line at the bottom is column 5.
:::

*End corrections.* If the odd derivatives at the ends are known, the terms can be subtracted. For $\int_0^1 e^{x}$ with $n = 8$, the errors of $T_8$ minus the first $m$ terms are $2.2 \cdot 10^{-3}$, $5.8 \cdot 10^{-7}$, $2.2 \cdot 10^{-10}$ and $8.5 \cdot 10^{-14}$ for $m = 0, 1, 2, 3$. The Go function `TrapezoidCorrected` does this. Replacing the derivatives by differences of values near the ends gives the classical Gregory rules.

*Periodic functions.* If $f$ is smooth and periodic with period $b - a$, all the end terms vanish, and $\lvert T_n(f) - I \rvert \le C_m (b - a) h^{2m} \max \lvert f^{(2m)} \rvert$ for every $m$. The error falls faster than any power of $h$. For analytic $f$, Chapter 5 sharpened this to a geometric rate. @fig:qdr-trapezoid-periodic compares $f(x) = e^{\cos x}$ over the full period $[0, 2\pi]$ and over $[0, \frac{\pi}{2}]$. Over the full period $n = 16$ gives $4.4 \cdot 10^{-15}$. Over the quarter period $f'(\frac{\pi}{2}) = -1 \ne f'(0) = 0$, the first term of @eq:qdr-euler-maclaurin is present, and $n^{2}$ times the error tends to $\frac{1}{12} (\frac{\pi}{2})^{2} = 0.2056$.

::: figure fig:qdr-trapezoid-periodic {fig=c1-qdr-trapezoid-periodic width=0.95}
The error of the trapezoidal rule $T_n$ for $\int e^{\cos x} \, dx$ against $n$. Over the full period $[0, 2\pi]$ (accent) the error falls geometrically and reaches the rounding level at $n = 14$. Over $[0, \frac{\pi}{2}]$ (black) the end terms do not cancel and the error falls only like $n^{-2}$, from $1.3 \cdot 10^{-2}$ at $n = 4$ to $5.0 \cdot 10^{-5}$ at $n = 64$.
:::

The series does not converge in general as $m \to \infty$, since $B_{2k}/(2k)!$ behaves like $\pm 2/(2\pi)^{2k}$ and $B_{2k}$ grows faster than any power. The formula is used with a fixed small $m$.

A non-example: for $f(x) = \sqrt{x}$ on $[0, 1]$ the derivative is unbounded at 0, the theorem does not apply even with $m = 1$, and there is no expansion in powers of $h^{2}$. The errors of $T_n$ fall like $h^{3/2}$, from $-2.3 \cdot 10^{-2}$ at $n = 4$ to $-5.0 \cdot 10^{-5}$ at $n = 256$. Romberg's method assumes the wrong law here and gains little.

::: pitfall pit:qdr-periodic-full-period
The fast convergence for periodic functions needs the interval to be a whole number of periods. The same smooth periodic $f$ over part of a period gives only the $h^{2}$ rate of a general function, as the black dots of @fig:qdr-trapezoid-periodic show.
:::

::: check chk:qdr-euler-maclaurin
1. Find $B_3$ from $B_2$ with the two conditions of @def:qdr-bernoulli.
2. Check @eq:qdr-euler-maclaurin with $m = 1$ for $f(x) = x^{2}$ on $[0, 1]$ and $n = 1$, where $R_1 = 0$.
3. Explain why the trapezoidal rule with $n$ points integrates $\cos kx$ over $[0, 2\pi]$ exactly when $k$ is not a multiple of $n$.
:::
