---
title: Replacement for sums
---

Before polynomials, take sums. This section proves a central limit theorem with an explicit error by the method of Lindeberg. We replace the variables by Gaussian ones, one at a time, and pay for each step with a third moment. P3 uses the same method under Lindeberg's condition (@thm:lind-replacement). Here we measure the error by third moments, since that form passes to polynomials in @sec:gsip-invariance.

Let $X_1, \dots, X_n$ be independent with $\mathbb{E}[X_i] = 0$, $\mathbb{E}[X_i^2] = 1$ and $\mathbb{E} \lvert X_i \rvert^3 < \infty$. Uniform signs are the main case. Let $a_1, \dots, a_n$ be real with $\sum_i a_i^2 = 1$, and put
$$ S = \sum_{i = 1}^n a_i X_i , \qquad \beta = \sum_{i = 1}^n \lvert a_i \rvert^3 \, \mathbb{E} \lvert X_i \rvert^3 . $$
For signs, $\beta = \sum_i \lvert a_i \rvert^3 \le \max_i \lvert a_i \rvert$, so $\beta$ is small when every influence $a_i^2$ is small.

The test functions need a bound on the change of the second derivative. If $\psi$ has two continuous derivatives and $\lvert \psi''(v) - \psi''(w) \rvert \le M \lvert v - w \rvert$ for all $v, w$, Taylor's formula with the integral remainder gives
$$ \begin{aligned} \Big\lvert \psi(w + d) - \psi(w) - \psi'(w) \, d - \frac{\psi''(w)}{2} \, d^2 \Big\rvert &= \Big\lvert \int_0^d \big( \psi''(w + u) - \psi''(w) \big) (d - u) \, du \Big\rvert \\ &\le \frac{M \lvert d \rvert^3}{6} . \end{aligned} $$ {#eq:gsip-taylor3}
If $\psi$ has a bounded third derivative, then $M = \lVert \psi''' \rVert_\infty$ works. Such a $\psi$ grows at most like $\lvert w \rvert^3$, so all the means below are finite.

::: proposition prop:gsip-sums (Replacement for sums) {lean="none: planned for Math3/D9/Ch09Invariance.lean, which is not written yet"}
Let $S$ and $\beta$ be as above, and let $Z$ be standard normal.

1. If $\psi : \mathbb{R} \to \mathbb{R}$ has two continuous derivatives and $\psi''$ is Lipschitz with the constant $M$, then
$$ \big\lvert \mathbb{E}[\psi(S)] - \mathbb{E}[\psi(Z)] \big\rvert \le K M \beta , \qquad K = \frac{1 + 2 \sqrt{2/\pi}}{6} \le 0.433 . $$
2. For all $u \in \mathbb{R}$, $\lvert \Pr[S \le u] - \Phi(u) \rvert \le 1.99 \, \beta^{1/4}$.
:::

::: proof
Part 1. Let $Y_1, \dots, Y_n$ be standard normal, independent of each other and of the $X_i$, on a product space. By part 2 of @prop:lind-gaussian-linear, $\sum_i a_i Y_i$ is normal with the variance $\sum_i a_i^2 = 1$, so it has the law of $Z$. For $0 \le t \le n$ let
$$ Z^{(t)} = (Y_1, \dots, Y_t, X_{t+1}, \dots, X_n) , \qquad S^{(t)} = \sum_{i \le t} a_i Y_i + \sum_{i > t} a_i X_i . $$
Then $S^{(0)} = S$, and $S^{(n)}$ has the law of $Z$. @fig:gsip-replace shows the rows $Z^{(t)}$. Two neighbouring rows differ in one place. Let $A_t = \sum_{i < t} a_i Y_i + \sum_{i > t} a_i X_i$, so $S^{(t-1)} = A_t + a_t X_t$ and $S^{(t)} = A_t + a_t Y_t$. Apply @eq:gsip-taylor3 with $w = A_t$ and $d = a_t X_t$, and take means. The variable $X_t$ is independent of $A_t$, so
$$ \mathbb{E}[\psi'(A_t) \, a_t X_t] = a_t \, \mathbb{E}[\psi'(A_t)] \, \mathbb{E}[X_t] = 0 , \qquad \mathbb{E}[\psi''(A_t) \, a_t^2 X_t^2] = a_t^2 \, \mathbb{E}[\psi''(A_t)] . $$
The same holds for $Y_t$, which has the same mean and variance. In the difference of the two means the terms of order $0$, $1$ and $2$ cancel, and
$$ \big\lvert \mathbb{E}[\psi(S^{(t-1)})] - \mathbb{E}[\psi(S^{(t)})] \big\rvert \le \frac{M}{6} \lvert a_t \rvert^3 \big( \mathbb{E} \lvert X_t \rvert^3 + \mathbb{E} \lvert Y_t \rvert^3 \big) . $$
Now $\mathbb{E} \lvert Y_t \rvert^3 = 2 \sqrt{2/\pi}$, and $\mathbb{E} \lvert X_t \rvert^3 \ge (\mathbb{E}[X_t^2])^{3/2} = 1$ since $\lVert X_t \rVert_2 \le \lVert X_t \rVert_3$ (@prop:lsp-inclusions). So $\mathbb{E} \lvert X_t \rvert^3 + \mathbb{E} \lvert Y_t \rvert^3 \le (1 + 2 \sqrt{2/\pi}) \, \mathbb{E} \lvert X_t \rvert^3$. Sum over $t$ and use the triangle inequality.

Part 2. Let $q(v) = 1 - 10 v^3 + 15 v^4 - 6 v^5$ for $0 \le v \le 1$, $q = 1$ on $(-\infty, 0)$ and $q = 0$ on $(1, \infty)$. Then $q'(v) = -30 v^2 (1 - v)^2$ and $q''(v) = -60 v (1 - v)(1 - 2v)$ on $[0, 1]$. Both vanish at $0$ and $1$, so $q$ has two continuous derivatives. On $[0, 1]$, $q'''(v) = -60 (1 - 6v + 6v^2)$ has the largest absolute value $60$, at the ends. So $q''$ is Lipschitz with the constant $60$. Let $\eta > 0$ and $\psi(s) = q((s - u)/\eta)$. Then $\psi''$ is Lipschitz with the constant $60/\eta^3$, and $\mathbf{1}\{s \le u\} \le \psi(s) \le \mathbf{1}\{s \le u + \eta\}$. @fig:gsip-step shows this step. By part 1 and $\Phi' \le 1/\sqrt{2 \pi}$,
$$ \Pr[S \le u] \le \mathbb{E}[\psi(S)] \le \mathbb{E}[\psi(Z)] + \frac{60 K \beta}{\eta^3} \le \Phi(u) + \frac{\eta}{\sqrt{2 \pi}} + \frac{60 K \beta}{\eta^3} . $$
The step $q((s - u + \eta)/\eta)$ lies between $\mathbf{1}\{s \le u - \eta\}$ and $\mathbf{1}\{s \le u\}$, and it gives the same bound for $\Phi(u) - \Pr[S \le u]$. For $a, b > 0$ the least value of $a \eta + b \eta^{-3}$ over $\eta > 0$ is $\frac{4}{3} a^{3/4} (3b)^{1/4}$, at $\eta = (3b/a)^{1/4}$. With $a = 1/\sqrt{2 \pi}$ and $b = 60 K \beta$ this is $\frac{4}{3} (2 \pi)^{-3/8} (180 K)^{1/4} \beta^{1/4} = 1.9882 \, \beta^{1/4}$.
:::

