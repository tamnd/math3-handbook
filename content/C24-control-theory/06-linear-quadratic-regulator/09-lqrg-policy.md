---
title: Learning the gain
---

Suppose you do not know $A$ and $B$, but you can run the system with a gain $K$ and measure the price. Can you improve $K$ by steps downhill, as in gradient descent, without solving any Riccati equation? The price is not a convex function of $K$, and the set of the gains that stabilize is not convex. Still, gradient descent finds the optimal gain. A method that improves the gain along the gradient of its price is a **policy gradient method**. This section proves that it works in discrete time, as Fazel, Ge, Kakade and Mesbahi did in 2018.

## The price of a gain

Let $A$, $B$ be as in @sec:lqrg-discrete, with $Q \succ 0$ and $R \succ 0$. The start $x_0$ is random with $\mathbb{E}[x_0 x_0^{\mathsf T}] = \Sigma_0 \succ 0$. For a gain $K$ put $A_K = A + BK$, so that $x_k = A_K^k x_0$ and $u_k = K x_k$. The expected price is
$$ C(K) = \mathbb{E} \sum_{k=0}^\infty \bigl( x_k^{\mathsf T} Q x_k + u_k^{\mathsf T} R u_k \bigr) = \sum_{k=0}^\infty \operatorname{tr} \bigl( (Q + K^{\mathsf T} R K) A_K^k \Sigma_0 (A_K^{\mathsf T})^k \bigr) \in [0, \infty] . $$ {#eq:lqrg-policy-cost}
The second equality holds also when the price is $+\infty$: the terms of the sum are at least $0$, so by monotone convergence the expectation and the sum may be exchanged. Let $\mathcal{S}$ be the set of the gains $K$ for which all eigenvalues of $A_K$ lie in the open unit disc. We assume that $\mathcal{S}$ is not empty. For $K \in \mathcal{S}$, @lem:lqrg-stein gives the two matrices
$$ P_K = \sum_{k=0}^\infty (A_K^{\mathsf T})^k (Q + K^{\mathsf T} R K) A_K^k , \qquad \Sigma_K = \sum_{k=0}^\infty A_K^k \Sigma_0 (A_K^{\mathsf T})^k , $$
which solve $P_K = A_K^{\mathsf T} P_K A_K + Q + K^{\mathsf T} R K$ and $\Sigma_K = A_K \Sigma_K A_K^{\mathsf T} + \Sigma_0$. Then $C(K) = \operatorname{tr}(P_K \Sigma_0) = \operatorname{tr}((Q + K^{\mathsf T} R K) \Sigma_K)$. We also put $M_K = R + B^{\mathsf T} P_K B$ and
$$ E_K = M_K K + B^{\mathsf T} P_K A . $$

Four facts about $C$ come first.

1. $C(K) < \infty$ if and only if $K \in \mathcal{S}$. Indeed, each term of @eq:lqrg-policy-cost is at least $\sigma_{\min}(Q) \, \sigma_{\min}(\Sigma_0) \, \|A_K^k\|_F^2$. If the sum is finite, then $A_K^k \to 0$. If $A_K v = \lambda v$ with $v \ne 0$, then $\lambda^k v = A_K^k v \to 0$, so $|\lambda| < 1$ and $K \in \mathcal{S}$. Conversely, for $K \in \mathcal{S}$ the series converges by @lem:lqrg-stein.
2. The set $\mathcal{S}$ is open. Let $K \in \mathcal{S}$ and $X = \sum_k (A_K^{\mathsf T})^k A_K^k$, so $A_K^{\mathsf T} X A_K = X - I$ and $X \succeq I$. For $K'$ near $K$, $A_{K'}^{\mathsf T} X A_{K'} \preceq X - \frac12 I \preceq (1 - \frac{1}{2\|X\|}) X$. If $A_{K'} v = \lambda v$ with $v \ne 0$, then $|\lambda|^2 v^* X v \le (1 - \frac{1}{2\|X\|}) v^* X v$, so $|\lambda| < 1$.
3. On $\mathcal{S}$, the function $C$ is a rational function of the entries of $K$ with no pole, so it is infinitely differentiable. Indeed, $\Sigma_K$ solves a linear system whose matrix has entries that are polynomials in $K$, and the system has exactly one solution. By Cramer's rule its entries are quotients of polynomials.
4. By @thm:lqrg-discrete, whose condition (b) holds since $Q \succ 0$, the gain $K^* = K_P$ lies in $\mathcal{S}$, and $P_{K^*} = P$. For each start, the price of each gain is at least $x_0^{\mathsf T} P x_0$. Taking expectations, which is allowed since both prices are at least $0$, $C(K) \ge \operatorname{tr}(P \Sigma_0) = C(K^*) = C^*$.

