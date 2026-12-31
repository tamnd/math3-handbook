---
title: Growth, structure and reproductive value
---

The changed beetle of @eq:popm-beetle-two forgets its start, and its total grows by about $1.165$ each year. Which start gives the largest population after many years? A start of 100 newborns and a start of 100 old females lead to the same shares in the end, but not to the same totals. This section finds both the shares and the totals.

## The theorem on growth

Recall the theorem of Perron and Frobenius, @thm:man-perron-frobenius. An irreducible matrix $A \ge 0$ has the [[perron-root|Perron root]] $\lambda = \rho(A) > 0$, an eigenvalue of algebraic multiplicity 1 with an eigenvector $w > 0$. If $A$ is primitive, every other eigenvalue $\mu$ has $\lvert \mu \rvert < \lambda$. The transpose $A^{\mathsf T}$ is irreducible too, since its graph has the same arrows in the other direction, and it has the same eigenvalues. So there is also a left vector $v > 0$ with $v^{\mathsf T} A = \lambda v^{\mathsf T}$. Then $v^{\mathsf T} w > 0$, and we scale $v$ so that $v^{\mathsf T} w = 1$.

::: theorem thm:popm-growth (Growth of a structured population) {lean="none: the proof uses the theorem of Perron and Frobenius of A2, which has no Lean proof in this handbook"}
Let $A \ge 0$ be an irreducible $m \times m$ matrix with Perron root $\lambda$, right vector $w > 0$ and left vector $v > 0$ with $v^{\mathsf T} w = 1$. Let $n_0 \in \mathbb{R}^m$.

1. If $A$ is primitive, then $\lambda^{-t} A^t \to w v^{\mathsf T}$ as $t \to \infty$, so $\lambda^{-t} A^t n_0 \to (v^{\mathsf T} n_0) \, w$. For each $q$ with $\max \{ \lvert \mu \rvert / \lambda : \mu \ne \lambda \text{ an eigenvalue} \} < q < 1$ there is a $C$ with $\lVert \lambda^{-t} A^t - w v^{\mathsf T} \rVert \le C q^t$ for all $t \ge 1$ (a maximum over no eigenvalues is 0).
2. In all cases the averages converge: $\frac1T \sum_{t=0}^{T-1} \lambda^{-t} A^t \to w v^{\mathsf T}$ as $T \to \infty$.
3. For all $t$, $v^{\mathsf T} A^t n_0 = \lambda^t \, v^{\mathsf T} n_0$.
:::

::: proof
Let $B = A / \lambda$, $P = w v^{\mathsf T}$ and $Q = B - P$. Since $v^{\mathsf T} w = 1$, we have $P^2 = w (v^{\mathsf T} w) v^{\mathsf T} = P$. Since $B w = w$ and $v^{\mathsf T} B = v^{\mathsf T}$, we have $BP = PB = P$. So $QP = BP - P^2 = 0$ and $PQ = PB - P^2 = 0$. By induction $B^t = P + Q^t$ for $t \ge 1$: the step is
$$ (P + Q^t)(P + Q) = P^2 + PQ + Q^{t-1} (QP) + Q^{t+1} = P + Q^{t+1} . $$

Next we show that $1$ is not an eigenvalue of $Q$, and that every eigenvalue $\mu \ne 0$ of $Q$ is an eigenvalue of $B$. Let $Q x = \mu x$ with $x \ne 0$ and $\mu \ne 0$. Then $P x = P Q x / \mu = 0$, so $B x = P x + Q x = \mu x$. If $\mu = 1$, then $B x = x$. The eigenvalue $1$ of $B$ has algebraic multiplicity 1, so its eigenvectors are the multiples of $w$, and $x = c w$ with $c \ne 0$. Then $P x = c w \ne 0$, which contradicts $P x = 0$.

