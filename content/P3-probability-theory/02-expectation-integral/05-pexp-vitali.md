---
title: Vitali's theorem and Scheffé's lemma
---

Uniform integrability is the exact condition that turns convergence in probability into convergence of the means. Before the theorem, here is a case where we can compute the distance in mean exactly.

::: example ex:pexp-coin-mean (The fraction of heads in mean)
Let $\bar X_n$ be the fraction of heads in $n$ tosses of a fair coin. The weak law of P1 says that $\bar X_n \to \frac12$ in probability. The variables are bounded by $1$, so the family is uniformly integrable. The distance in mean $\mathbb{E}|\bar X_n - \frac12|$, summed over the binomial law, is

| $n$ | $\mathbb{E}\lvert \bar X_n - \frac12\rvert$ | bound $\frac{1}{2\sqrt{n}}$ | $\sqrt{n} \, \mathbb{E}\lvert \bar X_n - \frac12\rvert$ |
| --- | --- | --- | --- |
| $10$ | $0.1230$ | $0.1581$ | $0.3891$ |
| $100$ | $0.0398$ | $0.0500$ | $0.3979$ |
| $1000$ | $0.0126$ | $0.0158$ | $0.3988$ |

The bound comes from Lyapunov's inequality, $\mathbb{E}|\bar X_n - \frac12| \le \sqrt{\operatorname{Var}(\bar X_n)} = \frac{1}{2\sqrt{n}}$. The last column tends to $\frac12 \sqrt{2/\pi} \approx 0.3989$, the mean of $\frac12 |Z|$ for a standard normal $Z$. This is the central limit theorem of Chapter 7 at work.
:::

## Vitali's theorem

N6 proves Vitali's theorem on a finite measure space (@thm:mct-vitali). Here is the form for random variables, with convergence in probability. We write $X_n \to X$ in $L^1$ when $\mathbb{E}|X_n - X| \to 0$; @sec:pexp-modes defines this mode in general.