::: example ex:lqrg-nonconvex (The stabilizing gains are not convex)
Let $A = 0$, $B = I_2$ and $Q = R = \Sigma_0 = I_2$. The gains $K_1 = \begin{bmatrix} 0 & a \\ 0 & 0 \end{bmatrix}$ and $K_2 = \begin{bmatrix} 0 & 0 \\ a & 0 \end{bmatrix}$ have $A_K^2 = 0$, so they lie in $\mathcal{S}$, and $C(K_1) = C(K_2) = 2(1 + a^2)$. Their mean $\begin{bmatrix} 0 & a/2 \\ a/2 & 0 \end{bmatrix}$ has the eigenvalues $\pm a/2$. For $a \ge 2$ it is not in $\mathcal{S}$, and its price is infinite. On the plane of the gains $\begin{bmatrix} 0 & s \\ t & 0 \end{bmatrix}$ we have $A_K^2 = st \, I$, so the gain lies in $\mathcal{S}$ exactly when $|st| < 1$. Summing the even and the odd terms of @eq:lqrg-policy-cost gives
$$ C = \frac{2 (1 + s^2)(1 + t^2)}{1 - s^2 t^2} . $$
For $a = 2$ the two gains cost $10$, and for $a = 3$ they cost $20$. @fig:lqrg-nonconvex shows this plane.
:::

::: figure fig:lqrg-nonconvex {fig=c24-lqrg-nonconvex width=0.6}
The plane of the gains $\begin{bmatrix} 0 & s \\ t & 0 \end{bmatrix}$ for $A = 0$, $B = I_2$ and $Q = R = \Sigma_0 = I_2$. The stabilizing gains fill the region $|st| < 1$ between the four branches of the hyperbolas $st = \pm 1$. The curves are the levels $C = 3, 5, 10, 20$. The two dots at $(2, 0)$ and $(0, 2)$ are stabilizing gains of price $10$; their midpoint $(1, 1)$, the circle, lies on the boundary.
:::

## The gradient

::: theorem thm:lqrg-gradient (Gradient and gradient domination) {lean="none: Mathlib has no control systems"}
Let $K, K' \in \mathcal{S}$ and $D = K' - K$.

1. $C(K') - C(K) = \operatorname{tr} \bigl( (D^{\mathsf T} E_K + E_K^{\mathsf T} D + D^{\mathsf T} M_K D) \Sigma_{K'} \bigr)$.
2. The gradient of $C$ with the inner product $\langle X, Y \rangle = \operatorname{tr}(X^{\mathsf T} Y)$ is $\nabla C(K) = 2 E_K \Sigma_K$.
3. $C(K) - C^* \le \dfrac{\|\Sigma_{K^*}\|}{4 \, \sigma_{\min}(\Sigma_0)^2 \, \sigma_{\min}(R)} \, \|\nabla C(K)\|_F^2$.
4. $C(K) - C^* \ge \sigma_{\min}(R) \, \sigma_{\min}(\Sigma_0) \, \|K - K^*\|_F^2$.
:::

::: proof
Part 1. Put $Y = Q + K'^{\mathsf T} R K' + A_{K'}^{\mathsf T} P_K A_{K'} - P_K$. Subtract $P_K$ from both sides of the equation for $P_{K'}$: $P_{K'} - P_K = A_{K'}^{\mathsf T} (P_{K'} - P_K) A_{K'} + Y$. By @lem:lqrg-stein, $P_{K'} - P_K = \sum_k (A_{K'}^{\mathsf T})^k Y A_{K'}^k$, so $C(K') - C(K) = \operatorname{tr}(Y \Sigma_{K'})$. Insert $K' = K + D$, $A_{K'} = A_K + BD$ and $P_K = Q + K^{\mathsf T} R K + A_K^{\mathsf T} P_K A_K$ into $Y$. The terms without $D$ cancel, and
$$ Y = D^{\mathsf T} (R K + B^{\mathsf T} P_K A_K) + (R K + B^{\mathsf T} P_K A_K)^{\mathsf T} D + D^{\mathsf T} (R + B^{\mathsf T} P_K B) D . $$
Here $R K + B^{\mathsf T} P_K A_K = M_K K + B^{\mathsf T} P_K A = E_K$.

