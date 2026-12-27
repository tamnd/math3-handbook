---
title: Exercises
---

::: exercise exr:gchn-triangle {level=1}
Let $c > 0$ and $f(x) = \frac{c - |x|}{c^2}$ for $|x| \le c$, and 0 outside.

1. Show that $h(X) = \log(c \sqrt e)$.
2. Compare with the uniform law on $[-c, c]$.
:::

::: exercise exr:gchn-units {level=1}
A temperature $X$ in degrees Celsius has $h(X) = 1.5$.

1. Find $h(2X)$, $h(X + 3)$ and $h\big( -\frac X4 \big)$.
2. Find the differential entropy of the same temperature in degrees Fahrenheit, $\frac95 X + 32$.
3. $X$ is stored with 8 binary digits after the point. About how many bits does one value need? Do the bits depend on the unit?
:::

::: exercise exr:gchn-ratios {level=1}
1. Find the ratio $\frac PN$ for which $C$ is $\frac12$, 1, 2 and 3 bits.
2. A link has $\frac PN = 3$. By which factor must the power grow for 3 bits?
3. Show that at a high ratio each further bit needs about 6 dB more.
:::

::: exercise exr:gchn-equal-channels {level=1}
1. Two channels have the noise power 1, and the budget is 6. Find the shares and the largest sum. Compare with all the power in one channel.
2. The budget $P$ is shared by $k$ channels with the same noise $N$. Which sum do you get, and what is its limit for $k \to \infty$?
:::

::: exercise exr:gchn-infinite-value {level=2}
1. Let $f(x) = \frac1{2 \sqrt x}$ on $(0, 1]$, and 0 elsewhere. Why is $f$ not tame? Show that $h(X)$ exists all the same, and compute it. (Use $X = U^2$ with $U$ uniform on $[0, 1]$.)
2. Let $f(x) = \frac1{x (\ln x)^2}$ on $\big( 0, \frac1e \big)$, and 0 elsewhere. Show that $f$ is a density, and that $-\int f \log f$ is $-\infty$.
:::

::: exercise exr:gchn-interval {level=2}
1. Let $X$ have a piecewise continuous density that is 0 outside of $[a, b]$, and let $h(X)$ exist. Show that $h(X) \le \log(b - a)$, with equality exactly for the uniform law.
2. Now you also know that $\mathbb{P}(X \le c) = \theta$ for a number $c$ with $a < c < b$ and $0 < \theta < 1$. Find the largest entropy and its density.
:::

::: exercise exr:gchn-exponential {level=2}
Let $m > 0$.

1. Let $X \ge 0$ have a piecewise continuous density, $\mathbb{E} X = m$, and an entropy. Show that $h(X) \le \log(em)$, with equality exactly for the exponential law.
2. Let $X$ be exponential with the mean $m = 1$. Compute the exact entropy of the whole part of $\frac X\Delta$. Compare it with $h(X) - \log \Delta$ for $\Delta = 1$ and $\Delta = 0.1$.
:::

::: exercise exr:gchn-two-antennas {level=2}
Two antennas receive the same signal, $Y_1 = x + Z_1$ and $Y_2 = x + Z_2$. The noises are independent with the law $\mathcal{N}(0, N)$. The sender has the power constraint $P$.

1. The receiver uses only $\frac12 (Y_1 + Y_2)$. Which rates can it reach?
2. Show that a receiver that uses both outputs in any way it likes cannot reach a rate above $\frac12 \log(1 + \frac{2P}N)$.
3. Show that this is less than twice the number for one antenna. When is it nearly twice as large?
:::

::: exercise exr:gchn-normal-pair {level=2}
Let $(X, Y)$ have a bivariate normal law (@def:bivariate-normal) with the variances $\sigma_1^2, \sigma_2^2 > 0$ and the correlation $\rho$, where $|\rho| < 1$. Let $f$ be the joint density, and put $h(X, Y) = -\mathbb{E} \log f(X, Y)$.

1. Show that $h(X, Y) = \log \big( 2 \pi e \, \sigma_1 \sigma_2 \sqrt{1 - \rho^2} \big)$.
2. Conclude that $I(X; Y) = h(X) + h(Y) - h(X, Y) = -\frac12 \log(1 - \rho^2)$.
3. Get @eq:gchn-capacity for a normal input from part 2.
:::

