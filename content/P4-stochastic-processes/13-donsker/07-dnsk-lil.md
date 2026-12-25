---
title: The law of the iterated logarithm
---

How far from $0$ does one walk go, if we follow it forever? The central limit theorem says that $S_n / \sqrt n$ is of the order $\sigma$ at a fixed large $n$. But over all $n$ the ratio is not bounded almost surely, since there are more and more nearly independent chances to be large. Let
$$ \psi(t) = \sqrt{2 t \log \log t} , \qquad t > e . $$ {#eq:dnsk-psi}
By @thm:bpth-lil this is the right size for a Brownian motion. The embedding carries the result to walks. It is the statement @prop:slaw-lil, which was left without a proof there.

::: theorem thm:dnsk-hartman-wintner (Law of the iterated logarithm, Hartman and Wintner) {lean="none: the proof rests on the Skorokhod embedding and on the law of the iterated logarithm for Brownian motion, which are not in Lean yet"}
Let $\xi_1, \xi_2, \ldots$ be i.i.d. with the mean $0$ and the variance $\sigma^2 \in (0, \infty)$, and let $S_n = \xi_1 + \cdots + \xi_n$. Then almost surely
$$ \limsup_{n \to \infty} \frac{S_n}{\sigma \, \psi(n)} = 1 \qquad \text{and} \qquad \liminf_{n \to \infty} \frac{S_n}{\sigma \, \psi(n)} = -1 . $$
:::

::: proof
Let $\sigma = 1$. The upper and the lower limit are Borel functions of the sequence $(S_n)$. So the probability of the claim depends only on the law of the walk, and we may take the walk $S_n = B_{\tau_n}$ of @thm:dnsk-skorokhod-embedding.

*The path moves little between $t / q$ and $tq$.* Let $0 < \varepsilon \le 1$ and $q = 1 + \varepsilon$. We show that almost surely
$$ \limsup_{t \to \infty} \ \sup_{t/q \le s \le tq} \frac{\lvert B_s - B_t \rvert}{\psi(t)} \le 8 \sqrt\varepsilon . $$ {#eq:dnsk-short-moves}
If $q^j \le t \le q^{j+1}$, then all these $s$ lie in $I_j = [q^{j-1}, q^{j+2}]$. This interval has the length $\ell = q^{j-1} (q^3 - 1) \le 7 \varepsilon q^{j-1}$. By @cor:ctm-maximum for $B$ and $-B$, and by $\mathbb{P}(Z \ge x) \le \frac12 e^{-x^2/2}$ for $x \ge 0$ and $Z \sim N(0, 1)$,
$$ \mathbb{P}\big(\max_{u \in I_j} \lvert B_u - B_{q^{j-1}} \rvert \ge \lambda\big) \le 4 \, \mathbb{P}(B_\ell \ge \lambda) \le 2 e^{-\lambda^2 / (2 \ell)} . $$
For $\lambda = 2 \sqrt{\ell \log j}$ the bound is $2 j^{-2}$. By the lemma of Borel and Cantelli (@thm:borel-cantelli-first) almost surely the maximum is below $\lambda$ for all large $j$. Then $\lvert B_s - B_t \rvert \le 2 \lambda \le 4 \sqrt{7 \varepsilon q^{j-1} \log j}$ for these $s$ and $t$. On the other side $\psi(t)^2 \ge 2 q^j \log \log q^j$, and $\log \log q^j = \log j + \log \log q$. So the upper limit of the ratio is at most $4 \sqrt{7 \varepsilon / (2q)} \le \sqrt{56 \varepsilon} \le 8 \sqrt\varepsilon$.

*The walk and the path have the same size.* By the strong law $\frac{\tau_n}{n} \to 1$ almost surely. So for each $\varepsilon$ and all large $n$ we have $n/q \le \tau_n \le nq$, and by @eq:dnsk-short-moves the upper limit of $\lvert B_{\tau_n} - B_n \rvert / \psi(n)$ is at most $8 \sqrt\varepsilon$. Let $\varepsilon$ run through $1, \frac12, \frac13, \ldots$. Then almost surely
$$ \frac{S_n - B_n}{\psi(n)} \to 0 . $$ {#eq:dnsk-strong-approximation}

*From all times to whole numbers.* It remains to prove the claim for $B_n$. By @thm:bpth-lil the upper limit of $B_n / \psi(n)$ is at most $1$. By the same theorem there are times $t_i \to \infty$ with $B_{t_i} / \psi(t_i) \to 1$. Let $n_i = \lfloor t_i \rfloor$. By @eq:dnsk-short-moves, for each $\varepsilon$, $\lvert B_{n_i} - B_{t_i} \rvert / \psi(t_i) \to 0$. Also $\psi(n_i) / \psi(t_i) \to 1$. So $B_{n_i} / \psi(n_i) \to 1$, and the upper limit is $1$. The lower limit follows in the same way.
:::

The theorem is sharp in this sense. Almost surely the mean of the first $n$ steps satisfies
$$ \Big\lvert \frac{S_n}{n} \Big\rvert \le (1 + \varepsilon) \, \sigma \sqrt{\frac{2 \log \log n}{n}} \qquad \text{for all large } n , $$
and with $1 - \varepsilon$ in place of $1 + \varepsilon$ this fails for infinitely many $n$, for each $\varepsilon \in (0, 1)$.

::: pitfall pit:dnsk-lil (Two different limits)
At a fixed large $n$ the ratio $S_n / (\sigma \psi(n))$ is near $0$ with a high probability: it tends to $0$ in probability, since $S_n / (\sigma \sqrt n)$ has a limit law and $\log \log n \to \infty$. Almost surely it does not tend to $0$. Both are true. The times at which the ratio is near $1$ exist almost surely, but they are rare.
:::

## Why a simulation does not show it

The function $\log \log n$ grows extremely slowly. At $n = 10^6$ the bound $\psi(n) / \sqrt n$ is $2.29$, and at $n = 10^{100}$ it is $3.30$. For a normal variable $Z$ the probabilities $\mathbb{P}(\lvert Z \rvert > 2.29)$ and $\mathbb{P}(\lvert Z \rvert > 3.30)$ are $0.022$ and $0.00097$. So at the fixed time $n = 10^6$ the walk is outside of the bounds with a probability of about $2$ percent. A walk of $10^7$ steps passes through only $16$ intervals of the form $[e^j, e^{j+1}]$, so there are only a few nearly independent chances for $S_n / \sqrt n$ to be large.

@fig:dnsk-lil shows this for simulated walks. It illustrates the size of $S_n$. It is no evidence for the limit $1$: a different constant in the bound would look as good.

::: figure fig:dnsk-lil {fig=p4-dnsk-lil width=1.0 panels=2}
Simulated walks with $10^7$ steps $\pm 1$ from numpy seed $21$, on a logarithmic scale for $n \ge 10$. (a) $S_n / \sqrt n$ for four walks, with $\pm \psi(n) / \sqrt n$ dashed. (b) The largest value of $S_m / \psi(m)$ over $n \le m \le 10^7$ for the same walks. It says little about the limit $1$ as $n \to \infty$, since it stops at $10^7$. In (a) each narrow column of the picture shows only the least and the largest value in it.
:::

::: check chk:dnsk-lil
1. What are the upper limits of $\lvert S_n \rvert / (\sigma \psi(n))$ and of $S_n / \sqrt n$, almost surely?
2. Why is it not enough for the proof that $\frac{\tau_n}{n} \to 1$ in probability?
3. Does @thm:dnsk-donsker imply the theorem?
:::
