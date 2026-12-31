---
title: Leslie matrices
---

The beetle has three classes and one birth age. A real life table has many classes and many ages with births. How do we find the growth factor of such a population without the computation of all eigenvalues, and when does every start forget its age distribution?

## Classes, fertilities and survival

::: definition def:popm-leslie (Projection matrix and Leslie matrix) {lean="none: a definition of a model, with no statement to check"}
Split a population into $m \ge 1$ classes, and let $n(t) \in \mathbb{R}^m$ hold the numbers in the classes at the census of year $t$. A **population projection matrix** is a matrix $A \in \mathbb{R}^{m \times m}$ with entries $a_{ij} \ge 0$ such that $n(t + 1) = A n(t)$. The entry $a_{ij}$ is the mean number of members of class $i$ at the next census that come from one member of class $j$, by survival or by birth. The *life cycle graph* of $A$ has an arrow from class $j$ to class $i$ when $a_{ij} > 0$.

Let the classes be ages: class $i$ holds the females in their $i$-th year. Let $f_i \ge 0$ be the mean number of daughters of a female of class $i$ that are alive at the next census, the fertility of class $i$. Let $s_i \in [0, 1]$, for $1 \le i \le m - 1$, be the probability that a female of class $i$ lives to class $i + 1$. The **Leslie matrix** of these numbers is
$$ L = \begin{pmatrix} f_1 & f_2 & \cdots & f_{m-1} & f_m \\ s_1 & 0 & \cdots & 0 & 0 \\ 0 & s_2 & \cdots & 0 & 0 \\ \vdots & & \ddots & & \vdots \\ 0 & 0 & \cdots & s_{m-1} & 0 \end{pmatrix} . $$ {#eq:popm-leslie}
The survivorship $\ell_i$ is the probability that a newborn reaches class $i$: $\ell_1 = 1$ and $\ell_i = s_1 s_2 \cdots s_{i-1}$ for $2 \le i \le m$.
:::

The graph of a Leslie matrix has the arrows $i \to i + 1$ for $s_i > 0$ and $j \to 1$ for $f_j > 0$. This is the graph of A2, Section 13.6, where an arrow from $j$ to $i$ stands for $a_{ij} > 0$. A model with classes of size or of stage instead of age has the same form $n(t + 1) = A n(t)$. Its matrix can have $a_{ii} > 0$, for members that stay in their stage, and arrows that skip a class. @fig:popm-life-cycle shows such a graph.

::: figure fig:popm-life-cycle {fig=c23-popm-life-cycle width=0.75}
The life cycle graph of a model with three stages: young, juveniles and adults. An arrow from $j$ to $i$ carries the entry $a_{ij}$. The loops are members that stay in their stage for one more year, and the arrows into the young are births.
:::

::: example ex:popm-three-classes (Three age classes)
Take $m = 3$, $f = (0, 3, 4.5)$ and $s_1 = s_2 = 1/2$. Then $\ell = (1, 1/2, 1/4)$ and
$$ L = \begin{pmatrix} 0 & 3 & 4.5 \\ 1/2 & 0 & 0 \\ 0 & 1/2 & 0 \end{pmatrix} . $$
A newborn has on average $\ell_2 f_2 + \ell_3 f_3 = 1.5 + 1.125 = 2.625$ daughters in her life. We use this matrix again in @sec:popm-growth and @sec:popm-sensitivity.
:::

## The equation of Euler and Lotka

Look for a census that keeps its shares: $L x = \mu x$. The rows of @eq:popm-leslie give $x_{i+1} = s_i x_i / \mu$, so the vector is fixed by $x_1$. The first row then gives one equation for $\mu$. The equation
$$ \sum_{i=1}^m \ell_i f_i \, \lambda^{-i} = 1 $$ {#eq:popm-euler-lotka}
is the **Euler-Lotka equation** of the Leslie matrix. Its sum is the number of daughters of one newborn over her life, each daughter discounted by $\lambda$ for each year of the age of her mother.

::: proposition prop:popm-euler-lotka (The equation of Euler and Lotka) {lean="none: the proof is a cofactor expansion and a monotone function of one variable; Mathlib has both, but no Leslie matrices"}
Let $L$ be the Leslie matrix @eq:popm-leslie, and assume that $\ell_i f_i > 0$ for some $i$. Then:

1. A number $\mu \ne 0$ is an eigenvalue of $L$ if and only if $\sum_i \ell_i f_i \mu^{-i} = 1$. Each such $\mu$ has, up to a factor, exactly one eigenvector, $x_i = \ell_i \mu^{-(i-1)}$.
2. The characteristic polynomial is $p(z) = \det(zI - L) = z^m - \sum_{i=1}^m \ell_i f_i z^{m-i}$.
3. @eq:popm-euler-lotka has exactly one root $\lambda > 0$. It is a simple root of $p$, it equals the spectral radius $\rho(L)$, and its eigenvector $w_i = \ell_i \lambda^{-(i-1)}$ has $w \ge 0$ and $w_1 = 1$.
:::

::: proof
1\. Let $L x = \mu x$ with $\mu \ne 0$ and $x \ne 0$. Row $i + 1$ of $L$ gives $s_i x_i = \mu x_{i+1}$, so $x_i = \ell_i \mu^{-(i-1)} x_1$ for all $i$. If $x_1 = 0$ then $x = 0$, so $x_1 \ne 0$, and we can take $x_1 = 1$. Row 1 gives $\sum_j f_j x_j = \mu x_1$, that is $\sum_j \ell_j f_j \mu^{-(j-1)} = \mu$. Divide by $\mu$. Conversely, if $\mu \ne 0$ solves this equation, the vector $x_i = \ell_i \mu^{-(i-1)}$ satisfies all $m$ rows. The eigenvector is unique up to a factor, since $x_1$ fixes it.

2\. Expand $\det(zI - L)$ along the first row, whose entries are $z - f_1, -f_2, \dots, -f_m$. Delete the first row and the column $j$. What is left is block diagonal: a triangular block of size $j - 1$ with the diagonal $-s_1, \dots, -s_{j-1}$, and a triangular block of size $m - j$ with the diagonal $z, \dots, z$. So this minor is $(-1)^{j-1} \ell_j z^{m-j}$. The term of $j = 1$ is $(z - f_1) z^{m-1}$. For $j \ge 2$ the term is $(-1)^{1+j} (-f_j) (-1)^{j-1} \ell_j z^{m-j} = -\ell_j f_j z^{m-j}$. The sum is $z^m - \sum_j \ell_j f_j z^{m-j}$, since $\ell_1 = 1$.

3\. Let $\varphi(x) = \sum_i \ell_i f_i x^{-i}$ for $x > 0$. It is continuous and strictly decreasing, since one term is positive and none is negative. It tends to $\infty$ as $x \to 0^+$ and to $0$ as $x \to \infty$. So $\varphi(x) = 1$ has exactly one root $\lambda > 0$. For $z \ne 0$ we have $p(z) = z^m (1 - \varphi(z))$ by part 2. So
$$ p'(\lambda) = m \lambda^{m-1} (1 - \varphi(\lambda)) - \lambda^m \varphi'(\lambda) = -\lambda^m \varphi'(\lambda) > 0 , $$
and $\lambda$ is a simple root. Let $\mu \ne 0$ be any eigenvalue. By part 1 and the triangle inequality,
$$ 1 = \Big\lvert \sum_i \ell_i f_i \mu^{-i} \Big\rvert \le \sum_i \ell_i f_i \lvert \mu \rvert^{-i} = \varphi(\lvert \mu \rvert) . $$
Since $\varphi$ decreases and $\varphi(\lambda) = 1$, this gives $\lvert \mu \rvert \le \lambda$. The eigenvalue $0$ is smaller than $\lambda$ as well. So $\rho(L) = \lambda$. The vector $w$ is the vector of part 1 with $\mu = \lambda$.
:::

The proposition needs no irreducibility. A class after the last fertile age, or a survival $s_i = 0$, changes nothing in the proof. This matters in @sec:popm-sensitivity, where a life table ends with years without births.

::: example ex:popm-euler-lotka-cases (Three equations)
For the beetle of @eq:popm-beetle, $\ell = (1, 1/2, 1/6)$ and $f = (0, 0, 6)$, so @eq:popm-euler-lotka reads $\lambda^{-3} = 1$ and $\lambda = 1$. For the changed beetle of @eq:popm-beetle-two it reads $\frac12 \lambda^{-2} + \lambda^{-3} = 1$, with the root $\lambda = 1.16537$. For @ex:popm-three-classes it reads $1.5 \lambda^{-2} + 1.125 \lambda^{-3} = 1$. Try $\lambda = 3/2$: $1.5/2.25 + 1.125/3.375 = 2/3 + 1/3 = 1$. So $\lambda = 3/2$, and the population grows by one half each year.
:::

The function `EulerLotka` of the examples finds the root by bisection. It uses only that $\varphi$ decreases.

```go file=examples/C23/structured/leslie.go region=eulerlotka
// EulerLotka returns the root x > 0 of sum_i l_i f_i x^(-i) = 1; some l_i f_i must be > 0.
func EulerLotka(f, s []float64) float64 {
    l := Survivorship(s, len(f))
    phi := func(x float64) (sum float64) {
        for i := range f {
            sum += l[i] * f[i] * math.Pow(x, -float64(i+1))
        }
        return sum
    }
    lo, hi := 1e-9, 1+LeslieR0(f, s) // phi(x) <= R0/x for x >= 1
    for range 200 {
        if mid := (lo + hi) / 2; phi(mid) > 1 {
            lo = mid
        } else {
            hi = mid
        }
    }
    return (lo + hi) / 2
}
```

## When is a Leslie matrix primitive?

Recall from A2, Section 13.6, that a matrix $A \ge 0$ is [[irreducible-matrix|irreducible]] if its graph has a path of length at least 1 from each node to each node. It is [[primitive-matrix|primitive]] if $A^t > 0$ for some $t$. For a Leslie matrix both properties can be read from the fertile ages.

::: proposition prop:popm-primitive (Primitive Leslie matrices) {lean="none: the proof needs the paths of the graph of a Leslie matrix and a count of their lengths; Mathlib has no such count"}
Let $L$ be the Leslie matrix @eq:popm-leslie with $s_1, \dots, s_{m-1} > 0$ and $f_m > 0$. Let $I = \{ i : f_i > 0 \}$ be the set of fertile ages, and let $d$ be the greatest common divisor of $I$. Then $L$ is irreducible, and $L$ is primitive if and only if $d = 1$.
:::

::: proof
The arrows of the graph are $i \to i + 1$ for $1 \le i \le m - 1$ and $j \to 1$ for $j \in I$. From a class $j$ to a class $i$ there is the path $j \to j + 1 \to \dots \to m \to 1 \to 2 \to \dots \to i$, which uses the arrow $m \to 1$ since $m \in I$. It has length $m - j + i \ge 1$. So $L$ is irreducible.

Now look at closed walks from class 1 to class 1. The only arrow out of a class $i < m$ that does not go to class 1 is $i \to i + 1$. So a closed walk that meets class 1 only at its two ends is $1 \to 2 \to \dots \to j \to 1$ with $j \in I$, and it has length $j$. Every closed walk at class 1 is a chain of such walks. So the lengths of closed walks at class 1 are exactly the sums $j_1 + \dots + j_q$ with $q \ge 1$ and all $j_k \in I$. Since all entries on the arrows are positive, $(L^t)_{11} > 0$ if and only if $t$ is such a sum.

Let $d > 1$. Every such sum is a multiple of $d$, so $(L^t)_{11} = 0$ for every $t$ that is not a multiple of $d$. If $L^t > 0$ for some $t$, then $L^{t'} > 0$ for all $t' \ge t$, since $L$ has no zero column: column $j$ holds $s_j > 0$ for $j < m$, and column $m$ holds $f_m > 0$. This is false for $t' = dt + 1$. So $L$ is not primitive.

Let $d = 1$. The integer combinations $\sum_{i \in I} c_i i$ with $c_i \in \mathbb{Z}$ form a subgroup of $\mathbb{Z}$. It is $d' \mathbb{Z}$ for its least positive element $d'$, and $d'$ divides each $i \in I$, so $d' = 1$. Collect the positive and the negative terms of a combination with value 1: $1 = P - N$, where $P$ and $N$ are sums of elements of $I$ or are 0. If $N = 0$, then $P = 1$, so $1 \in I$ and every $t \ge 1$ is a sum. If $N \ge 1$, let $t \ge N^2$ and write $t = qN + r$ with $0 \le r < N$. Then $q \ge N > r$ and
$$ t = (q - r) N + r (N + 1) = (q - r) N + r P , $$
a sum of elements of $I$. So $(L^t)_{11} > 0$ for all $t \ge N^2$. For any $i$ and $j$, the path $j \to \dots \to m \to 1$ has length $a = m - j + 1$ and the path $1 \to \dots \to i$ has length $b = i - 1$. Since all entries are $\ge 0$,
$$ (L^t)_{ij} \ge (L^b)_{i1} \, (L^{t-a-b})_{11} \, (L^a)_{1j} > 0 \quad \text{for } t \ge N^2 + 2m . $$
So $L^t > 0$ for $t \ge N^2 + 2m$, and $L$ is primitive.
:::

We call $d$ the period of the Leslie matrix. For the beetle $I = \{3\}$ and $d = 3$, which is the period of three years of @sec:popm-opening. For the changed beetle $I = \{2, 3\}$ and $d = 1$. Here $1 = 3 - 2$, so $N = 2$, and the proof gives $\tilde L^t > 0$ for $t \ge 10$. A direct computation shows that $\tilde L^5$ is the first positive power.

::: pitfall pit:popm-last-class (Years after the last births)
@prop:popm-primitive needs $f_m > 0$. Take $f = (1, 1, 0)$ and $s_1 = s_2 = 1/2$. The fertile ages $\{1, 2\}$ have the divisor 1, but the third column of $L$ is $0$: a female in her third year has no daughters and dies. So every power $L^t$ has a zero third column, and $L$ is neither irreducible nor primitive. A start with females of class 3 only dies out in one step. For the other starts the growth factor is still the root $\lambda$ of $\lambda^{-1} + \frac12 \lambda^{-2} = 1$, by @prop:popm-euler-lotka, which needs no irreducibility.
:::

::: check chk:popm-leslie
1. Is the Leslie matrix with $f = (0, 0, 1, 1)$ and $s_1 = s_2 = s_3 = 0.9$ primitive? What is its period?
2. Write $\det(zI - L)$ for $m = 2$, and check it against part 2 of @prop:popm-euler-lotka.
3. Find $\lambda$ for $f = (1, 1, 0)$ and $s_1 = s_2 = 1/2$ in closed form.
:::
