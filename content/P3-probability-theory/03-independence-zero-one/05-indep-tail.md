---
title: Tail events and Kolmogorov's 0-1 law
---

In the last section each question had the answer $0$ or $1$: infinitely many runs happen with probability $1$ or with probability $0$, and $L_n / \log_2 n$ tends to $1$ with probability $1$. None of these events changes when the first few tosses change. This section shows that such events always have the probability $0$ or $1$.

::: example ex:indep-change-start (Change the first tosses)
Take a sequence of fair tosses with seed $3$, and make a second sequence from it by changing each of its first $8$ tosses, a head to a tail and a tail to a head. After place $8$ the two sequences agree. The numbers of heads in the first $n$ tosses differ by at most $8$, so the frequencies of heads differ by at most $8/n$. So the frequency of the first sequence tends to $\frac12$ exactly when the frequency of the second one does.

The same holds for each question about the far end of the sequence. Are there infinitely many runs of $10$ heads? Does $\sum_n X_n / n$ converge, for $X_n = \pm 1$ by the tosses? Does the longest run $L_n$ satisfy $L_n / \log_2 n \to 1$? Each answer is the same for the two sequences. A question such as "is the first toss a head?" or "is the number of heads in the first $100$ tosses even?" can have different answers.
:::

@fig:indep-tail shows two sequences that differ only in their first $8$ tosses, and their frequencies of heads.

::: figure fig:indep-tail {fig=p3-indep-tail width=1.0 panels=2}
(a) The first $40$ places of two sequences of tosses with seed $3$. The second row has its first $8$ tosses changed and agrees with the first row after place $8$. (b) The frequency of heads in the first $n$ tosses of both sequences, for $n \le 2000$. The two curves differ by at most $8/n$, and they meet.
:::

## The tail σ-algebra

Let $X_1, X_2, \ldots$ be random variables. The σ-algebra $\sigma(X_{n+1}, X_{n+2}, \ldots)$ holds the events that do not depend on $X_1, \ldots, X_n$. An event that is in all of these σ-algebras does not depend on any finite part of the sequence.

::: definition def:indep-tail (The tail σ-algebra)
The **tail σ-algebra** of the sequence $X_1, X_2, \ldots$ is
$$ \mathcal{T} = \bigcap_{n \ge 1} \sigma(X_{n+1}, X_{n+2}, \ldots) . $$
An event of $\mathcal{T}$ is a **tail event**, and a random variable with values in $[-\infty, \infty]$ that is measurable for $\mathcal{T}$ is a tail variable. For a sequence of σ-algebras $\mathcal{F}_1, \mathcal{F}_2, \ldots$ the tail σ-algebra is $\bigcap_n \sigma\big( \bigcup_{k > n} \mathcal{F}_k \big)$.
:::

The intersection of σ-algebras is a σ-algebra, so $\mathcal{T}$ is one. Here are tail events and tail variables of a sequence of real random variables:

1. $\{\lim_n X_n \text{ exists}\}$, and $\limsup_n X_n$ and $\liminf_n X_n$. For each $n$, $\limsup_k X_k = \limsup_k X_{n+k}$ is a function of $X_{n+1}, X_{n+2}, \ldots$.
2. $\{\sum_n X_n \text{ converges}\}$, since convergence does not depend on the first $n$ terms. The sum of the series is not a tail variable: it changes when $X_1$ changes.
3. $\{\frac1n (X_1 + \cdots + X_n) \to 0\}$ and $\limsup_n \frac1n (X_1 + \cdots + X_n)$. The first $k$ terms add $\frac1n (X_1 + \cdots + X_k)$, which tends to $0$.
4. $\limsup_n A_n = \{A_n \text{ infinitely often}\}$ for events $A_n \in \sigma(X_n)$, or more generally with $A_n \in \sigma(X_n, \ldots, X_{n + r})$ for a fixed $r$.

The run events $A_n$ of @ex:indep-run-events use the windows $[n, n + r_n - 1]$, which start at $n$. So $\bigcup_{k \ge n} A_k$ is in $\sigma(X_n, X_{n+1}, \ldots)$, and $\limsup_k A_k = \bigcap_n \bigcup_{k \ge n} A_k$ is a tail event of the tosses.

## Kolmogorov's 0-1 law

The next theorem is **Kolmogorov's 0-1 law**. It says that the run events above, and all tail events of independent variables, are certain or impossible.

