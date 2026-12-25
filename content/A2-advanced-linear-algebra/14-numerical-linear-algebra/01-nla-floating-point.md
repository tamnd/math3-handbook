---
title: Floating point
---

A computer stores a real number in a fixed number of binary digits. N1 described the format `float64` (@def:num-float): a number is $\pm m \cdot 2^{E - 52}$ with an integer $m$ of 53 binary digits, and the stored value $\operatorname{fl}(x)$ of a real $x$ in range is the nearest such number. We need one number from this format.

::: definition def:nla-machine-epsilon (Machine epsilon) {lean="none: the rounding model is an assumption about the hardware; the proofs of backward stability are in C3"}
The **machine epsilon** $\varepsilon_{\mathrm{mach}}$ of a floating point format is the distance from 1 to the next larger floating point number. The unit roundoff is $u = \varepsilon_{\mathrm{mach}} / 2$.
:::

For `float64` the numbers between 1 and 2 have the spacing $2^{-52}$, so $\varepsilon_{\mathrm{mach}} = 2^{-52} \approx 2.2 \cdot 10^{-16}$ and $u = 2^{-53}$, the number of @prop:num-rounding. Some books, among them [@trefethenbau1997], use the name machine epsilon for $u$. @fig:nla-floating-line shows a toy format with three binary digits, where the gaps are large enough to see.

::: figure fig:nla-floating-line {fig=a2-nla-floating-line width=0.95}
The positive numbers of a toy format with three binary digits, $(1.d_1 d_2)_2 \cdot 2^e$ for $e = -2, \dots, 2$. In each interval $[2^e, 2^{e + 1})$ there are four numbers, and the gap doubles from one interval to the next. The gap after 1 is $\varepsilon_{\mathrm{mach}} = 2^{-2}$. The gap divided by the number stays between $\varepsilon_{\mathrm{mach}} / 2$ and $\varepsilon_{\mathrm{mach}}$.
:::

The IEEE standard rounds the result of each operation once (@rem:num-ieee). So for real numbers $x$ and $y$ that are stored exactly, and for each of the operations $\circ = +, -, \times, /$,
$$ \operatorname{fl}(x \circ y) = (x \circ y)(1 + \delta) , \qquad \lvert \delta \rvert \le u , $$ {#eq:nla-model}
as long as the result stays in range. All the analysis of this chapter uses only @eq:nla-model. A chain of operations multiplies such factors, and the next lemma collects them.

::: lemma lem:nla-gamma (Products of rounding factors)
Let $\lvert \delta_i \rvert \le u$ for $i = 1, \dots, n$ and $nu < 1$. Then $\prod_{i = 1}^{n} (1 + \delta_i) = 1 + \theta$ with
$$ \lvert \theta \rvert \le \gamma_n = \frac{nu}{1 - nu} . $$
:::

::: proof
Each factor is positive, so the product lies between $(1 - u)^n$ and $(1 + u)^n$. From $e^{-t} \ge 1 - t$ we get $e^{t} \le 1/(1 - t)$ for $0 \le t < 1$. So $(1 + u)^n \le e^{nu} \le 1/(1 - nu) = 1 + \gamma_n$. On the other side, $(1 - u)^n \ge 1 - nu \ge 1 - \gamma_n$ by Bernoulli's inequality. So $\lvert \theta \rvert \le \gamma_n$.
:::

::: lean lem:nla-gamma
:::

For $n u \le 0.01$ the bound is $\gamma_n \le 1.01 \, nu$. In `float64` that holds up to $n \approx 10^{14}$, so $\gamma_n$ is about $n$ times $u$.

::: proposition prop:nla-dot (Rounding error of an inner product) {lean="none: the rounding model is an assumption about the hardware; the proofs of backward stability are in C3"}
Let $x, y \in \mathbb{R}^n$ hold floating point numbers, and let $\hat{s}$ be the value of $s = \sum_i x_i y_i$ computed from left to right under @eq:nla-model. Then
$$ \hat{s} = \sum_{i = 1}^{n} x_i y_i (1 + \theta_i) , \quad \lvert \theta_i \rvert \le \gamma_n , \qquad \text{so} \qquad \lvert \hat{s} - s \rvert \le \gamma_n \sum_{i = 1}^{n} \lvert x_i y_i \rvert . $$ {#eq:nla-dot}
:::

::: proof
The product $x_i y_i$ is rounded once. The partial sum that first holds it is rounded at most $n - 1$ times more, once at each addition after it. So $x_i y_i$ reaches $\hat{s}$ multiplied by at most $n$ factors $1 + \delta$, and @lem:nla-gamma gives $\lvert \theta_i \rvert \le \gamma_n$. The bound on $\lvert \hat{s} - s \rvert$ follows by the triangle inequality.
:::

Read @eq:nla-dot in two ways. As a forward bound it says that $\hat{s}$ is close to $s$ when the terms do not cancel, that is, when $\sum \lvert x_i y_i \rvert$ is not much larger than $\lvert s \rvert$. If they cancel, the relative error of $\hat{s}$ can be large. The second reading is better. Put $\hat{y}_i = y_i (1 + \theta_i)$. Then $\hat{s} = x^{\mathsf T} \hat{y}$ exactly: the computed value is the exact inner product of $x$ with a vector $\hat{y}$ that differs from $y$ by a relative amount of at most $\gamma_n$ in each entry. The next section makes this second reading into a definition.

The products $Av$ and $AB$ are made of inner products, so the same bound holds for each entry. In particular $\lvert \operatorname{fl}(Av) - Av \rvert \le \gamma_n \lvert A \rvert \lvert v \rvert$, where $\lvert A \rvert$ is the matrix of the sizes of the entries and the inequality holds entry by entry.

::: check chk:nla-floating
1. The format `float32` keeps 24 binary digits. Find its $\varepsilon_{\mathrm{mach}}$ and $u$.
2. Find $\gamma_3$ for `float64` to two digits.
3. In `float64`, take $x = (1, 1)$ and $y = (1, -1 + 2^{-52})$. What does @eq:nla-dot say about the relative error of $\hat{s}$?
:::
