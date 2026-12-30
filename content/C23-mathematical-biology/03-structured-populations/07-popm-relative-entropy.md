---
title: A relative entropy that decreases
---

@thm:popm-growth gives the limit of $\lambda^{-t} A^t n$ from the eigenvalues. A second proof uses one inequality, the inequality of Jensen, and gives a whole family of quantities that decrease along every solution. Each convex function gives one of them.

## The setting

Let $A$ be a real $m \times m$ matrix with $a_{ij} \ge 0$ for $i \ne j$, and let $A + cI$ be irreducible for a $c > 0$ with $A + cI \ge 0$. For $n(0) \in \mathbb{R}^m$ let $n(t) = e^{tA} n(0)$, the solution of $n' = A n$ ([[matrix-exponential]]). The Perron root of $A + cI$, minus $c$, is a real eigenvalue $\lambda$ of $A$. Each eigenvalue $\mu$ of $A$ has $\operatorname{Re} \mu + c \le \lvert \mu + c \rvert \le \lambda + c$, so $\lambda = s(A)$, the largest real part. By @thm:man-perron-frobenius, applied to $A + cI$ and to its transpose,
$$ A w = \lambda w , \qquad v^{\mathsf T} A = \lambda v^{\mathsf T} , \qquad w > 0 , \quad v > 0 , \quad \sum_{i=1}^m v_i w_i = 1 . $$ {#eq:popm-entropy-vectors}
Compare each $n_i(t)$ with the stable solution $e^{\lambda t} w$, and put
$$ u_i(t) = \frac{e^{-\lambda t} n_i(t)}{w_i} . $$ {#eq:popm-entropy-ratio}
If $n(0)$ is a multiple $c_0 w$, then $u_i(t) = c_0$ for all $i$ and $t$.

::: definition def:popm-general-entropy (General relative entropy) {lean="none: a quantity of the handbook, with no counterpart in Mathlib"}
Let $J \subseteq \mathbb{R}$ be an interval and $H : J \to \mathbb{R}$ convex, and let $u_i(t) \in J$ for all $i$. The **general relative entropy** of $n(t)$ for $H$ is
$$ \mathcal{H}(t) = \sum_{i=1}^m v_i w_i \, H\big( u_i(t) \big) . $$ {#eq:popm-general-entropy}
:::

The name comes from the title of a paper of Michel, Mischler and Perthame [@michelmischlerperthame2005]. For $H(x) = x \ln x$ on $[0, \infty)$ it is a weighted form of the [[relative-entropy]] of probability. For $H(x) = x$ it is $e^{-\lambda t} v^{\mathsf T} n(t)$, the total reproductive value over $e^{\lambda t}$.

## The inequality

::: theorem thm:popm-relative-entropy (The relative entropy decreases) {lean="none: Mathlib has Jensen's inequality for finite sums, ConvexOn.map_sum_le, but no Perron vectors of a matrix with entries of both signs"}
Let $A$, $\lambda$, $v$ and $w$ be as in @eq:popm-entropy-vectors, and let $H : J \to \mathbb{R}$ be convex, with $u_i(0) \in J$ for all $i$.

1. For all $t \ge 0$ we have $u_i(t) \in J$, and $\mathcal{H}$ is nonincreasing on $[0, \infty)$.
2. If $J$ is open and $H$ is $C^1$, then $\mathcal{H}$ is differentiable and
$$ \frac{d \mathcal{H}}{dt} = - \sum_{i \ne j} v_i \, a_{ij} \, w_j \Big[ H(u_j) - H(u_i) - H'(u_i) (u_j - u_i) \Big] \le 0 . $$ {#eq:popm-entropy-derivative}
:::

::: proof
*Part 1.* Fix $h > 0$ and let $P = e^{hA}$. Put $B = A + cI \ge 0$. The matrices $hA$ and $chI$ commute, so $P = e^{-ch} e^{hB}$. The series of $e^{hB}$ has terms $\ge 0$, so $P \ge 0$. From $A w = \lambda w$ the series gives $P w = e^{\lambda h} w$, and in the same way $v^{\mathsf T} P = e^{\lambda h} v^{\mathsf T}$. Let
$$ \pi_{ij} = e^{-\lambda h} \, P_{ij} \, \frac{w_j}{w_i} \ge 0 , \qquad \sum_j \pi_{ij} = \frac{e^{-\lambda h} (P w)_i}{w_i} = 1 . $$
So each row of $(\pi_{ij})$ is a probability vector. Since $n(t + h) = P n(t)$,
$$ u_i(t + h) = \frac{e^{-\lambda (t + h)}}{w_i} \sum_j P_{ij} \, w_j u_j(t) \, e^{\lambda t} = \sum_j \pi_{ij} \, u_j(t) . $$
So $u_i(t + h)$ is a mean of the $u_j(t)$, and it lies in $J$ since $J$ is convex. Jensen's inequality for finite sums, which follows from the definition of convexity by induction on the number of terms, gives $H(u_i(t + h)) \le \sum_j \pi_{ij} H(u_j(t))$. Multiply by $v_i w_i$ and add over $i$:
$$ \mathcal{H}(t + h) \le \sum_j H(u_j(t)) \sum_i v_i w_i \, e^{-\lambda h} P_{ij} \frac{w_j}{w_i} = \sum_j H(u_j(t)) \, w_j \, e^{-\lambda h} (v^{\mathsf T} P)_j = \mathcal{H}(t) . $$

*Part 2.* From $n' = A n$ we get $u_i' = -\lambda u_i + \sum_j a_{ij} w_j u_j / w_i$. Since $\sum_j a_{ij} w_j = \lambda w_i$, this is
$$ u_i' = \sum_{j \ne i} a_{ij} \frac{w_j}{w_i} (u_j - u_i) , \qquad \text{so} \qquad \mathcal{H}' = \sum_{i \ne j} v_i a_{ij} w_j \, H'(u_i) (u_j - u_i) . $$
Next, $\sum_{i, j} v_i a_{ij} w_j H(u_j) = \sum_j (v^{\mathsf T} A)_j w_j H(u_j) = \lambda \sum_j v_j w_j H(u_j)$, and $\sum_{i, j} v_i a_{ij} w_j H(u_i) = \sum_i v_i (A w)_i H(u_i)$ has the same value. So $\sum_{i, j} v_i a_{ij} w_j [H(u_j) - H(u_i)] = 0$. The terms with $i = j$ are $0$, so the sum over $i \ne j$ is $0$ too. Subtract it from $\mathcal{H}'$ to get @eq:popm-entropy-derivative. A convex $C^1$ function lies above its tangents, so each bracket is $\ge 0$, and $v_i a_{ij} w_j \ge 0$ for $i \ne j$. $\square$
:::

Part 1 needs no derivative of $H$, and no derivative in $t$: it uses only that $e^{hA}$ has entries $\ge 0$. For a Leslie matrix or another matrix $A \ge 0$ with $\lambda = \rho(A) > 0$ and Perron vectors $v, w > 0$, put $u_i(t) = \lambda^{-t} n_i(t) / w_i$ for $n(t + 1) = A n(t)$. The same proof with $P = A$ and $e^{\lambda h}$ replaced by $\lambda$ gives $\mathcal{H}(t + 1) \le \mathcal{H}(t)$ (@exr:popm-entropy-discrete).

## Convergence

The theorem gives a decrease. With $e^{hA} > 0$ it gives convergence. Since the weights $v_i w_i$ have the sum $1$, the number
$$ m^* = \sum_i v_i w_i \, u_i(t) = e^{-\lambda t} v^{\mathsf T} n(t) = v^{\mathsf T} n(0) $$
does not depend on $t$, by $v^{\mathsf T} e^{tA} = e^{\lambda t} v^{\mathsf T}$.

::: corollary cor:popm-convergence (Convergence to the stable solution) {lean="none: the proof uses the theorem of Perron and Frobenius of A2, which has no Lean proof in this handbook"}
Let $A$, $\lambda$, $v$ and $w$ be as in @eq:popm-entropy-vectors, and let $m^* = v^{\mathsf T} n(0)$. Then:

1. The weighted distance $\sum_i v_i \lvert e^{-\lambda t} n_i(t) - m^* w_i \rvert$ is nonincreasing in $t$.
2. There is $\delta \in (0, 1]$, which depends only on $A$, such that $D(t) = \sum_i v_i w_i (u_i(t) - m^*)^2$ satisfies $D(t + 1) \le (1 - \delta) D(t)$ for all $t \ge 0$.
3. As $t \to \infty$, $e^{-\lambda t} n(t) \to m^* w$.
:::

::: proof
*Part 1.* Take $H(x) = \lvert x - m^* \rvert$ on $J = \mathbb{R}$, which is convex with no derivative at $m^*$. Then $v_i w_i H(u_i) = v_i \lvert e^{-\lambda t} n_i - m^* w_i \rvert$, and part 1 of @thm:popm-relative-entropy applies.

*Part 2.* First, $e^{A} > 0$. Indeed $B = A + cI \ge 0$ is irreducible, so $(I + B)^{m-1} = \sum_{k=0}^{m-1} \binom{m-1}{k} B^k > 0$ by @lem:man-irreducible-positive. Each $B^k \ge 0$, so $e^{B} \ge \sum_{k=0}^{m-1} B^k / k! \ge \frac{1}{(m-1)!} \frac{1}{2^{m-1}} (I + B)^{m-1} > 0$, and $e^{A} = e^{-c} e^{B} > 0$. With $h = 1$ in the proof of the theorem, let $\delta = \min_{i, j} \pi_{ij} > 0$. Since each row of $\pi$ has the sum $1$, $\delta \le 1$.

Fix $t$, write $u_j = u_j(t)$, and let $\bar u_i = \sum_j \pi_{ij} u_j = u_i(t + 1)$. For each $i$, a direct expansion gives
$$ \sum_j \pi_{ij} (u_j - m^*)^2 = (\bar u_i - m^*)^2 + \sum_j \pi_{ij} (u_j - \bar u_i)^2 . $$
Multiply by $v_i w_i$ and add over $i$. The left side gives $D(t)$, by the computation at the end of the proof of the theorem. The first term on the right gives $D(t + 1)$. So
$$ D(t) - D(t + 1) = \sum_i v_i w_i \sum_j \pi_{ij} (u_j - \bar u_i)^2 \ge \delta \sum_i v_i w_i \sum_j v_j w_j (u_j - \bar u_i)^2 , $$
since $\pi_{ij} \ge \delta$ and $v_j w_j \le 1$. A weighted mean of squares $\sum_j v_j w_j (u_j - c)^2$ is least at the weighted mean $c = m^*$. So the inner sum is at least $D(t)$, and $D(t) - D(t + 1) \ge \delta D(t)$.

*Part 3.* By part 1 of the theorem for $H(x) = (x - m^*)^2$, $D$ is nonincreasing. So $D(t) \le D(\lfloor t \rfloor) \le (1 - \delta)^{\lfloor t \rfloor} D(0) \to 0$. Since $v_i w_i > 0$, each $u_i(t) \to m^*$, which is the claim. $\square$
:::

The rate $1 - \delta$ is poor, but the proof uses no eigenvalue other than $\lambda$, and no vector other than $v$ and $w$.

::: example ex:popm-entropy-toy (Two stages in balance)
In @ex:popm-two-stages take $g = 1$, $d_1 = 0$, $d_2 = 2$ and $b = 2$. Then $R_0 = 1$ and
$$ A = F - V = \begin{pmatrix} -1 & 2 \\ 1 & -2 \end{pmatrix} , $$
with the eigenvalues $0$ and $-3$. So $\lambda = 0$, $w = (2, 1)$ and $v = (1/3, 1/3)$, with $\sum v_i w_i = 1$. Start with $n(0) = (0, 3)$. Then $m^* = 1$, and $n(0) - w = (-2, 2)$ is an eigenvector for $-3$. So
$$ n(t) = (2, 1) + e^{-3t} (-2, 2) , \qquad u(t) = \big( 1 - e^{-3t} , \ 1 + 2 e^{-3t} \big) . $$
For $H(x) = (x - 1)^2$ we get $D(t) = \frac23 e^{-6t} + \frac13 \cdot 4 e^{-6t} = 2 e^{-6t}$. In @eq:popm-entropy-derivative the bracket is $(u_j - u_i)^2 = 9 e^{-6t}$, and $v_1 a_{12} w_2 = v_2 a_{21} w_1 = 2/3$. So $D' = -\frac43 \cdot 9 e^{-6t} = -12 e^{-6t}$, which agrees. The weighted distance of part 1 of @cor:popm-convergence is $\frac43 e^{-3t}$.
:::

```go file=examples/C23/structured/entropy.go region=entropy
// Entropy returns sum_i v_i w_i H(u_i) with u_i = n_i / (c w_i), the general relative
// entropy of n against c w with the weights v_i w_i.
func Entropy(h func(float64) float64, n, v, w []float64, c float64) float64 {
    s := 0.0
    for i := range n {
        s += v[i] * w[i] * h(n[i]/(c*w[i]))
    }
    return s
}
```

The test `TestEntropyDecreases` follows the changed beetle @eq:popm-beetle-two for 60 years and checks the discrete form for $H(x) = x^2$, $H(x) = \lvert x - 0.3 \rvert$ and $H(x) = x \ln x$.

::: pitfall pit:popm-entropy-constant (A decrease is not a convergence)
For $A = I$, every $w > 0$ is a right vector, and every $u_i(t) = u_i(0)$ is constant. So every $\mathcal{H}$ is constant, and the shares of the classes never change. The matrix $I$ is not irreducible, and $e^{A}$ is not $> 0$. The proof of part 1 of @thm:popm-relative-entropy works for any $v, w > 0$ with $A w = \lambda w$ and $v^{\mathsf T} A = \lambda v^{\mathsf T}$, but part 2 of @cor:popm-convergence fails here. Convergence comes from $\delta > 0$. The decrease of $\mathcal{H}$ does not give it.
:::

::: check chk:popm-relative-entropy
1. Show that $\mathcal{H}(t) \ge H(m^*)$ for every convex $H$, from Jensen's inequality with the weights $v_i w_i$.
2. What does @thm:popm-relative-entropy say for $H(x) = x$ and for $H(x) = -x$?
3. In @ex:popm-entropy-toy, compute $\mathcal{H}$ for $H(x) = x \ln x$ at $t = 0$, and its limit.
:::