::: theorem thm:pexp-vitali (Vitali's convergence theorem)
Let $X_1, X_2, \ldots$ be integrable random variables with $X_n \to X$ in probability. Then these two statements are equivalent:

1. the family $(X_n)$ is uniformly integrable;
2. $X$ is integrable and $\mathbb{E}|X_n - X| \to 0$.

If they hold, then $\mathbb{E}[X_n] \to \mathbb{E}[X]$.
:::

::: proof
We prove that 1 implies 2. The converse is @exr:pexp-vitali-converse.

First, $X$ is integrable. By the theorem of Riesz in N6 (@prop:lsp-riesz-subsequence), a subsequence $X_{n_k}$ tends to $X$ almost surely. By Fatou's lemma, $\mathbb{E}|X| \le \liminf_k \mathbb{E}|X_{n_k}| \le \sup_n \mathbb{E}|X_n|$, which is finite by @prop:pexp-ui-forms.

Next, fix $\varepsilon > 0$. The family $(X_n)$ and the single variable $X$ are uniformly integrable, so by part 2 of @prop:pexp-ui-forms there is $\delta > 0$ with $\mathbb{E}[|X_n| \mathbf{1}_A] < \varepsilon$ and $\mathbb{E}[|X| \mathbf{1}_A] < \varepsilon$ for each $n$ and each event $A$ with $\mathbb{P}(A) < \delta$. Let $A_n = \{|X_n - X| > \varepsilon\}$. Then
$$ \mathbb{E}|X_n - X| \le \varepsilon + \mathbb{E}\big[|X_n - X| \mathbf{1}_{A_n}\big] \le \varepsilon + \mathbb{E}\big[|X_n| \mathbf{1}_{A_n}\big] + \mathbb{E}\big[|X| \mathbf{1}_{A_n}\big] . $$
Since $X_n \to X$ in probability, $\mathbb{P}(A_n) < \delta$ for each large $n$, and then the right side is less than $3\varepsilon$. Finally, $|\mathbb{E}[X_n] - \mathbb{E}[X]| \le \mathbb{E}|X_n - X|$.
:::

Vitali's theorem contains the dominated convergence theorem, by part 2 of @prop:pexp-bounded-lp-ui, and it also needs only convergence in probability. For the spikes, $X_n \to 0$ almost surely, and $\mathbb{E}|X_n - 0| = 1$ does not tend to $0$: the theorem says that the family cannot be uniformly integrable, which we saw in @ex:pexp-ui-three-families. For the smaller spikes, $\mathbb{E}|X_n| = 1/\sqrt{n} \to 0$, as the theorem predicts.

::: pitfall pit:pexp-vitali-means (Convergent means do not give uniform integrability)
Convergence of the means $\mathbb{E}[X_n] \to \mathbb{E}[X]$ is weaker than statement 2. Let $X_n = n \, \mathbf{1}\{U < 1/n\} - n \, \mathbf{1}\{U > 1 - 1/n\}$. Then $\mathbb{E}[X_n] = 0$ for each $n$ and $X_n \to 0$ almost surely, but $\mathbb{E}|X_n| = 2$. Two spikes of opposite signs cancel in the mean. For nonnegative variables the cancellation cannot happen, and Scheffé's lemma below makes this exact.
:::

## Scheffé's lemma

For nonnegative variables, convergence of the means is enough. The same argument applies to densities, and then it gives a strong form of convergence of laws. Both forms are called **Scheffé's lemma**.

::: proposition prop:pexp-scheffe (Scheffé's lemma)
1. Let $X_n \ge 0$ with $X_n \to X$ almost surely and $\mathbb{E}[X_n] \to \mathbb{E}[X] < \infty$. Then $\mathbb{E}|X_n - X| \to 0$.
2. Let $\mu$ be a measure on a space $S$, and let $f_n$ and $f$ be probability densities with respect to $\mu$ with $f_n \to f$ $\mu$-almost everywhere. Then $\int |f_n - f| \, d\mu \to 0$, and the laws $P_n = f_n \mu$ and $P = f \mu$ satisfy
$$ \sup_{A} |P_n(A) - P(A)| = \frac12 \int |f_n - f| \, d\mu \to 0 . $$ {#eq:pexp-total-variation}
:::

::: proof
1. Since $|x| = 2x^+ - x$, we have $|X - X_n| = 2(X - X_n)^+ - (X - X_n)$. The variable $(X - X_n)^+$ tends to $0$ almost surely and lies between $0$ and $X$, which is integrable. By dominated convergence $\mathbb{E}[(X - X_n)^+] \to 0$. Also $\mathbb{E}[X - X_n] \to 0$ by the hypothesis. So $\mathbb{E}|X - X_n| \to 0$.

2. The first claim is part 1 on the measure space $(S, \mu)$, with $\int f_n \, d\mu = \int f \, d\mu = 1$; the proof did not use $\mu(S) = 1$, only that $f$ is integrable. For an event $A$, $P_n(A) - P(A) = \int_A (f_n - f) \, d\mu$. This is largest for $A = \{f_n > f\}$, where it is $\int (f_n - f)^+ \, d\mu$. Since $\int (f_n - f) \, d\mu = 0$, the positive and negative parts have equal integrals, each $\frac12 \int |f_n - f| \, d\mu$. The same bound holds for $P(A) - P_n(A)$.
:::

The left side of @eq:pexp-total-variation is the [[total-variation-distance]] of $P_n$ and $P$, as in P1, Chapter 12. It controls the probability of every event at once, so it is much stronger than the convergence in distribution of P1. Chapter 5 studies the weaker convergence, which is all that the central limit theorem gives.

::: example ex:pexp-scheffe-normal (Two normal laws)
The density of the normal law with mean $\frac1n$ and variance $1$ tends to the standard normal density at each point. The distance $\int |f_n - f| \, dx$ is $2\big(2\Phi(\frac{1}{2n}) - 1\big)$, where $\Phi$ is the standard normal distribution function. The program computes it from this formula and by the midpoint rule on $[-12, 12]$ with $200\,000$ cells; the two agree to $10^{-6}$.

| $n$ | $1$ | $2$ | $4$ | $8$ | $16$ |
| --- | --- | --- | --- | --- | --- |
| $\int \lvert f_n - f\rvert$ | $0.765850$ | $0.394825$ | $0.198953$ | $0.099671$ | $0.049860$ |

The distance is about $\frac{0.8}{n}$ for large $n$, since $2\Phi'(0) \cdot 2 \cdot \frac{1}{2n} = \frac{2}{\sqrt{2\pi}} \cdot \frac1n \approx \frac{0.798}{n}$.
:::

::: example ex:pexp-scheffe-uniform (Uniform laws on longer intervals)
Let $f_n$ be the uniform density on $[0, 1 + \frac1n]$ and $f$ the uniform density on $[0, 1]$. Then $f_n \to f$ at each point $x \neq 1$. On $[0, 1]$, $f - f_n = 1 - \frac{n}{n + 1} = \frac{1}{n + 1}$, and on $(1, 1 + \frac1n]$, $f_n - f = \frac{n}{n + 1}$. So $\int |f_n - f| = \frac{1}{n + 1} + \frac1n \cdot \frac{n}{n + 1} = \frac{2}{n + 1}$, and the event $A = [0, 1]$ has $P(A) - P_n(A) = \frac{1}{n + 1}$, half of the distance.
:::

::: check chk:pexp-vitali
1. Let $X_n = \bar X_n^2$ for the fraction $\bar X_n$ of heads in $n$ fair tosses. Does $\mathbb{E}[X_n]$ converge, and to which value?
2. Let $X_n \ge 0$ be uniformly integrable with $X_n \to 0$ in probability. Show that $\mathbb{E}[X_n] \to 0$.
3. In @ex:pexp-scheffe-uniform, find the total variation distance for $n = 9$.
:::
