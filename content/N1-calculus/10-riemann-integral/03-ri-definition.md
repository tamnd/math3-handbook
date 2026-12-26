---
title: The integral and Riemann's criterion
---

By @lem:ri-lower-upper each upper sum is an upper bound of the set of all lower sums. This set is not empty, so by completeness it has a supremum, and the supremum is at most each upper sum. In the same way the set of all upper sums has an infimum.

::: definition def:ri-lower-upper-integral (Lower and upper integral)
Let $f$ be bounded on $[a, b]$. The **lower integral** and the **upper integral** of $f$ on $[a, b]$ are
$$ \begin{gathered} L(f) = \sup \{ L(f, P) : P \text{ a partition of } [a, b] \} , \\ U(f) = \inf \{ U(f, P) : P \text{ a partition of } [a, b] \} . \end{gathered} $$
:::

::: lean def:ri-lower-upper-integral
:::

::: proposition prop:ri-lower-le-upper (The lower integral is at most the upper integral)
For each bounded function $f$ on $[a, b]$, and for each partition $P$,
$$ L(f, P) \le L(f) \le U(f) \le U(f, P) . $$
:::

::: proof
The outer inequalities hold by the definitions of a supremum and an infimum. Fix a partition $Q$. By @lem:ri-lower-upper, $U(f, Q)$ is an upper bound of all lower sums, so $L(f) \le U(f, Q)$, since $L(f)$ is the least upper bound. This holds for each $Q$, so $L(f)$ is a lower bound of all upper sums, and $L(f) \le U(f)$, since $U(f)$ is the greatest lower bound.
:::

::: lean prop:ri-lower-le-upper
:::

The area that we want lies between all lower sums and all upper sums, so it lies in $[L(f), U(f)]$. If this interval is one point, that point is the only candidate.

::: definition def:riemann-integrable (Riemann integrable)
A bounded function $f$ on $[a, b]$ is **Riemann integrable** on $[a, b]$ when $L(f) = U(f)$. We say also that $f$ is integrable.
:::

::: lean def:riemann-integrable
:::

::: definition def:riemann-integral (Riemann integral)
If $f$ is integrable on $[a, b]$, the common value $L(f) = U(f)$ is the **Riemann integral** of $f$ over $[a, b]$, or the integral of $f$ from $a$ to $b$. We write it
$$ \int_a^b f \qquad\text{or}\qquad \int_a^b f(x) \, dx . $$
:::

::: lean def:riemann-integral
:::

In the second form, $x$ is a dummy variable, as the index of a sum: $\int_a^b f(x)\,dx$, $\int_a^b f(t)\,dt$ and $\int_a^b f(u)\,du$ are the same number. The symbol $dx$ names the variable, and the sign $\int$ is a long S, for "sum". Leibniz chose both in 1675, as a reminder of a sum of terms $f(x) \cdot \Delta x$.

Only bounded functions have lower and upper sums, so only bounded functions are Riemann integrable. @sec:ri-not-integrable returns to this point.

::: example ex:ri-constant (A constant function)
Let $f(x) = c$ on $[a, b]$. For each partition, $m_k = M_k = c$, so $L(f, P) = U(f, P) = c \sum \Delta x_k = c(b - a)$. Hence $L(f) = U(f) = c(b - a)$, and
$$ \int_a^b c \, dx = c(b - a) . $$
This is the area of a rectangle, as fact 1 of @sec:ri-area asks.
:::

::: example ex:ri-x-squared (The integral of $x^2$ on $[0, 1]$)
Let $P_n$ be the partition of $[0, 1]$ into $n$ equal pieces. By @ex:ri-squares, $L(f, P_n) = L_n$ and $U(f, P_n) = U_n$, with $U_n - L_n = \tfrac1n$. By @prop:ri-lower-le-upper,
$$ L_n \le L(f) \le U(f) \le U_n , $$
so $0 \le U(f) - L(f) \le \tfrac1n$ for each $n$. By @cor:reals-one-over-n, $U(f) = L(f)$, and $x^2$ is integrable on $[0, 1]$. The integral lies in $[L_n, U_n]$ for each $n$, and so does $\tfrac13$, so the integral is $\tfrac13$ by the argument of @sec:ri-area:
$$ \int_0^1 x^2 \, dx = \frac13 . $$
:::

The example never computed $L(f)$ or $U(f)$ as a supremum or an infimum over all partitions. It used a sequence of partitions for which the gap $U - L$ tends to 0. The next theorem shows that this is always enough.

