---
title: Two choices
---

Change one rule of the model. Each ball now looks at two bins, chosen at random, and goes into the one that holds fewer balls. This costs one more random choice and one comparison per ball. In the run of @sec:bins-opening the maximum load fell from $5$ to $3$. This section proves that the fall is large for every large $n$: the maximum load drops from about $\ln n/\ln\ln n$ to about $\ln\ln n/\ln 2$. The large gain from one extra choice is called the **power of two choices**.

::: definition def:bins-two-choices (Balls into bins with $d$ choices) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Let $m \ge 0$, $n \ge 1$ and $d \ge 1$ be integers. The balls $t = 1, \dots, m$ are placed one by one into $n$ bins. Ball $t$ chooses $d$ bins $I_{t,1}, \dots, I_{t,d}$, each uniformly at random from the $n$ bins, with repetition allowed. All the $md$ choices are independent. Ball $t$ goes into one of its chosen bins with the least load at the time of its arrival. If several chosen bins have this least load, a tie rule picks one of them. The tie rule may depend on all earlier choices and on extra random variables $C_1, \dots, C_m$ with values in a finite set, where $(C_1, \dots, C_m)$ is independent of all the choices; ball $t$ may use $C_1, \dots, C_t$.
:::

For $d = 1$ this is the model of @def:bins-model. In a hash table with two hash functions, each key is stored in the shorter of its two chains. Chapter 3 returns to this use. The tie rule may be any rule that does not look at the future choices. For example, it may always pick the bin with the smaller number, or flip a coin.

::: example ex:bins-twenty (Twenty balls, two ways)
Throw $20$ balls into $20$ bins with the generator `rand.NewPCG(20, 20)` of Go. With one choice, the loads of the bins $1, \dots, 20$ were
$$ 1, 1, 0, 1, 1, 1, 0, 1, 2, 1, 3, 0, 0, 0, 2, 0, 2, 1, 1, 2 , $$
with maximum load $3$ and $6$ empty bins. Then the same generator, continued, threw the balls again with two choices, with ties to the first chosen bin. The loads were
$$ 0, 1, 2, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 2, 1, 0, 1, 2, 2 , $$
with maximum load $2$ and $4$ empty bins. In the first run, the pairs of balls in the same bin number $4 \cdot 1 + 3 = 7$, while their expected number is $\binom{20}{2}/20 = 9.5$ (@exr:bins-pairs).
:::

The proof uses the following words. The height $h(t)$ of ball $t$ is the load of its bin right after ball $t$ is placed. For $i \ge 0$ and $0 \le t \le m$, let $\nu_i(t)$ be the number of bins with load at least $i$ after $t$ balls. Let $\eta_i(t)$ be the number of balls among the first $t$ with height at least $i$. Each bin with load at least $i$ holds exactly one ball of height $i$, the $i$-th ball placed into it. So

