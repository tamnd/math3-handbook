---
title: Computing
---

Huber's estimate is a weighted mean: its equation is $\sum_i w_i (x_i - \theta) = 0$ with $w_i = \psi(x_i - \theta)/(x_i - \theta)$. The weights depend on $\theta$, so we compute the two in turn. This method is called iteratively reweighted least squares. Let $w(r) = \min(1, \frac{c}{\lvert r \rvert})$ for a fixed cut $c > 0$, with $w(0) = 1$.

::: algorithm alg:mzes-irls (Huber's estimate by weighted means)
Input: data $x_1, \ldots, x_n$, a cut $c$, a start $\theta_0$. Output: an approximate lowest point of $L(\theta) = \sum_i \rho(x_i - \theta)$.

1. For the present value $\theta_j$ compute the weights $w_i = w(x_i - \theta_j)$.
2. Let $\theta_{j+1} = \sum_i w_i x_i \big/ \sum_i w_i$.
3. Repeat until the change is small.
:::

```go file=examples/P7/mest/mest.go region=irls
for range rounds {
    num, den := 0.0, 0.0
    for _, v := range x {
        w := 1.0
        if r := math.Abs(v - theta); r > c {
            w = c / r // the weight psi(r)/r
        }
        num += w * v
        den += w
    }
    theta = num / den
    path = append(path, theta)
}
```

::: proposition prop:mzes-irls (The criterion never grows) {lean="none: Mathlib has convex functions, but not this algorithm"}
1. In each round of @alg:mzes-irls $L(\theta_{j+1}) \le L(\theta_j)$. Equality holds only if $\theta_{j+1} = \theta_j$, and then $\theta_j$ is a lowest point of $L$.
2. Each limit point of the sequence is a lowest point of $L$. If the lowest point is unique, the sequence converges to it.
:::

::: proof
*Part 1.* Huber's loss is $\rho(r) = g(r^2)$ with $g'(u) = \frac12 w(\sqrt u)$. This derivative does not grow, so $g$ is concave and lies below its tangents. With $r_i = x_i - \theta_j$ the tangent at $r_i^2$ gives
$$ \rho(x_i - \theta) \le \rho(r_i) + \tfrac12 w_i \big( (x_i - \theta)^2 - r_i^2 \big) , $$ {#eq:mzes-majorizer}
with equality for $\theta = \theta_j$. The sum over $i$ is a quadratic function $Q(\theta) \ge L(\theta)$ that touches $L$ at $\theta_j$. Its lowest point is $\theta_{j+1}$. With $w = \sum_i w_i > 0$
$$ L(\theta_{j+1}) \le Q(\theta_{j+1}) = L(\theta_j) - \tfrac12 w \, (\theta_{j+1} - \theta_j)^2 . $$
If $\theta_{j+1} = \theta_j$, then $\sum_i w_i r_i = \sum_i \psi(r_i) = 0$. This sum is $-L'(\theta_j)$, and $L$ is convex, so $\theta_j$ is a lowest point.

*Part 2.* Let $T$ be the map of one round. It is continuous. A subsequence $\theta_{j_l}$ converges to $\theta^*$. The numbers $L(\theta_j)$ do not grow, so they converge. Hence $L(T(\theta^*)) = \lim_l L(\theta_{j_l + 1}) = L(\theta^*)$, and by part 1 $\theta^*$ is a lowest point. After the first round all $\theta_j$ lie between the least and the largest value of the data. So if the lowest point is unique, each subsequence has a further one that converges to it.
:::

::: example ex:mzes-newcomb-rounds (Four rounds for Newcomb's data)
We start at the median $27$ with the cut $c = 1.345 \cdot 4.448 = 5.982$.

| Round | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $\theta$ | $27$ | $27.316$ | $27.369$ | $27.378$ | $27.380$ |
| $L(\theta)$ | $1297.18$ | $1293.67$ | $1293.57$ | $1293.57$ | $1293.57$ |

In the end the value $-44$ has the weight $0.084$ and $-2$ has $0.204$. For the standard error use @eq:mzes-hats. The matrix $\hat V$ is the share of the data inside the cut, here $\frac{50}{66}$, and $\hat S$ is the mean of the squares of the clipped distances. The result $\sqrt{\hat S / n} \big/ \hat V$ is $0.64$, half of the $1.32$ of the mean. It treats the scale as known. For symmetric laws this makes no difference in the limit (@exr:mzes-huber-scale).
:::

In regression $\theta$ is a vector, and step 2 is a weighted least squares fit. The proof of part 1 is the same. The program also solves general estimating equations by Newton's method and computes the sandwich. If $\psi$ is not monotone, the equation can have several zeros, and the start decides which one we get. Then use a good start and few steps, as in @thm:mzes-one-step.

::: check chk:mzes-computing
1. What does @alg:mzes-irls return after one round if $c$ is larger than all distances?
2. Check from the table of the data that $16$ values lie outside the cut around $27.38$.
3. Why does the loop not change the scale? What could happen to $L$ if it did?
:::
