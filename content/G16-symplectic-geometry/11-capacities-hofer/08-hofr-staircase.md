---
title: Ellipsoids in balls
---

Chapter 10 asked how large a ball must be to contain a symplectic image of a given set. For an ellipsoid in dimension $4$ the answer is known, and it has an unexpected shape: an infinite staircase. This section states the result of McDuff and Schlenk and computes the first steps.

## The embedding function

For $a \ge 1$ let
$$ s(a) = \inf\{ \mu > 0 : E(1, a) \text{ embeds into } E(\mu, \mu) \} . $$ {#eq:hofr-embedding-function}
Here $E(\mu, \mu) = \{ \pi|z_1|^2 + \pi|z_2|^2 < \mu \}$ is the ball of capacity $\mu$. Three bounds are at hand.

* The inclusion $E(1, a) \subseteq E(a, a)$ gives $s(a) \le a$.
* Each capacity gives $s(a) \ge 1$, because $c(E(1, a)) = 1$ by @prop:hofr-ellipsoid.
* A symplectic embedding keeps the volume, and $\operatorname{vol} E(a_1, a_2) = \frac12 a_1a_2$. So $\frac12 a \le \frac12\mu^2$, and $s(a) \ge \sqrt a$.

The capacities of @sec:hofr-capacities see only the smaller axis, so they give less than the volume. To go further we need a finer list of invariants.

## Lists of capacities

For $a, b > 0$ let $N(a, b) = (N_0, N_1, N_2, \dots)$ be the numbers $ia + jb$ with integers $i, j \ge 0$, in increasing order and with repetitions. So $N(1, 1) = (0, 1, 1, 2, 2, 2, 3, \dots)$, where each $d$ occurs $d + 1$ times. Hutchings defined a sequence of symplectic invariants of domains in $\mathbb{R}^4$, the ECH capacities, which are monotone under embeddings. For the ellipsoid $E(a, b)$ they are the numbers $N_k(a, b)$ [@hutchings2011]. McDuff proved that these numbers decide the question for ellipsoids [@mcduff2011]. In our notation the two results give
$$ s(a) = \sup_{k \ge 1} \frac{N_k(1, a)}{N_k(1, 1)} . $$ {#eq:hofr-ech}
We use only the inequality $\ge$. It is the monotone property of the ECH capacities, together with $N_k(\mu, \mu) = \mu N_k(1, 1)$.

::: example ex:hofr-first-step (The first step)
Let $1 \le a \le 2$. The list $N(1, a)$ starts with $0, 1, a$, so $N_2(1, a) = a$, while $N_2(1, 1) = 1$. So $s(a) \ge a$, and the inclusion gives $s(a) = a$. For $2 \le a \le 4$ the term $k = 2$ gives $s(a) \ge 2$. So $E(1, 3)$ does not embed into a ball of capacity less than $2$, although the volume allows $\sqrt3 = 1.732$. The ball $E(2, 2)$ does not contain $E(1, 3)$. That an embedding into it exists for $a \le 4$ is part of the theorem below.
:::

## The staircase

Let $g_0 = g_1 = 1$ and $g_{n+2} = 3g_{n+1} - g_n$. This gives the Fibonacci numbers with odd index, $1, 1, 2, 5, 13, 34, \dots$. Let
$$ a_n = \Bigl( \frac{g_{n+1}}{g_n} \Bigr)^2 , \qquad b_n = \frac{g_{n+2}}{g_n} , \qquad \tau = \frac{1 + \sqrt5}{2} . $$ {#eq:hofr-stair-corners}
So $a_0 = 1$, $b_0 = 2$, $a_1 = 4$, $b_1 = 5$, $a_2 = \frac{25}{4}$, $b_2 = \frac{13}{2}$, and $a_n$ and $b_n$ increase to $\tau^4 = 6.854$.

::: theorem thm:hofr-staircase (McDuff and Schlenk) {lean="none: the proof uses ECH capacities and embeddings that are not in Mathlib"}
The function $s$ of @eq:hofr-embedding-function has the following form [@mcduffschlenk2012].

1. On $[a_n, b_n]$ we have $s(a) = a/\sqrt{a_n}$, and on $[b_n, a_{n+1}]$ we have $s(a) = \sqrt{a_{n+1}}$.
2. On $[\tau^4, 7]$ we have $s(a) = \frac13(a + 1)$.
3. On $[7, \frac{289}{36}]$ we have $s(a) = \sqrt a$ except on finitely many closed intervals. On each of these the function $s$ is piecewise linear.
4. For $a \ge \frac{289}{36}$ we have $s(a) = \sqrt a$.
:::

So $s(a) = 2$ on $[2, 4]$, $s(a) = \frac a2$ on $[4, 5]$, $s(a) = \frac52$ on $[5, \frac{25}{4}]$, and so on. This shape is the **Fibonacci staircase**. Each step has a slanted part and a flat part, and the corners $(a_{n+1}, \sqrt{a_{n+1}})$ lie on the graph of the volume bound $\sqrt a$. Above $\frac{289}{36}$ only the volume obstructs an embedding.

The program below computes the right side of @eq:hofr-ech for $k \le K$, for $a = m/100$, with integers only. A finite $K$ gives a lower bound for $s(a)$.

```go file=examples/G16/capacities/capacities.go region=ech
// Terms returns the K+1 smallest numbers i*p + j*q with i, j >= 0, in
// increasing order and with repetitions, for integers 0 < p <= q.
func Terms(p, q, K int) []int {
    for L := q; ; L *= 2 {
        var v []int
        for j := 0; j*q <= L; j++ {
            for i := 0; i*p+j*q <= L; i++ {
                v = append(v, i*p+j*q)
            }
        }
        if len(v) > K { // all terms up to L are in v
            sort.Ints(v)
            return v[:K+1]
        }
    }
}

// LowerBound returns the largest quotient N_k(1, a) / N_k(1, 1) for
// 1 <= k <= K and a = m/100, m >= 100, as a fraction num/den, and the
// first k where it occurs.
func LowerBound(m, K int) (num, den, arg int) {
    n, b := Terms(100, m, K), Terms(1, 1, K)
    num, den = 0, 1
    for k := 1; k <= K; k++ {
        if n[k]*den > num*100*b[k] {
            num, den, arg = n[k], 100*b[k], k
        }
    }
    return num, den, arg
}
```

On our test machine, $K = 4000$ gives the exact values of part 1 and part 2 on the grid $a = 1, 1.05, \dots, 7$. It gives $s(8) \ge \frac{17}{6}$, which is larger than $\sqrt8$, with $k = 27$. For $a = 8.5$ it gives only $\frac{169}{58}$, with $k = 3915$, which is below the volume bound $\sqrt{8.5} = 2.9155$. So near the end of the staircase a finite list sees less than the volume.

@fig:hofr-staircase shows the result. The steps become shorter and accumulate at $\tau^4$.

::: figure fig:hofr-staircase {fig=g16-hofr-staircase width=0.95}
(a) The function $s$ on $[1, 7]$ by @thm:hofr-staircase, solid, the volume bound $\sqrt a$, dashed, and the lower bounds from @eq:hofr-ech with $K = 4000$ on $[7, 9]$, dots. Some dots lie below the dashed curve, where the volume gives the better bound. (b) The part $6 \le a \le 7$, with the corners $a_2 = 6.25$, $a_3 = 6.76$ and $a_4 = 6.84$ and a dotted vertical line at $\tau^4$.
:::

In @sec:hofr-capacities, @ex:hofr-ellipsoid-2-12 gave the value $5$ for $E(2, 12) = \sqrt2\,E(1, 6)$. The factor $\sqrt2$ doubles all areas, so this is $2s(6) = 2 \cdot \frac52$. In higher dimensions much less is known, and @sec:hofr-viterbo returns to the general question of how a capacity compares with the volume.

::: check chk:hofr-staircase
1. Write $N(1, 4)$ up to $N_6$, and find $N_5(1, a)/N_5(1, 1)$ for $4 \le a \le 5$.
2. Check that $\frac13(\tau^4 + 1) = \tau^2 = \sqrt{a_\infty}$, where $a_\infty = \lim a_n$.
3. Is $s$ continuous at $a = 2$? Is it differentiable there?
:::