1\. Let $A$ be primitive. The eigenvalues of $B$ other than $1$ have modulus $\lvert \mu \rvert / \lambda < 1$. By the last paragraph, $\rho(Q) \le \max \{ \lvert \mu \rvert / \lambda : \mu \ne \lambda \}$, or $\rho(Q) = 0$. Take $q$ as in the statement. By Gelfand's formula @thm:man-gelfand, $\lVert Q^t \rVert^{1/t} \to \rho(Q) < q$, so $\lVert Q^t \rVert \le q^t$ for all large $t$, and $\lVert Q^t \rVert \le C q^t$ for all $t \ge 1$ with some $C$. So $B^t - P = Q^t \to 0$.

2\. Since $B^t w = w$ and all entries are $\ge 0$, we have $(B^t)_{ij} w_j \le (B^t w)_i = w_i$, so $(B^t)_{ij} \le w_i / w_j$ for all $t$. So the powers $B^t$ are bounded, and so are the powers $Q^t = B^t - P$ for $t \ge 1$. Since $1$ is not an eigenvalue of $Q$, the matrix $I - Q$ is invertible, and $\sum_{t=0}^{T-1} Q^t = (I - Q^T)(I - Q)^{-1}$. Now $B^0 = I$ and $B^t = P + Q^t$ for $t \ge 1$, so
$$ \frac1T \sum_{t=0}^{T-1} B^t = \frac{T-1}{T} P + \frac1T \sum_{t=0}^{T-1} Q^t = \frac{T-1}{T} P + \frac1T (I - Q^T)(I - Q)^{-1} \to P . $$

3\. $v^{\mathsf T} A^t = \lambda^t v^{\mathsf T}$, by $t$ steps of $v^{\mathsf T} A = \lambda v^{\mathsf T}$.
:::

So a primitive population grows like $\lambda^t$, with the fixed shares of $w$. The number $\ln \lambda$ is its growth rate per step, and $\lambda$ is its growth factor. For an irreducible matrix that is not primitive the census can oscillate, as for the beetle, but its averages over time settle. The beetle shows part 2 in its simplest form: $L^3 = I$ gives $\frac13 (I + L + L^2) = w v^{\mathsf T}$ exactly, with $w = (6, 3, 1)$ and $v = (1, 2, 6)/18$. This is @eq:popm-beetle-mean.

::: definition def:popm-stable-distribution (Stable distribution) {lean="none: a definition of a model, with no statement to check"}
Let $A$ be an irreducible projection matrix with Perron root $\lambda$. The *stable distribution* of $A$ is its right Perron vector $w$, scaled so that $\sum_i w_i = 1$. If the classes are ages, it is the **stable age distribution**.
:::

::: definition def:popm-reproductive-value (Reproductive value) {lean="none: a definition of a model, with no statement to check"}
Let $A$ be an irreducible projection matrix with Perron root $\lambda$. The **reproductive value** of class $i$ is the entry $v_i$ of the left Perron vector $v$. For a Leslie matrix we scale it so that $v_1 = 1$, the value of a newborn.
:::

By part 3 of @thm:popm-growth, the total reproductive value $v^{\mathsf T} n(t)$ grows by exactly the factor $\lambda$ in each step, from every start. By part 1 the start $n_0$ fixes the size of the population in the long run only through the number $v^{\mathsf T} n_0$. So the reproductive value of a class is its weight for the future: $v_i / v_j$ newborns of class $j$ lead to the same population in the long run as one member of class $i$.

## The two vectors of a Leslie matrix

