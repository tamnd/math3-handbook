---
title: Donsker's theorem
---

Now let $\xi_1, \xi_2, \ldots$ be i.i.d. with the mean $0$ and the variance $\sigma^2 \in (0, \infty)$, as in @def:dnsk-rescaled-walk. By @prop:dnsk-fdd-tight two things are left to prove for $\widetilde{W}_n$: the convergence at finitely many times (@fig:dnsk-fdd shows it for two times), and tightness.

## Finitely many times

::: lemma lem:dnsk-fdd (Convergence at finitely many times) {lean="none: the proof needs the multivariate central limit theorem with independent increments, which is not in Lean yet"}
1. We have $\max_{k \le n} \lvert \xi_k \rvert / (\sigma \sqrt n) \to 0$ in probability.
2. For $t_1, \ldots, t_m \in [0, 1]$ we have $(\widetilde{W}_n(t_1), \ldots, \widetilde{W}_n(t_m)) \Rightarrow (B_{t_1}, \ldots, B_{t_m})$.
:::

::: proof
Divide the steps by $\sigma$. So we may take $\sigma = 1$.

1. For $\varepsilon > 0$ the union bound gives
$$ \mathbb{P}\big(\max_{k \le n} \lvert \xi_k \rvert > \varepsilon \sqrt n\big) \le n \, \mathbb{P}(\lvert \xi_1 \rvert > \varepsilon \sqrt n) \le \frac{1}{\varepsilon^2} \, \mathbb{E}\big[\xi_1^2 ; \lvert \xi_1 \rvert > \varepsilon \sqrt n\big] , $$
and the right side tends to $0$ by dominated convergence, since $\mathbb{E}[\xi_1^2] < \infty$.
2. Let $0 = t_0 < t_1 < \cdots < t_m \le 1$. This is enough, since $\widetilde{W}_n(0) = 0$. The increments
$$ D_i = \frac{S_{\lfloor n t_i \rfloor} - S_{\lfloor n t_{i-1} \rfloor}}{\sqrt n} , \qquad i = 1, \ldots, m , $$
are functions of disjoint blocks of steps, so they are independent. The block $i$ has $k_i = \lfloor n t_i \rfloor - \lfloor n t_{i-1} \rfloor$ steps, and $k_i / n \to t_i - t_{i-1} > 0$. By the central limit theorem (@thm:chf-clt) the sum of the block over $\sqrt{k_i}$ tends in law to $N(0, 1)$. Multiply by $\sqrt{k_i / n}$. By Slutsky's lemma (@thm:wconv-slutsky) $D_i \Rightarrow N(0, t_i - t_{i-1})$. The characteristic function of $(D_1, \ldots, D_m)$ is the product of those of the $D_i$. It converges to that of a vector of independent normal variables with the variances $t_i - t_{i-1}$. So the vectors converge in law (@thm:chf-cramer-wold). The sums $D_1 + \cdots + D_i$ are a continuous function of the vector, so
$$ \frac{1}{\sqrt n} \big(S_{\lfloor n t_1 \rfloor}, \ldots, S_{\lfloor n t_m \rfloor}\big) \Rightarrow (B_{t_1}, \ldots, B_{t_m}) . $$
The time $t_i$ lies in the interval $[\frac{k}{n}, \frac{k+1}{n}]$ with $k = \lfloor n t_i \rfloor$, and $\widetilde{W}_n$ is linear there. So $\lvert \widetilde{W}_n(t_i) - S_{\lfloor n t_i \rfloor} / \sqrt n \rvert \le \max_{k \le n} \lvert \xi_k \rvert / \sqrt n$, and for $t_i = 1$ the difference is $0$. By part 1 and @lem:dnsk-close the vectors $(\widetilde{W}_n(t_i))_i$ have the same limit.
:::

::: figure fig:dnsk-fdd {fig=p4-dnsk-fdd width=1.0 panels=2}
The pair $(\widetilde{W}_n(\frac12), \widetilde{W}_n(1))$ in $500$ simulated walks with the steps $E - 1$, from numpy seed $8$, for $n = 4$ and $n = 400$. The ellipses belong to $(B_{1/2}, B_1)$, which lies inside them with the probabilities $\frac12$ and $\frac{9}{10}$. For $n = 4$ all points satisfy $\widetilde{W}_n(\frac12) \ge -1$, and the cloud has a corner.
:::