Part 2. Since $\mathcal{S}$ is open, $K + D \in \mathcal{S}$ for small $D$, and $\Sigma_{K + D} \to \Sigma_K$ by fact 3. Since $\Sigma$ is symmetric, $\operatorname{tr}(E_K^{\mathsf T} D \Sigma) = \operatorname{tr}(D^{\mathsf T} E_K \Sigma)$. So part 1 gives $C(K + D) - C(K) = 2 \operatorname{tr}(D^{\mathsf T} E_K \Sigma_K) + o(\|D\|)$.

Part 3. Apply part 1 with $K' = K^*$, so $D = K^* - K$, and complete the square:
$$ D^{\mathsf T} E_K + E_K^{\mathsf T} D + D^{\mathsf T} M_K D = (D + M_K^{-1} E_K)^{\mathsf T} M_K (D + M_K^{-1} E_K) - E_K^{\mathsf T} M_K^{-1} E_K \succeq -E_K^{\mathsf T} M_K^{-1} E_K . $$
For $U, W \succeq 0$ we have $\operatorname{tr}(U W) \ge 0$ and $\operatorname{tr}(U W) \le \|W\| \operatorname{tr} U$. With $M_K \succeq R$ this gives
$$ C(K) - C^* \le \operatorname{tr}(E_K^{\mathsf T} M_K^{-1} E_K \Sigma_{K^*}) \le \frac{\|\Sigma_{K^*}\|}{\sigma_{\min}(R)} \, \|E_K\|_F^2 . $$
Finally $\Sigma_K \succeq \Sigma_0$, so $\|\nabla C(K)\|_F^2 = 4 \operatorname{tr}(E_K \Sigma_K^2 E_K^{\mathsf T}) \ge 4 \sigma_{\min}(\Sigma_0)^2 \|E_K\|_F^2$.

Part 4. Since $P_{K^*} = P$ and $K^* = -M_P^{-1} B^{\mathsf T} P A$, we get $E_{K^*} = -B^{\mathsf T} P A + B^{\mathsf T} P A = 0$. Part 1 with the roles of $K$ and $K^*$ exchanged gives $C(K) - C^* = \operatorname{tr}(D^{\mathsf T} M_{K^*} D \Sigma_K)$ with $D = K - K^*$. Use $M_{K^*} \succeq R$ and $\Sigma_K \succeq \Sigma_0$.
:::

Part 3 is a [[polyak-lojasiewicz-inequality|Polyak-Łojasiewicz inequality]]: where the gradient is small, the price is close to its least value. A nonconvex function can have this property, and it is what gradient methods need.

## Gradient flow and gradient descent

::: theorem thm:lqrg-policy (Policy gradient converges) {lean="none: Mathlib has no control systems"}
Let $K_0 \in \mathcal{S}$ and $\gamma = 4 \, \sigma_{\min}(\Sigma_0)^2 \, \sigma_{\min}(R) / \|\Sigma_{K^*}\|$.

1. For each $c$, the set $\mathcal{L}_c = \{ K \in \mathcal{S} : C(K) \le c \}$ is compact.
2. The gradient flow $\frac{d}{dt} K(t) = -\nabla C(K(t))$ with $K(0) = K_0$ has a solution on $[0, \infty)$ in $\mathcal{S}$, and $C(K(t)) - C^* \le e^{-\gamma t} (C(K_0) - C^*)$.
3. There is $\bar\eta > 0$, which depends on the data and on $C(K_0)$, such that for each $\eta \in (0, \bar\eta]$ the steps $K_{j+1} = K_j - \eta \nabla C(K_j)$ stay in $\mathcal{S}$, and $C(K_j) - C^* \le (1 - \eta\gamma/2)^j (C(K_0) - C^*)$.

In parts 2 and 3 the gains converge to $K^*$, by part 4 of @thm:lqrg-gradient.
:::

The plan of the proof has four points.

- The first term of @eq:lqrg-policy-cost bounds $\|K\|_F$ on $\mathcal{L}_c$, and partial sums show that $\mathcal{L}_c$ is closed.
- The price decreases along the flow, so the flow stays in the compact set $\mathcal{L}_{C(K_0)}$ and cannot end in finite time.
- Along the flow, @thm:lqrg-gradient (3) turns $\frac{d}{dt} C = -\|\nabla C\|_F^2$ into an exponential decrease.
- A small step stays in a compact neighbourhood of $\mathcal{L}_{C(K_0)}$ inside $\mathcal{S}$, where the second derivative of $C$ is bounded, and each step keeps a fixed part of the decrease.

