---
title: Solutions
---

## Check yourself

::: answer chk:mutu-opening
1. It is $\frac12 \log 1.5 + \frac12 \log 0.5 = -0.208$.
2. The first tail takes all his money, so the logarithm becomes $-\infty$. The cost has the term $0.5 \log \frac{0.5}0 = \infty$. A bet of nothing on a side that can occur is the worst mistake.
:::

::: answer chk:mutu-divergence
1. $D(p \,\Vert\, q) = 2 \cdot \frac12 \log 2 = 1$. For the other direction $q$ is positive at the third place and $p$ is $0$ there, so $D(q \,\Vert\, p) = \infty$.
2. For $x \in A$ the quotient $p_A(x)/p(x)$ is $1/p(A)$. So $D(p_A \,\Vert\, p) = \log \frac1{p(A)}$.
3. Equality needs $a_i n = a$ for all $i$. So all $a_i$ are equal, and this includes the case that all are $0$.
:::

::: answer chk:mutu-information
1. $Y$ is a function of $X$, so $H(Y \mid X) = 0$ and $I(X; Y) = H(Y) = 1$.
2. $I(X; Y) \le H(Y) \le 20$ bits, by @thm:entr-bounds. It is $20$ if the hash value is uniform on the words of $20$ bits.
3. $I(X_1; Y) = 0$ and $I(X_2; Y \mid X_1) = 0$, since $X_3$ makes $Y$ a fair bit whatever $X_1$ and $X_2$ are. If $X_1$ and $X_2$ are known, then $Y$ gives $X_3$, so $I(X_3; Y \mid X_1, X_2) = 1$. The whole information comes with the last bit.
:::

::: answer chk:mutu-convexity
1. Let $U$ be a bit with $\mathbb{P}(U = 1) = \lambda$, and let $X$ have the law $p_1$ if $U = 1$ and $p_2$ if $U = 0$. Then $X$ has the law $p$. By @eq:mutu-mean-divergence the left side is $I(U; X)$, and $I(U; X) \le H(U) = h(\lambda)$.
2. Both channels give $1$ bit, because the input can be found from the output. The mixture has a fair output bit for each input, so its information is $0$.
:::

::: answer chk:mutu-data-processing
1. It lies between $0$ and $0.1$. It is at most the smaller of the two numbers, and it can be $0$.
2. The two laws after $k + 1$ steps are $p_k W$ and $q_k W$, where $W$ is the channel of one step. @thm:mutu-divergence-processing gives $D(p_{k+1} \,\Vert\, q_{k+1}) \le D(p_k \,\Vert\, q_k)$.
3. Let $X$ and $R$ be independent fair bits, $Y = (X, R)$ and $Z = g(Y) = X$. Both numbers are $1$. The part $R$ of $Y$ says nothing about $X$.
:::

::: answer chk:mutu-contraction
1. The two noises together flip the bit with the probability $0.1 * 0.2 = 0.26$. We have $(1 - 0.52)^2 = 0.2304$, and this is $0.64 \cdot 0.36$.
2. As in @ex:mutu-three-bits, $I(U; Y^n) = 1 - h(p_n)$ with $1 - 2p_n = (1 - 2p)^n$. This is at most $(1 - 2p)^{2n}$, while the theorem gives $(1 - 2p)^2$. For large $n$ the parity loses nearly everything.
3. The step with $X_n$ and $X^{n-1}$ independent, @eq:mutu-independent-condition. For $U = X_1 = X_2$ we have $J = I(U; X_1 \mid X_2) = 0$, but $I(U; Y_1) > 0$.
:::

::: answer chk:mutu-pinsker
1. The total variation is at most $\sqrt{0.001 \cdot \frac{\ln 2}2} = 0.0186$. So the probability lies between $0.281$ and $0.319$.
2. Only for $a = \frac12$. For $a \ne \frac12$ the derivative @eq:mutu-pinsker-derivative has the strict sign for all $b$ between $a$ and $\frac12$ except $b = \frac12$. So the value at $b = \frac12$ is larger than the value $0$ at $b = a$.
3. Both are allowed, since the total variation is symmetric. The number $D(q \,\Vert\, p) = 0.02905$ is a little smaller than $D(p \,\Vert\, q) = 0.02945$, so it gives the better bound $n \ge 81$ and not $n \ge 80$.
:::

