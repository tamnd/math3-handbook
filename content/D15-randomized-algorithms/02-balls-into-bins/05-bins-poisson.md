---
title: The Poisson approximation
---

An upper bound on the maximum load needs only the law of one load. A lower bound is harder. The maximum load is small only if every bin stays small, and these $n$ events are dependent. If the loads were independent, the probability would be a product of $n$ equal factors. The loads are not independent, but they are close to independent [[poisson-distribution|Poisson]] variables. This section makes that precise, and then proves that the maximum load is at least $\ln n/\ln \ln n$ with high probability.

Fix $n \ge 1$. For $k \ge 0$, let $X^{(k)} = (X^{(k)}_1, \dots, X^{(k)}_n)$ be the loads when $k$ balls are thrown into $n$ bins as in @def:bins-model. For $m > 0$, let $Y^{(m)} = (Y^{(m)}_1, \dots, Y^{(m)}_n)$ be $n$ independent random variables, each with the law $\operatorname{Poisson}(m/n)$. Then $S = Y^{(m)}_1 + \dots + Y^{(m)}_n$ has the law $\operatorname{Poisson}(m)$, by @thm:jd-poisson-sum. The vector $Y^{(m)}$ is the Poisson model of the loads. Each $Y^{(m)}_j$ has the same mean $m/n$ as $X^{(m)}_j$, and for large $n$ the law $\operatorname{Bin}(m, \frac{1}{n})$ of $X^{(m)}_j$ is close to $\operatorname{Poisson}(m/n)$, by @thm:poisson-limit. @fig:bins-poisson shows the two laws.

::: figure fig:bins-poisson {fig=d15-bins-poisson width=0.8}
The law $\operatorname{Bin}(n, \frac{1}{n})$ of one load, for $n = 5$ and $n = 50$ (bars), against the law $\operatorname{Poisson}(1)$ (dots), at the loads $k = 0, \dots, 5$. The total variation distance to the Poisson law is $0.0626$ for $n = 5$ and $0.0056$ for $n = 50$.
:::

The first fact is exact. If we condition the Poisson model on its total, we get the loads of balls in bins.

::: proposition prop:bins-poisson-conditional (The Poisson model given its sum) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Let $n \ge 1$ and $m > 0$, and let $S = Y^{(m)}_1 + \dots + Y^{(m)}_n$. For each integer $k \ge 0$, the law of $Y^{(m)}$ given $S = k$ is the law of $X^{(k)}$. This law does not depend on $m$.
:::

::: proof
Let $k_1, \dots, k_n \ge 0$ be integers with $k_1 + \dots + k_n = k$, and let $\lambda = m/n$. The $Y^{(m)}_j$ are independent, and $S$ has the law $\operatorname{Poisson}(n\lambda)$. So
$$ \begin{aligned} \mathbb{P}\bigl(Y^{(m)} = (k_1, \dots, k_n) \mid S = k\bigr) &= \frac{\prod_{j} e^{-\lambda}\lambda^{k_j}/k_j!}{e^{-n\lambda}(n\lambda)^k/k!} \\ &= \frac{k!}{k_1! \cdots k_n!} \cdot \frac{1}{n^k} . \end{aligned} $$
The powers of $e^{-\lambda}$ and of $\lambda$ cancel, since $\sum_j k_j = k$. On the other side, the $k$ balls give the loads $(k_1, \dots, k_n)$ exactly when $k_j$ of them go into the bin $j$ for each $j$. There are $k!/(k_1! \cdots k_n!)$ ways to choose which balls go into which bin, and each way has probability $n^{-k}$. So $\mathbb{P}(X^{(k)} = (k_1, \dots, k_n))$ is the same number. If the $k_j$ do not sum to $k$, both probabilities are $0$.
:::

With this fact, an expectation in the true model is at most a fixed factor times the same expectation in the Poisson model. This is the **Poisson approximation for balls and bins**. A function $f \colon \{0, 1, 2, \dots\}^n \to [0, \infty)$ of the loads may be the indicator of an event, such as the event that every load is at most $3$.

::: theorem thm:bins-poisson (Poisson approximation) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Let $n \ge 1$ and $m \ge 1$ be integers. Let $f \colon \{0, 1, 2, \dots\}^n \to [0, \infty)$, and put $g(k) = \mathbb{E}f(X^{(k)})$ for $k \ge 0$. Assume that $\mathbb{E}f(Y^{(m)})$ is finite.

1. In all cases, $\mathbb{E}f(X^{(m)}) \le e\sqrt{m} \; \mathbb{E}f(Y^{(m)})$.
2. If $g$ is nonincreasing, that is $g(k+1) \le g(k)$ for every $k \ge 0$, then $\mathbb{E}f(X^{(m)}) \le 2 \, \mathbb{E}f(Y^{(m)})$.
:::

::: proof
Let $S = Y^{(m)}_1 + \dots + Y^{(m)}_n$. By @prop:bins-poisson-conditional, $\mathbb{E}[f(Y^{(m)}) \mid S = k] = g(k)$ for each $k \ge 0$. So, by the law of total expectation,

