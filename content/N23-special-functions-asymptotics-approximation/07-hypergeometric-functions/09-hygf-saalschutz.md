---
title: Sums with three parameters, and computing
---

## More parameters

::: definition def:hygf-general (The generalized hypergeometric series) {lean="none: Mathlib has the series divided by gamma factors as Complex.regularizedHGFun; the tie comes with the Lean file of the volume"}
Let $p, q \ge 0$, and let no $c_j$ be in $\{0, -1, -2, \dots\}$. The **generalized hypergeometric series** is
$$ {}_pF_q(a_1, \dots, a_p; c_1, \dots, c_q; z) = \sum_{n=0}^{\infty} \frac{(a_1)_n \cdots (a_p)_n}{(c_1)_n \cdots (c_q)_n \, n!} \, z^n $$ {#eq:hygf-general}
for all $z$ for which it converges.
:::

So $F = {}_2F_1$ and $M = {}_1F_1$. By the ratio test the series converges for all $z$ if $p \le q$, and for $|z| < 1$ if $p = q + 1$. If $p > q + 1$, it converges only at 0, unless it ends. If some $a_j = -n$ is an integer $\le 0$, the sum ends at the index $n$, and then we allow each $c_j$ that is not in $\{0, -1, \dots, -(n - 1)\}$. The method of @sec:hygf-transformations works for each sum in which the quotient of two terms is a rational function of $k$.

At $z = 1$ there is no formula for a general ${}_3F_2$. Some special cases have one.

::: theorem thm:hygf-saalschutz (Theorem of Pfaff and Saalschütz) {lean="none: Mathlib does not have this sum"}
Let $n \ge 0$ be an integer and $a, b, c \in \mathbb{C}$. Suppose that neither $c$ nor $c - a - b$ is in $\{0, -1, \dots, -(n - 1)\}$. Then
$$ {}_3F_2(-n, a, b; c, 1 + a + b - c - n; 1) = \frac{(c - a)_n (c - b)_n}{(c)_n (c - a - b)_n} . $$ {#eq:hygf-saalschutz}
:::

::: proof
Let $e = c - a - b$. We write Euler's transformation (@thm:hygf-pfaff-euler) in the form
$$ (1 - z)^{-e} F(a, b; c; z) = F(c - a, c - b; c; z) $$
and compare the coefficients of $z^n$, first for $c \notin \{0, -1, -2, \dots\}$. The coefficient of $z^m$ in $(1 - z)^{-e}$ is $\frac{(e)_m}{m!}$. So
$$ \sum_{k=0}^{n} \frac{(a)_k (b)_k}{(c)_k \, k!} \cdot \frac{(e)_{n-k}}{(n - k)!} = \frac{(c - a)_n (c - b)_n}{(c)_n \, n!} . $$
We have $\frac{n!}{(n - k)!} = (-1)^k (-n)_k$. If we reverse the order of the last $k$ factors of $(e)_n$, we find $(e)_n = (e)_{n-k} \, (-1)^k (1 - e - n)_k$. By hypothesis $(e)_n \ne 0$, so we can divide by $\frac{(e)_n}{n!}$, and the sum becomes
$$ \sum_{k=0}^{n} \frac{(-n)_k (a)_k (b)_k}{(c)_k (1 - e - n)_k \, k!} = \frac{(c - a)_n (c - b)_n}{(c)_n (e)_n} . $$
Since $1 - e - n = 1 + a + b - c - n$, this is @eq:hygf-saalschutz. Both sides are rational functions of $c$, so the equation also holds for $c = -n, -n - 1, \dots$.
:::

The parameters of the sum satisfy one relation: the sum of the two lower ones is $1$ plus the sum of the three upper ones. One should test this condition first when a sum of this type appears.

::: example ex:hygf-saalschutz (A sum with three terms)
Let $n = 2$, $a = b = 1$, $c = 3$. The second lower parameter is $1 + 1 + 1 - 3 - 2 = -2$. The three terms are $1$, $\frac{(-2) \cdot 1 \cdot 1}{3 \cdot (-2) \cdot 1} = \frac13$ and $\frac{2 \cdot 2 \cdot 2}{12 \cdot 2 \cdot 2} = \frac16$, with the sum $\frac32$. The right side is $\frac{(2)_2 (2)_2}{(3)_2 (1)_2} = \frac{36}{24} = \frac32$.
:::

Another case is Dixon's sum. For $\operatorname{Re}(a - 2b - 2c) > -2$, and if no gamma function in the numerator has a pole,
$$ {}_3F_2(a, b, c; 1 + a - b, 1 + a - c; 1) = \frac{\Gamma(1 + \frac a2) \, \Gamma(1 + \frac a2 - b - c) \, \Gamma(1 + a - b) \, \Gamma(1 + a - c)}{\Gamma(1 + a) \, \Gamma(1 + a - b - c) \, \Gamma(1 + \frac a2 - b) \, \Gamma(1 + \frac a2 - c)} . $$ {#eq:hygf-dixon}
We do not prove it here; see [@andrewsaskeyroy1999, Chapter 2]. @exr:hygf-cubes proves a sum of cubes of binomial coefficients that is a limit case.

## Which formula for which z?

The substitutions $z \to 1 - z$ and $z \to \frac1z$ generate a group of six fractional linear maps. They permute the points $0, 1, \infty$. For each of the six arguments we have a formula for $F$.

| Argument | Formula | Condition |
| --- | --- | --- |
| $z$ | the series | |
| $\frac{z}{z - 1}$ | Pfaff, @eq:hygf-pfaff | |
| $1 - z$ | @eq:hygf-connection-one | $c - a - b \notin \mathbb{Z}$ |
| $1 - \frac1z$ | @eq:hygf-connection-one, then Pfaff | $c - a - b \notin \mathbb{Z}$ |
| $\frac1z$ | @eq:hygf-connection-infinity | $a - b \notin \mathbb{Z}$ |
| $\frac{1}{1 - z}$ | @eq:hygf-connection-pfaff | $a - b \notin \mathbb{Z}$ |

The speed of a series depends on the absolute value of its argument. So we take the argument with the least one. @fig:hygf-arguments shows the regions. Is this least value always less than 1? If not, then $|z| \ge 1$ and $|\frac1z| \ge 1$, so $|z| = 1$. In the same way $|1 - z| = 1$. This leaves the two points $e^{\pm i \pi/3}$. There each of the six arguments is $e^{i\pi/3}$ or $e^{-i\pi/3}$, and near these points all six series are slow.

::: figure fig:hygf-arguments {fig=n23-hygf-arguments width=0.85}
The regions of the plane in which each of the six arguments has the least absolute value. The borders are the circles $|z| = 1$ and $|z - 1| = 1$ and the line $\operatorname{Re} z = \frac12$. All six regions meet at the points $e^{i \pi/3}$ and $e^{-i\pi/3}$ (dots).
:::

The differential equation helps at these points. For $\operatorname{Re} z \le 2$ the function $F$ is holomorphic in the disc with center $\frac z2$ and radius $|1 - \frac z2|$, because its only finite singular point is 1. For $z = e^{i\pi/3}$ this radius is $\frac{\sqrt3}{2}$, and $z$ has the distance $\frac12$ from the center. So the Taylor series at $\frac z2$ converges like a geometric series with the ratio $\frac{1}{\sqrt3} = 0.577$. The equation gives a recurrence for its coefficients. The value and the derivative at $\frac z2$ come from the series at 0.

::: algorithm alg:hygf-choice (F by the best argument)
Input: $a$, $b$, $c$ with $c \notin \{0, -1, -2, \dots\}$, and $z \in \mathbb{C} \setminus [1, \infty)$. Output: an approximation of $F(a, b; c; z)$.

1. List the six arguments. Leave out those whose condition fails or almost fails.
2. Take the argument with the least absolute value.
3. If this value is above $0.8$, and $z$ is near $e^{\pm i \pi/3}$, use the Taylor series at $\frac z2$.
4. Otherwise use the formula in the table. Add the terms of each series until a term does not change the sum.
:::

In the Go package `examples/N23/hypergeometric` steps 2 to 4 have the following form.

```go file=examples/N23/hypergeometric/hypergeometric.go region=choice
best := all[0]
for _, m := range all[1:] {
    if m.ok && cmplx.Abs(m.arg) < cmplx.Abs(best.arg) {
        best = m
    }
}
if cmplx.Abs(best.arg) > 0.8 && cmplx.Abs(z) < 1.2 && real(z) < 0.8 {
    return Taylor(a, b, c, z/2, z), "Taylor"
}
return best.sum(), best.name
```

The tests compare the results with Euler's integral at more than 1400 points $z$ and find a relative error below $2 \cdot 10^{-11}$. They also check @eq:hygf-saalschutz in exact fractions.

::: pitfall pit:hygf-near-integer (A parameter that is almost an integer)
The conditions in the table exclude only integers. In floating-point arithmetic the neighborhood of an integer is a problem too. Let $c - a - b = \varepsilon$ be small. Then $C_1$ and $C_2$ in @eq:hygf-connection-one are close to $\frac{1}{\varepsilon}$ and $-\frac{1}{\varepsilon}$, times the same factor. The two terms are large, and their sum is not. So about $\log_{10} \frac{1}{\varepsilon}$ digits are lost. For $a = b = \frac12$, $c = 1 + \varepsilon$ and $z = 0.9$ the value is close to $1.6413$. Double precision gave the relative errors $8 \cdot 10^{-12}$ for $\varepsilon = 10^{-4}$, $1.5 \cdot 10^{-7}$ for $\varepsilon = 10^{-8}$, and $1.3 \cdot 10^{-4}$ for $\varepsilon = 10^{-12}$.

The formula gives no warning. Use another argument, or the limit formula @eq:hygf-logarithm with its next terms in $\varepsilon$, or more digits.
:::

::: check chk:hygf-saalschutz
1. Write $\sum_{n \ge 1} \frac{1}{n^2}$ as a ${}_3F_2$ at 1.
2. Which argument does @alg:hygf-choice take for $z = -4$, for $z = 2 + i$, and for $z = 0.9 + 0.1i$, if all conditions hold?
3. Show that ${}_3F_2(-n, a, b; c, 1 + a + b - c - n; 1)$ tends to $F(a, b; c; 1)$ as $n \to \infty$ in each term. Is the limit of the right side of @eq:hygf-saalschutz the value of Gauss's theorem?
:::