::: figure fig:gsip-replace {fig=d9-gsip-replace width=0.6}
The rows $Z^{(0)} = X$ to $Z^{(5)} = Y$ for $n = 5$. Row $t$ takes the first $t$ variables from $Y$ and the rest from $X$. The heavy frame marks the one place where row $t$ differs from row $t - 1$.
:::

::: figure fig:gsip-step {fig=d9-gsip-step width=0.75}
The indicator of $(-\infty, u]$, the indicator of $(-\infty, u + \eta]$ (dashed), and two smooth steps between them: $q$, with two continuous derivatives, and $r$ of @sec:gsip-tests, with three.
:::

The smooth step is costly. For $n$ uniform signs with equal weights $a_i = 1/\sqrt{n}$, $\beta = n^{-1/2}$, and part 2 gives $1.99 \, n^{-1/8}$, which is $0.354$ for $n = 10^6$. The true order is $1/\sqrt{n}$. The theorem of Berry and Esseen (@thm:lind-berry-esseen), proved in P3 for summands with the same law, gives $3/\sqrt{n} = 0.003$ here. For even $n$ the sum has an atom at $0$ of mass about $0.798/\sqrt{n}$, so no bound below about $0.399/\sqrt{n}$ is possible.

For summands with different laws we state the theorem in the form of [@odonnell2014, Section 5.2], and we do not prove it. Let $X_1, \dots, X_n$ be independent with $\mathbb{E}[X_i] = 0$ and $\sum_i \operatorname{Var}(X_i) = 1$, and let $S = \sum_i X_i$. Then $\lvert \Pr[S \le u] - \Phi(u) \rvert \le c \sum_i \mathbb{E} \lvert X_i \rvert^3$ for all $u$, with a universal constant $c$, and $c = 0.56$ is acceptable. The notes of that book credit the theorem to Berry [@berry1941] and to Esseen [@esseen1942], working independently. With $X_i = a_i x_i$ the right side is $c \beta$. We keep part 2 because its proof passes to polynomials, where characteristic functions do not help.

::: check chk:gsip-sums

1. Compute $\beta$ for $a = (\frac{3}{5}, \frac{4}{5})$ with uniform signs. Is part 2 of @prop:gsip-sums useful here?
2. Why must $X_t$ and $Y_t$ have the same mean and the same variance in the proof of part 1?
3. For which $\eta$ is the bound in the proof of part 2 smallest when $\beta = 10^{-4}$?
:::
