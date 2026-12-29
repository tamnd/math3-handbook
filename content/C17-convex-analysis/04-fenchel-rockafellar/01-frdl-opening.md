---
title: A denoised signal and its certificate
---

A sensor gives the four values $b = (0, 0, 3, 3)$. We look for a signal $u \in \mathbb{R}^4$ near $b$ with few jumps, and we measure the jumps by their total size. So we minimize
$$ P(u) = \frac12 \lVert u - b \rVert^2 + \lambda \sum_{i=1}^{3} \lvert u_{i+1} - u_i \rvert $$ {#eq:frdl-opening-primal}
with the weight $\lambda = 1$. Write $D \colon \mathbb{R}^4 \to \mathbb{R}^3$ for the difference map, $(Du)_i = u_{i+1} - u_i$. Then the second term is $\lambda \lVert Du \rVert_1$, the discrete form of the [[total-variation|total variation]] of the signal.

The candidate $u = (\frac12, \frac12, \frac52, \frac52)$ has $u - b = (\frac12, \frac12, -\frac12, -\frac12)$ and $Du = (0, 2, 0)$. So $P(u) = \frac12 + 2 = \frac52$. How do you prove that no other $u$ is better?

## A lower bound from a vector of prices

Take any $p \in \mathbb{R}^3$ with $\lvert p_i \rvert \le \lambda$ for all $i$. Then $\lambda \lvert t \rvert \ge p_i t$ for every real $t$, so $\lambda \lVert Du \rVert_1 \ge \langle Du, p \rangle = \langle u, D^{\mathsf T} p \rangle$. Put $w = D^{\mathsf T} p$. The function $z \mapsto \frac12 \lVert z - b \rVert^2 + \langle z, w \rangle$ has its minimum at $z = b - w$, so
$$ P(u) \ge \frac12 \lVert u - b \rVert^2 + \langle u, w \rangle \ge \langle b, w \rangle - \frac12 \lVert w \rVert^2 = Q(p) , $$
where
$$ Q(p) = \frac12 \lVert b \rVert^2 - \frac12 \lVert b - D^{\mathsf T} p \rVert^2 . $$ {#eq:frdl-opening-dual}
So every admissible $p$ gives a lower bound. Here $D^{\mathsf T} p = (-p_1, p_1 - p_2, p_2 - p_3, p_3)$.

Take $p = (\frac12, 1, \frac12)$. Then $D^{\mathsf T} p = (-\frac12, -\frac12, \frac12, \frac12)$ and $b - D^{\mathsf T} p = (\frac12, \frac12, \frac52, \frac52)$. This vector has $\frac12 \lVert \cdot \rVert^2 = \frac{13}{2}$, and $\frac12 \lVert b \rVert^2 = 9$. So $Q(p) = 9 - \frac{13}{2} = \frac52 = P(u)$, and $u$ is a minimizer.

The signs matter: $-p$ is admissible too, but $b + D^{\mathsf T} p = (-\frac12, -\frac12, \frac72, \frac72)$ gives only the bound $Q(-p) = 9 - \frac{25}{2} = -\frac72$. So $p$ is a certificate: anyone can check $\lvert p_i \rvert \le 1$ and compute $Q(p)$.

## The two relations

The first inequality above is an equality exactly when $p_i (Du)_i = \lambda \lvert (Du)_i \rvert$ for each $i$. The second is an equality exactly when $u = b - w$. So the bounds meet exactly when

$$ u = b - D^{\mathsf T} p , \qquad \lvert p_i \rvert \le \lambda \quad \text{and} \quad p_i (Du)_i = \lambda \lvert (Du)_i \rvert \ \text{for all } i . $$ {#eq:frdl-opening-relations}

Here $(Du)_2 = 2 > 0$ forces $p_2 = \lambda = 1$. Where $(Du)_i = 0$ the last relation holds for every $p_i$ in $[-\lambda, \lambda]$.

The relations have a picture. Let $B_j = b_1 + \dots + b_j$ and $S_j = u_1 + \dots + u_j$. Sum the entries of $u = b - D^{\mathsf T} p$: this gives $S_j = B_j + p_j$ for $j = 1, 2, 3$, and $S_4 = B_4$. So the path $S$ runs between the two walls $B \pm \lambda$ (@fig:frdl-signal). The slope of $S$ changes at $j$ exactly when $(Du)_j \ne 0$, and then $p_j = \pm \lambda$. So the path bends only where it touches a wall, here at $j = 2$.

::: figure fig:frdl-signal {fig=c17-frdl-signal width=0.95}
(a) The data $b = (0, 0, 3, 3)$ and the minimizer $u = (\frac12, \frac12, \frac52, \frac52)$. (b) The sums $S_j$ of $u$ lie between the walls $B_j \pm 1$, where $B_j$ are the sums of $b$. The path bends only at $j = 2$, where it touches the upper wall, and there $p_2 = 1$.
:::

## A program that finds the certificate

The value $Q$ is concave in $p$, and its gradient is $D(b - D^{\mathsf T} p) = Du$ for $u = b - D^{\mathsf T} p$. The function `Denoise` takes a step of ascent and then cuts each entry back to $[-\lambda, \lambda]$. The gradient has the Lipschitz constant $\lVert D \rVert^2 \le 4$, so the step $\frac14$ is safe. It stops when the gap $P(u) - Q(p)$, a bound for $P(u) - \min P$, is at most a tolerance. So the stop is a proof.

```go file=examples/C17/tvdual/tvdual.go region=step
du := Diff(u) // the gradient of the dual value at p
for i := range p {
    p[i] = math.Max(-lambda, math.Min(lambda, p[i]+du[i]/4))
}
```

From $p = 0$ the program reaches a gap below $10^{-8}$ after 28 steps, with $p \approx (\frac12, 1, \frac12)$. On 200 random signals the tests find equal primal and dual values within the tolerance.

Where does the dual problem come from, and does an exact certificate always exist? @sec:frdl-perturbation builds a dual for any convex problem, and @thm:frdl-fenchel-rockafellar answers the second question.

::: check chk:frdl-opening
(a) For $u = b$ and $p = 0$ compute $P(u)$, $Q(p)$ and the gap. (b) Take $\lambda = 1$ and the data $b = (0, 2)$, so that there is one difference. Use @eq:frdl-opening-relations to find $u$ and $p$.
:::