$$ \mathbb{E}f(Y^{(m)}) = \sum_{k \ge 0} g(k) \, \mathbb{P}(S = k) . $$ {#eq:bins-poisson-total}

All terms are at least $0$.

Part 1. Keep only the term $k = m$ in @eq:bins-poisson-total. This gives $\mathbb{E}f(Y^{(m)}) \ge g(m) e^{-m} m^m/m!$, that is $g(m) \le (m! \, e^m/m^m) \, \mathbb{E}f(Y^{(m)})$. It remains to show $m! \le e\sqrt{m}\,(m/e)^m$. The function $\ln$ is concave, so on each interval $[k-1, k]$ it lies above its chord, and
$$ \int_{k-1}^{k} \ln x \, dx \ge \frac{\ln(k-1) + \ln k}{2} \quad \text{for } k \ge 2 . $$
Add these for $k = 2, \dots, m$. The left sides give $\int_1^m \ln x \, dx = m\ln m - m + 1$. The right sides give $\ln m! - \frac{1}{2}\ln m$, since $\ln 1 = 0$. So $\ln m! \le m \ln m - m + 1 + \frac{1}{2}\ln m$, which is the claim.

Part 2. Keep the terms $k \le m$ in @eq:bins-poisson-total, and use $g(k) \ge g(m)$ for $k \le m$. This gives $\mathbb{E}f(Y^{(m)}) \ge g(m)\,\mathbb{P}(S \le m)$. It remains to show $\mathbb{P}(S \le m) \ge \frac{1}{2}$. For $a \ge 0$ let $F(a) = \sum_{k=0}^{m} e^{-a}a^k/k!$. The derivative of $F$ is a telescoping sum, $F'(a) = -e^{-a}a^m/m!$, and $F(a) \to 0$ as $a \to \infty$. So
$$ \mathbb{P}(S \le m) = F(m) = \frac{1}{m!}\int_m^\infty h(x)\,dx , \qquad h(x) = x^m e^{-x} . $$
Also $\frac{1}{m!}\int_0^\infty h(x)\,dx = 1$. So it suffices to show $\int_m^{2m} h \ge \int_0^m h$, and for that it suffices to show $h(m + t) \ge h(m - t)$ for $0 \le t < m$. Put $s = t/m$. Then
$$ \ln h(m+t) - \ln h(m-t) = m\Bigl(\ln\frac{1+s}{1-s} - 2s\Bigr) \ge 0 , $$
since $\ln\frac{1+s}{1-s} = 2(s + s^3/3 + s^5/5 + \cdots) \ge 2s$ for $0 \le s < 1$.
:::

The factor $2$ is not far from the truth. The values of $\mathbb{P}(S \le m)$ are $2/e = 0.735759$ for $m = 1$, $0.58304$ for $m = 10$ and $0.526562$ for $m = 100$. By the central limit theorem they tend to $\frac{1}{2}$. If $g$ is nondecreasing, the same proof works with the terms $k \ge m$ and the bound $\mathbb{P}(S \ge m) \ge \frac{1}{2}$, which @exr:bins-poisson-increasing proves.

::: pitfall pit:bins-poisson-monotone (Which function must be monotone)
In part 2 of @thm:bins-poisson the hypothesis is on $g$, the expectation as a function of the number of balls, and not on $f$ as a function of the loads. For an event $A$, the function $g(k) = \mathbb{P}(X^{(k)} \in A)$ is nonincreasing when adding a ball can only destroy $A$. The event that every load is at most $3$ has this property. For $n > 5$, the event that exactly $5$ bins are empty has neither property, and only part 1 applies to it.
:::

::: example ex:bins-poisson-counts (Counts against the Poisson model)
In a run with $m = n = 1000$ and the generator `rand.NewPCG(5, 1000)` of the Go package math/rand/v2, the numbers of bins with the loads $0, 1, 2, 3, 4, 5$ were $356$, $381$, $188$, $60$, $12$ and $3$. In the Poisson model the expected numbers are $1000\,e^{-1}/k!$, that is $367.879$, $367.879$, $183.940$, $61.313$, $15.328$ and $3.066$. The counts in the true model and in the Poisson model agree to within the random error.
:::

Now the lower bound. The event that every bin holds fewer than $k$ balls has a nonincreasing $g$, so part 2 of @thm:bins-poisson applies. In the Poisson model the $n$ loads are independent, and the probability is a product.

::: corollary cor:bins-max-load-lower (Lower bound on the maximum load) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Throw $m = n$ balls into $n \ge 443$ bins as in @def:bins-model. Then

$$ \mathbb{P}\Bigl(\max_j X_j \ge \frac{\ln n}{\ln \ln n}\Bigr) \ge 1 - \frac{1}{n} . $$ {#eq:bins-max-load-lower}
:::

::: proof
Let $k = \lceil \ln n/\ln \ln n \rceil$. The loads are integers, so $\max_j X_j \ge \ln n/\ln\ln n$ holds exactly when $\max_j X_j \ge k$. Let $A$ be the set of load vectors with all entries at most $k - 1$, and let $f$ be its indicator. Then $g(r) = \mathbb{P}(X^{(r)} \in A)$ is nonincreasing in $r$. Indeed, throw $r + 1$ balls; the first $r$ of them give loads with the law of $X^{(r)}$, and the last ball only adds to one load. So if the loads of all $r + 1$ balls lie in $A$, then the loads of the first $r$ balls lie in $A$. By part 2 of @thm:bins-poisson with $m = n$,
$$ \mathbb{P}(X^{(n)} \in A) \le 2\,\mathbb{P}(Y^{(n)} \in A) = 2 \prod_{j=1}^{n} \mathbb{P}(Y^{(n)}_j \le k - 1) . $$
Each $Y^{(n)}_j$ has the law $\operatorname{Poisson}(1)$, so $\mathbb{P}(Y^{(n)}_j \ge k) \ge \mathbb{P}(Y^{(n)}_j = k) = 1/(e\,k!)$. With $1 - x \le e^{-x}$,
$$ \mathbb{P}(X^{(n)} \in A) \le 2\Bigl(1 - \frac{1}{e\,k!}\Bigr)^{n} \le 2\exp\Bigl(-\frac{n}{e\,k!}\Bigr) . $$
The right side is at most $2\exp(-\ln(2n)) = \frac{1}{n}$ if

$$ k! \le \rho(n) , \qquad \text{where } \rho(n) = \frac{n}{e\ln(2n)} . $$ {#eq:bins-lower-condition}

It remains to check @eq:bins-lower-condition for every $n \ge 443$. The derivative of $\rho$ is $(\ln(2n) - 1)/(e\ln^2(2n))$, which is positive for $n \ge 2$, so $\rho$ increases. For $n \ge e^{e^3} = 5.28491 \cdot 10^8$, @exr:bins-lower-constants proves $k! \le n/(2e\ln n)$. Since $\ln(2n) \le 2\ln n$ for $n \ge 2$, this gives @eq:bins-lower-condition.

Now let $443 \le n < e^{e^3}$. Then $\ln n/\ln\ln n \le e^3/3 = 6.695$, so $k \le 7$. The function $\ell/\ln \ell$ increases for $\ell > e$, so $k$ is a nondecreasing function of $n$ for $n > e^e$, and each value of $k$ holds on an interval of $n$. On such an interval $k!$ is fixed and $\rho(n)$ increases. So if @eq:bins-lower-condition holds at one $n$ of the interval, it holds at every larger $n$ of the interval. It is enough to check $n = 443$ and the first $n$ of each later interval:

1. At $n = 443$ we have $k = 4$ and $\rho(443) = 24.013 \ge 4! = 24$.
2. From $n = 5504$ on, $k = 5$, and $\rho(5504) = 217.57 \ge 5! = 120$.
3. From $n = 332106$ on, $k = 6$, and $\rho(332106) = 9113.2 \ge 6! = 720$.
4. From $n = 24128092$ on, $k = 7$, and $\rho(24128092) = 501707.6 \ge 7! = 5040$.

The program in examples/D15/bins finds these first points and checks the four values.
:::

The condition @eq:bins-lower-condition fails for small $n$. For $n = 100$ we get $k = 4$, but $\rho(100) = 6.943 < 24$. The program tests each $n \le 200000$. The condition fails exactly for $3 \le n \le 83$ and for $94 \le n \le 442$, and it holds for every other $n \ge 3$. The last failure is at $n = 442$, where $\rho(442) = 23.967 < 24$. So $443$ is the least bound from which this proof covers every larger $n$.

For a given $n$ the proof gives more than the corollary says. For $n = 1000$ we get $k = 4$, and the proof gives $\mathbb{P}(\max_j X_j < 4) \le 2\exp(-1000/(24e)) = 4.41 \cdot 10^{-7}$, far below $1/n = 10^{-3}$. For $n = 10^6$ we get $k = 6$ and $720 \le \rho(10^6) = 25356$, and for $n = 10^9$ we get $k = 7$ and $5040 \le \rho(10^9) = 1.718 \cdot 10^7$.

So with one choice the maximum load lies between $\ln n/\ln\ln n$ and $3\ln n/\ln\ln n$ with high probability. @sec:bins-known states the sharper result of Raab and Steger: the maximum load is $(1 + o(1))\ln n/\ln\ln n$ with high probability.

::: check chk:bins-poisson

1. Let $n = 2$ and $m = 1$. Compute $\mathbb{P}(Y^{(1)} = (1, 0) \mid S = 1)$ and compare it with $\mathbb{P}(X^{(1)} = (1, 0))$.
2. Is $g(r) = \mathbb{P}(\text{some bin is empty after } r \text{ balls})$ nonincreasing in $r$?
3. Which step of the proof of @cor:bins-max-load-lower needs the Poisson model and not the true model?
:::