::: exercise exr:gchn-bit-energy {level=2}
In the model of @sec:gchn-parallel let $\rho = \frac rW$ be the number of bits in a second for each Hz.

1. Show that a rate $r$ below $C_W$ needs $\frac{E_b}{N_0} > \frac{2^\rho - 1}\rho$.
2. Show that the right side is strictly increasing in $\rho$, with the limit $\ln 2$ for $\rho \to 0$.
3. Compute it in decibels for $\rho = 6$, 2, 1 and 0.1.
4. A radio has $\frac{E_b}{N_0} = 3$ dB. Which $\rho$ is its limit?
:::

::: exercise exr:gchn-uniform-noise {level=2}
The noise $Z$ is uniform on $[-1, 1]$, and each input letter must lie in $[-1, 1]$.

1. Let $X$ have finitely many values in $[-1, 1]$. Show that $h(X + Z) - h(Z) \le 1$, and find an input with equality.
2. Give a code of the rate 1 without any error.
3. Show that each $(n, M)$ code has an average chance of success of at most $\frac{2^n}M$.
4. Now the inputs lie in $[-A, A]$ for a whole number $A \ge 1$. Answer parts 1 and 2 again.
:::

::: exercise exr:gchn-large-power {level=2}
1. Let $P \ge \sum_j (\max_i N_i - N_j)$. Find a formula for the shares of @thm:gchn-water-filling.
2. Compute the shares for the noise powers 1, 2 and 5 and the budget 13. Compare the best sum with the sum for equal shares.
3. Show that the difference between these two sums goes to 0 for $P \to \infty$ and every choice of the noise powers.
:::

::: exercise exr:gchn-worst-noise {level=2}
Let $Z$ have a tame density $f$ with the mean 0 and the variance $N$. It need not be normal. Let $X$ have the law $\mathcal{N}(0, P)$ and be independent of $Z$, and $Y = X + Z$ with the density $q$.

1. Let $T = \frac{q(Y) \, \varphi_N(Z)}{f(Z) \, \varphi_{P + N}(Y)}$. Show that $\mathbb{E} T \le 1$.
2. Conclude from $\ln t \le t - 1$ that $h(Y) - h(Z) \ge \frac12 \log(1 + \frac PN)$.
3. Which noise with the variance $N$ is the worst for a sender with a normal input? Compare part 2 with what the entropy power inequality gives.
:::

::: exercise exr:gchn-counting-questions {level=3}
1. Let $K$ be a random whole number with finitely many values. Show that
$$ H(K) \le \frac12 \log \Big( 2 \pi e \Big( \operatorname{Var} K + \frac1{12} \Big) \Big) . $$
(Add a variable that is uniform on $[0, 1]$.)
2. Compare both sides for the number of heads in one toss of a fair coin.
3. There are $k$ coins on a table, each heads or tails, and you do not see them. You choose $s$ sets of coins in advance. For each set you are told how many of its coins show heads. Afterwards you know all coins, whatever they show. Prove that
$$ s \ge \frac{2k}{\log \big( 2 \pi e ( \frac k4 + \frac1{12} ) \big)} . $$
4. How many sets are needed for $k = 100$ by this bound? What does the simple bound $H(K) \le \log(k + 1)$ give?
:::

::: exercise exr:gchn-time-slots {level=3}
A Gaussian channel with the noise power $N$ is switched off in every second use. Sender and receiver know when. The power constraint is the usual one: the squares of a word of the length $n$ have a sum of at most $nP$.

1. Let $n$ be even. Show that $\frac14 \log(1 + \frac{2P}N)$ is the supremum of the achievable rates.
2. Compare with the channel that is always on, for $\frac PN = 1000$ and for $\frac PN = 0.01$. When does the switch cost half of the rate, and when nearly nothing?
3. The channel is always on, but a sender uses only a share $\theta$ of the time, with $0 < \theta \le 1$. Show that it can reach the rates below $g(\theta) = \frac\theta2 \log(1 + \frac P{\theta N})$, and that $g$ is strictly increasing.
4. Two senders share one channel in turns. Each has the power constraint $P$, and each gets every second use. Compare the sum of their rates with the best rate of one sender with the power constraint $2P$.
:::