::: answer chk:mutu-testing
1. The false alarms are the error under $p$, and the ill people that we miss are the error under $q$. So the exponent is $D(p \,\Vert\, q)$, the divergence of the healthy law from the ill law.
2. $10^{-6}$ is $2^{-19.9}$. So $n$ is about $\frac{19.9}{0.5} \approx 40$, up to a term of the order $\sqrt n$.
3. Under $p$ all $2^n$ words of the first two letters have the probability $2^{-n}$, and each has the probability $4^{-n}$ under $q$. We need $\lceil 0.99 \cdot 2^n \rceil$ of them, so $\beta_n = \lceil 0.99 \cdot 2^n \rceil 4^{-n} \approx 0.99 \cdot 2^{-n}$. Here $D = 1$ and $\sigma = 0$. The bounds are $n$ and $n + \log \frac2{0.99} = n + 1.01$, and the true value is about $n + 0.01$.
:::

::: answer chk:mutu-max-entropy
1. The uniform law has the mean $1$ and the largest entropy of all laws on three letters. For the mean $2$ only one law is possible, with all the probability on the letter $2$.
2. The law of two independent bits. The laws of $X$ and $Y$ are fixed, and $H(X, Y) = H(X) + H(Y) - I(X; Y)$. So the first two terms are fixed. The largest value has $I(X; Y) = 0$.
3. In the uniqueness, where the midpoint must be in $C$, and in the step with $p_t \in C$. The existence does not use it.
:::

## Exercises

::: solution exr:mutu-loaded-dice
1. The logarithms of $p(x)/q(x)$ are $-1, 0, 0, 1, 2, 2$. So $D(p \,\Vert\, q) = -\frac14 + \frac18 + \frac28 + \frac28 = 0.375$. For the other direction the signs change, and $D(q \,\Vert\, p) = \frac12 - \frac1{16} - \frac2{32} - \frac2{32} = 0.3125$.
2. The numbers of questions are $\log \frac1{q(x)}$, so the mean is $H(p) + D(p \,\Vert\, q)$ by @eq:mutu-cross. Here $H(p) = 2 \cdot \frac14 \cdot 2 + 4 \cdot \frac18 \cdot 3 = 2.5$. He needs $2.875$ questions. With $2, 2, 3, 3, 3, 3$ questions the mean is $2.5$.
:::

::: solution exr:mutu-three-bits-sum
The law of $S$ is $(\frac18, \frac38, \frac38, \frac18)$, with $H(S) = 1.811$. If $X_1$ is known, $S - X_1$ is the sum of two fair bits, with the entropy $1.5$. So $I(X_1; S) = 0.311$. If $X_1$ and $X_2$ are known, one fair bit is left, so $I(X_1, X_2; S) = 0.811$. Given $X_2$, the sum $S$ tells the same as $X_1 + X_3$, so $I(X_1; S \mid X_2) = 0.5$ by @ex:mutu-two-bits. This agrees with the chain rule: $I(X_2; S) + I(X_1; S \mid X_2) = 0.311 + 0.5$.
:::

::: solution exr:mutu-infinite
1. $D(p \,\Vert\, q) = \infty$, since $q$ gives $0$ to the second letter. $D(q \,\Vert\, p) = \log \frac1{0.9} = 0.152$.
2. Say "$p$" exactly if the second letter occurs. This never happens under $q$. The only other word is the one with the first letter in all places, and it has the probability $1$ under $q$, so it must not be in $A$. The error under $p$ is $0.9^n$. It is at most $0.01$ for $n \ge \frac{\ln 100}{\ln(1/0.9)} = 43.7$, so from $n = 44$ on.
:::

::: solution exr:mutu-self
Use $I(X; Y) = H(Y) - H(Y \mid X)$. For $Y = X$ and for $Y = g(X)$ the second term is $0$. So the values are $H(X)$ and $H(g(X))$.