::: proof
Part 1. The term with $k = 0$ of @eq:lqrg-policy-cost gives $C(K) \ge \operatorname{tr}(K^{\mathsf T} R K \Sigma_0) \ge \sigma_{\min}(R) \, \sigma_{\min}(\Sigma_0) \|K\|_F^2$, so $\mathcal{L}_c$ is bounded. Let $K_i \in \mathcal{L}_c$ converge to $K$. The partial sum $C_N$ of the first $N$ terms of @eq:lqrg-policy-cost is a polynomial in $K$, and $C_N(K_i) \le C(K_i) \le c$. So $C_N(K) \le c$ for all $N$, hence $C(K) \le c$, and $K \in \mathcal{S}$ by fact 1. So $\mathcal{L}_c$ is closed.

Part 2. By fact 3, $\nabla C$ is continuously differentiable on the open set $\mathcal{S}$, so it is locally Lipschitz by @prop:exu-c1-lipschitz. By @thm:exu-maximal there is a maximal solution on $[0, \omega_+)$. Along it, $\frac{d}{dt} C(K(t)) = -\|\nabla C(K(t))\|_F^2 \le 0$, so $K(t) \in \mathcal{L}_{C(K_0)}$. If $\omega_+ < \infty$, the compact set $[0, \omega_+] \times \mathcal{L}_{C(K_0)}$ would contain $(t, K(t))$ for all $t$, against @thm:exu-blowup. So $\omega_+ = \infty$. By @thm:lqrg-gradient (3), $\frac{d}{dt} (C - C^*) \le -\gamma (C - C^*)$. So $e^{\gamma t} (C(K(t)) - C^*)$ is nonincreasing, which is the claim.

Part 3. Put $\mathcal{L} = \mathcal{L}_{C(K_0)}$. The compact set $\mathcal{L}$ and the closed complement of $\mathcal{S}$ are disjoint, so they have a distance $\delta > 0$; if $\mathcal{S}$ is the whole space, take $\delta = 1$. The set $\mathcal{L}'$ of the points at a distance at most $\delta/2$ from $\mathcal{L}$ is compact and lies in $\mathcal{S}$. By fact 3 there are bounds $g \ge 1$ for $\|\nabla C\|_F$ on $\mathcal{L}'$ and $\ell \ge 1$ for the norm of the second derivative of $C$ on $\mathcal{L}'$. Put $\bar\eta = \min(\delta / (2g), 1/\ell)$, and let $0 < \eta \le \bar\eta$.

Let $K \in \mathcal{L}$, $V = \nabla C(K)$ and $K_s = K - s \eta V$ for $s \in [0, 1]$. Then $\|K_s - K\|_F \le \eta g \le \delta/2$, so the segment lies in $\mathcal{L}'$. Along it, $\|\nabla C(K_s) - V\|_F \le \ell s \eta \|V\|_F$. So
$$ C(K_1) - C(K) = -\eta \int_0^1 \langle \nabla C(K_s), V \rangle \, ds \le -\eta \|V\|_F^2 + \frac{\ell \eta^2}{2} \|V\|_F^2 \le -\frac{\eta}{2} \|V\|_F^2 , $$
since $\ell \eta \le 1$. Hence $K_1 \in \mathcal{L}$, and by @thm:lqrg-gradient (3), $C(K_1) - C^* \le (1 - \eta\gamma/2)(C(K) - C^*)$. Induction over $j$ gives the claim.
:::

Fazel, Ge, Kakade and Mesbahi proved part 3 with an explicit step that is polynomial in the data and in $C(K_0)$ [@fazel2018]. They also treat gradients that are estimated from runs with a bounded random start. With the number of runs and their length polynomial in the data and in $1/\varepsilon$, the gain reaches a price within $\varepsilon$ of $C^*$ with high probability (Theorem 9 of the arXiv version). We state this and do not prove it. Mohammadi, Zare, Soltanolkotabi and Jovanović proved the same kind of results for continuous time [@mohammadi2022].