$$ \nu_i(t) \le \eta_i(t) \quad \text{for all } i \ge 1 \text{ and } t \ge 0 . $$ {#eq:bins-nu-eta}

The main fact is this. Ball $t$ has height at least $i + 1$ exactly when all its chosen bins have load at least $i$ before it arrives, whatever the tie rule does. Its choices are independent of the past. So, given the past, this has probability $(\nu_i(t-1)/n)^d$. With two choices, a small share of full bins gives a much smaller share of balls above them. The proof turns this square into a bound by **layered induction**: a sequence of numbers $\beta_i$ such that, with high probability, $\nu_i \le \beta_i$ holds for one layer $i$ after another.

The counts are dependent, so we cannot use @thm:bins-chernoff for $\eta_{i+1}$ at once. The next lemma replaces such a count by a binomial variable.

::: lemma lem:bins-domination (Domination by a binomial law) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Let $X_1, \dots, X_N$ be random variables, each with values in a finite set, and let $0 \le p \le 1$. For each $t$, let $Y_t \in \{0, 1\}$ be a function of $(X_1, \dots, X_t)$. Assume that $\mathbb{P}(Y_t = 1 \mid X_1 = x_1, \dots, X_{t-1} = x_{t-1}) \le p$ for each $t$ and all values $x_1, \dots, x_{t-1}$ with positive probability. Then for each integer $k$,
$$ \mathbb{P}(Y_1 + \dots + Y_N \ge k) \le \mathbb{P}\bigl(\operatorname{Bin}(N, p) \ge k\bigr) . $$
:::

::: proof
Write $G_N(k) = \mathbb{P}(\operatorname{Bin}(N, p) \ge k)$. Then $G_N(k) = 1$ for $k \le 0$, and $G_N(k)$ is nonincreasing in $k$. A variable with the law $\operatorname{Bin}(N+1, p)$ is the sum of one with the law $\operatorname{Bin}(N, p)$ and an independent coin that is $1$ with probability $p$, so
$$ G_{N+1}(k) = (1 - p)\,G_N(k) + p\,G_N(k-1) . $$
We prove the lemma by induction on $N$, for all probability spaces at once. For $N = 1$ the claim holds: for $k \le 0$ both sides are $1$, for $k = 1$ the left side is $\mathbb{P}(Y_1 = 1) \le p$, and for $k \ge 2$ the left side is $0$.

Assume the claim for $N$, and take $N + 1$ variables. Fix a value $x$ of $X_1$ with positive probability, and let $y = Y_1$ on the event $X_1 = x$. Under the conditional probability $\mathbb{P}(\cdot \mid X_1 = x)$, the variables $X_2, \dots, X_{N+1}$ and the indicators $Y_2, \dots, Y_{N+1}$ satisfy the hypotheses of the lemma with $N$ in place of $N + 1$. So the induction hypothesis gives
$$ \mathbb{P}\bigl(Y_2 + \dots + Y_{N+1} \ge k - y \bigm| X_1 = x\bigr) \le G_N(k - y) . $$
Average over $x$, and let $q = \mathbb{P}(Y_1 = 1) \le p$. Since $G_N(k-1) \ge G_N(k)$,
$$ \begin{aligned} \mathbb{P}\Bigl(\sum_{t=1}^{N+1} Y_t \ge k\Bigr) &\le (1 - q)\,G_N(k) + q\,G_N(k-1) \\ &\le (1 - p)\,G_N(k) + p\,G_N(k-1) = G_{N+1}(k) . \end{aligned} $$
:::

We apply the lemma with $X_t = (I_{t,1}, I_{t,2}, C_t)$. Here the bin of ball $t$ is a function of $X_1, \dots, X_t$, and the choices $(I_{t,1}, I_{t,2})$ are independent of $X_1, \dots, X_{t-1}$. Fix $i \ge 1$ and $b$ with $0 \le b \le n$, and let $Y_t = 1$ when $h(t) \ge i + 1$ and $\nu_i(t - 1) \le b$. Given $X_1, \dots, X_{t-1}$, the number $\nu_i(t-1)$ is fixed, and $Y_t = 1$ has probability $(\nu_i(t-1)/n)^2 \le (b/n)^2$ if $\nu_i(t-1) \le b$, and $0$ otherwise. The counts $\nu_i(t)$ never decrease in $t$. So on the event $\nu_i(m) \le b$, every ball of height at least $i + 1$ has $Y_t = 1$, and $\eta_{i+1}(m) = Y_1 + \dots + Y_m$. The lemma gives, for each $k$,

$$ \mathbb{P}\bigl(\eta_{i+1}(m) \ge k \text{ and } \nu_i(m) \le b\bigr) \le \mathbb{P}\Bigl(\operatorname{Bin}\bigl(m, (b/n)^2\bigr) \ge k\Bigr) . $$ {#eq:bins-step}

This is the step of the layered induction. Now fix $m = n$, and write $\nu_i = \nu_i(n)$ and $\eta_i = \eta_i(n)$. The layers start at $i = 6$, where a bound holds surely: $n$ balls fill at most $n/6$ bins to load $6$. Put

$$ \beta_6 = \frac{n}{2e} , \qquad \beta_{i+1} = \frac{e\,\beta_i^2}{n} , \qquad p_i = \Bigl(\frac{\beta_i}{n}\Bigr)^{2} \qquad (i \ge 6) . $$ {#eq:bins-layers}

With $r_i = e\beta_i/n$ the rule reads $r_{i+1} = r_i^2$ and $r_6 = \frac{1}{2}$. So $\beta_{6+k} = n\,2^{-2^k}/e$ for $k \ge 0$: the layers fall doubly exponentially. Also $\beta_{i+1} = e\,np_i$, so the next layer is $e$ times the mean of the binomial law in @eq:bins-step, and @eq:bins-chernoff-e applies to it. The steps work while the mean $np_i$ is at least $2\ln n$, since then the error $e^{-np_i}$ is at most $n^{-2}$. Let $i^*$ be the least $i \ge 6$ with $np_i < 2\ln n$. This number depends only on $n$.

::: theorem thm:bins-two-choices (The maximum load with two choices) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Throw $m = n$ balls into $n \ge 3$ bins as in @def:bins-two-choices with $d = 2$ and any tie rule. Then

$$ \mathbb{P}\Bigl(\max_j X_j \ge \lceil \log_2\log_2 n \rceil + 8\Bigr) \le \frac{700 \ln^4 n}{n^2} . $$ {#eq:bins-two-choices}

So the maximum load is at most $\ln\ln n/\ln 2 + 8.53$ with probability $1 - o(1/n)$.
:::

The plan of the proof has four steps.

1. A ball rises above level $i$ only if both its choices lie in the $\nu_i$ bins of load at least $i$, which happens with probability at most $(\nu_i/n)^2$.
2. Start at $i = 6$, where $\nu_6 \le \beta_6$ surely, and pass from $\nu_i \le \beta_i$ to $\nu_{i+1} \le \beta_{i+1}$ by @eq:bins-step and @eq:bins-chernoff-e, with an error of at most $n^{-2}$ per layer.
3. At the layer $i^*$ the mean $np_{i^*}$ is below $2\ln n$, and one more step gives $\nu_{i^*+1} \le 6\ln n$, again with an error of at most $n^{-2}$.
4. A last step shows that at most one ball has height $i^* + 2$ or more, with an error of at most $648\ln^4 n/n^2$; this term is the largest one, and it is the source of the $o(1/n)$.

::: proof
Let $E_i$ be the event $\nu_i \le \beta_i$, for $i \ge 6$. Each bin with load at least $6$ holds at least $6$ balls, so $\nu_6 \le n/6 \le n/(2e) = \beta_6$, since $2e < 6$. So $E_6$ always holds.

Step 2. Let $6 \le i < i^*$. On $E_i \setminus E_{i+1}$ we have $\eta_{i+1} \ge \nu_{i+1} > \beta_{i+1}$ by @eq:bins-nu-eta. Apply @eq:bins-step with $b = \beta_i$; then $(b/n)^2 = p_i$. Since $\beta_i \le \beta_6 < n$, we have $0 < p_i < 1$, and the binomial law has the mean $np_i > 0$. By @eq:bins-chernoff-e with $\mu_H = np_i$ and $e\,np_i = \beta_{i+1}$,
$$ \mathbb{P}(E_i \setminus E_{i+1}) \le \mathbb{P}\bigl(\operatorname{Bin}(n, p_i) \ge \beta_{i+1}\bigr) \le e^{-np_i} \le n^{-2} , $$
where the last step uses $np_i \ge 2\ln n$, which holds since $i < i^*$. The complement of $E_{i^*}$ lies in the union of the events $E_i \setminus E_{i+1}$ for $6 \le i < i^*$, since $E_6$ always holds. So $\mathbb{P}(\text{not } E_{i^*}) \le (i^* - 6)/n^2$.

Next we bound $i^*$. Let $k_0 = \lceil \log_2\log_2 n \rceil$. Since $n \ge 3$, $\log_2 n > 1$ and $k_0 \ge 1$. By the closed form, $np_{6+k} = \beta_{6+k}^2/n = n\,2^{-2^{k+1}}/e^2$. For $k = k_0 - 1$ we have $2^{k+1} = 2^{k_0} \ge \log_2 n$, so $2^{-2^{k+1}} \le 1/n$ and $np_{5+k_0} \le e^{-2} = 0.135$. This is less than $2\ln 3 = 2.197 \le 2\ln n$. So $i^* \le 5 + k_0$.

Step 3. Let $F$ be the event $\nu_{i^*+1} \le 6\ln n$. On $E_{i^*} \setminus F$ we have $\eta_{i^*+1} > 6\ln n$. Apply @eq:bins-step with $b = \beta_{i^*}$, and then @thm:bins-chernoff with the mean $np_{i^*} < 2\ln n$, with $\mu_H = 2\ln n$ and with $\delta = 2$:
$$ \begin{aligned} \mathbb{P}(E_{i^*} \setminus F) &\le \mathbb{P}\bigl(\operatorname{Bin}(n, p_{i^*}) \ge 6\ln n\bigr) \le \Bigl(\frac{e^2}{27}\Bigr)^{2\ln n} \\ &= n^{-2(3\ln 3 - 2)} \le n^{-2} , \end{aligned} $$
since $2(3\ln 3 - 2) = 2.591674$.

Step 4. If $6\ln n \ge n$, then $648\ln^4 n/n^2 \ge n^2/2 > 1$, and @eq:bins-two-choices holds, because every probability is at most $1$. So let $6\ln n < n$, and apply @eq:bins-step with $i^* + 1$ in place of $i$ and $b = 6\ln n$. The probability that a binomial variable is at least $2$ is at most the expected number of pairs of successes, so
$$ \begin{aligned} \mathbb{P}(\eta_{i^*+2} \ge 2 \text{ and } F) &\le \binom{n}{2}\Bigl(\frac{6\ln n}{n}\Bigr)^{4} \\ &\le \frac{n^2}{2} \cdot \frac{1296 \ln^4 n}{n^4} = \frac{648\ln^4 n}{n^2} . \end{aligned} $$
If some bin has load at least $i^* + 3$, it holds two balls of heights $i^* + 2$ and $i^* + 3$, so $\eta_{i^*+2} \ge 2$. Putting the three bounds together,
$$ \mathbb{P}\Bigl(\max_j X_j \ge i^* + 3\Bigr) \le \frac{i^* - 6}{n^2} + \frac{1}{n^2} + \frac{648\ln^4 n}{n^2} = \frac{i^* - 5 + 648\ln^4 n}{n^2} . $$
Now $i^* + 3 \le k_0 + 8$, so the event in @eq:bins-two-choices lies in the event on the left. Also $i^* - 5 \le k_0 \le 1 + \log_2 n \le 1 + 1.45\ln n \le 3\ln n \le 52\ln^4 n$, since $\ln n \ge \ln 3 > 1$. This gives @eq:bins-two-choices.

Finally, $\lceil \log_2\log_2 n \rceil + 7 \le \log_2\log_2 n + 8$, and $\log_2\log_2 n = \ln\ln n/\ln 2 - \ln\ln 2/\ln 2 = \ln\ln n/\ln 2 + 0.528766$. Also $700\ln^4 n/n^2 = o(1/n)$, since $\ln^4 n/n \to 0$.
:::

The constants of the proof are generous. The bound in @eq:bins-two-choices is below $1/n$ only for $n$ above about $7.59 \cdot 10^7$, although it is below $1$ for $n \ge 10^4$. The shape is what matters: the layers fall doubly exponentially, so they reach the level $\ln n$ after only $\log_2\log_2 n + O(1)$ steps.

::: example ex:bins-million (A million balls)
Let $m = n = 10^6$. The layers of @eq:bins-layers and their means are as follows.

| $i$ | $\beta_i$ | $np_i$ |
| --- | --- | --- |
| $6$ | $183940$ | $33833.8$ |
| $7$ | $91969.9$ | $8458.46$ |
| $8$ | $22992.5$ | $528.653$ |
| $9$ | $1437.03$ | $2.06505$ |

Here $2\ln n = 27.6310$, so $i^* = 9$. The proof shows that the maximum load is at most $i^* + 2 = 11$, with an error of at most $(4 + 648\ln^4 n)/n^2 = 2.36 \cdot 10^{-5}$. The weaker form @eq:bins-two-choices gives the bound $\lceil \log_2\log_2 n \rceil + 7 = 12$ with an error of at most $700\ln^4 n/n^2 = 2.55 \cdot 10^{-5}$. The values of $i^*$ are $7$ for $n = 10^3$ and $10$ for $n = 10^9$ and $n = 10^{12}$.

The true loads are much smaller. One run with the generator `rand.NewPCG(7, 1000000)` of Go and two choices, with ties to the first chosen bin, gave $\nu_1, \dots, \nu_4 = 761719, 229414, 8859, 8$, and maximum load $4$. Then one choice, with the same generator continued, gave $\nu_1, \dots, \nu_9 = 632087, 264527, 80203, 18966, 3543, 575, 84, 14, 1$, and maximum load $9$. With two choices the counts fall like a square at each step; with one choice they fall by a factor that grows only slowly. @fig:bins-layers shows the same picture for another pair of runs with the same parameters.
:::

::: figure fig:bins-layers {fig=d15-bins-layers width=0.85}
For $n = 10^6$ balls in $10^6$ bins, the $\log_{10}$ of the number $\nu_i$ of bins with load at least $i$, for $i = 1, \dots, 10$. The dashed curve is one run with one choice, and the solid curve is one run with two choices. Both runs use the generator `random.Random(7)` of Python, so they are not the runs of @ex:bins-million. The dotted curve shows the layers $\beta_6, \dots, \beta_9$ of @eq:bins-layers. The stair of two choices ends at $i = 4$, far below the layers of the proof.
:::

The same proof works for $m = 2n$ balls (@exr:bins-two-n), and for the rule that chooses one bin in each half of the bins and breaks ties to the left (@exr:bins-left). The generator of @ex:bins-million, continued after its two runs, gave the following. The rule with halves gave $\nu_1, \nu_2, \nu_3 = 771932, 223655, 4413$, with maximum load $3$, and two choices with $m = 2 \cdot 10^6$ balls gave $\nu_1, \dots, \nu_5 = 964347, 748384, 271114, 16131, 24$, with maximum load $5$.

::: pitfall pit:bins-two-choices-independence (Conditioning on the event)
The counts $\eta_{i+1}$ are not binomial. The probability that ball $t$ rises above level $i$ depends on $\nu_i(t-1)$, which depends on the earlier balls. It is tempting to say "on $E_i$, $\eta_{i+1}$ is binomial with $p_i$", but the event $E_i$ concerns the end of the process, and conditioning on it changes the law of every ball. The proof avoids this. It never conditions on $E_i$; it caps each indicator at the times when $\nu_i(t-1) \le \beta_i$ and uses @lem:bins-domination.
:::

::: check chk:bins-two-choices

1. Why does @eq:bins-nu-eta hold? Can the inequality be strict?
2. Compute $\beta_7$ and $\beta_8$ in terms of $n$ from @eq:bins-layers.
3. With $d = 3$ choices, what is the probability that ball $t$ has height at least $i + 1$, given the past?
:::