::: theorem thm:indep-kolmogorov-01 (Kolmogorov's 0-1 law)
Let $X_1, X_2, \ldots$ be independent random elements. Then each tail event $A$ has $\mathbb{P}(A) = 0$ or $\mathbb{P}(A) = 1$. The same holds for the tail σ-algebra of independent σ-algebras $\mathcal{F}_1, \mathcal{F}_2, \ldots$.
:::

::: proof
The plan is to show that $\mathcal{T}$ is independent of itself. Then a tail event $A$ satisfies $\mathbb{P}(A) = \mathbb{P}(A \cap A) = \mathbb{P}(A)^2$, and so $\mathbb{P}(A)$ is $0$ or $1$.

1. Fix $n$. The σ-algebras $\mathcal{G}_n = \sigma(X_1, \ldots, X_n)$ and $\sigma(X_{n+1}, X_{n+2}, \ldots)$ are independent, by @thm:indep-grouping with the blocks $\{1, \ldots, n\}$ and $\{n + 1, n + 2, \ldots\}$. The second one contains $\mathcal{T}$, so $\mathcal{G}_n$ and $\mathcal{T}$ are independent.
2. The union $\mathcal{P} = \bigcup_n \mathcal{G}_n$ is a π-system, since the $\mathcal{G}_n$ increase: two events of $\mathcal{P}$ lie in one $\mathcal{G}_n$, and so does their intersection. By step 1, the classes $\mathcal{P}$ and $\mathcal{T}$ are independent. By @thm:indep-pi-system, $\sigma(\mathcal{P}) = \sigma(X_1, X_2, \ldots)$ and $\mathcal{T}$ are independent.
3. $\mathcal{T} \subseteq \sigma(X_1, X_2, \ldots)$. So each $A \in \mathcal{T}$ is independent of itself.

For σ-algebras $\mathcal{F}_k$ the same proof works, with $\sigma(\mathcal{F}_1 \cup \cdots \cup \mathcal{F}_n)$ as $\mathcal{G}_n$.
:::

So the second lemma of Borel and Cantelli for mutually independent events has a weaker form that needs no computation: $\mathbb{P}(\limsup A_n)$ is $0$ or $1$. The 0-1 law does not say which. That is the work of the lemmas, of the strong law or of the next chapter.

::: proposition prop:indep-tail-constant (Tail variables are constant)
Let $Y$ be a tail variable of an independent sequence, with values in $[-\infty, \infty]$. Then there is a constant $c \in [-\infty, \infty]$ with $Y = c$ almost surely.
:::

::: proof
For each $y \in \mathbb{R}$ the event $\{Y \le y\}$ is a tail event, so $F(y) = \mathbb{P}(Y \le y)$ is $0$ or $1$. The function $F$ is nondecreasing. Put $c = \inf\{y \in \mathbb{R} : F(y) = 1\}$, with $\inf \varnothing = \infty$. If $c$ is finite, then $F(y) = 0$ for $y < c$ and $F(y) = 1$ for $y > c$. So $\mathbb{P}(Y \le c - 1/k) = 0$ and $\mathbb{P}(Y \le c + 1/k) = 1$ for each $k$, and by continuity $\mathbb{P}(Y < c) = 0$ and $\mathbb{P}(Y \le c) = 1$. So $Y = c$ almost surely. If $c = \infty$, then $\mathbb{P}(Y \le k) = 0$ for each $k$, and $Y = \infty$ almost surely. If $c = -\infty$, then $\mathbb{P}(Y \le -k) = 1$ for each $k$, and $Y = -\infty$ almost surely.
:::

For an independent sequence, $\limsup_n X_n$ and $\limsup_n \frac1n (X_1 + \cdots + X_n)$ are constants. Each of them can be $\pm \infty$. The longest run of @prop:indep-longest-run gives the tail variable $\lim_n L_n / \log_2 n$, where the limit exists, and the proposition says only that it is a constant. The lemmas say that the constant is $1$.

## The radius of a random power series

A power series $\sum_n a_n z^n$ has the radius of convergence $R = 1 / \limsup_n |a_n|^{1/n}$, by the formula of Cauchy and Hadamard ([[radius-of-convergence]]). For random coefficients $X_n$ the radius is a tail variable of the sequence, as in item 1 of the list above. So if the $X_n$ are independent, all samples give one radius. A simulation and a computation show which one.

::: example ex:indep-radius (Normal coefficients)
Let $X_1, X_2, \ldots$ be independent standard normal variables. The program estimates the radius by $R_N = 1 / \max_{N/2 < j \le N} |X_j|^{1/j}$, the largest of the last half of the terms. For $N = 10^4$ and the twenty seeds $101$ to $120$, the estimates lie between $0.9997$ and $0.9998$. The figure draws $R_N$ against $\log_{10} N$ for twenty samples.
:::

```go file=examples/P3/zeroone/zeroone.go region=radius
best := 0.0
for j := 1; j <= nmax; j++ {
    x := math.Abs(rng.NormFloat64())
    if 2*j > nmax {
        best = max(best, math.Log(x)/float64(j)) // log |X_j|^{1/j}
    }
}
return math.Exp(-best)
```

@fig:indep-radius draws the estimate $R_N$ for twenty samples.

::: figure fig:indep-radius {fig=p3-indep-radius width=0.8}
The estimate $R_N$ of the radius of convergence of $\sum_n X_n z^n$ with independent standard normal coefficients, against $\log_{10} N$, for twenty samples. The samples are spread for small $N$, and all of them close in on the radius $1$.
:::

::: proposition prop:indep-radius (The radius of a random power series)
Let $X_1, X_2, \ldots$ be independent with one law, and not almost surely $0$. Let $R$ be the radius of convergence of $\sum_n X_n z^n$.

1. If $\mathbb{E}[\log^+ |X_1|] < \infty$, then $R = 1$ almost surely.
2. If $\mathbb{E}[\log^+ |X_1|] = \infty$, then $R = 0$ almost surely.

Here $\log^+ t = \max(\log t, 0)$.
:::

::: proof
For part 1 we show that $\limsup_n |X_n|^{1/n} = 1$ almost surely. Fix $\varepsilon > 0$ and put $Z = \log^+ |X_1| / \varepsilon$. For $t \le n$, $\mathbb{P}(Z > n) \le \mathbb{P}(Z > t)$, so the tail formula for the mean (@prop:fub-tail-formula, used in Chapter 2) gives
$$ \sum_{n \ge 1} \mathbb{P}\big( |X_n| > e^{\varepsilon n} \big) = \sum_{n \ge 1} \mathbb{P}(Z > n) \le \int_0^\infty \mathbb{P}(Z > t) \, dt = \mathbb{E}[Z] < \infty . $$
By the first lemma, $|X_n| \le e^{\varepsilon n}$ for all large $n$, almost surely, so $\limsup_n |X_n|^{1/n} \le e^{\varepsilon}$. Take $\varepsilon = 1/k$ for all $k$: the limsup is at most $1$. For the other bound, there is $\delta > 0$ with $p = \mathbb{P}(|X_1| > \delta) > 0$, since $X_1$ is not almost surely $0$. The events $\{|X_n| > \delta\}$ are independent with the sum of probabilities $\infty$. By the second lemma, $|X_n| > \delta$ for infinitely many $n$, and for these $n$, $|X_n|^{1/n} > \delta^{1/n} \to 1$. So the limsup is at least $1$.

For part 2, fix $K > 0$ and put $Z = \log^+ |X_1| / K$. Then $\mathbb{E}[Z] = \infty$. Now $\mathbb{P}(Z > n) \ge \mathbb{P}(Z > t)$ for $t \ge n$, so $\sum_{n \ge 0} \mathbb{P}(Z > n) \ge \int_0^\infty \mathbb{P}(Z > t) \, dt = \infty$. By the second lemma, $|X_n| > e^{K n}$ for infinitely many $n$, almost surely. So $\limsup_n |X_n|^{1/n} \ge e^K$ for each $K$, and $R = 0$.
:::

The standard normal law has $\mathbb{E}[\log^+ |X_1|] \le \mathbb{E}|X_1| < \infty$, so $R = 1$, as the simulation shows. The Cauchy law also gives $R = 1$, although it has no mean. A law with the tail $\mathbb{P}(|X_1| > t) = 1 / \log t$ for $t \ge e$ gives $R = 0$ (@exr:indep-radius-laws).

::: check chk:indep-tail
1. Which of these are tail events of a sequence $X_1, X_2, \ldots$: $\{X_n > 0 \text{ for all } n\}$; $\{X_n > 0 \text{ for all large } n\}$; $\{\sup_n X_n < 1\}$; $\{\sum_n X_n^2 < \infty\}$?
2. Let $X_n = X$ for all $n$, for one random variable $X$. What is the tail σ-algebra? Why does this not contradict the 0-1 law?
3. Let $A_n$ be independent events. Show with the 0-1 law, and without the lemmas, that $\mathbb{P}(A_n \text{ infinitely often})$ is $0$ or $1$.
:::