::: corollary cor:popm-leslie-vectors (Vectors of a Leslie matrix) {lean="none: the proof checks two eigenvector equations by sums over the ages; Mathlib has no Leslie matrices"}
Let $L$ be the Leslie matrix @eq:popm-leslie with $s_1, \dots, s_{m-1} > 0$ and $\ell_i f_i > 0$ for some $i$, and let $\lambda$ be the root of @eq:popm-euler-lotka. Put
$$ w_i = \ell_i \lambda^{-(i-1)} , \qquad v_i = \frac{\lambda^{i-1}}{\ell_i} \sum_{k=i}^m \ell_k f_k \lambda^{-k} , \qquad \bar T = \sum_{k=1}^m k \, \ell_k f_k \lambda^{-k} . $$ {#eq:popm-leslie-vectors}
Then $L w = \lambda w$, $v^{\mathsf T} L = \lambda v^{\mathsf T}$, $v_1 = 1$ and $v^{\mathsf T} w = \bar T$. If also $f_m > 0$, then $v > 0$ and $w > 0$ are the Perron vectors of $L$, and the limit of the averages in @thm:popm-growth is $(v^{\mathsf T} n_0 / \bar T) \, w$. If $L$ is primitive, this is also the limit of $\lambda^{-t} L^t n_0$.
:::

::: proof
The vector $w$ is the eigenvector of @prop:popm-euler-lotka. For $v$ we first note $v_1 = \sum_k \ell_k f_k \lambda^{-k} = 1$ by @eq:popm-euler-lotka. Column $j < m$ of $L$ holds $f_j$ in row 1 and $s_j$ in row $j + 1$, so $(v^{\mathsf T} L)_j = v_1 f_j + v_{j+1} s_j$. Since $\ell_{j+1} = \ell_j s_j$,
$$ v_{j+1} s_j = \frac{\lambda^j s_j}{\ell_{j+1}} \sum_{k > j} \ell_k f_k \lambda^{-k} = \frac{\lambda^j}{\ell_j} \sum_{k > j} \ell_k f_k \lambda^{-k} , $$
and $f_j = \frac{\lambda^j}{\ell_j} \ell_j f_j \lambda^{-j}$. So $(v^{\mathsf T} L)_j = \frac{\lambda^j}{\ell_j} \sum_{k \ge j} \ell_k f_k \lambda^{-k} = \lambda v_j$. Column $m$ holds only $f_m$, and $v_m = f_m / \lambda$, so $(v^{\mathsf T} L)_m = f_m = \lambda v_m$. Next,
$$ v^{\mathsf T} w = \sum_{i=1}^m \sum_{k=i}^m \ell_k f_k \lambda^{-k} = \sum_{k=1}^m \sum_{i=1}^k \ell_k f_k \lambda^{-k} = \bar T . $$
If $f_m > 0$, then $L$ is irreducible by @prop:popm-primitive, every $w_i > 0$, and every $v_i \ge \lambda^{i-1} f_m \lambda^{-m} \ell_m / \ell_i > 0$. By @thm:man-perron-frobenius the eigenvectors of $\lambda$ are multiples of $w$, and the same holds for $v$ and $L^{\mathsf T}$. Scaled to $v^{\mathsf T} w = 1$, the left vector is $v / \bar T$.
:::

The formula for $v_i$ reads well as a sum over the future of a female of class $i$. She reaches class $k$ with probability $\ell_k / \ell_i$, and her daughters of that year count $f_k \lambda^{-(k-i+1)}$, discounted by $\lambda$ for each year until their census. The number $\bar T$ is the mean age of the mothers at the births in the stable population. Indeed, in the stable population the births of year $t$ from mothers of class $k$ are proportional to $w_k f_k = \ell_k f_k \lambda^{-k} \cdot \lambda$, and the weights $\ell_k f_k \lambda^{-k}$ have the sum 1.

::: example ex:popm-three-vectors (The vectors of three classes)
For @ex:popm-three-classes, $\lambda = 3/2$, $\ell = (1, 1/2, 1/4)$ and $f = (0, 3, 4.5)$. The terms $\ell_k f_k \lambda^{-k}$ are $0$, $2/3$ and $1/3$. So
$$ w = \big( 1, \tfrac13, \tfrac19 \big) , \qquad v = \Big( 1, \ \frac{3/2}{1/2} \Big( \frac23 + \frac13 \Big), \ \frac{9/4}{1/4} \cdot \frac13 \Big) = (1, 3, 3) , \qquad \bar T = 2 \cdot \frac23 + 3 \cdot \frac13 = \frac73 . $$
Check: $v^{\mathsf T} w = 1 + 1 + \frac13 = \frac73$. The stable age distribution is $(9, 3, 1)/13$. A female of the second or third class is worth three newborns. A start of 100 newborns gives $\lambda^{-t} n(t) \to \frac{100}{7/3} w = (42.9, 14.3, 4.8)$, and a start of 100 females of class 2 gives three times as much.

For the changed beetle, $\lambda = 1.16537$, and @eq:popm-leslie-vectors gives $w = (1, 0.4290, 0.1227)$, $v = (1, 2.3307, 5.1486)$ and $\bar T = 2.6318$. The functions `LeslieVectors` and `Perron` of the examples compute these vectors in two ways, by the closed forms and by the power method, and the test `TestThreeClasses` compares them.
:::

```go file=examples/C23/structured/perron.go region=perron
// Perron returns the Perron root of an irreducible a >= 0, its right vector w with sum 1
// and its left vector v with v^T w = 1, by the power method for the primitive matrix I + a.
func Perron(a Mat) (lambda float64, w, v []float64) {
    n := len(a)
    b := Add(Identity(n), a, 1)
    w, v = normal(ones(n)), normal(ones(n))
    for range 100000 {
        w1, v1 := normal(MulVec(b, w)), normal(VecMul(v, b))
        d := math.Max(dist(w1, w), dist(v1, v))
        w, v = w1, v1
        if d < 1e-16 {
            break
        }
    }
    for _, x := range MulVec(a, w) {
        lambda += x
    }
    return lambda, w, scale(v, 1/dot(v, w))
}
```

The power method in `Perron` iterates $I + A$ and not $A$. The matrix $I + A$ is primitive when $A$ is irreducible, by @lem:man-irreducible-positive, and its Perron vectors are those of $A$. So the method works for the beetle too, where the powers of $L$ do not converge.

@fig:popm-convergence shows the shares of the changed beetle on the triangle of all age distributions. Every path tends to $w$, and it turns around $w$ on its way, since the other two eigenvalues are complex.

::: figure fig:popm-convergence {fig=c23-popm-convergence width=0.7}
The age distributions of the changed beetle @eq:popm-beetle-two on the triangle of all distributions of three classes. One path starts at the corner of class 3 and visits the other two corners at $t = 1$ and $t = 2$. The other paths start at the center and at the middle of the side opposite the corner of class 1. Each path follows $t = 0, 1, \dots, 30$. All paths tend to the stable age distribution $w = (0.6444, 0.2765, 0.0791)$, the black dot.
:::

::: pitfall pit:popm-two-scalings (Two scalings of the left vector)
The limit $(v^{\mathsf T} n_0) w$ of @thm:popm-growth needs $v^{\mathsf T} w = 1$. With the scaling $v_1 = 1$ of a Leslie matrix and $w_1 = 1$ the product is $\bar T$, not 1. For @ex:popm-three-vectors, $v = (1, 3, 3)$ and $w = (1, 1/3, 1/9)$ give $v^{\mathsf T} n_0 \, w = 100 w$ for 100 newborns, which is wrong by the factor $\bar T = 7/3$. The right limit is $(v^{\mathsf T} n_0 / v^{\mathsf T} w) \, w$ for any scaling.
:::

::: check chk:popm-growth
1. For the Leslie matrix with $f = (1, 2)$ and $s_1 = 1/2$, find $\lambda$, $w$, $v$ with $v_1 = 1$, and $\bar T$.
2. In the proof of @thm:popm-growth, where does it use that the eigenvalue $\lambda$ is simple?
3. A population of the changed beetle has 50 females in each class. How large is $\lambda^{-t} N(t)$ in the long run?
:::