Since $I(X; Y) = H(X) - H(X \mid Y)$, equality $I(X; Y) = H(X)$ holds exactly if $H(X \mid Y) = 0$. This means that for each $y$ of positive probability the law of $X$ given $Y = y$ is concentrated in one point. So $X = g(Y)$ with probability $1$ for some function $g$.
:::

::: solution exr:mutu-markov-condition
1. This is the first line of the proof of @thm:mutu-data-processing: $I(X; Y) + 0 = I(X; Z) + I(X; Y \mid Z)$. So $I(X; Y \mid Z) \le I(X; Y)$.
2. $X_0 \to X_1 \to X_2$ is a Markov triple. So the value is $I(X_0; X_1) - I(X_0; X_2) = 0.531 - 0.320 = 0.211$.
:::

::: solution exr:mutu-entropy-concave
Let $0 < \lambda < 1$ and $s = \lambda p + (1 - \lambda) r$. For fixed $x$ use the lemma for $a_1 = \lambda p(x)$, $a_2 = (1 - \lambda) r(x)$, $b_1 = \lambda$ and $b_2 = 1 - \lambda$. Then $b = 1$, and
$$ \lambda p(x) \log p(x) + (1 - \lambda) r(x) \log r(x) \ge s(x) \log s(x) . $$
Add over $x$ and change the sign. Equality holds exactly if it holds for each $x$, so if $a_1 = b_1 a$. This is $\lambda p(x) = \lambda s(x)$, so $p(x) = s(x)$ and hence $p(x) = r(x)$. Equality holds exactly for $p = r$.
:::

