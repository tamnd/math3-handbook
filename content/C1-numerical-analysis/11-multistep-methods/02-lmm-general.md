---
title: Linear multistep methods
---

The Adams methods combine one past value of $y$ with several values of $f$. Other methods use several values of $y$ too, like the method in @fig:lmm-opening. All of them have one form.

## The general form

::: definition def:lmm-method (Linear multistep method)
Let $k \ge 1$, and let $\alpha_0, \dots, \alpha_k$ and $\beta_0, \dots, \beta_k$ be real numbers with $\alpha_k = 1$ and $\lvert \alpha_0 \rvert + \lvert \beta_0 \rvert > 0$. The **linear multistep method** with $k$ steps and these coefficients computes $y_{n + k}$ from $y_n, \dots, y_{n + k - 1}$ by
$$ \sum_{j = 0}^{k} \alpha_j y_{n + j} = h \sum_{j = 0}^{k} \beta_j f_{n + j} , \qquad f_{n + j} = f(t_{n + j}, y_{n + j}) . $$ {#eq:lmm-method}
It is explicit if $\beta_k = 0$ and implicit otherwise. It needs $k$ starting values $y_0, \dots, y_{k - 1}$. For a function $y \in C^{1}$ let
$$ L[y, h](t) = \sum_{j = 0}^{k} \big( \alpha_j y(t + jh) - h \beta_j y'(t + jh) \big) . $$ {#eq:lmm-operator}
The [[local-truncation-error|local truncation error]] at step $n + k$ is $\tau_{n + k} = L[y, h](t_n)$, where $y$ solves @eq:osm-ivp.
:::

::: lean def:lmm-method
:::

The word linear refers to the values $f_{n + j}$, which enter linearly; $f$ itself may be nonlinear. The condition on $\alpha_0$ and $\beta_0$ says that the method has exactly $k$ steps. As in Chapter 10, $\tau_{n + k}$ is the amount by which the solution fails to satisfy the method. If the past values are exact and the method is explicit, it is the error $y(t_{n + k}) - y_{n + k}$ of the new value, because $\alpha_k = 1$. We say that the method has order $p$ if $\lvert \tau_{n + k} \rvert \le C h^{p + 1}$ for every $f$ with enough continuous derivatives, as in @def:osm-order.

Some examples, with $\alpha$ and $\beta$ listed from $j = 0$ to $j = k$:

- The Adams methods have $\alpha = (0, \dots, 0, -1, 1)$. AB2 has $\beta = (-\frac{1}{2}, \frac{3}{2}, 0)$.
- The [explicit midpoint rule]{.idx}, $y_{n + 2} - y_n = 2 h f_{n + 1}$, has $\alpha = (-1, 0, 1)$ and $\beta = (0, 2, 0)$. It replaces the derivative at $t_{n + 1}$ by the central difference.
- The [Milne-Simpson method]{.idx}, $y_{n + 2} - y_n = \frac{h}{3} (f_{n + 2} + 4 f_{n + 1} + f_n)$, applies Simpson's rule to the integral of $y'$ over two steps.
- The method of @fig:lmm-opening has $\alpha = (-5, 4, 1)$ and $\beta = (2, 4, 0)$.

The program carries out @eq:lmm-method for any coefficients. It collects the known part, and for an implicit method it solves $y_{n + k} = g + h \beta_k f(t_{n + k}, y_{n + k})$ by Newton's method or by fixed point iteration.

```go file=examples/C1/multistep/multistep.go region=lmm-step
g := make([]float64, len(start[0])) // the known part sum_{j<k} (h beta_j f_{n+j} - alpha_j y_{n+j})
for j := 0; j < k; j++ {
    for i := range g {
        g[i] += h*b[j]*fs[s+j][i] - a[j]*ys[s+j][i]
    }
}
y := g
if b[k] != 0 {
    y = implicit(f, jac, t, g, h*b[k], ys[s+k-1]) // y = g + h beta_k f(t_{n+k}, y)
}
```

::: definition def:lmm-characteristic (Characteristic polynomials)
The **characteristic polynomials of a multistep method** @eq:lmm-method are the **first characteristic polynomial** and the **second characteristic polynomial**
$$ \rho(\zeta) = \sum_{j = 0}^{k} \alpha_j \zeta^{j} , \qquad \sigma(\zeta) = \sum_{j = 0}^{k} \beta_j \zeta^{j} . $$ {#eq:lmm-rho-sigma}
:::

::: lean def:lmm-characteristic
:::

The pair $\rho, \sigma$ determines the method, so we can speak of the method $(\rho, \sigma)$. The $k$-step Adams methods have $\rho(\zeta) = \zeta^{k} - \zeta^{k - 1}$. The explicit midpoint rule and the Milne-Simpson method have $\rho(\zeta) = \zeta^{2} - 1$, and the method of @fig:lmm-opening has $\rho(\zeta) = \zeta^{2} + 4 \zeta - 5 = (\zeta - 1)(\zeta + 5)$. The second root, $-5$, will explain the explosion.

## The order from the coefficients

The order of a method is a property of its coefficients. Expand $L[y, h](t)$ by Taylor's theorem in powers of $h$. With $0^{0} = 1$, let
$$ C_0 = \sum_{j = 0}^{k} \alpha_j , \qquad C_q = \sum_{j = 0}^{k} \Big( \frac{j^{q}}{q!} \alpha_j - \frac{j^{q - 1}}{(q - 1)!} \beta_j \Big) \quad (q \ge 1) . $$ {#eq:lmm-constants}

::: theorem thm:lmm-order-conditions (Order conditions) {lean="none: the proof needs Taylor expansions with a remainder of y and y' at k + 1 points, and it is long"}
Let $y \in C^{p + 2}$. Then
$$ L[y, h](t) = C_0 y(t) + C_1 h y'(t) + \dots + C_{p + 1} h^{p + 1} y^{(p + 1)}(t) + O(h^{p + 2}) . $$ {#eq:lmm-expansion}
The method @eq:lmm-method has order $p$ if and only if $C_0 = C_1 = \dots = C_p = 0$. In this case $\tau_{n + k} = C_{p + 1} h^{p + 1} y^{(p + 1)}(t_n) + O(h^{p + 2})$.
:::

::: proof
By Taylor's theorem, for each component,
$$ y(t + jh) = \sum_{q = 0}^{p + 1} \frac{(jh)^{q}}{q!} y^{(q)}(t) + O(h^{p + 2}) , \qquad h \, y'(t + jh) = \sum_{q = 1}^{p + 1} \frac{j^{q - 1} h^{q}}{(q - 1)!} y^{(q)}(t) + O(h^{p + 2}) . $$
Multiply by $\alpha_j$ and $\beta_j$, take the difference and add over $j$. The coefficient of $h^{q} y^{(q)}(t)$ is $C_q$, and this is @eq:lmm-expansion. If $C_0 = \dots = C_p = 0$, it gives $\tau_{n + k} = C_{p + 1} h^{p + 1} y^{(p + 1)}(t_n) + O(h^{p + 2})$, so the order is $p$. Conversely, let $C_q \ne 0$ for some $q \le p$, and take the least such $q$. The function $y(t) = t^{q}/q!$ solves $y' = t^{q - 1}/(q - 1)!$, and it is a polynomial of degree $q$. Its Taylor expansion at $t = 0$ ends with the term $q$, so the expansion is exact, and $L[y, h](0) = C_q h^{q}$. This is not $O(h^{p + 1})$, so the method does not have order $p$.
:::

The conditions are linear in the coefficients. A method with $k$ steps has $2k + 1$ free coefficients after $\alpha_k = 1$, and the conditions $C_0 = \dots = C_p = 0$ are $p + 1$ linear equations. So we can expect order $2k$ for an implicit and $2k - 1$ for an explicit method. @sec:lmm-first-barrier shows that stability does not allow this.

The constants are exact fractions, and the program computes them with `math/big`, so that a zero is a true zero and not a rounding error. `Order` returns the least $q$ with $C_q \ne 0$, minus one, and $C_{p + 1}$.

```go file=examples/C1/multistep/multistep.go region=order-constants
C := make([]*big.Rat, qmax+1)
C[0] = new(big.Rat)
for _, a := range m.Alpha {
    C[0].Add(C[0], a)
}
for q := 1; q <= qmax; q++ {
    C[q] = new(big.Rat)
    for j := 0; j <= m.K(); j++ {
        jq := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(j)), big.NewInt(int64(q)), nil))
        jq1 := new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(j)), big.NewInt(int64(q-1)), nil))
        fq := new(big.Rat).SetInt(new(big.Int).MulRange(1, int64(q)))            // q!
        fq1 := new(big.Rat).SetInt(new(big.Int).MulRange(1, int64(q-1)))         // (q-1)!, and 0! = 1
        t := new(big.Rat).Mul(jq.Quo(jq, fq), m.Alpha[j])                        // j^q / q! alpha_j
        C[q].Add(C[q], t.Sub(t, new(big.Rat).Mul(jq1.Quo(jq1, fq1), m.Beta[j]))) // - j^(q-1) / (q-1)! beta_j
    }
}
return C
```

For the Milne-Simpson method, $\alpha = (-1, 0, 1)$ and $\beta = (\frac{1}{3}, \frac{4}{3}, \frac{1}{3})$:
$$ \begin{gathered} C_0 = 0 , \quad C_1 = 2 - 2 = 0 , \quad C_2 = 2 - 2 = 0 , \\ C_3 = \tfrac{8}{6} - \tfrac{4}{3} = 0 , \quad C_4 = \tfrac{16}{24} - \tfrac{2}{3} = 0 , \quad C_5 = \tfrac{32}{120} - \tfrac{5}{18} = -\tfrac{1}{90} . \end{gathered} $$
So it has order 4 with only two steps. For the method of @fig:lmm-opening, $C_0 = C_1 = C_2 = C_3 = 0$ and $C_4 = \frac{1}{6}$, so it has order 3.

## The error constant

The constant $C_{p + 1}$ depends on the scale of the coefficients: the method $2 \rho, 2 \sigma$ is the same method with twice the constants. To compare methods we divide by $\sigma(1)$, the sum of the $\beta_j$.

::: definition def:lmm-error-constant (Error constant)
Let the method @eq:lmm-method have order $p \ge 1$. Its **error constant** is $C_{p + 1}/\sigma(1)$.
:::

::: lean def:lmm-error-constant
:::

We will see in @sec:lmm-consistency that $\sigma(1) \ne 0$ for every method of order at least 1 whose first characteristic polynomial has a simple root at 1. For the Adams methods $\sigma(1) = 1$, and the error constant is the constant $\gamma_p$ or $\gamma_p^{*}$ of @prop:lmm-adams-coefficients. Among methods of the same order, the one with the smaller error constant usually has the smaller global error [@hairer1993, Section III.2]. The table gives the error constants of the methods so far, as the program computes them.

| Method | $p$ | Error constant |
| --- | --- | --- |
| AB1, AB2, AB3, AB4 | 1, 2, 3, 4 | $\frac{1}{2}$, $\frac{5}{12}$, $\frac{3}{8}$, $\frac{251}{720}$ |
| AM1, AM2, AM3, AM4 | 1, 2, 3, 4 | $-\frac{1}{2}$, $-\frac{1}{12}$, $-\frac{1}{24}$, $-\frac{19}{720}$ |
| BDF2, BDF3, BDF4 | 2, 3, 4 | $-\frac{1}{3}$, $-\frac{1}{4}$, $-\frac{1}{5}$ |
| Milne-Simpson | 4 | $-\frac{1}{180}$ |
| method of @fig:lmm-opening | 3 | $\frac{1}{36}$ |

## Backward differentiation formulas

The Adams methods interpolate $f$. The other natural choice interpolates $y$. Let $P$ be the polynomial of degree at most $k$ with $P(t_{n + j}) = y_{n + j}$ for $j = 0, \dots, k$, and ask that it satisfies the equation at the new point: $P'(t_{n + k}) = f(t_{n + k}, y_{n + k})$. With the Lagrange basis of the nodes $0, \dots, k$, $P(t_n + sh) = \sum_j y_{n + j} \ell_j(s)$, so the condition reads
$$ \sum_{j = 0}^{k} \ell_j'(k) \, y_{n + j} = h f_{n + k} . $$ {#eq:lmm-bdf}
Divided by $\ell_k'(k)$, this is the **backward differentiation formula** with $k$ steps, BDF$k$. It is implicit, and $\sigma(\zeta) = \beta_k \zeta^{k}$ has only one term. For $k = 1$ it is the implicit Euler method. For $k = 2$, $\ell_0'(2) = \frac{1}{2}$, $\ell_1'(2) = -2$ and $\ell_2'(2) = \frac{3}{2}$, which gives
$$ y_{n + 2} - \tfrac{4}{3} y_{n + 1} + \tfrac{1}{3} y_n = \tfrac{2}{3} h f_{n + 2} . $$
If $y$ is a polynomial of degree at most $k$, the interpolant of its values is $y$, and @eq:lmm-bdf holds exactly. So $L[y, h] = 0$ for $y = 1, t, \dots, t^{k}$, which gives $C_0 = \dots = C_k = 0$ by the proof of @thm:lmm-order-conditions: BDF$k$ has order $k$. Its error constant is $-1/(k + 1)$.

```go file=examples/C1/multistep/multistep.go region=bdf
nodes := make([]int, k+1)
for j := range nodes {
    nodes[j] = j
}
m := Method{Name: "BDF" + itoa(k)}
for j := 0; j <= k; j++ {
    m.Alpha = append(m.Alpha, derivative(lagrange(nodes, j), k)) // l_j'(k)
    m.Beta = append(m.Beta, new(big.Rat))
}
m.Beta[k].SetInt64(1)
return normalize(m)
```

The BDF methods were proposed by Curtiss and Hirschfelder in 1952 for stiff problems from chemical kinetics [@curtiss1952], and they are the base of most stiff solvers today. Chapter 12 explains why. Here they raise a question: BDF$k$ has order $k$ for every $k$, so why do codes stop at $k = 5$ or $6$? The answer is zero-stability.

::: check chk:lmm-general
1. Write $\rho$ and $\sigma$ for AB3 and for BDF2.
2. Compute $C_0, \dots, C_3$ for AB2 and confirm the error constant $\frac{5}{12}$.
3. For which $a$ does $y_{n + 2} + a y_{n + 1} - (1 + a) y_n = h (f_{n + 1} + f_n)$ satisfy $C_0 = C_1 = 0$?
:::
