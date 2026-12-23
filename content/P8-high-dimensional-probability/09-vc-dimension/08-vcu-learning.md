---
title: What a sample can teach
---

Let each $f \in \mathcal{F}$ be the cost of one possible decision. We want a decision with a small mean cost $Pf$, but we know only the sample. The natural rule is to take a decision that is best on the sample. The uniform law says how good this is.

::: proposition prop:vcu-learning (The best on the sample) {lean="none: Mathlib has no uniform law for a class of functions"}
Let $\mathcal{F}$ follow the rule for suprema, let $\eta \ge 0$, and let $\hat f \in \mathcal{F}$ depend on the sample with $P_N \hat f \le \inf_{f \in \mathcal{F}} P_N f + \eta$. Then for every sample
$$ P \hat f \le \inf_{f \in \mathcal{F}} Pf + 2 \sup_{f \in \mathcal{F}} \lvert P_N f - Pf \rvert + \eta . $$ {#eq:vcu-learning}
If $P \hat f$ is a random variable, then $\mathbb{E} \, P\hat f \le \inf_{f \in \mathcal{F}} Pf + 2R_N(\mathcal{F}) + \eta$.
:::

In $P \hat f$ the mean is over a new point, for the function that this sample has chosen. A best function need not exist, on the sample or for $P$, so the statement allows an error $\eta$. For $\eta > 0$ there is a measurable choice: take the first good function in a list of the countable subclass.

::: proof
Let $\Delta$ be the supremum in @eq:vcu-learning. For each $f \in \mathcal{F}$
$$ P \hat f \le P_N \hat f + \Delta \le P_N f + \eta + \Delta \le Pf + \eta + 2 \Delta , $$
and the infimum over $f$ gives the first claim. For the second one use $P \hat f \le P_N \hat f + \sup_g (Pg - P_N g) \le P_N f + \eta + \sup_g (Pg - P_N g)$ and take the mean. Here $\mathbb{E} P_N f = Pf$, and the mean of the supremum is at most $2R_N(\mathcal{F})$ by @thm:vcu-symmetrization for the class of the functions $-g$, because the signs $-\varepsilon_i$ have the law of the signs $\varepsilon_i$.
:::

::: example ex:vcu-rule (The best half-plane)
The data are independent pairs $(X_i, Y_i)$ with a law $P$ on $\mathbb{R}^2 \times \{0, 1\}$, where $X_i$ has a density. A set $A$ is a rule: it says $1$ on $A$ and $0$ elsewhere. Its cost is $f_A(x, y) = 1$ if $\mathbf{1}_A(x) \ne y$, and $0$ otherwise, so $P f_A$ is the probability of an error. For a fixed sample the vector of the costs $f_A(X_i, Y_i)$ is known when $(\mathbf{1}_A(X_i))_i$ is known. So for all half-planes together there are at most $c(N)$ vectors, with $c(N)$ from @eq:vcu-count. As in @eq:vcu-one-sided the best half-plane on $N = 10{,}000$ points has a probability of error that is, in the mean, at most
$$ 2 \sqrt{\frac{2 \log c(N)}{N}} < 0.122 $$
above that of the best half-plane. This holds for every such law $P$, also when the values $Y_i$ have little to do with the $X_i$.
:::

By @thm:vcu-characterization a class of infinite dimension gives no such bound for all laws. The theory of learning starts at this point, and C12 (Mathematics of Machine Learning) takes it up.

## A finite set that meets every large set

The dimension also bounds the number of points that we need to hit all large sets of a class. For one set with $P(A) \ge \varepsilon$ a sample of $N$ points misses it with a probability of at most $(1 - \varepsilon)^N \le e^{-\varepsilon N}$. For a whole class the price is a logarithm.

::: proposition prop:vcu-net (Points in every large set) {lean="none: Mathlib has no VC dimension of an infinite class"}
Let $\mathcal{A}$ follow the rule for suprema and have the finite VC dimension $d \ge 1$. Let $P$ be a law on $S$, $0 < \varepsilon \le 1$ and
$$ N \ge \frac{80 \, d}{\varepsilon} \log \frac2\varepsilon . $$ {#eq:vcu-net-size}
Then with a probability of at least $\frac12$ a sample of $N$ points meets every $A \in \mathcal{A}$ with $P(A) \ge \varepsilon$. In particular there is a set of at most $N$ points that meets all these sets.
:::

Such a set is called an $\varepsilon$-net of the class. It is not a net in the sense of @def:rmn-covering, where the balls around the points cover a metric space. The number of points depends on the dimension and on $\varepsilon$, but not on the size of $S$ or of $\mathcal{A}$. For $\varepsilon = 0.01$ and rectangles in the plane ($d = 4$) @eq:vcu-net-size asks for $169{,}547$ points, and the constant $80$ is far from the best.

The uniform law would need an error below $\varepsilon$, so about $\varepsilon^{-2}$ points. The proof (@exr:vcu-net) uses a second sample again, but it compares the numbers of points in $A$ in a different way. If the first sample misses $A$ and the second one hits it about $\varepsilon N$ times, then an exchange of the pairs has to put all these hits into the second sample. This has a probability of about $2^{-\varepsilon N}$.

::: check chk:vcu-learning
1. Let $\mathcal{F}$ hold the costs of $M$ rules, with $0 \le f \le 1$. Bound $\mathbb{E} \, P \hat f - \min_f Pf$ for $\eta = 0$.
2. Let $\mathcal{A}$ hold all finite subsets of $[0, 1]$ as rules, let $X_i$ be uniform on $[0, 1]$, and $Y_i = 1$ always. Which rule is best on the sample, and what is its probability of error?
3. Give for the intervals $[a, b]$ in $[0, 1]$ and the uniform law a set of at most $1/\varepsilon$ points that meets every interval of length $\varepsilon$ or more.
:::