## The maximum of a block

For tightness we need the maximum of $\lvert S_k \rvert$ in one block of steps. Kolmogorov's inequality (@thm:slaw-maximal) gives $\mathbb{P}(\max_{k \le n} \lvert S_k \rvert \ge L \sigma \sqrt n) \le L^{-2}$. This is not enough. A block of the length $\delta$ needs $L$ of the order $\varepsilon / \sqrt\delta$, so its bound is of the order $\delta / \varepsilon^2$, and the sum over $\frac1\delta$ blocks does not tend to $0$. The next lemma is better, since it uses the central limit theorem at the end of the block.

::: lemma lem:dnsk-maximal (The maximum of a block) {lean="none: the maximal inequality for walks has a long proof that is not in Lean yet"}
Let the steps have the variance $1$.

1. If $\lambda^2 \ge 2n$, then $\mathbb{P}\big(\max_{k \le n} \lvert S_k \rvert \ge 2 \lambda\big) \le 2 \, \mathbb{P}(\lvert S_n \rvert \ge \lambda)$.
2. We have
$$ \lim_{L \to \infty} \limsup_{n \to \infty} L^2 \, \mathbb{P}\big(\max_{k \le n} \lvert S_k \rvert \ge L \sqrt n\big) = 0 . $$ {#eq:dnsk-maximal}
:::

::: proof
1. Let $A_k$ be the event that $k$ is the first index with $\lvert S_k \rvert \ge 2 \lambda$, for $1 \le k \le n$. If $A_k$ happens and $\lvert S_n - S_k \rvert \le \lambda$, then $\lvert S_n \rvert \ge \lambda$. The event $A_k$ depends on the first $k$ steps and $S_n - S_k$ on the others. By Chebyshev's inequality $\mathbb{P}(\lvert S_n - S_k \rvert > \lambda) \le \frac{n - k}{\lambda^2} \le \frac12$. So
$$ \mathbb{P}(\lvert S_n \rvert \ge \lambda) \ge \sum_{k=1}^n \mathbb{P}(A_k) \, \mathbb{P}(\lvert S_n - S_k \rvert \le \lambda) \ge \frac12 \sum_{k=1}^n \mathbb{P}(A_k) , $$
and the last sum is the probability on the left side of the claim.
2. Let $L \ge \sqrt 8$ and use part 1 with $\lambda = \frac12 L \sqrt n$. Let $Z \sim N(0, 1)$. By the central limit theorem and Markov's inequality for $Z^4$,
$$ \limsup_{n \to \infty} \mathbb{P}\big(\max_{k \le n} \lvert S_k \rvert \ge L \sqrt n\big) \le 2 \, \mathbb{P}\big(\lvert Z \rvert \ge \tfrac L2\big) \le \frac{2 \cdot 16 \cdot \mathbb{E}[Z^4]}{L^4} = \frac{96}{L^4} . $$
So the upper limit in the claim is at most $96 / L^2$.
:::

The step has only a second moment, and still the maximum has the tail of a normal variable in the limit. The steps themselves need not have a fourth moment.

## The theorem

::: theorem thm:dnsk-donsker (Donsker's invariance principle) {lean="none: the proof rests on tightness in the continuous functions and on convergence at finitely many times, which are not in Lean yet"}
Let $\xi_1, \xi_2, \ldots$ be i.i.d. with the mean $0$ and the variance $\sigma^2 \in (0, \infty)$, let $\widetilde{W}_n$ be the rescaled walk, and let $B$ be a Brownian motion. Then
$$ \widetilde{W}_n \Rightarrow B \qquad \text{on } C[0, 1] . $$
This is **Donsker's invariance principle**, also called the functional central limit theorem.
:::

::: proof
Let $\sigma = 1$. By @lem:dnsk-fdd and @prop:dnsk-fdd-tight it is enough to show that the laws of $\widetilde{W}_n$ are tight. Since $\widetilde{W}_n(0) = 0$, by @thm:dnsk-tightness it is enough to show that they have a uniformly small modulus.

Let $\varepsilon > 0$, $0 < \delta \le 1$ and $n \ge \frac1\delta$, and let $m = \lceil n \delta \rceil$. Then $n \delta \le m \le 2 n \delta$. Cut $[0, 1]$ at the times $\frac mn, \frac{2m}{n}, \ldots$ below $1$. The blocks have the length $\frac mn \ge \delta$, except perhaps the last one, and there are at most $\frac1\delta + 1 \le \frac2\delta$ of them. On a block the path is linear between the times $\frac kn$. So its largest distance to its value at the start of the block is reached at such a time. Let $D_m = \max_{k \le m} \lvert S_k \rvert$. The distance is at least $c$ with a probability of at most $\mathbb{P}(D_m \ge c \sqrt n)$, with equality for a full block. By @eq:dnsk-block-bound
$$ \mathbb{P}\big(\omega_{\widetilde{W}_n}(\delta) \ge \varepsilon\big) \le \frac2\delta \, \mathbb{P}\Big(D_m \ge \frac{\varepsilon \sqrt n}{3}\Big) \le \frac2\delta \, \mathbb{P}\big(D_m \ge L \sqrt m\big) , \qquad L = \frac{\varepsilon}{3 \sqrt{2 \delta}} , $$
since $\sqrt n \ge \sqrt{m / (2 \delta)}$. Here $\frac2\delta = \frac{36 L^2}{\varepsilon^2}$. As $n \to \infty$ also $m \to \infty$, so
$$ \limsup_{n \to \infty} \mathbb{P}\big(\omega_{\widetilde{W}_n}(\delta) \ge \varepsilon\big) \le \frac{36}{\varepsilon^2} \, \limsup_{m \to \infty} L^2 \, \mathbb{P}\big(D_m \ge L \sqrt m\big) . $$
As $\delta \to 0$, $L \to \infty$, and the right side tends to $0$ by part 2 of @lem:dnsk-maximal.
:::

This proves @prop:brown-donsker. @exr:bmc-chentsov1956 proved it under the stronger condition $\mathbb{E}[\xi_1^4] < \infty$, by the moments of the increments. The word "invariance" says that the limit stays the same if we change the law of the steps.

::: corollary cor:dnsk-functionals (Limits of functionals) {lean="none: the proof rests on the Donsker invariance principle, which is not in Lean yet"}
Let $h : C[0, 1] \to \mathbb{R}$ be Borel and continuous at $B$ almost surely, that is, $\mathbb{P}(B \in D_h) = 0$. Then $h(\widetilde{W}_n) \Rightarrow h(B)$, for every law of the steps with the mean $0$ and a variance in $(0, \infty)$.
:::

::: proof
This is the mapping theorem (@thm:wconv-mapping) with @thm:dnsk-donsker.
:::

::: example ex:dnsk-integral (The area under a walk)
The functional $x \mapsto \int_0^1 x(t) \, dt$ is continuous. So $\int_0^1 \widetilde{W}_n(t) \, dt \Rightarrow \int_0^1 B_t \, dt$. The limit is a limit of sums of jointly normal variables, so it is normal. Its mean is $0$ and its variance is $\int_0^1 \int_0^1 \min(s, t) \, ds \, dt = \frac13$. By the trapezoid rule the integral on the left is
$$ \frac{1}{\sigma n^{3/2}} \Big( S_1 + S_2 + \cdots + S_{n-1} + \tfrac12 S_n \Big) , $$
so $n^{-3/2} (S_1 + \cdots + S_n) \Rightarrow N(0, \frac{\sigma^2}{3})$, since $S_n / n^{3/2} \to 0$ in probability.
:::

::: pitfall pit:dnsk-one-time (Convergence at each time is not enough)
The central limit theorem gives $\widetilde{W}_n(t) \Rightarrow B_t$ for each $t$. The limit law of the maximum does not follow from this. The proof needs the modulus for all $n$ at once, which comes from @lem:dnsk-maximal. The variance must be finite: for steps with $\mathbb{E}[\xi_1^2] = \infty$ the largest step need not be small compared with $\sqrt n$.
:::

::: check chk:dnsk-donsker
1. Which part of the proof fails if we use Kolmogorov's inequality in place of @lem:dnsk-maximal?
2. What is the limit law of $\widetilde{W}_n(1) - 2 \widetilde{W}_n(\frac12)$?
3. Let $\xi_k$ be i.i.d. with the mean $m$ and the variance $1$. To which process does the polygon through $(S_k - km) / \sqrt n$ at the times $\frac kn$ converge in law?
:::