::: exercise exr:gchn-two-levels {level=3}
Let $u = \frac PN$. The input $X$ is $\sqrt P$ or $-\sqrt P$, each with the chance $\frac12$.

1. Show that for the noise power 1 and $P = a^2$
$$ I(X; Y) = \big( a^2 - \mathbb{E} \ln \cosh(aY) \big) \log e . $$
2. Show that $\cosh t \le e^{t^2/2}$ for all real $t$.
3. Conclude that $0 \le C - I(X; Y) \le \frac{u^2}2 \log e$ for every $N$. So for small power the two levels lose almost nothing.
4. In the model of @cor:gchn-band a sender uses only these two levels for each sample, and $W$ grows with fixed $P$ and $N_0$. Which rates in bits for each second can it reach?
:::

::: exercise exr:gchn-mean-power {level=4 source=polyanskiy2010b}
The power is limited only in the mean over the messages, as in @eq:gchn-mean-power. Let $C(p) = \frac12 \log(1 + \frac pN)$.

1. Let $C(P) < R < C(2P)$. Build codes with at least $2^{nR}$ messages that keep this limit, such that the average error is below $\frac12 + \eta$ for each $\eta > 0$ and all large $n$. Why is this no contradiction to @thm:gchn-strong-converse?
2. Let $0 < \varepsilon < 1$ and $R < C\big( \frac P{1 - \varepsilon} \big)$. Build codes with at least $2^{nR}$ messages and an average error of at most $\varepsilon$ for all large $n$.
3. Let $P = N$ and $R = 0.6$. Which errors do you reach with part 2? Which errors does @eq:gchn-weak forbid for large $n$?
4. Now ask for a small *maximal* error. Show that for $R > C(P)$ the maximal error of all codes with the limit @eq:gchn-mean-power tends to 1.
:::

::: exercise exr:gchn-many-levels {level=3 compute=true}
Let the noise power be 1, and take $m$ equally likely levels @eq:gchn-levels with the largest level $A$. For a level $x_j$ and the noise $z$ let $J_j(z) = \ln \frac{\varphi_1(z)}{q(x_j + z)}$, let $J$ be the mean of the $J_j$, and $G = \varphi_1 J$. So $\int G(z) \, dz$ is the information in nats.

1. Show that $-\frac{z^2}2 \le J_j(z) \le \ln m$, $|J_j'| \le 2A$ and $|J_j''| \le A^2$.
2. Conclude that $\int |G''| \, dz \le \ln m + 2 + 3.2 A + A^2$.
3. The sum $s \sum_i G(is)$ over all whole numbers $i$ is the trapezoid rule with the step $s$. Show that its error is at most $\frac{s^2}8 \int |G''| \, dz$.
4. Compute the information for 2, 4, 8, 16, 32 and 64 levels at 10 dB, with a bound for the error. Does it tend to $C$? Explain the result.
:::

::: exercise exr:gchn-lean-water {level=2 lean=true}
For two channels that are both wet, part 2 of @thm:gchn-water-filling is an inequality for real numbers. Prove it in Lean:

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

theorem water_two (N₁ N₂ ν P₁ P₂ : ℝ) (h₁ : 0 < N₁) (h₂ : 0 < N₂)
    (hν₁ : N₁ ≤ ν) (hP₁ : 0 ≤ P₁) (hP₂ : 0 ≤ P₂)
    (hsum : P₁ + P₂ ≤ (ν - N₁) + (ν - N₂)) :
    Real.log (1 + P₁ / N₁) + Real.log (1 + P₂ / N₂)
      ≤ Real.log (ν / N₁) + Real.log (ν / N₂) := by
  sorry
```

There is no hypothesis $N_2 \le \nu$. Why is the statement true without it?
:::

## Talk about it

- **Teach a classmate.** Fill a tank with steps of paper or toy bricks on the bottom, and pour in water. Explain why the level tells you where to put the power. What happens if one step becomes higher?
- **Discuss.** Your phone shows a weak signal and a slow connection. Which of the numbers $W$, $P$ and $N_0$ can your phone change, which ones can the network change, and which one can nobody change?
- **Project.** Record ten seconds of silence with a phone, and then ten seconds of speech. Compute the mean squares of the samples. Which number of bits for each sample does the formula for $C$ give? Compare with the 16 bits of the sound file, and say which assumptions of the chapter your recording does not satisfy.
