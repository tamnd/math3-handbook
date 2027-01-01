---
title: Sampling from counting
---

Now we go the other way. Suppose that we can count approximately, and we want almost uniform samples. With exact counts the method is simple: walk down the tree of self-reducibility, and at each node go to a child with the probability of its share of the solutions. A solution $\omega$ at the end of the path $x = y_0, y_1, \dots, y_t$ is then reached with the probability
$$
\frac{f(y_1)}{f(y_0)} \cdot \frac{f(y_2)}{f(y_1)} \cdots
    \frac{f(y_t)}{f(y_{t-1})} = \frac{f(y_t)}{f(x)} = \frac{1}{f(x)} ,
$$
since the leaf $y_t$ has one solution. So the output is exactly uniform (@exr:cntg-exact-sampler). With estimated counts each share is a little wrong, and the errors multiply along the path. A last step of rejection removes this bias.

## The sampler

Let $\Omega$ be self-reducible (@def:cntg-self-reducible), and let $d \ge 1$ and $k$ be the bounds on the depth and on the number of children for the instance $x$. We call the scheme for $f$ at a node $y$ in the following way. For a leaf we use its exact count, $0$ or $1$. For another node we run the scheme with the accuracy $\eta/2$ and take the median of an odd number at least $8 \ln(1/\delta')$ of runs, with new random bits for each call. We write $\hat C(y)$ for the result of one call.

::: algorithm alg:cntg-jvv-sampler (The sampler of Jerrum, Valiant and Vazirani) {lean="none: planned for Math3/D15/Ch10Counting.lean, with the output as a PMF and the walk as a PMF.map"}
Input: an instance $x$, a tolerance $\delta \in (0, 1)$, the bounds $d$ and $k$, and a scheme for $f$. Output: an element of $\Omega(x)$, or $\bot$.

1. Put $\eta = 1/(2d + 2)$, $\delta' = \delta/(3(dk + 1))$ and $R = \lceil 2e \ln(3/\delta) \rceil$.
2. Compute $\hat C = \hat C(x)$. If $\hat C = 0$, output $\bot$ and stop. Otherwise put $\beta = e^{-(2d + 1)\eta}/\hat C$.
3. Make at most $R$ trials, each by the steps 4 and 5. A trial starts at $y = x$ with $\tilde p = 1$.
4. While $y$ is not a leaf, find its children $y_1, \dots, y_j$ and call $c_i = \hat C(y_i)$ for each $i$. If all $c_i$ are $0$, the trial fails. Otherwise choose $i$ with the probability $c_i/(c_1 + \dots + c_j)$, multiply $\tilde p$ by this probability, and put $y = y_i$.
5. If the leaf $y$ has no solution, the trial fails. Otherwise let $\omega$ be the solution of $x$ that the leaf gives. With the probability $\min(1, \beta/\tilde p)$ output $\omega$ and stop; otherwise the trial fails.
6. If all $R$ trials fail, output $\bot$.
:::

The number $\tilde p$ is the estimated probability of the path. The trial keeps $\omega$ with a probability proportional to $1/\tilde p$, as long as $\beta/\tilde p \le 1$. This is rejection sampling (@thm:rejection-correct) with the envelope $\beta$. The factor $e^{-(2d + 1)\eta}$ in $\beta$ makes $\beta$ smaller than every $\tilde p$ when all calls are good, and the choice $\eta = 1/(2d + 2)$ keeps the probability of acceptance at least about $1/e$.

The proof has four steps.

1. One call is within the factor $e^{\pm \eta}$ of the truth, except with probability $\delta'$.
2. If all calls on the path to $\omega$ are good, the trial outputs $\omega$ with probability exactly $\beta$.
3. So a trial outputs each solution with nearly the same probability, and it succeeds with probability at least $1/(2e)$.
4. The $R$ trials and the bad events add at most $\delta$ to the distance from uniform.

::: theorem thm:cntg-jvv-sampling (Sampling from counting) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Let $\Omega$ be self-reducible, and let $f$ have a fully polynomial randomized approximation scheme. Then @alg:cntg-jvv-sampler is a fully polynomial almost uniform sampler for $\Omega$. For each instance $x$ and each $\delta \in (0, 1)$, its output lies within $\delta$ of the uniform law on $\Omega(x)$ in total variation if $\Omega(x) \ne \emptyset$, it is $\bot$ if $\Omega(x) = \emptyset$, and the running time is bounded by a polynomial in $|x|$ and $\ln(1/\delta)$.
:::

::: proof
*Step 1.* Call $\hat C(y)$ *good* if $e^{-\eta} f(y) \le \hat C(y) \le e^{\eta} f(y)$. For $0 \le t \le 1$ the series of $e^{-t}$ alternates with terms of decreasing size, so $e^{-t} \le 1 - t + t^2/2 \le 1 - t/2$. Also $1 + t/2 \le e^{t}$. So the interval $[(1 - \eta/2) f(y), (1 + \eta/2) f(y)]$ lies in the window of a good call. By the median trick (@prop:bins-median-trick) each call is good with probability at least $1 - \delta'$. Calls at the leaves are always good. A good call at a node with $f(y) = 0$ gives $0$.

*Step 2.* Fix a value of $\hat C$ that is good and positive, so $f(x) > 0$. Write $N = f(x)$. The trials are independent and have the same law, given $\hat C$. For the analysis of one trial we may assume that it has made one call at each node of the tree in advance, with independent bits, and that it uses the call of $y_i$ when it needs it. This does not change the law of the trial. Fix $\omega \in \Omega(x)$, and let $x = y_0, \dots, y_t$ be the path to its leaf, with $t \le d$. Let $s_r$ be the estimated share of $y_{r+1}$ among the children of $y_r$, or $0$ if all their calls are $0$. Given the calls, the trial follows the path with probability $\tilde p = s_0 \cdots s_{t-1}$ and then accepts with probability $\min(1, \beta/\tilde p)$. So the probability that the trial outputs $\omega$ is
$$
q_\omega = \mathbb{E} \min(\tilde p, \beta) .
$$
Let $B_\omega$ be the event that the calls at all children of $y_0, \dots, y_{t-1}$ are good. There are at most $dk$ such calls, so the union bound (@thm:union-bound) gives $\mathbb{P}(B_\omega) \ge 1 - \gamma$ with $\gamma = dk\delta'$. On $B_\omega$ each share satisfies $s_r \ge e^{-2\eta} f(y_{r+1})/f(y_r)$, since the call of $y_{r+1}$ is at least $e^{-\eta}$ times its count and the sum of the calls of the children is at most $e^{\eta} f(y_r)$. So on $B_\omega$
$$
\tilde p \ge e^{-2t\eta} \, \frac{f(y_t)}{f(x)}
    \ge \frac{e^{-2d\eta}}{N}
    \ge \frac{e^{-(2d + 1)\eta}}{\hat C} = \beta ,
$$
where the last step uses $\hat C \ge e^{-\eta} N$. Hence $\min(\tilde p, \beta) = \beta$ on $B_\omega$, and $\min(\tilde p, \beta) \le \beta$ always. This gives
$$
(1 - \gamma) \beta \le q_\omega \le \beta .
$$ {#eq:cntg-trial-law}

*Step 3.* A trial outputs only solutions of $x$, since it fails at a leaf without a solution. Let $a = \sum_\omega q_\omega$ be the probability that a trial succeeds. By @eq:cntg-trial-law, $(1 - \gamma) N\beta \le a \le N\beta$. Also $\hat C \le e^{\eta} N$ gives $N\beta \ge e^{-(2d + 2)\eta} = e^{-1}$. We have $\gamma = dk\delta' < \delta/3 < \frac12$, so $a \ge 1/(2e)$.

*Step 4.* Let $\lambda(\omega) = q_\omega/a$, the law of the output of a trial that succeeds, and let $u$ be the uniform law on $\Omega(x)$. By @eq:cntg-trial-law, $\lambda(\omega) \ge (1 - \gamma)\beta/(N\beta) = (1 - \gamma)/N$. For a set $C$ of solutions, $u(C) - \lambda(C) \le |C| \gamma/N \le \gamma$. The same bound for the complement of $C$ gives $\lambda(C) - u(C) \le \gamma$, as both laws have the total mass $1$ on $\Omega(x)$. So $d_{TV}(\lambda, u) \le \gamma$. The output of the algorithm is $\omega$ with probability
$$
\sum_{r=1}^{R} (1 - a)^{r-1} q_\omega
    = \big(1 - (1 - a)^R\big) \lambda(\omega) ,
$$
and $\bot$ with probability $(1 - a)^R$. So its law $\nu$ differs from $\lambda$ by at most $(1 - a)^R$ on each set, and
$$
d_{TV}(\nu, u) \le \gamma + \Big(1 - \frac{1}{2e}\Big)^R
    \le \gamma + e^{-R/(2e)} \le \gamma + \frac{\delta}{3} ,
$$
by the choice of $R$. The call $\hat C$ at the root is bad with probability at most $\delta'$, and then we bound the distance by $1$. So for each set $C$ the probability that the output lies in $C$ differs from $u(C)$ by at most
$$
\delta' + \gamma + \frac{\delta}{3} = (dk + 1)\delta' + \frac{\delta}{3}
    = \frac{2\delta}{3} \le \delta .
$$

If $\Omega(x) = \emptyset$, then every leaf of the tree has no solution, so every trial fails, and the output is $\bot$. For the time, the algorithm makes at most $1 + Rdk$ calls. Each call runs the scheme $O(\ln(1/\delta'))$ times with the accuracy $\eta/2 = 1/(4d + 4)$ on an instance of length at most $|x|$. Here $d$ and $k$ are polynomials in $|x|$, and $\ln(1/\delta') = \ln(3(dk + 1)) + \ln(1/\delta)$. So the time is bounded by a polynomial in $|x|$ and $\ln(1/\delta)$.
:::

This is a Monte Carlo algorithm. It always stops after at most $R$ trials, but its output can be $\bot$, or a little biased, with a small probability. Together, @thm:cntg-jvv-counting for chains and @thm:cntg-jvv-sampling show that for matchings, and for the other problems of @ex:cntg-self-reducible with chains, approximate counting and almost uniform sampling are equally hard: a fully polynomial algorithm for one gives one for the other. @fig:cntg-jvv shows one trial of the sampler on the tree of @fig:cntg-tree.

```go file=examples/D15/counting/jvv.go region=jvv-sample
// JVVSample runs alg:cntg-jvv-sampler for the matchings of g with the approximate counter est, whose answers
// should be within the factor e^eta of the truth, and the depth bound d of the tree. It computes the estimate C of
// the root once and beta = e^(-(2d+1) eta)/C. Then it runs at most r trials. A trial runs the walk and accepts the
// matching with the chance min(1, beta/p). The leaf has one matching, so p is the estimated chance of the matching.
// JVVSample returns the first accepted matching, the number of trials it used, and false if none is accepted.
func JVVSample(c *Counter, est func(uint64) float64, eta float64, d, r int, rng *rand.Rand) (Matching, int, bool) {
    cRoot := est(c.All())
    if cRoot <= 0 {
        return nil, 0, false
    }
    beta := math.Exp(-float64(2*d+1)*eta) / cRoot
    for i := 1; i <= r; i++ {
        m, p, ok := JVVWalk(c, est, rng)
        if ok && rng.Float64() < math.Min(1, beta/p) {
            return m, i, true
        }
    }
    return nil, r, false
}
```

::: figure fig:cntg-jvv {fig=d15-cntg-jvv width=0.95}
One run of the trial of @alg:cntg-jvv-sampler on the tree of @fig:cntg-tree, with $d = 4$ and $\eta = \frac{1}{10}$. Left: the estimated shares on the steps of the tree, from a counter that is wrong by a factor between $e^{-\eta}$ and $e^{\eta}$ at some nodes. Right: the estimated probability $\tilde p$ of each of the $7$ matchings as a bar, and the level $\beta$. A trial that reaches $\omega$ keeps it with the probability $\beta/\tilde p$, which cuts each bar down to the level $\beta$.
:::

::: example ex:cntg-c6-sampler (A test on the cycle with six vertices)
The cycle $C_6$ has $18$ matchings, and its tree has the depth $d = 6$, so $\eta = \frac{1}{14}$. The program `TestNumbersJVVSampler` uses a counter whose answers are always within the factor $e^{\pm \eta}$ of the truth, so no call is bad. It allows $R = 27$ trials for each sample, the value $\lceil 2e \ln 120 \rceil$ for $\delta = \frac{1}{40}$. With the generator `rand.NewPCG(2026, 61)` it draws $18000$ samples. None of them is $\bot$, and all $18$ matchings occur. The statistic of Pearson's test (@def:sim-chi-squared) against the uniform law is $13.31$, well below $40.79$, the value that a $\chi^2$ variable with $17$ degrees of freedom exceeds with probability $0.001$. The $18000$ samples used $45704$ trials, so a trial succeeded with the frequency $0.3938$, with the $95\%$ interval $0.3938 \pm 0.0045$. Step 3 of the proof promises at least $N\beta \ge e^{-1} \approx 0.3679$ here, since no call is bad.
:::

::: check chk:cntg-jvv-sampling

1. Why does the algorithm compute $\hat C(x)$ once, before the trials, and not once in each trial?
2. With an exact counter and $\eta = 0$, what are $\tilde p$, $\beta$ and the probability of acceptance?
:::