::: solution exr:mutu-sufficient
1. For $u$ and $t$ with $\mathbb{P}(U = u, T = t) > 0$ we have $\mathbb{P}(T = t \mid U = u) = g(t, u) \sum_{x' : T(x') = t} k(x')$. So for $T(x) = t$,
$$ \mathbb{P}(X = x \mid T = t, U = u) = \frac{k(x)}{\sum_{x' : T(x') = t} k(x')} . $$
This does not depend on $u$, so $U \to T \to X$. Since $T$ is a function of $X$, also $U \to X \to T$. By the case of equality in @thm:mutu-data-processing, $I(U; T) = I(U; X)$.

2. A word with $n_j$ throws of the face $j$ has the probability $\prod_j u(j)^{n_j}$. This is a function of $u$ and of $T = (n_1, \ldots, n_6)$, and $k = 1$. So the six numbers $n_j$ lose nothing.
:::

::: solution exr:mutu-binomial
1. Let $p^n$ and $q^n$ be the laws of the words for the two coins. Then $D(p^n \,\Vert\, q^n) = n \, d(a \,\Vert\, b)$ by @prop:mutu-divergence-chain. The number of heads is a function of the word, so $D(B_{n,a} \,\Vert\, B_{n,b}) \le n \, d(a \,\Vert\, b)$. The quotient of the probabilities of a word is $\frac{a^k (1 - a)^{n - k}}{b^k (1 - b)^{n - k}}$ for $k$ heads. It is equal for all words with $k$ heads, so $B_{n,a}(k)/B_{n,b}(k)$ is the same number. Hence both divergences are the mean of the same logarithm, and they are equal.
2. $100 \cdot 0.02945 = 2.945$ bits.
:::

::: solution exr:mutu-chi-square
1. The logarithm is concave on $(0, \infty)$. By @prop:jensen-finite, applied to $-\log$ and the points $x$ with $p(x) > 0$,
$$ \sum_x p(x) \log \frac{p(x)}{q(x)} \le \log \sum_x \frac{p(x)^2}{q(x)} . $$
Since $\frac{(p - q)^2}q = \frac{p^2}q - 2p + q$ at each place, $\sum_x \frac{p(x)^2}{q(x)} = 1 + \chi^2(p, q)$. The second inequality is $\ln(1 + t) \le t$.

2. Let $t = d_{TV}(p, q)$. Each $\lvert p(x) - q(x) \rvert$ is at most $t$, and their sum is $2t$. So $\sum_x (p(x) - q(x))^2 \le 2t^2$ and $\chi^2(p, q) \le 2t^2/q_0$. Use part 1.

3. Here $\chi^2 = 2 \cdot \frac{0.01}{0.5} = 0.04$. The bounds are $\log 1.04 = 0.0566$ and $\frac{0.04}{\ln 2} = 0.0577$. The divergence is $0.0290$, and Pinsker gives at least $0.0289$. So the bounds of part 1 are about twice the true value.
:::

::: solution exr:mutu-uniform-chain
Let $u$ be the uniform law, so $uW = u$. By @thm:mutu-divergence-processing, $D(p_{k+1} \,\Vert\, u) = D(p_k W \,\Vert\, uW) \le D(p_k \,\Vert\, u)$. Since $D(p \,\Vert\, u) = \log m - H(p)$, this says $H(p_{k+1}) \ge H(p_k)$.
:::

::: solution exr:mutu-stationary
1. We have $\pi W = \pi$. So $D(p_{k+1} \,\Vert\, \pi) = D(p_k W \,\Vert\, \pi W) \le D(p_k \,\Vert\, \pi)$.
2. From $0.1 \pi_1 = 0.4 \pi_2$ we get $\pi = (0.8, 0.2)$. The laws are $(0, 1)$, $(0.4, 0.6)$, $(0.6, 0.4)$ and $(0.7, 0.3)$. The divergences are $2.322$, $0.551$, $0.151$ and $0.041$. The entropies are $0$, $0.971$, $0.971$ and $0.881$. The entropy rises first and falls later, so the uniform stationary law in @exr:mutu-uniform-chain is needed.
:::

::: solution exr:mutu-erasure
Let $E = 1$ if the letter is lost and $E = 0$ if not. $E$ is a function of $Y$, and it is independent of $(U, X)$. So $I(U; Y) = I(U; E, Y) = I(U; E) + I(U; Y \mid E) = I(U; Y \mid E)$. Given $E = 1$, $Y = e$ is constant and the information is $0$. Given $E = 0$, $Y = X$, and the law of $(U, X)$ is not changed by the condition, so the information is $I(U; X)$. The mean is $(1 - \alpha) I(U; X)$.
:::

::: solution exr:mutu-small-tilt
Let $\lvert g \rvert \le M$ and $\lvert \varepsilon \rvert M \le \frac12$. Then all $q_\varepsilon(x) \ge 0$, and their sum is $1$.

1. $D(p \,\Vert\, q_\varepsilon) = -\frac1{\ln 2} \sum_x p(x) \ln(1 + \varepsilon g(x))$. By @thm:taylor-lagrange, $\ln(1 + t) = t - \frac{t^2}2 + O(t^3)$ for $\lvert t \rvert \le \frac12$. The linear terms add up to $0$, since $\sum_x p(x) g(x) = 0$. The quadratic terms give the claim.
2. $D(q_\varepsilon \,\Vert\, p) = \frac1{\ln 2} \sum_x p(x) (1 + \varepsilon g(x)) \ln(1 + \varepsilon g(x))$, and $(1 + t) \ln(1 + t) = t + \frac{t^2}2 + O(t^3)$. The linear terms are $0$ again.
:::

::: solution exr:mutu-chernoff
1. For $0 \le \lambda \le 1$ let $r_\lambda(x) = p(x)^\lambda q(x)^{1 - \lambda} 2^{-\varphi(\lambda)}$, which is a law, and $v(x) = \log \frac{p(x)}{q(x)}$. Since $p^\lambda q^{1 - \lambda} = q \, 2^{\lambda v}$, the computation for @eq:mutu-mean-derivative gives
$$ \varphi'(\lambda) = \sum_x r_\lambda(x) v(x) , \qquad \varphi''(\lambda) = \ln 2 \cdot \Big( \sum_x r_\lambda(x) v(x)^2 - \varphi'(\lambda)^2 \Big) . $$
The bracket is the variance of $v$ under $r_\lambda$. If $v$ were constant, then $p$ would be a multiple of $q$, so $p = q$. Hence $\varphi'' > 0$, and $\varphi$ is strictly convex.

   Also $\varphi(0) = \varphi(1) = 0$. So the minimum is negative and is attained at some $\lambda^* \in (0, 1)$ with $\varphi'(\lambda^*) = 0$. Let $r = r_{\lambda^*}$. From $\log \frac{r}{q} = \lambda^* v + C$ and $\log \frac rp = (\lambda^* - 1) v + C$ and $\sum_x r(x) v(x) = 0$ we get $D(r \,\Vert\, q) = C = D(r \,\Vert\, p)$.

2. Let $A$ be the set of the words with $p^n(x^n) > q^n(x^n)$. On $A$ we have $q^n \le (p^n)^{\lambda^*} (q^n)^{1 - \lambda^*}$, and outside $A$ the same bound holds for $p^n$. The sum of $(p^n)^{\lambda^*} (q^n)^{1 - \lambda^*}$ over all words is $\big( \sum_x p(x)^{\lambda^*} q(x)^{1 - \lambda^*} \big)^n = 2^{-nC}$. So $q^n(A) \le 2^{-nC}$ and $p^n(A^c) \le 2^{-nC}$.

3. Let $A$ be any test. Then $r^n(A) \ge \frac12$ or $r^n(A^c) \ge \frac12$. In the first case use the right half of @eq:mutu-stein for the pair $(r, q)$ and $\varepsilon = \frac12$. It gives $q^n(A) \ge 2^{-nC - 2\sigma \sqrt n - 2}$, where $\sigma^2$ is the variance of $\log \frac{r}{q}$ under $r$. In the second case the pair $(r, p)$ gives the same kind of bound for $p^n(A^c)$. Let $c$ be the larger of the two numbers $2 \sigma$.

For the coins $0.5$ and $0.6$ we get $C = 0.0073$. This is a quarter of $D(p \,\Vert\, q)$: both errors together need about four times as many samples.
:::

::: solution exr:mutu-best-constant
Given $U$, the bit $X$ has the chances $\frac12 \pm \delta$, and $Y$ has the chances $\frac12 \pm (1 - 2p) \delta$ by @eq:mutu-star. $X$ and $Y$ are fair. So $I(U; X) = d(\frac12 + \delta \,\Vert\, \frac12)$ and $I(U; Y) = d(\frac12 + (1 - 2p) \delta \,\Vert\, \frac12)$. By the last step of the proof of @thm:mutu-pinsker, $d(\frac12 + \varepsilon \,\Vert\, \frac12)/\varepsilon^2 \to \frac2{\ln 2}$. So the quotient tends to $(1 - 2p)^2$, and no smaller factor holds for all $\delta$.
:::

::: solution exr:mutu-tree
Let $\eta = (1 - 2p)^2$. All bits of the tree are fair, by induction on the depth.

1. Let $S' = S + N$ modulo $2$, with the noise $N$ independent of $S$. For all $s', z$ we have $\mathbb{P}(S' = s', N = z) = \mathbb{P}(S = s' + z) \, \mathbb{P}(N = z) = \frac12 \mathbb{P}(N = z)$, with $s' + z$ modulo $2$. So $N$ is independent of $S'$, and $S = S' + N$ is a noisy copy of $S'$. The word $L'$ is made from $S'$ and from noises below the child. These noises are independent of $(S', N)$, so $N$ is independent of $(S', L')$. Hence $L' \to S' \to S$, where the second step is the binary symmetric channel. @thm:mutu-contraction with $U = L'$, $X = S'$ and $Y = S$ gives $I(S; L') \le \eta \, I(S'; L')$.

2. Let $L^{(1)}, \ldots, L^{(b)}$ be the parts of $L_n$ below the $b$ children. Given $S$ they are independent. So
$$ I(S; L_n) = H(L_n) - H(L_n \mid S) \le \sum_{i=1}^b H(L^{(i)}) - \sum_{i=1}^b H(L^{(i)} \mid S) = \sum_{i=1}^b I(S; L^{(i)}) , $$
by @cor:entr-subadditivity and the chain rule for entropy. By part 1 each term is at most $\eta$ times the information between a child and the bits at depth $n - 1$ below it. This is $I(S; L_{n-1})$, since the tree below a child is a tree of the same kind. So $I(S; L_n) \le b \eta \, I(S; L_{n-1})$. With $I(S; L_0) = H(S) = 1$ the claim follows by induction.

   @thm:mutu-contraction-many needs independent bits before the noise. The bits at depth $n - 1$ are not independent, because they come from the same root. A node with $b$ children gives $b$ equal bits before the noise. For depth $1$ and $b = 2$ this is the example of two noisy looks in @sec:mutu-contraction, where the factor $\eta$ is too small.

3. $I(S; L_n)$ is the divergence of the joint law of $(S, L_n)$ from the product of its marginals. The event $\{(s, l) : g(l) = s\}$ has the probability $\frac12$ under the product, because there $S$ is a fair bit that is independent of $L_n$. By @thm:mutu-pinsker, $I(S; L_n) \ge \frac2{\ln 2} \big( \mathbb{P}(g(L_n) = S) - \frac12 \big)^2$, which is the claim. For $b \eta < 1$ the information tends to $0$, and each guess is right with a probability of at most $\frac12 + o(1)$. The number of leaves grows, but the root is lost. For example $b = 2$ and $p = 0.2$ give $b \eta = 0.72$, and for $n = 10$ each guess is right with a probability of at most $0.614$.
:::

::: solution exr:mutu-four-bits
1. For all five noises the largest value is $1 - h(p)$. It is $0.9192$, $0.7136$, $0.5310$, $0.1887$ and $0.0290$. Only the eight functions $x_i$ and $1 - x_i$ have it. The program is `All` in `examples/P5/divergence/`, and its test checks this.
2. The second values are $0.8947$, $0.6687$, $0.4810$, $0.1606$ and $0.0241$. For all five noises they belong to the same $128$ functions: those that differ from a function $x_i$ or $1 - x_i$ at exactly one word. An example is the function that is $1$ on all words with $x_4 = 0$ except one.
:::

::: solution exr:mutu-lean-log-sum
For $t > 0$ the lemma `Real.log_le_sub_one_of_pos` at $\frac{bt}a$ gives $a - bt \le a \ln \frac ab - a \ln t$. For the two terms and $t = (a_1 + a_2)/(b_1 + b_2)$ the left sides add up to $0$.

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

theorem log_sum_term {a b t : ℝ} (ha : 0 < a) (hb : 0 < b) (ht : 0 < t) :
    a - b * t ≤ a * Real.log (a / b) - a * Real.log t := by
  have h := Real.log_le_sub_one_of_pos (show 0 < b * t / a by positivity)
  rw [Real.log_div (mul_pos hb ht).ne' ha.ne', Real.log_mul hb.ne' ht.ne'] at h
  rw [Real.log_div ha.ne' hb.ne']
  have ha0 : a ≠ 0 := ha.ne'
  have h1 : a * (b * t / a) = b * t := by
    field_simp
  have h2 := mul_le_mul_of_nonneg_left h ha.le
  rw [mul_sub a (b * t / a), h1] at h2
  linarith

theorem log_sum_two {a₁ a₂ b₁ b₂ : ℝ} (ha₁ : 0 < a₁) (ha₂ : 0 < a₂)
    (hb₁ : 0 < b₁) (hb₂ : 0 < b₂) :
    (a₁ + a₂) * Real.log ((a₁ + a₂) / (b₁ + b₂)) ≤
      a₁ * Real.log (a₁ / b₁) + a₂ * Real.log (a₂ / b₂) := by
  have ht : 0 < (a₁ + a₂) / (b₁ + b₂) := by positivity
  have h₁ := log_sum_term ha₁ hb₁ ht
  have h₂ := log_sum_term ha₂ hb₂ ht
  have h₃ : b₁ * ((a₁ + a₂) / (b₁ + b₂)) + b₂ * ((a₁ + a₂) / (b₁ + b₂)) = a₁ + a₂ := by
    have hb : b₁ + b₂ ≠ 0 := by positivity
    rw [← add_mul]
    field_simp
  linarith
```
:::
