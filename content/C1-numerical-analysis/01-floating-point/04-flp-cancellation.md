---
title: Cancellation
---

For $0 < x < 1$ the function $f(x) = (1 - \cos x)/x^2$ lies between $1/2 - x^2/24$ and $1/2$. In double precision at $x = 1.2 \cdot 10^{-8}$, the true $\cos x = 1 - 7.2 \cdot 10^{-17}$ rounds to $1 - 2^{-53}$, and $2^{-53}/x^2$ gives $0.77098821\ldots$, with not one digit right. At $x = 10^{-8}$ the answer is $0$. Every operation had a relative error of at most $u$; the damage came from one subtraction.

## Subtracting numbers that carry errors

Let $\hat{x} = x(1 + \delta_1)$ and $\hat{y} = y(1 + \delta_2)$ be approximations of real numbers $x \ne y$, with $\lvert \delta_1 \rvert, \lvert \delta_2 \rvert \le \varepsilon$. They may come from rounding or from earlier computations. Even if the difference $\hat{x} - \hat{y}$ is computed exactly, as @lem:flp-sterbenz promises when $\hat{x}$ and $\hat{y}$ are close, it has the relative error
$$ \frac{\lvert (\hat{x} - \hat{y}) - (x - y) \rvert}{\lvert x - y \rvert} = \frac{\lvert x \delta_1 - y \delta_2 \rvert}{\lvert x - y \rvert} \le \varepsilon \, \frac{\lvert x \rvert + \lvert y \rvert}{\lvert x - y \rvert} . $$ {#eq:flp-cancel}
The factor $(\lvert x \rvert + \lvert y \rvert)/\lvert x - y \rvert$ is large when $x$ and $y$ are close. The subtraction creates no error, but it keeps the absolute errors of $\hat{x}$ and $\hat{y}$ while the result becomes small.

::: definition def:flp-cancellation (Catastrophic cancellation)
The subtraction of two approximate numbers $\hat{x}$ and $\hat{y}$ of the same sign with $\lvert x - y \rvert \ll \lvert x \rvert + \lvert y \rvert$ is a **catastrophic cancellation** when the errors of $\hat{x}$ and $\hat{y}$ are large compared with $x - y$. Then the leading digits of $\hat{x}$ and $\hat{y}$ agree and cancel, and the digits that remain are mostly the old errors.
:::

::: lean def:flp-cancellation
:::

In the example, $\operatorname{fl}(\cos x)$ has the error $3.9 \cdot 10^{-17}$ and $1 - \cos x \approx 7.2 \cdot 10^{-17}$, so @eq:flp-cancel allows a relative error near 1.

A non-example: if $x$ and $y$ are exact numbers of $F$, then $\varepsilon = 0$, and by @lem:flp-sterbenz their difference is exact when they are within a factor 2. This benign cancellation loses nothing. But $1.000001 - 1$ is wrong in about the tenth digit, because the input $1.000001$ was rounded when it was read.

## Rewriting the formula

Cancellation is a property of a formula, not of the function. The identity $1 - \cos x = 2 \sin^2(x/2)$ gives
$$ \frac{1 - \cos x}{x^2} = \frac{2 \sin^2 (x/2)}{x^2} , $$ {#eq:flp-cos-stable}
with only products and quotients on the right. @fig:flp-cancellation compares the two formulas.

::: figure fig:flp-cancellation {fig=c1-flp-cancellation width=0.9}
The computed value of $(1 - \cos x)/x^2$ (dots) and of $2 \sin^2(x/2)/x^2$ (accent) in double precision, for 400 values of $x$ from $10^{-8.3}$ to $10^{-0.5}$ on a scale of powers of ten. The second formula has a relative error below $8u$ everywhere. The first loses about half of its digits at $x = 10^{-4}$, gives $0.77$ at $x = 1.2 \cdot 10^{-8}$, and gives $0$ below about $10^{-8}$, where $\cos x$ rounds to $1$.
:::

Three more rewrites are standard. For large $x$, $\sqrt{x + 1} - \sqrt{x} = 1/(\sqrt{x + 1} + \sqrt{x})$. For small $x$, Go computes $e^{x} - 1$ as `math.Expm1(x)` and $\log(1 + x)$ as `math.Log1p(x)`, to full relative accuracy. No formula in terms of $1 + x$ can do this, since the digits of $x$ that fall off in $1 + x$ are lost before $\log$ is called.

## The quadratic formula

The roots of $ax^2 + bx + c$ with $b^2 > 4ac$ are $(-b \pm \sqrt{b^2 - 4ac})/(2a)$. When $b^2 \gg 4\lvert ac \rvert$, one sign subtracts nearly equal numbers: the square root has an error near $u \lvert b \rvert$, and the small root is about $\lvert c/b \rvert$, so its relative error can be about $u b^2 / \lvert ac \rvert$.

For $x^2 + 10^{8} x + 1$ the small root is $-1.0000000000000001 \cdot 10^{-8}$ to 17 digits. The school formula gives $-7.450580596923828 \cdot 10^{-9}$, wrong by 25 percent. The cure uses the sign of $b$:
$$ q = -\frac{b + \operatorname{sign}(b) \sqrt{b^2 - 4ac}}{2} $$ {#eq:flp-q}
adds two numbers of the same sign, and the roots are $x_1 = q/a$ and $x_2 = c/q$, because $x_1 x_2 = c/a$.

```go file=examples/C1/floating/cancel.go region=quadratic
d := math.Sqrt(b*b - 4*a*c)
q := -(b + math.Copysign(d, b)) / 2 // b and sign(b) d have one sign
if q == 0 {                         // b = 0 and c = 0: a double root 0
    return 0, 0
}
return q / a, c / q // x1 x2 = c/a gives the second root
```

::: proposition prop:flp-quadratic-stable (The stable quadratic formula)
Let $a$, $b \ne 0$ and $c$ be numbers of $F$ with $b^2 > 4ac$, and let the computed discriminant be $d(1 + \epsilon)$ with $d = b^2 - 4ac$ and $\lvert \epsilon \rvert \le \epsilon_d < 1$. Under the standard model the roots computed by @eq:flp-q satisfy
$$ \hat{x}_i = x_i (1 + \rho_i) , \qquad \lvert \rho_i \rvert \le \frac{\epsilon_d}{2} + 3u + O(u^2 + \epsilon_d^2) , \quad i = 1, 2 . $$
:::

::: proof
The computed square root is $\sqrt{d (1 + \epsilon)} \, (1 + \delta_1) = \sqrt{d} \, (1 + \eta)$ with $\lvert \eta \rvert \le \epsilon_d/2 + u + O(u^2 + \epsilon_d^2)$, since $\sqrt{1 + \epsilon} = 1 + \epsilon/2 + O(\epsilon^2)$. The numbers $b$ and $\operatorname{sign}(b) \sqrt{d}$ have the same sign, so the sum in @eq:flp-q has the size $\lvert b \rvert + \sqrt{d}$, and the computed sum is
$$ \bigl( \lvert b \rvert + \sqrt{d} (1 + \eta) \bigr)(1 + \delta_2) = \bigl( \lvert b \rvert + \sqrt{d} \bigr) \Bigl( 1 + \frac{\sqrt{d}}{\lvert b \rvert + \sqrt{d}} \, \eta \Bigr) (1 + \delta_2) $$
up to its sign. The fraction is at most 1. The division by 2 is exact, so $\hat{q} = q(1 + \rho)$ with $\lvert \rho \rvert \le \epsilon_d/2 + 2u + O(u^2 + \epsilon_d^2)$. Then $\hat{x}_1 = (q/a)(1 + \rho)(1 + \delta_3)$ and $\hat{x}_2 = (c/q)(1 + \delta_4)/(1 + \rho)$, and both relative errors are at most $\epsilon_d/2 + 3u$ to first order.
:::

::: lean prop:flp-quadratic-stable
:::

When $ac \le 0$ the discriminant adds two nonnegative terms and $\epsilon_d \le 2u + u^2$. When $0 < 4ac \le b^2/2$, @eq:flp-cancel gives $\epsilon_d \le 4u$ to first order. So the roots have relative errors of at most about $5u$. Only when $b^2 \approx 4ac$ does the discriminant cancel; the roots are then near a double root, where every method loses digits (@sec:flp-conditioning). @fig:flp-quadratic shows both formulas for $x^2 + bx + 1$.

::: figure fig:flp-quadratic {fig=c1-flp-quadratic width=0.9}
The relative error of the small root of $x^2 + bx + 1$ in double precision, for $b$ from $10$ to $10^{9}$, both axes in powers of ten. The school formula (dots) has an error that grows like $b^2 u$ (dashed line) and reaches 1 near $b = 10^{8}$. The stable formula @eq:flp-q (accent) stays below $2u$. Errors below $10^{-17}$ are drawn at $10^{-17}$.
:::

The Go example prints the school and the stable small root for $b = 10^{8}$:

```text
-7.450580596923828e-09 -1e-08
```

## The variance

Cancellation also hides in harmless formulas. The sample variance of $x_1, \dots, x_n$ with the mean $m$ is
$$ s^2 = \frac{1}{n - 1} \sum_{i = 1}^{n} (x_i - m)^2 = \frac{1}{n - 1} \Bigl( \sum_{i = 1}^{n} x_i^2 - n m^2 \Bigr) . $$ {#eq:flp-variance}
The second form needs one pass through the data, but subtracts two large numbers:

```go file=examples/C1/floating/cancel.go region=variance-one-pass
s, q := 0.0, 0.0 // the sums of x_i and of x_i^2
for _, xi := range x {
    s += xi
    q += float64(xi * xi)
}
n := float64(len(x))
m := s / n
return (q - float64(n*m*m)) / (n - 1) // two large numbers, nearly equal
```

The two-pass form subtracts the mean first, and adds the squares of small differences with small errors.

```go file=examples/C1/floating/cancel.go region=variance-two-pass
n := float64(len(x))
m := SumRecursive(x) / n
q := 0.0
for _, xi := range x {
    d := xi - m // small numbers, computed with a small error
    q += float64(d * d)
}
return q / (n - 1)
```

For the data $c + 4$, $c + 7$, $c + 13$, $c + 16$ the variance is $30$. The Go program prints the one-pass and two-pass values for $c = 10^{8}$ and $c = 10^{9}$:

```text
29.333333333333332 30
-170.66666666666666 30
```

For $c = 10^{9}$ the sum of squares is near $4 \cdot 10^{18}$, where the gap is $512$, larger than the difference $90$ that should remain. The one-pass formula is a bad algorithm for a good problem.

::: pitfall pit:flp-hidden-cancel
Do not look only for a minus sign. A sum of terms with different signs cancels too, as in the series $e^{-x} = \sum_k (-x)^k / k!$ for $x = 20$. Its terms reach $4.3 \cdot 10^{7}$, so the sum carries errors near $10^{-8}$, while $e^{-20} \approx 2.1 \cdot 10^{-9}$. Compute $1/e^{20}$ instead.
:::

::: check chk:flp-cancellation
1. Rewrite $\sqrt{x^2 + 1} - x$ for large $x > 0$ so that it does not cancel.
2. Find the factor $(\lvert x \rvert + \lvert y \rvert)/\lvert x - y \rvert$ of @eq:flp-cancel for $x = 1$ and $y = \cos 10^{-4}$.
3. For which sign of $b$ does the school formula lose the root $(-b + \sqrt{b^2 - 4ac})/(2a)$?
:::