::: example ex:lqrg-descent-scalar (Descent for one state)
Take $a = 2$, $b = 1$ and $q = r = \sigma_0 = 1$, as in @ex:lqrg-discrete-scalar. Then $\mathcal{S} = (-3, -1)$, and by @lem:lqrg-stein
$$ C(k) = \frac{1 + k^2}{1 - (2 + k)^2} , \qquad C^* = 2 + \sqrt5 \text{ at } k^* = -\frac{1 + \sqrt5}{2} . $$
With $m = 2 + k \in (-1, 1)$ we get $C = -1 + \frac{1}{1 - m} + \frac{5}{1 + m}$, so here the price is convex on $\mathcal{S}$, and @ex:lqrg-nonconvex uses two states. This example shows the effect of the step size. At the start, $C(-2.5) = 29/3$ and $C'(-2.5) = -19.5556$. With $\eta = 0.05$ from $k_0 = -2.5$ the errors $C(k_j) - C^*$ for $j = 0, 1, \dots, 5$ are $5.431$, $0.06228$, $0.004566$, $5.917 \cdot 10^{-4}$, $8.438 \cdot 10^{-5}$ and $1.241 \cdot 10^{-5}$, and for $j = 11$ the error is $1.383 \cdot 10^{-10}$. Each step divides the error by about $6.7$. With $\eta = 0.1$ the first step goes to $k_1 = -0.544$, outside $\mathcal{S}$, where the price is infinite. So the step must be small, as part 3 says. @fig:lqrg-descent shows the errors.
:::

::: figure fig:lqrg-descent {fig=c24-lqrg-descent width=0.7}
Gradient descent for $x_{k+1} = 2 x_k + u_k$ with $q = r = \sigma_0 = 1$ from $k_0 = -2.5$. The error $C(k_j) - C^*$ in a logarithmic scale for the steps $\eta = 0.01$, $0.02$ and $0.05$. After the first steps each line is straight, as the linear rate of @thm:lqrg-policy predicts.
:::

The Go package of this chapter computes $P_K$ and $\Sigma_K$ with two Stein equations, then the gradient $2 E_K \Sigma_K$. Its test compares the gradient with difference quotients and repeats the numbers of @ex:lqrg-descent-scalar.

```go file=examples/C24/lqr/lqr.go region=gradient
// Policy holds the cost C(K) of Section 6.9 and the matrices behind it.
type Policy struct {
    Cost  float64       // C(K) = tr(P_K Sigma0)
    P     linsys.Matrix // P_K = sum_k (A_K^T)^k (Q + K^T R K) A_K^k
    Sigma linsys.Matrix // Sigma_K = sum_k A_K^k Sigma0 (A_K^T)^k
    Grad  linsys.Matrix // 2 E_K Sigma_K
}

// Evaluate returns the cost, the two Stein solutions and the gradient for a
// gain K with A + B K stable in discrete time.
func Evaluate(a, b, q, r, sigma0, k linsys.Matrix) Policy {
    ak := lin(1, a, 1, linsys.Mul(b, k))
    kt, bt := linsys.Transpose(k), linsys.Transpose(b)
    p := Stein(ak, lin(1, q, 1, linsys.Mul(linsys.Mul(kt, r), k)))
    sig := Stein(linsys.Transpose(ak), sigma0)
    mk := lin(1, r, 1, linsys.Mul(linsys.Mul(bt, p), b))
    e := lin(1, linsys.Mul(mk, k), 1, linsys.Mul(linsys.Mul(bt, p), a))
    return Policy{
        Cost:  Trace(linsys.Mul(p, sigma0)),
        P:     p,
        Sigma: sig,
        Grad:  linsys.Scale(2, linsys.Mul(e, sig)),
    }
}

// Descent runs K <- K - eta grad C(K) from K0 and returns the costs
// C(K_0), ..., C(K_steps).
func Descent(a, b, q, r, sigma0, k0 linsys.Matrix, eta float64, steps int) []float64 {
    k := k0
    var costs []float64
    for j := 0; j <= steps; j++ {
        pol := Evaluate(a, b, q, r, sigma0, k)
        costs = append(costs, pol.Cost)
        k = lin(1, k, -eta, pol.Grad)
    }
    return costs
}

```

::: check chk:lqrg-policy
1. In @ex:lqrg-nonconvex, compute $C$ at $s = 0.5$ and $t = 0.8$.
2. Why does fact 1 need $Q \succ 0$? Give a gain with a finite price for $A = 2$, $B = 1$, $Q = 0$, $R = 1$ and $\Sigma_0 = 1$ that is not in $\mathcal{S}$.
3. In part 2 of @thm:lqrg-policy, why can the flow not leave $\mathcal{S}$?
:::