::: theorem thm:riemann-criterion (Riemann's criterion)
A bounded function $f$ on $[a, b]$ is integrable if and only if for each $\varepsilon > 0$ there is a partition $P$ of $[a, b]$ with
$$ U(f, P) - L(f, P) < \varepsilon . $$
:::

::: proof
Suppose that $f$ is integrable, with integral $I = L(f) = U(f)$, and let $\varepsilon > 0$. Since $I - \varepsilon/2$ is less than the supremum $L(f)$, it is not an upper bound of the lower sums (@prop:reals-sup-approx), so there is a partition $P_1$ with $L(f, P_1) > I - \varepsilon/2$. In the same way there is a partition $P_2$ with $U(f, P_2) < I + \varepsilon/2$. Let $P = P_1 \cup P_2$. By @lem:ri-refinement,
$$ I - \frac{\varepsilon}{2} < L(f, P_1) \le L(f, P) \le U(f, P) \le U(f, P_2) < I + \frac{\varepsilon}{2} , $$
so $U(f, P) - L(f, P) < \varepsilon$.

Conversely, suppose that for each $\varepsilon > 0$ there is such a partition $P$. By @prop:ri-lower-le-upper,
$$ 0 \le U(f) - L(f) \le U(f, P) - L(f, P) < \varepsilon . $$
So the number $U(f) - L(f) \ge 0$ is less than each positive number, and it is 0. Hence $f$ is integrable.
:::

::: lean thm:riemann-criterion
:::

The criterion replaces two numbers that are hard to compute, $L(f)$ and $U(f)$, by one partition. To prove that $f$ is integrable, we look for a partition with a small gap. @fig:ri-riemann-criterion shows the gaps for $x^2$: the light strips have the total area $U - L$, and they get thinner as $n$ grows.

::: figure fig:ri-riemann-criterion {fig=n1-riemann-criterion width=1}
The function $x^2$ on $[0, 1]$ with $n = 4$, 8 and 16 equal pieces. The dark rectangles make the lower sum, and the light strips between the lower and the upper rectangles make the gap $U - L$. The strips stack into a column of width $\tfrac1n$ and height 1, so the gap is $\tfrac1n$.
:::

The proof of the criterion gives more: if $U(f, P) - L(f, P) < \varepsilon$, then both $L(f, P)$ and $U(f, P)$ are within $\varepsilon$ of the integral, since all three numbers lie in $[L(f, P), U(f, P)]$. With a sequence of partitions this becomes a method of computation.

::: corollary cor:ri-sequence-of-partitions (Integrals as limits of sums)
Let $f$ be bounded on $[a, b]$, and let $(P_n)$ be a sequence of partitions with $U(f, P_n) - L(f, P_n) \to 0$. Then $f$ is integrable, and
$$ \int_a^b f = \lim_{n \to \infty} L(f, P_n) = \lim_{n \to \infty} U(f, P_n) . $$
:::

::: proof
For $\varepsilon > 0$ some $P_n$ has a gap less than $\varepsilon$, so $f$ is integrable by @thm:riemann-criterion. Let $I$ be the integral. Then $L(f, P_n) \le I \le U(f, P_n)$, so $0 \le I - L(f, P_n) \le U(f, P_n) - L(f, P_n) \to 0$, and $L(f, P_n) \to I$ by @thm:squeeze. The upper sums follow in the same way.
:::

::: lean cor:ri-sequence-of-partitions
:::

The Go program below computes the two sums of an increasing function for $n$ equal pieces, in exact rational arithmetic with `math/big`. For an increasing function the infimum on a piece is the value at the left end and the supremum is the value at the right end, so no supremum needs to be searched for.

```go file=examples/N1/riemann/riemann.go region=sums
h := new(big.Rat).Sub(b, a)
h.Quo(h, big.NewRat(int64(n), 1)) // the width of each piece
lower, upper = new(big.Rat), new(big.Rat)
for k := 1; k <= n; k++ {
    lower.Add(lower, f(point(a, b, n, k-1))) // m_k = f(x_{k-1})
    upper.Add(upper, f(point(a, b, n, k)))   // M_k = f(x_k)
}
lower.Mul(lower, h)
upper.Mul(upper, h)
return lower, upper
```

For $x^2$ on $[0, 1]$ it gives the exact fractions of @ex:ri-squares. With $n = 10$, $L = \tfrac{57}{200} = 0.285$ and $U = \tfrac{77}{200} = 0.385$. With $n = 1000$, $L = 0.3328335$ and $U = 0.3338335$. The gap is $\tfrac1n$ for each $n$, and the tests check this for $n \le 60$. The gap shrinks slowly: three more correct digits cost a thousand times more pieces. Chapter 13 finds faster methods.

::: check chk:ri-definition
1. Why is a function that is unbounded on $[a, b]$ not Riemann integrable under @def:riemann-integrable?
2. Suppose that $U(f, P) - L(f, P) < 0.01$ and $L(f, P) = 2.37$. What can you say about $\int_a^b f$?
3. Use @cor:ri-sequence-of-partitions with equal pieces to find $\int_0^1 x \, dx$. Use $1 + 2 + \dots + m = m(m + 1)/2$.
:::
