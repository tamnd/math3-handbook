---
title: Dirichlet's approximation theorem
---

The fraction $22/7 = 3.142857\ldots$ is close to $\pi = 3.141592\ldots$; the error is about $0.0013$. For a denominator $q$, the fractions $p/q$ are spaced $1/q$ apart, so some fraction with denominator $q$ is within $1/(2q)$ of any real number. For $q = 7$ this guarantees an error of at most $1/14 \approx 0.07$, and $22/7$ does fifty times better. Is this luck? The pigeonhole principle shows that for each real number some denominators always do much better than $1/(2q)$.

For a real number $\alpha$ and an integer $k$, write
$$ f_k = k\alpha - \lfloor k\alpha \rfloor $$
for the fractional part of $k\alpha$. It lies in $[0, 1)$, and $k\alpha - f_k = \lfloor k\alpha \rfloor$ is an integer.

::: theorem thm:dirichlet-approximation (Dirichlet's approximation theorem)
Let $\alpha$ be a real number and $n \ge 1$ an integer. Then there are integers $p$ and $q$ with $1 \le q \le n$ and
$$ \lvert q\alpha - p \rvert \le \frac{1}{n + 1} . $$ {#eq:pig-dirichlet}
:::

::: lean thm:dirichlet-approximation
:::

This is **Dirichlet's approximation theorem**. The proof puts $n + 2$ numbers into $n + 1$ boxes.

::: proof
Consider the $n + 2$ numbers
$$ 0 = f_0, \ f_1, \ f_2, \ \dots, \ f_n, \ 1 . $$
Each of them has the form $k\alpha - p_k$ for an integer $k$ with $0 \le k \le n$ and an integer $p_k$: the number $f_k$ is $k\alpha - \lfloor k\alpha \rfloor$, and $1 = 0 \cdot \alpha - (-1)$. All of them lie in $[0, 1]$. Cut $[0, 1]$ into the $n + 1$ boxes
$$ \Bigl[0, \frac{1}{n+1}\Bigr), \ \Bigl[\frac{1}{n+1}, \frac{2}{n+1}\Bigr), \ \dots, \ \Bigl[\frac{n}{n+1}, 1\Bigr] , $$
each of length $1/(n + 1)$. By @thm:pigeonhole two of the $n + 2$ numbers lie in one box, so their distance is at most $1/(n + 1)$.

The two numbers are not 0 and 1, since 0 is in the first box and 1 in the last, and these differ because $n \ge 1$. So the two numbers are $k\alpha - p_k$ and $l\alpha - p_l$ with $k \ne l$. Say $k > l$, and put $q = k - l$ and $p = p_k - p_l$. Then $1 \le q \le n$ and
$$ \lvert q\alpha - p \rvert = \bigl\lvert (k\alpha - p_k) - (l\alpha - p_l) \bigr\rvert \le \frac{1}{n + 1} . $$
:::

Divide @eq:pig-dirichlet by $q$: the fraction $p/q$ satisfies $\lvert \alpha - p/q \rvert \le 1/(q(n + 1))$. Since $q \le n < n + 1$, this is less than $1/q^2$. So the error is at most about the square of the spacing $1/q$, not the spacing itself.

For $\alpha = \pi$ and $n = 7$ the eight numbers $f_0, \dots, f_7$ are about $0, 0.14, 0.28, 0.42, 0.57, 0.71, 0.85, 0.99$. Together with 1 they are nine numbers in eight boxes of length $1/8$, and the two in one box are $f_7 \approx 0.991$ and $1$. Here $f_7 = 7\pi - 21$, so the proof gives $q = 7$, $p = 22$ and $\lvert 7\pi - 22 \rvert \approx 0.0088 \le 1/8$.

@fig:dirichlet-circle shows a second view of the proof. Bend $[0, 1]$ into a circle of length 1, so that 0 and 1 become one point. The $n + 1$ points $f_0, \dots, f_n$ cut the circle into $n + 1$ arcs with total length 1, so some arc has length at most $1/(n + 1)$ by @prop:pig-average. The two ends of that arc give the same $p$ and $q$ as before.

::: figure fig:dirichlet-circle {fig=d1-dirichlet-circle width=0.5}
The fractional parts $f_k$ of $k\pi$ for $k = 0, \dots, 7$, on a circle of length 1, clockwise from the top. The ticks cut the circle into eight arcs of length $1/8$. The points for $k = 0$ and $k = 7$ are the closest pair, at distance $\lvert 7\pi - 22 \rvert \approx 0.0088$.
:::

The proof also gives an algorithm: compute the numbers, put each into its box, and stop at the first box that is hit twice. The program in `examples/D1/lis` does this; its test checks the bound for several numbers $\alpha$ and all $n \le 300$, and finds $22/7$ for $\pi$ and $n = 10$.

```go file=examples/D1/lis/lis.go region=dirichlet
type point struct{ q, p int } // the number q*alpha - p in [0, 1]
box := make([]*point, n+1)
put := func(x float64, pt point) (int, int, bool) {
    b := min(int(x*float64(n+1)), n) // the box [b/(n+1), (b+1)/(n+1)), and 1 goes in the last box
    if old := box[b]; old != nil {
        dq, dp := pt.q-old.q, pt.p-old.p
        if dq < 0 {
            dq, dp = -dq, -dp
        }
        return dp, dq, true
    }
    box[b] = &pt
    return 0, 0, false
}
if p, q, ok := put(1, point{0, -1}); ok {
    return p, q
}
for k := 0; k <= n; k++ {
    fl := math.Floor(float64(k) * alpha)
    if p, q, ok := put(float64(k)*alpha-fl, point{k, int(fl)}); ok {
        return p, q
    }
}
panic("unreachable: n + 2 numbers in n + 1 boxes")
```

## Infinitely many good fractions

::: corollary cor:pig-dirichlet-infinite (Infinitely many good fractions)
Let $\alpha$ be an irrational number. Then there are infinitely many fractions $p/q$, with integers $p$ and $q \ge 1$, such that
$$ \Bigl\lvert \alpha - \frac{p}{q} \Bigr\rvert < \frac{1}{q^2} . $$
:::

::: proof
Suppose that only finitely many rational numbers $r_1, \dots, r_s$ have the property. Since $\alpha$ is irrational, $\alpha \ne r_i$ for each $i$, so the smallest distance $\delta = \min_i \lvert \alpha - r_i \rvert$ is positive. (If there are no $r_i$ at all, put $\delta = 1$.) Choose $n$ with $1/(n + 1) < \delta$. By @thm:dirichlet-approximation there are $p$ and $1 \le q \le n$ with $\lvert \alpha - p/q \rvert \le 1/(q(n+1)) < 1/q^2$, so $p/q$ has the property. But $\lvert \alpha - p/q \rvert \le 1/(n + 1) < \delta$, so $p/q$ is none of the $r_i$. This is a contradiction.
:::

::: lean cor:pig-dirichlet-infinite
:::

For a rational number $\alpha = a/b$ the corollary fails: only finitely many fractions satisfy the inequality, as @exr:pig-rational-dirichlet shows. So the corollary gives a test for irrationality, and number theory uses it in this way. Mathlib states @thm:dirichlet-approximation as `Real.exists_int_int_abs_mul_sub_le`.

::: check chk:pig-dirichlet
1. Take $\alpha = \sqrt{2}$ and $n = 5$. Compute $f_1, \dots, f_5$ to two places, and find $p$ and $q$ as in the proof.
2. Check that $\lvert \sqrt{2} - 7/5 \rvert < 1/25$ and $\lvert \sqrt{2} - 17/12 \rvert < 1/144$.
3. Why does the proof need the number 1 in the list, and not only $f_0, \dots, f_n$?
:::
