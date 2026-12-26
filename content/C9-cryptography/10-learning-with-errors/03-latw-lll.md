---
title: Lattice reduction
---

Give a computer the bad basis $(23, 14)$, $(37, 23)$ of the running lattice. Can it find the good basis $(1, 3)$, $(3, -2)$? In the plane the answer is a method that Lagrange and Gauss knew: subtract a multiple of the shorter vector from the longer one, swap them when the order changes, and repeat. In 1982 A. K. Lenstra, H. W. Lenstra and L. Lovász made this method work in every dimension, in polynomial time, at the price of a factor $2^{(n-1)/2}$ [@lenstralenstralovasz1982]. This section proves their theorem, solves the closest vector problem with the same factor, and uses both to break a toy signature scheme whose nonces are too short.

## Gram-Schmidt vectors

Let $b_1, \ldots, b_n$ be a basis of a lattice $L$ of full rank in $\mathbb{R}^n$. The Gram-Schmidt process of @alg:gram-schmidt, without the last division by the length, gives the vectors
$$ b_1^* = b_1, \qquad b_i^* = b_i - \sum_{j < i} \mu_{ij} b_j^*, \qquad \mu_{ij} = \frac{\langle b_i, b_j^* \rangle}{\langle b_j^*, b_j^* \rangle} \quad (j < i). $$ {#eq:latw-gram-schmidt}
By @thm:gram-schmidt the vectors $b_1^*, \ldots, b_n^*$ are orthogonal, and for each $i$ the vectors $b_1^*, \ldots, b_i^*$ span the same space as $b_1, \ldots, b_i$. The vector $b_i^*$ is the part of $b_i$ that is orthogonal to $b_1, \ldots, b_{i-1}$. It is in general not a vector of $L$.

Put $\mu_{ii} = 1$ and $\mu_{ij} = 0$ for $j > i$. Then $b_i = \sum_j \mu_{ij} b_j^*$, so $B = M B^*$, where $M = (\mu_{ij})$ is lower triangular with ones on the diagonal and $B^*$ has the rows $b_i^*$. Three facts follow.

1. $\det L = \lvert b_1^* \rvert \lvert b_2^* \rvert \cdots \lvert b_n^* \rvert$. Indeed $\det M = 1$, so $\lvert \det B \rvert = \lvert \det B^* \rvert$, and the rows of $B^*$ are orthogonal, so $(\det B^*)^2 = \det (B^* B^{*T}) = \prod_i \lvert b_i^* \rvert^2$.
2. $\lambda_1(L) \ge \min_i \lvert b_i^* \rvert$. Let $v = \sum_i a_i b_i$ be a nonzero vector of $L$, and let $k$ be the largest index with $a_k \ne 0$. The vectors $b_i$ with $i < k$ lie in the span of $b_1^*, \ldots, b_{k-1}^*$, so they are orthogonal to $b_k^*$, and $\langle b_k, b_k^* \rangle = \lvert b_k^* \rvert^2$. Hence $\langle v, b_k^* \rangle = a_k \lvert b_k^* \rvert^2$. By the Cauchy-Schwarz inequality $\lvert v \rvert \lvert b_k^* \rvert \ge \lvert a_k \rvert \lvert b_k^* \rvert^2 \ge \lvert b_k^* \rvert^2$, so $\lvert v \rvert \ge \lvert b_k^* \rvert$.
3. If $j < k$ and $c$ is an integer, then replacing $b_k$ by $b_k - c b_j$ leaves every $b_i^*$ unchanged. It changes only $\mu_{kl}$ for $l \le j$, to $\mu_{kl} - c \mu_{jl}$.

For the running lattice, the good basis has $b_1^* = (1, 3)$, $\mu_{21} = -\frac{3}{10}$ and $b_2^* = (3, -2) + \frac{3}{10}(1, 3) = (\frac{33}{10}, -\frac{11}{10})$. The lengths are $\sqrt{10}$ and $\sqrt{12.1}$, and their product is $11 = \det L$. The bad basis has $b_1^* = (23, 14)$, $\mu_{21} = \frac{1173}{725}$ and $b_2^* = \frac{1}{725}(-154, 253)$. Its lengths are $26.93$ and $0.4085$, with the same product $11$. Fact 2 then says only $\lambda_1 \ge 0.4085$. A basis is good when its Gram-Schmidt lengths do not fall fast, and reduction makes them fall slowly.

## The LLL algorithm

A basis is called LLL-reduced, with the parameter $\delta = \frac34$, when two conditions hold.

- Size condition: $\lvert \mu_{ij} \rvert \le \frac12$ for all $j < i$.
- Lovász condition: $\lvert b_k^* \rvert^2 \ge (\delta - \mu_{k,k-1}^2) \lvert b_{k-1}^* \rvert^2$ for $k = 2, \ldots, n$.

The Lovász condition says that $b_k^* + \mu_{k,k-1} b_{k-1}^*$, the part of $b_k$ orthogonal to $b_1, \ldots, b_{k-2}$, is not much shorter than $b_{k-1}^*$. If it were, swapping $b_{k-1}$ and $b_k$ would put a shorter vector earlier. The **LLL algorithm** makes the size condition hold by subtracting, and the Lovász condition by swapping.

::: algorithm alg:latw-lll (LLL reduction)
1. input: a basis $b_1, \ldots, b_n$ of vectors of integers, and $\delta = \frac34$
2. compute the $b_i^*$ and the $\mu_{ij}$ by @eq:latw-gram-schmidt, and set $k := 2$
3. while $k \le n$:
4. $\quad$ for $j = k - 1, k - 2, \ldots, 1$: if $\lvert \mu_{kj} \rvert > \frac12$, set $c := \lfloor \mu_{kj} \rceil$, replace $b_k$ by $b_k - c b_j$, and replace $\mu_{kl}$ by $\mu_{kl} - c \mu_{jl}$ for $l \le j$
5. $\quad$ if $\lvert b_k^* \rvert^2 \ge (\delta - \mu_{k,k-1}^2) \lvert b_{k-1}^* \rvert^2$, set $k := k + 1$
6. $\quad$ otherwise swap $b_{k-1}$ and $b_k$, compute the $b_i^*$ and the $\mu_{ij}$ again, and set $k := \max(k - 1, 2)$
7. return $b_1, \ldots, b_n$
:::

Here $\lfloor x \rceil = \lfloor x + \frac12 \rfloor$ is the nearest integer. Step 4 goes from $j = k - 1$ down, because the step for $j$ changes $\mu_{kl}$ only for $l \le j$. When step 4 ends, $\lvert \mu_{kj} \rvert \le \frac12$ for all $j < k$. When $k$ passes $n$, each $k$ has passed the test of step 5 after its size step, and nothing earlier has changed since, so the output is LLL-reduced. The Go code keeps exact fractions with `math/big`.

```go file=examples/C9/lattices/lattice.go region=lll
// LLL reduces the basis b, whose rows are linearly independent vectors of
// integers, with the parameter delta, which the text takes to be 3/4. It
// returns the reduced basis and the number of swaps.
func LLL(b [][]int64, delta *big.Rat) ([][]int64, int) {
    b = clone(b)
    n := len(b)
    _, mu, bb := GramSchmidt(b)
    half := big.NewRat(1, 2)
    swaps := 0
    for k := 1; k < n; {
        // Size reduction: make |mu[k][j]| <= 1/2 for j = k-1, ..., 0.
        for j := k - 1; j >= 0; j-- {
            if new(big.Rat).Abs(mu[k][j]).Cmp(half) <= 0 {
                continue
            }
            c := round(mu[k][j])
            for l := range b[k] {
                b[k][l] -= c * b[j][l]
            }
            mu[k][j].Sub(mu[k][j], rat(c))
            for l := 0; l < j; l++ {
                mu[k][l].Sub(mu[k][l], new(big.Rat).Mul(rat(c), mu[j][l]))
            }
        }
        // The Lovasz condition: bb[k] >= (delta - mu[k][k-1]^2) bb[k-1].
        bound := new(big.Rat).Mul(mu[k][k-1], mu[k][k-1])
        bound.Sub(delta, bound)
        bound.Mul(bound, bb[k-1])
        if bb[k].Cmp(bound) >= 0 {
            k++
            continue
        }
        b[k], b[k-1] = b[k-1], b[k]
        swaps++
        _, mu, bb = GramSchmidt(b)
        k = max(k-1, 1)
    }
    return b, swaps
}
```

The indices in Go start at $0$, so `k` runs from $1$ to $n - 1$. Recomputing all of Gram-Schmidt after a swap is slow but plain. A swap changes only $b_{k-1}^*$, $b_k^*$ and a few $\mu_{ij}$, and fast programs update only those.

::: example ex:latw-lll-plane (LLL on the bad basis)
Start with $b_1 = (23, 14)$, $b_2 = (37, 23)$. Here $\mu_{21} = \frac{1173}{725} = 1.618$, so $c = 2$ and $b_2 = (37, 23) - 2(23, 14) = (-9, -5)$. Now $\mu_{21} = -\frac{277}{725}$ and $\lvert b_2^* \rvert^2 = \frac{121}{725}$, far below $(\frac34 - \mu_{21}^2) \cdot 725$, so we swap.

With $b_1 = (-9, -5)$, $b_2 = (23, 14)$ we get $\mu_{21} = -\frac{277}{106} = -2.613$, so $c = -3$ and $b_2 = (-4, -1)$. Swap again. With $b_1 = (-4, -1)$, $b_2 = (-9, -5)$ we get $\mu_{21} = \frac{41}{17} = 2.412$, so $c = 2$ and $b_2 = (-1, -3)$. Now $\mu_{21} = \frac{7}{17}$ and $\lvert b_2^* \rvert^2 = \frac{121}{17} = 7.12$, below $(\frac34 - \frac{49}{289}) \cdot 17 = 9.87$. Swap a third time.

With $b_1 = (-1, -3)$, $b_2 = (-4, -1)$ we get $\mu_{21} = \frac{7}{10}$, so $c = 1$ and $b_2 = (-3, 2)$, with $\mu_{21} = -\frac{3}{10}$. The test $\frac{121}{10} \ge (\frac34 - \frac{9}{100}) \cdot 10 = \frac{33}{5}$ passes, and the algorithm stops with $(-1, -3)$, $(-3, 2)$. Up to signs this is the good basis. There were 3 swaps, and the squared length of $b_1$ went $725, 106, 17, 10$.
:::

In the plane, with $\delta = 1$ in place of $\frac34$, the algorithm is the method of Lagrange and Gauss, and its output reaches $\lambda_1$ and $\lambda_2$. With $\delta = \frac34$, and in higher dimensions, the output can miss the shortest vector. The next example shows every step in dimension $3$.

::: example ex:latw-lll-three (LLL in dimension 3)
Take $b_1 = (1, 1, 1)$, $b_2 = (-1, 0, 2)$, $b_3 = (3, 5, 6)$, a basis of a lattice of determinant $3$. Write $\beta_i = \lvert b_i^* \rvert^2$.

1. $k = 2$: $\mu_{21} = \frac13$ needs no size step, and $\beta_2 = \frac{14}{3} \ge (\frac34 - \frac19) \cdot 3 = \frac{23}{12}$. Set $k = 3$.
2. $k = 3$: $\mu_{32} = \frac{13}{14}$, so $c = 1$ and $b_3 = (4, 5, 4)$. Then $\mu_{31}$ becomes $\frac{14}{3} - \frac13 = \frac{13}{3}$, so $c = 4$ and $b_3 = (0, 1, 0)$, with $\mu_{32} = -\frac{1}{14}$. Now $\beta_3 = \frac{9}{14}$, below $(\frac34 - \frac{1}{196}) \cdot \frac{14}{3} = \frac{73}{21}$. Swap $b_2$ and $b_3$, which gives $(1, 1, 1)$, $(0, 1, 0)$, $(-1, 0, 2)$ with $\beta = 3, \frac23, \frac92$. Set $k = 2$.
3. $k = 2$: $\mu_{21} = \frac13$, and $\frac23 < \frac{23}{12}$. Swap, which gives $(0, 1, 0)$, $(1, 1, 1)$, $(-1, 0, 2)$ with $\beta = 1, 2, \frac92$. Set $k = \max(1, 2) = 2$.
4. $k = 2$: $\mu_{21} = 1$, so $c = 1$ and $b_2 = (1, 0, 1)$. The test $2 \ge \frac34 \cdot 1$ passes. Set $k = 3$.
5. $k = 3$: $\mu_{32} = \frac12$ and $\mu_{31} = 0$ need no size step, and $\frac92 \ge (\frac34 - \frac14) \cdot 2 = 1$. Stop.

The output is $(0, 1, 0)$, $(1, 0, 1)$, $(-1, 0, 2)$, after 2 swaps. Its first vector has length $1$, which is $\lambda_1$, since all vectors are integer vectors.
:::

@fig:latw-lll shows what LLL does to a larger basis, of rank 10. Before LLL the squared Gram-Schmidt lengths fall steeply with $i$, and after LLL they stay within one order of magnitude.

::: figure fig:latw-lll {fig=c9-latw-lll width=0.86}
The squared Gram-Schmidt lengths $\lvert b_i^* \rvert^2$ on a log scale, before (ink) and after (accent) LLL, for a bad basis of rank 10: a random basis with entries in $\{-3, \dots, 3\}$, spoiled by 60 random row operations. Before, the lengths fall by many orders of magnitude from $i = 1$ to $i = 10$. After, each is at least half the one before, as @eq:latw-lll-decay says, and the product stays $(\det L)^2$.
:::

## What LLL achieves

::: theorem thm:latw-lll (The LLL theorem)
Let $b_1, \ldots, b_n$ be a basis of vectors of integers of length at most $X \ge 2$, and let $L$ be its lattice.

(a) @alg:latw-lll stops after at most $n(n+1) \log_{4/3} X$ swaps, and its output is an LLL-reduced basis of $L$.

(b) Every LLL-reduced basis of $L$ satisfies $\lvert b_1 \rvert \le 2^{(n-1)/2} \lambda_1(L)$ and $\lvert b_1 \rvert \le 2^{(n-1)/4} (\det L)^{1/n}$.
:::

::: proof
(a) The algorithm changes the basis only by subtracting an integer multiple of one vector from another and by swapping two vectors. Both steps are unimodular, so the output is a basis of $L$ by @prop:latw-bases. We showed above that the output is reduced, if the algorithm stops.

For $i = 1, \ldots, n$ let $L_i$ be the lattice spanned by $b_1, \ldots, b_i$, and let $d_i = \prod_{j \le i} \lvert b_j^* \rvert^2$. By fact 1, applied in the span of $b_1, \ldots, b_i$, the number $d_i$ is $(\det L_i)^2$, the determinant of the Gram matrix $(\langle b_j, b_l \rangle)_{j, l \le i}$. That matrix has integer entries and is positive definite, so $d_i$ is a positive integer. Put $D = d_1 d_2 \cdots d_n \ge 1$.

A size step does not change the $b_j^*$, by fact 3, so it leaves $D$ unchanged. A swap of $b_{k-1}$ and $b_k$ leaves the set $\{b_1, \ldots, b_i\}$ unchanged for every $i \ne k - 1$, so it changes only $d_{k-1}$. The new $(k-1)$-th Gram-Schmidt vector is the part of $b_k$ orthogonal to $b_1, \ldots, b_{k-2}$, namely $b_k^* + \mu_{k,k-1} b_{k-1}^*$. Its squared length is $\lvert b_k^* \rvert^2 + \mu_{k,k-1}^2 \lvert b_{k-1}^* \rvert^2$, which is less than $\delta \lvert b_{k-1}^* \rvert^2$ because the Lovász test failed. So the swap multiplies $d_{k-1}$, and hence $D$, by a factor less than $\delta = \frac34$.

At the start $\lvert b_j^* \rvert \le \lvert b_j \rvert \le X$, so $d_i \le X^{2i}$ and $D \le X^{2(1 + 2 + \cdots + n)} = X^{n(n+1)}$. After $s$ swaps $1 \le D < (\frac34)^s X^{n(n+1)}$, so $s < n(n+1) \log_{4/3} X$. Each pass of the loop either swaps, and lowers $k$ by at most $1$, or raises $k$ by $1$. So the number of passes is at most $n - 1 + 2s$, and the algorithm stops.

(b) The size condition gives $\mu_{k,k-1}^2 \le \frac14$, so the Lovász condition gives $\lvert b_k^* \rvert^2 \ge (\frac34 - \frac14) \lvert b_{k-1}^* \rvert^2 = \frac12 \lvert b_{k-1}^* \rvert^2$. By induction,
$$ \lvert b_j^* \rvert^2 \le 2^{i - j} \lvert b_i^* \rvert^2 \qquad \text{for } j \le i . $$ {#eq:latw-lll-decay}
With $j = 1$ and $b_1^* = b_1$ this gives $\lvert b_1 \rvert^2 \le 2^{i-1} \lvert b_i^* \rvert^2 \le 2^{n-1} \lvert b_i^* \rvert^2$ for every $i$. So $\lvert b_1 \rvert^2 \le 2^{n-1} \min_i \lvert b_i^* \rvert^2 \le 2^{n-1} \lambda_1(L)^2$ by fact 2. For the second bound, multiply the $n$ inequalities $\lvert b_1 \rvert^2 \le 2^{i-1} \lvert b_i^* \rvert^2$:
$$ \lvert b_1 \rvert^{2n} \le 2^{0 + 1 + \cdots + (n-1)} \prod_i \lvert b_i^* \rvert^2 = 2^{n(n-1)/2} (\det L)^2 $$
by fact 1. Take the $2n$-th root.
:::

The theorem counts swaps, not bit operations. Each pass of the loop uses a count of arithmetic operations that is polynomial in $n$. Lenstra, Lenstra and Lovász also proved that all the numbers $\mu_{ij}$ and $\lvert b_i^* \rvert^2$ stay rational numbers of polynomial size, so the whole algorithm runs in time polynomial in $n$ and $\log X$ [@lenstralenstralovasz1982]. We do not repeat that part of the proof.

For the running lattice, $X = \sqrt{37^2 + 23^2} = 43.57$, and the bound in (a) is $6 \log_{4/3} 43.57 = 78.7$ swaps. The true number was 3. The bound is far from sharp, and in experiments the output of LLL is also much shorter than (b) promises. But the ratio to the shortest vector still grows exponentially with $n$, and in the dimensions of the schemes in this chapter it is far too large to break them.

## The nearest plane algorithm

Babai turned a reduced basis into an algorithm for the closest vector problem [@babai1986]. The idea is to round one coordinate at a time, from the last Gram-Schmidt direction down to the first.

::: algorithm alg:latw-babai (Nearest plane)
1. input: a basis $b_1, \ldots, b_n$ of $L$ and a target $t \in \mathbb{R}^n$
2. compute the $b_i^*$ by @eq:latw-gram-schmidt, and set $u := t$
3. for $i = n, n - 1, \ldots, 1$:
4. $\quad$ $c_i := \lfloor \langle u, b_i^* \rangle / \lvert b_i^* \rvert^2 \rceil$ and $u := u - c_i b_i$
5. return $w = c_1 b_1 + \cdots + c_n b_n = t - u$
:::

The name comes from the planes. The lattice lies in the parallel hyperplanes $c\, b_n + \operatorname{span}(b_1, \ldots, b_{n-1})$, $c \in \mathbb{Z}$, which are $\lvert b_n^* \rvert$ apart. The first step picks the plane nearest to $t$, and the rest of the algorithm solves the same problem in that plane, one dimension lower. The **nearest plane algorithm** has a guarantee of two kinds.

::: proposition prop:latw-babai (Babai's guarantee)
Let $w$ be the output of @alg:latw-babai.

(a) $t - w = \sum_i \theta_i b_i^*$ with $\lvert \theta_i \rvert \le \frac12$ for every $i$. So $\lvert t - w \rvert^2 \le \frac14 \sum_i \lvert b_i^* \rvert^2$.

(b) If some $v \in L$ has $\lvert t - v \rvert < \frac12 \min_i \lvert b_i^* \rvert$, then $w = v$.
:::

::: proof
(a) Write $u_i$ for the value of $u$ after the step for $i$. That step gives $\langle u_i, b_i^* \rangle = \langle u_{i+1}, b_i^* \rangle - c_i \lvert b_i^* \rvert^2$, since $\langle b_i, b_i^* \rangle = \lvert b_i^* \rvert^2$. So $\theta_i = \langle u_i, b_i^* \rangle / \lvert b_i^* \rvert^2$ is the difference between a number and its nearest integer, and $\lvert \theta_i \rvert \le \frac12$. The later steps subtract vectors $b_j$ with $j < i$, which are orthogonal to $b_i^*$, so the final $u = t - w$ also has $\langle u, b_i^* \rangle = \theta_i \lvert b_i^* \rvert^2$. The $b_i^*$ form an orthogonal basis of $\mathbb{R}^n$, so $u = \sum_i \theta_i b_i^*$, and $\lvert u \rvert^2 = \sum_i \theta_i^2 \lvert b_i^* \rvert^2$.

(b) Suppose $w \ne v$, write $w - v = \sum_i a_i b_i$, and let $k$ be the largest index with $a_k \ne 0$. As in fact 2, $\langle w - v, b_k^* \rangle = a_k \lvert b_k^* \rvert^2$, and $\lvert a_k \rvert \ge 1$. On the other hand $w - v = (t - v) - (t - w)$, so by (a)
$$ \lvert a_k \rvert \lvert b_k^* \rvert^2 \le \lvert \langle t - v, b_k^* \rangle \rvert + \lvert \theta_k \rvert \lvert b_k^* \rvert^2 < \tfrac12 \lvert b_k^* \rvert^2 + \tfrac12 \lvert b_k^* \rvert^2 , $$
using $\lvert \langle t - v, b_k^* \rangle \rvert \le \lvert t - v \rvert \lvert b_k^* \rvert$. So $\lvert a_k \rvert < 1$, a contradiction.
:::

Part (a) says that $t - w$ lies in the box $\{\sum \theta_i b_i^* : \lvert \theta_i \rvert \le \frac12\}$, with sides of the lengths $\lvert b_i^* \rvert$. Its volume is $\det L$, and its copies about the lattice points tile the space. With an LLL-reduced basis, the decay @eq:latw-lll-decay gives $\lvert t - w \rvert \le 2^{n/2} \operatorname{dist}(t, L)$; this is @exr:latw-babai. Part (b) says that the algorithm solves $\mathrm{BDD}_d$ for $d < \frac12 \min_i \lvert b_i^* \rvert$, which is the use that Section 10.8 makes of it.

```go file=examples/C9/lattices/lattice.go region=babai
// NearestPlane runs Babai's nearest plane algorithm on the basis b and the
// target t. It returns the coefficients c and the lattice point
// w = c[0] b[0] + ... + c[n-1] b[n-1].
func NearestPlane(b [][]int64, t []*big.Rat) ([]int64, []*big.Rat) {
    star, _, bb := GramSchmidt(b)
    u := make([]*big.Rat, len(t))
    for l := range t {
        u[l] = new(big.Rat).Set(t[l])
    }
    c := make([]int64, len(b))
    for i := len(b) - 1; i >= 0; i-- {
        c[i] = round(new(big.Rat).Quo(dot(u, star[i]), bb[i]))
        for l := range u {
            u[l].Sub(u[l], rat(c[i]*b[i][l]))
        }
    }
    w := make([]*big.Rat, len(t))
    for l := range t {
        w[l] = new(big.Rat).Sub(t[l], u[l])
    }
    return c, w
}
```

::: example ex:latw-babai (Nearest plane with a good and a bad basis)
Take the target $t = (6, 4)$ in the running lattice.

With the good basis, $b_2^* = (\frac{33}{10}, -\frac{11}{10})$ and $\lvert b_2^* \rvert^2 = \frac{121}{10}$. The step $i = 2$ gives $\langle t, b_2^* \rangle / \lvert b_2^* \rvert^2 = \frac{154}{121} = 1.27$, so $c_2 = 1$ and $u = (6, 4) - (3, -2) = (3, 6)$. The step $i = 1$ gives $\frac{21}{10}$, so $c_1 = 2$ and $u = (1, 0)$. The output is $w = 2(1, 3) + (3, -2) = (5, 4)$, at the distance $1$. Since $1 < \frac12 \sqrt{10}$, part (b) says that $(5, 4)$ is the closest point.

With the bad basis, $b_2^* = \frac{1}{725}(-154, 253)$ and $\lvert b_2^* \rvert^2 = \frac{121}{725}$. The step $i = 2$ gives $\frac{88}{121} = 0.73$, so $c_2 = 1$ and $u = (-31, -19)$. The step $i = 1$ gives $-\frac{979}{725} = -1.35$, so $c_1 = -1$. The output is $w = -(23, 14) + (37, 23) = (14, 9)$, at the squared distance $89$. The box of the good basis is about $3.16 \times 3.48$, and that of the bad basis is $26.9 \times 0.41$. @fig:latw-babai shows both.
:::

::: figure fig:latw-babai {fig=c9-latw-babai width=0.86}
The nearest plane algorithm on the running lattice with the target $t = (6, 4)$ (cross). Left: the good basis, its box of sides $3.16$ and $3.48$ about the output $(5, 4)$, and the lines $c\, b_2 + \mathbb{R} b_1$. Right: the bad basis, whose box of sides $26.9$ and $0.41$ is long and thin, and the output $(14, 9)$, far from $t$.
:::

## Breaking signatures with short nonces

ECDSA, @def:eccr-ecdsa, signs a hash $h$ with a fresh nonce $k$: $r = x(kG) \bmod N$ and $s = k^{-1}(h + rd) \bmod N$. By @prop:eccr-nonce-reuse a repeated nonce gives away the key $d$. Here the nonces never repeat, but the signer draws them from a range that is too small: $0 \le k < K$ with $K$ much less than $N$. Each signature then leaks about $\log_2(N/K)$ bits of $d$, and a lattice collects them [@howgravegraham2001].

Solve the signing equation for $k$: $k_i \equiv t_i d + h_i s_i^{-1}$ with $t_i = r_i s_i^{-1} \bmod N$. The attacker knows $t_i$ and $h_i s_i^{-1}$, and knows that $k_i$ is small. It helps to centre both unknowns. Put $c = (N - 1)/2$ and
$$ u_i = h_i s_i^{-1} + c\, t_i - \tfrac{K}{2} \bmod N, \qquad\text{so that}\qquad k_i - \tfrac{K}{2} \equiv t_i (d - c) + u_i \pmod N . $$ {#eq:latw-nonce}
Now $\lvert k_i - \frac{K}{2} \rvert \le \frac{K}{2}$ and $\lvert d - c \rvert \le \frac{N-1}{2}$. Choose the weight $W = 2 \lceil N/K \rceil$ and put $M = WK/2$, so that the first $m$ entries below are about as large as the last two. Let $L$ be the lattice spanned by the $m + 2$ rows
$$ W N e_1, \ \ldots, \ W N e_m, \qquad (W t_1, \ldots, W t_m, 1, 0), \qquad (W u_1, \ldots, W u_m, 0, M) , $$
where $e_i$ is the $i$-th standard vector of length $m + 2$.

::: proposition prop:latw-nonce-attack (The hidden short vector)
Let $(r_i, s_i)$ be signatures on $h_i$ under the key $d$ with nonces $0 \le k_i < K$, for $i = 1, \ldots, m$. Then the vector
$$ z = \bigl( W(k_1 - \tfrac{K}{2}), \ldots, W(k_m - \tfrac{K}{2}),\ d - c,\ M \bigr) $$
lies in $L$, and $\lvert z \rvert^2 \le (m + 1) M^2 + (\frac{N-1}{2})^2 < (m + 2) M^2$. The determinant of $L$ is $(WN)^m M$.
:::

::: proof
By @eq:latw-nonce there are integers $\ell_i$ with $k_i - \frac{K}{2} = t_i(d - c) + u_i - \ell_i N$. So
$$ z = (d - c)(W t_1, \ldots, W t_m, 1, 0) + (W u_1, \ldots, W u_m, 0, M) - \sum_i \ell_i\, W N e_i \in L . $$
Each of the first $m$ entries has absolute value at most $WK/2 = M$, which gives the bound. The last part holds because $M = K \lceil N/K \rceil \ge N > \frac{N-1}{2}$. The matrix of the rows is lower triangular with the diagonal $WN, \ldots, WN, 1, M$, so its determinant is $(WN)^m M$.
:::

::: algorithm alg:latw-nonce-attack (Short nonces)
1. input: $G$ of prime order $N$, the public key $Q$, signatures $(r_i, s_i)$ on $h_i$ for $i = 1, \ldots, m$, and the bound $K$ on the nonces
2. compute $W$, $M$, $c$, the $t_i$ and the $u_i$, and the basis of $L$
3. run @alg:latw-lll on the basis
4. for each output vector $y$:
5. $\quad$ if $y_{m+2} = \pm M$, put $d' := \pm y_{m+1} + c \bmod N$, and if $d' G = Q$, return $d'$
6. return failure
:::

The check against $Q$ in step 5 makes a wrong answer impossible. The algorithm can only fail. Why look at every output vector and not at $b_1$ only? Because $L$ holds a vector that is even shorter than $z$: the combination $N (W t_1, \ldots, W t_m, 1, 0) - \sum_i t_i\, W N e_i = (0, \ldots, 0, N, 0)$ has length $N$, and $\lvert z \rvert$ is larger. That vector carries no information, and LLL often returns it first.

```go file=examples/C9/lattices/nonce.go region=nonce
// NonceLattice returns the basis of the lattice of the attack, for
// signatures whose nonces satisfy 0 <= k < K. Row i < m is W N e_i, row m is
// (W t_1, ..., W t_m, 1, 0) and row m+1 is (W u_1, ..., W u_m, 0, M), where
// t_i = r_i/s_i, u_i = h_i/s_i + c t_i - K/2 mod N and c = (N-1)/2. The
// vector (W(k_1 - K/2), ..., W(k_m - K/2), d - c, M) lies in the lattice.
func (c Curve) NonceLattice(sigs []Signature, K int64) (basis [][]int64, M int64) {
    m := len(sigs)
    w := 2 * ((c.N + K - 1) / K) // W = 2 ceil(N/K), so that W K/2 is about N
    M = w * K / 2
    half := (c.N - 1) / 2
    rowT := make([]int64, m+2)
    rowU := make([]int64, m+2)
    for i, sg := range sigs {
        e := make([]int64, m+2)
        e[i] = w * c.N
        basis = append(basis, e)
        t := mod(inv(sg.S, c.N)*sg.R, c.N)
        u := mod(inv(sg.S, c.N)*sg.H+half*t-K/2, c.N)
        rowT[i], rowU[i] = w*t, w*u
    }
    rowT[m], rowU[m+1] = 1, M
    return append(basis, rowT, rowU), M
}
```

::: example ex:latw-nonce (A toy curve with 8-bit nonces)
The Go package uses the curve $y^2 = x^3 - 3x + 41$ over $\mathbb{F}_{1019}$. It has $1021$ points, a prime, so the point $G = (2, 166)$ has order $N = 1021$. The signer draws nonces with $0 < k < K = 256$, so the top two of the ten bits of $k$ are always zero. Then $W = 8$ and $M = 1024$. Each trial draws a fresh key $d$, signs $m$ random hashes, and runs @alg:latw-nonce-attack. Out of 1000 trials for each $m$ (seed 1021), the key was found this often:

| signatures $m$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| keys found | 340 | 698 | 909 | 973 | 991 | 999 | 1000 |
:::

The table fits a count of information. Each signature leaks about $\log_2(1021/256) = 2.0$ bits, and the key has $\log_2 1021 = 10.0$ bits, so we need about $5$ signatures. A sharper count: a wrong key $d'$ makes all $m$ nonces fall below $K$ with probability about $(K/N)^m$, so about $1020 (256/1021)^m$ wrong keys fit the data. That is $4.0$ for $m = 4$, $1.0$ for $m = 5$ and $0.25$ for $m = 6$. When several keys fit, the shortest vector need not belong to the true key, and the attack fails often. Without the centring of @eq:latw-nonce the attack is much weaker: in a test in Python with $m = 10$, it found only 56 keys out of 100.

At this size a search over all $1020$ keys is faster than any lattice. The lattice method matters because it scales. For a curve of $256$ bits a search is hopeless. But if each nonce leaks a few bits, a lattice whose dimension is about the number of signatures still finds the key, as Howgrave-Graham and Smart showed for DSA [@howgravegraham2001]. The lesson for the signer is the one of @prop:eccr-nonce-reuse, made stronger: every bit of the nonce must be uniform and secret.

::: pitfall pit:latw-lll-exact (LLL finds a short vector, not the shortest)
@thm:latw-lll promises a vector within the factor $2^{(n-1)/2}$ of the shortest. That suffices in the attack above because the hidden vector is unusually short compared with the rest of $L$. It does not suffice to solve $\mathrm{SVP}$ or $\mathrm{SVP}_\gamma$ for a factor $\gamma$ polynomial in $n$. The schemes of the next sections choose their parameters so that no vector is unusually short in this sense.
:::

::: check chk:latw-lll
1. Find the Gram-Schmidt vectors of the basis $(2, 0)$, $(1, 3)$, and check that the product of their lengths is the determinant.
2. Is the basis $(1, 0)$, $(0, 1)$ LLL-reduced? Is the basis $(1, 0)$, $(1, 1)$?
3. Run @alg:latw-babai on the basis $(1, 0)$, $(0, 1)$ of $\mathbb{Z}^2$ with the target $(2.4, -0.7)$. Which point does it return?
:::
