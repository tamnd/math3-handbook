---
title: The partial coloring lemma
---

A random coloring has some large sums because it gives every point a color at once. Beck's idea is to color only a part of the points in one step, but to keep every sum small. Then we color the rest in later steps.

::: definition def:dsc-partial-coloring (Partial coloring)
A **partial coloring** of a finite set $X$ is a map $y \colon X \to \{-1, 0, 1\}$. The points $j$ with $y(j) \ne 0$ are colored, and the points with $y(j) = 0$ are not. For $S \subseteq X$ let $y(S) = \sum_{j \in S} y(j)$.
:::

::: lean def:dsc-partial-coloring
:::

A coloring is a partial coloring with no zeros. Two colorings $\chi_1$ and $\chi_2$ give the partial coloring
$$ y = \frac{\chi_1 - \chi_2}{2} , \qquad y(S) = \frac{\chi_1(S) - \chi_2(S)}{2} . $$ {#eq:dsc-half-difference}
The value $y(j)$ is 0 where $\chi_1$ and $\chi_2$ agree, and it is $\chi_1(j)$ where they differ. So $y$ colors exactly $d_H(\chi_1, \chi_2)$ points, where $d_H$ is the [[hamming-distance|Hamming distance]] (@def:ms-hamming-distance) of the two sign vectors. If $\chi_1(S)$ and $\chi_2(S)$ are close for each set, then every $y(S)$ is small. If also $\chi_1$ and $\chi_2$ are far apart, then $y$ colors many points.

## Boxes

Let $\Delta > 0$. For a coloring $\chi$ and a set $S_i$ let
$$ B_i(\chi) = \left\lfloor \frac{\chi(S_i)}{2 \Delta} + \frac{1}{2} \right\rfloor , $$ {#eq:dsc-box}
so that $B_i(\chi) = k$ exactly when $(2k - 1) \Delta \le \chi(S_i) < (2k + 1) \Delta$. The vector $B(\chi) = (B_1(\chi), \dots, B_m(\chi))$ is the box of $\chi$. If $\chi_1$ and $\chi_2$ lie in one box, then $\chi_1(S_i)$ and $\chi_2(S_i)$ lie in one interval of length $2 \Delta$ that is open at the right. So $\lvert \chi_1(S_i) - \chi_2(S_i) \rvert < 2 \Delta$, and the partial coloring @eq:dsc-half-difference has $\lvert y(S_i) \rvert < \Delta$ for each $i$. @fig:dsc-boxes shows the boxes of a small system.

::: figure fig:dsc-boxes {fig=d4-dsc-boxes width=1}
The points 1 to 10 with $S_1 = \{1, \dots, 6\}$ and $S_2 = \{4, \dots, 10\}$. Each of the 1024 colorings gives the point $(\chi(S_1), \chi(S_2))$, and a dot has an area in proportion to the number of colorings at it. With $\Delta = 5/2$, the gray lines cut the plane into the boxes of @eq:dsc-box, squares of side 5 centered at the multiples of 5. The central box holds 460 colorings, the most of any box.
:::

Most colorings have small sums, so a few boxes hold most of the colorings. We need a box with so many colorings that two of them are far apart. @fig:dsc-partial shows two colorings of the central box of @fig:dsc-boxes.

::: figure fig:dsc-partial {fig=d4-dsc-partial width=1}
Two colorings $\chi_1$ and $\chi_2$ in the central box of @fig:dsc-boxes, both with $\chi(S_1) = 0$ and $\chi(S_2) = -1$. They differ at 6 points. Their half difference $y = (\chi_1 - \chi_2)/2$ is a partial coloring with 6 colored points, and $y(S_1) = y(S_2) = 0$.
:::

## A box with many colorings

The next bound finds a box with many colorings from weights on the values of its coordinates.

::: proposition prop:dsc-box-count (A box with many colorings) {lean="none: an entropy argument with pigeonhole over boxes; the proof is long"}
Let $n \ge 1$, $m \ge 1$ and $c > 0$. Let $\chi$ be a uniform random coloring of $[n]$, and let $B_1, \dots, B_m$ be integers that depend on $\chi$. For each $i$ let $w_i \colon \mathbb{Z} \to [0, 1]$ be a function with $\sum_{k \in \mathbb{Z}} w_i(k) \le 1$ and $w_i(B_i) > 0$ for every $\chi$. If
$$ \sum_{i=1}^{m} \mathbb{E} \left[ \log_2 \frac{1}{w_i(B_i)} \right] \le \frac{c n}{2} , $$ {#eq:dsc-box-condition}
then some $b \in \mathbb{Z}^m$ has $B = b$ for at least $2^{(1 - c) n - 1}$ colorings.
:::

::: proof
For $b \in \mathbb{Z}^m$ let $W(b) = \prod_i w_i(b_i)$, and let $T$ be the set of the $b$ with $W(b) \ge 2^{-cn}$. The sum of $W(b)$ over all $b$ is $\prod_i \sum_k w_i(k) \le 1$. Each $b \in T$ adds at least $2^{-cn}$ to it, so $\lvert T \rvert \le 2^{cn}$.

Let $L = \log_2 (1/W(B)) = \sum_i \log_2 (1/w_i(B_i))$. Then $L \ge 0$, and $\mathbb{E}[L] \le cn/2$ by @eq:dsc-box-condition. The box $B$ lies outside $T$ exactly when $L > cn$. Markov's inequality (@thm:markov-inequality) gives
$$ \mathbb{P}(B \notin T) \le \mathbb{P}(L \ge c n) \le \frac{c n / 2}{c n} = \frac{1}{2} . $$
So at least $2^{n-1}$ of the $2^n$ colorings have their box in $T$. The set $T$ is not empty and has at most $2^{cn}$ elements. By the pigeonhole principle (@thm:pigeonhole-general), some $b \in T$ is the box of at least $2^{n-1}/2^{cn}$ colorings.
:::

## Binomial sums

Two colorings at Hamming distance less than $n/10$ give a partial coloring with fewer than $n/10$ colored points. So we must count the colorings near a given one, and these counts are sums of binomial coefficients.

::: proposition prop:dsc-binomial-sum (Binomial sums)
Let $n \ge 1$ and $0 < \alpha \le 1/2$, and let $h(\alpha) = -\alpha \log_2 \alpha - (1 - \alpha) \log_2 (1 - \alpha)$. Then
$$ \sum_{0 \le i \le \alpha n} \binom{n}{i} \le 2^{h(\alpha) n} . $$
:::

::: proof
Let $x = \alpha/(1 - \alpha)$. Then $0 < x \le 1$, so $x^{i - \alpha n} \ge 1$ for each $i \le \alpha n$. Thus
$$ \sum_{0 \le i \le \alpha n} \binom{n}{i} \le \sum_{i=0}^{n} \binom{n}{i} x^{i - \alpha n} = x^{-\alpha n} (1 + x)^n . $$
Here $1 + x = 1/(1 - \alpha)$ and $x^{-\alpha n} = \alpha^{-\alpha n} (1 - \alpha)^{\alpha n}$. So the right side is $\alpha^{-\alpha n} (1 - \alpha)^{-(1 - \alpha) n} = 2^{h(\alpha) n}$.
:::

::: lean prop:dsc-binomial-sum
:::

The number $\sum_{i \le \alpha n} \binom{n}{i}$ counts the points of the Hamming cube $\{-1, 1\}^n$ at distance at most $\alpha n$ from a given point. For $\alpha = 1/10$ we get $h(0.1) = 0.469$, to three places. So fewer than $2^{0.469 n}$ colorings lie within distance $n/10$ of a given coloring. @fig:dsc-binomial compares $h$ with the exact sums.

::: figure fig:dsc-binomial {fig=d4-dsc-binomial width=1}
The function $f_n(\alpha) = \frac{1}{n} \log_2 \sum_{i \le \alpha n} \binom{n}{i}$ for $n = 10$, $40$ and $160$, against $h(\alpha)$, for $0 < \alpha \le 1/2$. Each $f_n$ is a step function below $h$, as @prop:dsc-binomial-sum states, and it comes closer to $h$ as $n$ grows. At $\alpha = 0.1$ the values are $0.346$, $0.416$ and $0.450$, and $h(0.1) = 0.469$.
:::

## The lemma

The sum $\chi(S_i)$ has standard deviation $\sqrt{\lvert S_i \rvert} \le \sqrt{n}$. So we take boxes of width $2 \Delta$ with $\Delta = \lambda \sqrt{n}$. Hoeffding's inequality makes $B_i \ne 0$ rare when $\lambda$ is large.

::: lemma lem:dsc-partial-general (The partial coloring lemma) {lean="none: rests on prop:dsc-box-count"}
Let $n \ge 1$ and $m \ge 1$, let $\mathcal{S}$ be a system of $m$ sets on a set $X$ of $n$ points, and let $\lambda \ge 2$ with
$$ m \, e^{-\lambda^2/2} \left( \frac{\lambda^2}{\ln 2} + 6 \right) \le \frac{n}{5} . $$ {#eq:dsc-partial-condition}
Then $X$ has a partial coloring $y$ with at least $n/10$ colored points and $\lvert y(S_i) \rvert < \lambda \sqrt{n}$ for each $i$.
:::

::: proof
For $n = 1$ take $y = 1$ at the one point: each $\lvert y(S_i) \rvert \le 1 < \lambda$. Let $n \ge 2$ and $\Delta = \lambda \sqrt{n}$, and define the boxes by @eq:dsc-box. Let $\chi$ be a uniform random coloring, and fix $i$ and $k \ge 1$. If $S_i = \emptyset$, then $B_i = 0$. Otherwise, by Hoeffding's inequality as in the proof of @thm:dsc-random,
$$ \mathbb{P}(B_i \ge k) = \mathbb{P} \bigl( \chi(S_i) \ge (2k - 1) \Delta \bigr) \le e^{-(2k-1)^2 \lambda^2/2} , $$ {#eq:dsc-box-tail}
and $\mathbb{P}(B_i \le -k) \le \mathbb{P}(\chi(S_i) \le -(2k - 1) \Delta)$ has the same bound.

Let $u = 2 e^{-\lambda^2/2}$, so that $u \le 2 e^{-2} < 0.271$. Take the weights $w(0) = 1 - u$ and $w(k) = u \, 2^{-\lvert k \rvert - 1}$ for $k \ne 0$. They are positive, and their sum is $1 - u + 2u \sum_{k \ge 1} 2^{-k-1} = 1$. We bound the three parts of $\mathbb{E}[\log_2 (1/w(B_i))]$.

1. The value $B_i = 0$ adds at most $\log_2 (1/(1 - u)) \le u/((1 - u) \ln 2) \le 1.98 u$, since $\ln(1/(1 - u)) \le u/(1 - u)$.
2. The term $\log_2 (2/u)$ of $\log_2 (1/w(k)) = \log_2 (2/u) + \lvert k \rvert$ adds at most $\log_2 (2/u) \, \mathbb{P}(B_i \ne 0) \le u \log_2 (2/u)$, by @eq:dsc-box-tail with $k = 1$.
3. The term $\lvert k \rvert$ adds $\sum_{k \ge 1} \bigl( \mathbb{P}(B_i \ge k) + \mathbb{P}(B_i \le -k) \bigr)$. For $k \ge 2$ we have $(2k - 1)^2 - 1 = 4k(k - 1) \ge 8(k - 1)$, so the term $k$ of this sum is at most $u e^{-4(k-1) \lambda^2} \le u e^{-16(k-1)}$. The sum is at most $u (1 + 2 e^{-16}) \le 1.000001 u$.

Together, with $\log_2 (2/u) = \lambda^2/(2 \ln 2)$,
$$ \mathbb{E} \left[ \log_2 \frac{1}{w(B_i)} \right] \le u \left( \log_2 \frac{2}{u} + 3 \right) = e^{-\lambda^2/2} \left( \frac{\lambda^2}{\ln 2} + 6 \right) . $$
By @eq:dsc-partial-condition the sum over the $m$ sets is at most $n/5 = cn/2$ with $c = 2/5$. By @prop:dsc-box-count some box $b$ holds at least $2^{0.6 n - 1}$ colorings.

Let $\chi_1$ be a coloring in this box. For $n \ge 8$ we have $0.6 n - 1 > 0.469 n$. So by @prop:dsc-binomial-sum with $\alpha = 1/10$, the box has more colorings than the ball of the colorings at distance at most $n/10$ from $\chi_1$. So some $\chi_2$ in the box has $d_H(\chi_1, \chi_2) > n/10$. For $2 \le n \le 7$ the box holds at least $2^{0.2} > 1$ colorings, so it has a second coloring $\chi_2$, and $d_H(\chi_1, \chi_2) \ge 1 > n/10$. In both cases $y = (\chi_1 - \chi_2)/2$ colors more than $n/10$ points, and $\lvert y(S_i) \rvert < \Delta$ for each $i$ by the remark after @eq:dsc-box.
:::

The condition @eq:dsc-partial-condition asks that $m e^{-\lambda^2/2}$ be a small multiple of $n$. So when $m$ is much larger than $n$, the number $\lambda$ must be of order $\sqrt{\ln(m/n)}$. For $m \ge n$ a convenient choice gives the next theorem.

::: theorem thm:dsc-partial-coloring (Partial colorings) {lean="none: rests on lem:dsc-partial-general"}
Let $m \ge n \ge 1$, and let $\mathcal{S}$ be a system of $m$ sets on a set $X$ of $n$ points. Then $X$ has a partial coloring $y$ with at least $n/10$ colored points and
$$ \lvert y(S_i) \rvert < 4 \sqrt{n \ln(2m/n)} \quad \text{for each } i . $$ {#eq:dsc-partial-bound}
:::

::: proof
Let $x = 2m/n \ge 2$ and $\lambda = 4 \sqrt{\ln x}$. Then $\lambda^2 = 16 \ln x \ge 16 \ln 2 > 11$, so $\lambda > 3$. Also $e^{-\lambda^2/2} = x^{-8}$ and $m = xn/2$. So the left side of @eq:dsc-partial-condition is
$$ \frac{n}{2} \, g(x) , \qquad g(x) = x^{-7} \left( 16 \log_2 x + 6 \right) . $$
The derivative of $g$ is $x^{-8} (16/\ln 2 - 7 (16 \log_2 x + 6))$. For $x \ge 2$ the second term is at least $154$ and $16/\ln 2 < 24$, so $g$ is decreasing. Thus $g(x) \le g(2) = 22/128 < 0.172$, and the left side is less than $0.086 n \le n/5$. @lem:dsc-partial-general gives $y$, with $\lambda \sqrt{n} = 4 \sqrt{n \ln(2m/n)}$.
:::

For $m = n$ the bound @eq:dsc-partial-bound is $4 \sqrt{\ln 2} \sqrt{n} < 3.34 \sqrt{n}$. So a tenth of the points get colors with every sum of order $\sqrt{n}$, while a full random coloring has sums of order $\sqrt{n \ln n}$.

## The search as a program

For small $n$ we can follow the proof with all $2^n$ colorings.

::: algorithm alg:dsc-partial-search (Exhaustive partial coloring)
1. for each of the $2^n$ colorings $\chi$, compute its box $B(\chi)$ by @eq:dsc-box
2. take a box with the most colorings, and its first coloring $\chi_1$
3. take a coloring $\chi_2$ of this box with the largest Hamming distance from $\chi_1$
4. return $y = (\chi_1 - \chi_2)/2$
:::

The largest box holds at least as many colorings as the box of @prop:dsc-box-count. So for $n \ge 2$ and under the hypothesis of @lem:dsc-partial-general, the algorithm returns a partial coloring with the properties of the lemma. The function `PartialSearch` in `examples/D4/discrepancy` follows the steps for $n \le 20$. It codes a coloring as an integer whose bit $j$ is 1 when point $j$ has color $+1$.

```go file=examples/D4/discrepancy/discrepancy.go region=partial
for c := uint32(0); c < 1<<s.N; c++ {
    x := coloring(c, s.N)
    b := make([]byte, 0, 4*len(s.Sets))
    for _, set := range s.Sets {
        v := int32(math.Floor(float64(SetSum(set, x))/(2*delta) + 0.5))
        b = append(b, byte(v), byte(v>>8), byte(v>>16), byte(v>>24))
    }
    k := key(b)
    boxes[k] = append(boxes[k], c)
    if len(boxes[k]) > len(boxes[bigK]) {
        bigK = k
    }
}
box := boxes[bigK]
c1, c2 := box[0], box[0]
for _, c := range box {
    if dist(c, c1) > dist(c2, c1) {
        c2 = c
    }
}
```

The test takes five random systems of 16 sets on 16 points, with $\Delta = 4 \sqrt{16 \ln 2} = 13.3$, $\Delta = 3$ and $\Delta = 1.5$. It checks that $y$ has entries in $\{-1, 0, 1\}$ and that every $\lvert y(S_i) \rvert < \Delta$. For the first $\Delta$, the hypothesis of @thm:dsc-partial-coloring holds, and the test checks that $y$ colors at least 2 points.

## Entropy

Take the weights $w_i$ equal to the laws of the $B_i$. Then the left side of @eq:dsc-box-condition is the sum of the entropies of the $B_i$ in information theory, and $h(\alpha)$ is the entropy of a biased coin. The usual proof of the lemma uses entropy, and @prop:dsc-box-count replaces it with Markov's inequality and a count.

::: check chk:dsc-partial
1. Let $\chi_1 = (1, 1, -1, -1)$ and $\chi_2 = (1, -1, 1, -1)$. Find $y = (\chi_1 - \chi_2)/2$, the number of its colored points, and $y(\{1, 2, 3\})$.
2. In @fig:dsc-boxes, in which box lies a coloring with $\chi(S_1) = 4$ and $\chi(S_2) = -3$? Find such a coloring.
3. For $n = 100$ and $m = 1000$, compute the bound @eq:dsc-partial-bound and compare it with the bound of @thm:dsc-random.
:::
