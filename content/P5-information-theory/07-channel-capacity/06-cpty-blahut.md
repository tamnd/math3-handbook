---
title: An algorithm
---

A channel with 50 inputs has too many possible supports for guesses. The test suggests a better way. Start with a law that uses every letter. Compute the divergence of each row from the output law. A letter with a large divergence is used too little, so give it more weight, and repeat. The rule of this section multiplies each weight by 2 to the power of its divergence.

The **Blahut-Arimoto algorithm** starts with the uniform law $p_0$ on $\mathcal{X}$. For $t \ge 0$ let $q_t = p_t W$ and
$$ p_{t+1}(x) = \frac{p_t(x) \, 2^{D(W_x \,\Vert\, q_t)}}{Z_t} , \qquad Z_t = \sum_{x} p_t(x) \, 2^{D(W_x \,\Vert\, q_t)} . $$ {#eq:cpty-step}

All weights stay positive. If $p_t(x) > 0$ for each $x$, then $q_t(y) \ge p_t(x) W(y \mid x) > 0$ whenever $W(y \mid x) > 0$. So all divergences are finite, $Z_t$ is a finite positive number, and $p_{t+1}(x) > 0$. A letter that should not be used gets a weight that tends to 0, but it never gets the weight 0.

::: theorem thm:cpty-blahut-arimoto (The algorithm converges) {lean="none: not in Mathlib"}
Let $W$ be a channel from $\mathcal{X}$ to $\mathcal{Y}$, and let $p_t$ and $Z_t$ be as in @eq:cpty-step.

1. $I(p_t, W) \le \log Z_t \le I(p_{t+1}, W) \le C$ for each $t \ge 0$.
2. $C - I(p_t, W) \le \dfrac{\log |\mathcal{X}|}{t}$ for each $t \ge 1$.
3. The laws $p_t$ converge to a best input law.
4. $C \le \max_x D(W_x \,\Vert\, q_t)$ for each $t$, and this upper bound tends to $C$.
:::

The proof has four parts. Jensen's inequality and data processing give the chain in part 1. Then we measure the distance $D(p^* \,\Vert\, p_t)$ from a best law, and show that each step makes it smaller by at least $C - \log Z_t$. The sum of all these gains is at most the distance at the start, and this gives part 2. Since the distance never grows, one subsequence that converges to a best law pulls the whole sequence with it.

::: proof
*Part 1.* The function $u \mapsto 2^u$ is convex. By @thm:jensen, the mean of $2^{D(W_x \Vert q_t)}$ under $p_t$ is at least $2$ to the power of the mean, and by @eq:cpty-mean this mean is $I(p_t, W)$. So $Z_t \ge 2^{I(p_t, W)}$.

For the second inequality take the logarithm in @eq:cpty-step:
$$ \log \frac{p_{t+1}(x)}{p_t(x)} = D(W_x \,\Vert\, q_t) - \log Z_t \qquad \text{for each } x . $$ {#eq:cpty-log-step}
Take the mean under $p_{t+1}$. The left side becomes $D(p_{t+1} \,\Vert\, p_t)$. By @lem:cpty-compensation with $p = p_{t+1}$ and $r = q_t$ the right side becomes $I(p_{t+1}, W) + D(q_{t+1} \,\Vert\, q_t) - \log Z_t$. So
$$ I(p_{t+1}, W) - \log Z_t = D(p_{t+1} \,\Vert\, p_t) - D(q_{t+1} \,\Vert\, q_t) . $$
The two output laws come from $p_{t+1}$ and $p_t$ by the same channel. By @thm:mutu-divergence-processing the right side is at least 0. The last inequality of part 1 is the definition of $C$.

*The gain of a step.* Let $p^*$ be any best law. Its output law is $q^*$ (@cor:cpty-minimax). Take the mean of @eq:cpty-log-step under $p^*$. All weights of $p_t$ and $p_{t+1}$ are positive, so $D(p^* \,\Vert\, p_t)$ and $D(p^* \,\Vert\, p_{t+1})$ are finite, and the left side is their difference. The right side follows from @lem:cpty-compensation with $p = p^*$ and $r = q_t$:
$$ D(p^* \,\Vert\, p_t) - D(p^* \,\Vert\, p_{t+1}) = C + D(q^* \,\Vert\, q_t) - \log Z_t \ge C - \log Z_t \ge 0 . $$ {#eq:cpty-gain}

*Part 2.* Let $t \ge 1$ and add @eq:cpty-gain over the steps $s = 0, 1, \ldots, t - 1$:
$$ \sum_{s=0}^{t-1} (C - \log Z_s) \le D(p^* \,\Vert\, p_0) - D(p^* \,\Vert\, p_t) \le D(p^* \,\Vert\, p_0) = \log |\mathcal{X}| - H(p^*) \le \log |\mathcal{X}| . $$
By part 1 the numbers $\log Z_s$ do not decrease. So the last term of the sum is the least one, and $t (C - \log Z_{t-1}) \le \log |\mathcal{X}|$. Again by part 1, $I(p_t, W) \ge \log Z_{t-1}$. This proves part 2.

*Part 3.* The laws on $\mathcal{X}$ form a closed bounded set. By @prop:cpt-rm-sequential a subsequence $p_{t_k}$ converges to a law $p'$. By part 2 and @prop:mutu-continuous, $I(p', W) = \lim I(p_{t_k}, W) = C$. So $p'$ is a best law, and we can use @eq:cpty-gain with $p^* = p'$. It says that the numbers $D(p' \,\Vert\, p_t)$ do not increase with $t$. Along the subsequence
$$ D(p' \,\Vert\, p_{t_k}) = \sum_{x : p'(x) > 0} p'(x) \log \frac{p'(x)}{p_{t_k}(x)} \to 0 . $$
A sequence that does not increase and has a subsequence with the limit 0 has the limit 0. So $D(p' \,\Vert\, p_t) \to 0$ along the whole sequence.

Suppose that $p_t$ does not converge to $p'$. Then, again by @prop:cpt-rm-sequential, some subsequence converges to a law $p'' \ne p'$. If $p''(x) = 0$ for some $x$ with $p'(x) > 0$, then $D(p' \,\Vert\, p_t)$ goes to $\infty$ along this subsequence, because the other terms are bounded below. This is false. So the divergence converges along it to $D(p' \,\Vert\, p'')$, and this number is 0. By @thm:mutu-nonnegative $p'' = p'$, a contradiction.

*Part 4.* The bound is @eq:cpty-upper with $r = q_t$. By part 3 and @cor:cpty-minimax, $q_t \to p' W = q^*$. As the proof of @thm:cpty-kkt showed, $q^*(y) > 0$ for each $y$ with $W(y \mid x) > 0$ for some $x$. So each $D(W_x \,\Vert\, q_t)$ is a finite sum of terms that converge, and it tends to $D(W_x \,\Vert\, q^*)$. The largest of these limits is $C$.
:::

Parts 1 and 4 give a rule for when to stop. After the computation of all $D(W_x \,\Vert\, q_t)$ we know that
$$ \log Z_t \le C \le \max_x D(W_x \,\Vert\, q_t) . $$ {#eq:cpty-stop}
Stop when the two numbers differ by less than the error that you allow. By the theorem this happens after finitely many steps. The two bounds need no knowledge of the best law, and they are correct for each start with positive weights.

::: example ex:cpty-blahut (The Z-channel with the error $\frac12$)
Here we know the answer, $C = \log \frac54 = 0.321928$ with the chance 0.4 for the input 1. The algorithm starts with the chance 0.5.

| $t$ | $p_t(1)$ | $\log Z_t$ | $\max_x D(W_x \Vert q_t)$ |
| --- | --- | --- | --- |
| 0 | 0.50000 | 0.315006 | 0.415037 |
| 1 | 0.46410 | 0.319074 | 0.380917 |
| 5 | 0.41007 | 0.321857 | 0.331040 |
| 10 | 0.40096 | 0.321927 | 0.322798 |
| 20 | 0.40001 | 0.321928 | 0.321936 |

After 20 steps the two bounds differ by less than $10^{-5}$. Part 2 promises only $\log 2/20 = 0.05$ for the information. Here the algorithm is much faster than the theorem.
:::

::: figure fig:cpty-blahut {fig=p5-cpty-blahut width=1.0 panels=2}
The two bounds of @eq:cpty-stop in the first 12 steps. Left: the Z-channel with the error $\frac12$. Right: the first channel of @ex:cpty-three-rows, with three inputs. The line is the capacity.
:::

@fig:cpty-blahut shows the bounds for two channels. The lower bound is good after a few steps, and the upper bound needs more time. The weight of a letter converges more slowly than the information, since the information is flat at its peak. If the rows are linearly independent and the best law gives weight to all letters, then the error is at most $c \varrho^t$ with constants $c$ and $\varrho < 1$ (@exr:cpty-fixed-factor).

The step fits into a few lines of Go.

```go file=examples/P5/capacity/capacity.go region=step
// Step returns the law after p in the algorithm for the channel with the rows
// w, and two bounds for the capacity. All weights of p must be positive.
func Step(w [][]float64, p []float64) (next []float64, low, high float64) {
    q := Output(w, p)
    next = make([]float64, len(p))
    z := 0.0
    for x, row := range w {
        d := Divergence(row, q)
        high = max(high, d)
        next[x] = p[x] * math.Exp2(d)
        z += next[x]
    }
    for x := range next {
        next[x] /= z
    }
    return next, math.Log2(z), high
}
```

::: check chk:cpty-blahut
1. Do one step of the algorithm by hand for the Z-channel with the error $\frac12$, and compare it with the table.
2. What does the algorithm do for a symmetric channel?
3. Why must the start give a positive weight to each letter?
:::
