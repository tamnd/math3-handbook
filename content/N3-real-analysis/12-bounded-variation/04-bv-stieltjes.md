---
title: The Riemann-Stieltjes integral
---

A Riemann sum weights the value $f(t_i)$ with the length $x_i - x_{i-1}$ of its piece. Thomas Stieltjes weighted it with the mass $\alpha(x_i) - \alpha(x_{i-1})$ that a distribution of mass on the line puts in the piece, where $\alpha(x)$ is the mass to the left of $x$. The same idea covers sums, ordinary integrals and mixtures of the two.

## Sums and integrals

::: definition def:bv-rs-sum (Riemann-Stieltjes sum)
Let $f, \alpha \colon [a, b] \to \mathbb{R}$, and let $P = \{x_0, \dots, x_m\}$ be a partition of $[a, b]$ with tags $t_i \in [x_{i-1}, x_i]$, as in @def:riemann-sum. The **Riemann-Stieltjes sum** of $f$ with respect to $\alpha$ is
$$ S(f, \alpha, P, t) = \sum_{i = 1}^{m} f(t_i) \, \big( \alpha(x_i) - \alpha(x_{i-1}) \big) . $$
The function $\alpha$ is the **integrator**. We write $\Delta \alpha_i = \alpha(x_i) - \alpha(x_{i-1})$.
:::

::: lean def:bv-rs-sum
:::

::: definition def:bv-rs-integral (Riemann-Stieltjes integral)
The function $f$ is Riemann-Stieltjes integrable with respect to $\alpha$ on $[a, b]$ when there is a number $I$ with this property: for each $\varepsilon > 0$ there is $\delta > 0$ such that
$$ |S(f, \alpha, P, t) - I| < \varepsilon $$
for each partition $P$ with $\operatorname{mesh}(P) < \delta$ (@def:mesh) and each choice of tags. The number $I$ is the **Riemann-Stieltjes integral** $\int_a^b f \, d\alpha$.
:::

::: lean def:bv-rs-integral
:::

The limit is unique, as for sequences. For $\alpha(x) = x$ the sums are the Riemann sums, and by @thm:riemann-sums-converge the integral is the Riemann integral of N1. The sums are linear in $f$ and in $\alpha$. So if $\int f \, d\alpha$ and $\int g \, d\alpha$ exist, then $\int (f + g) \, d\alpha$ exists and is their sum, and the same holds for constant multiples and for sums of integrators. A constant integrator gives the integral $0$.

Some books, among them [@rudin1976, Chapter 6], let the partitions become finer by refinement instead of by the mesh. The two definitions give the same integral when $f$ is continuous, which is the main case of this chapter. They differ when $f$ and $\alpha$ jump at the same point (@exr:bv-common-discontinuity).

## Step integrators

If $\alpha$ is constant on an interval, the pieces inside that interval contribute nothing. Only the places where $\alpha$ changes count. For a step function $\alpha$ these are its jumps, and the integral becomes a finite sum (@fig:bv-rs-sum).

::: figure fig:bv-rs-sum {fig=n3-bv-rs-sum width=0.9}
A Riemann-Stieltjes sum of $f(x) = 1 + x^2/4$ with the integrator $\alpha(x) = \lfloor x \rfloor$ on $[0, 3.5]$, for a partition of mesh $0.25$ with midpoint tags. (a) The graph of $f$ and the tags; only the three pieces that end at a jump of $\alpha$ have $\Delta\alpha_i \ne 0$. (b) The integrator, with jumps $1$ at $1$, $2$ and $3$. The sum is $f(0.875) + f(1.875) + f(2.875) = 6.14$, close to the integral $f(1) + f(2) + f(3) = 6.5$.
:::

::: proposition prop:bv-step-integrator (Step integrators)
Let $a = c_0 < c_1 < \dots < c_k = b$, and let $\alpha$ be constant on each open interval $(c_{j-1}, c_j)$. Let $f$ be bounded on $[a, b]$ and continuous at each $c_j$. Then
$$ \int_a^b f \, d\alpha = \sum_{j = 0}^{k} f(c_j) \, \big( \alpha(c_j^+) - \alpha(c_j^-) \big) , $$ {#eq:bv-step-integrator}
with the conventions $\alpha(a^-) = \alpha(a)$ and $\alpha(b^+) = \alpha(b)$.
:::

::: proof
Write $J_j = \alpha(c_j^+) - \alpha(c_j^-)$ and $V = \sum_j \big( |\alpha(c_j) - \alpha(c_j^-)| + |\alpha(c_j^+) - \alpha(c_j)| \big)$. Let $\varepsilon > 0$, and choose $\delta > 0$ smaller than half of each gap $c_j - c_{j-1}$, with $|f(t) - f(c_j)| < \varepsilon$ for $|t - c_j| < 2\delta$ and each $j$. Let $P$ have mesh less than $\delta$. A piece $[x_{i-1}, x_i]$ that contains no $c_j$ lies inside some $(c_{j-1}, c_j)$, so $\Delta \alpha_i = 0$. Each other piece contains exactly one $c_j$, since the gaps exceed $2\delta$. The pieces that contain $c_j$ are one or two neighbours, and their union is an interval $[u, w]$ with $u < c_j < w$, except that $u = a$ for $c_0$ and $w = b$ for $c_k$. Since $\alpha$ is constant on $(c_{j-1}, c_j)$ and on $(c_j, c_{j+1})$, the sum of their $\Delta \alpha_i$ is $\alpha(w) - \alpha(u) = J_j$. Their tags lie within $\delta$ of $c_j$. So
$$ \Big| S(f, \alpha, P, t) - \sum_{j} f(c_j) J_j \Big| \le \sum_j \sum_{[x_{i-1}, x_i] \ni c_j} |f(t_i) - f(c_j)| \, |\Delta \alpha_i| \le \varepsilon V . $$
Here $\sum |\Delta \alpha_i|$ over the pieces at $c_j$ is at most the term of $V$ for $c_j$, since these pieces change $\alpha$ only at $c_j$.
:::

For example, $\lfloor x \rfloor$ jumps by $1$ at each integer, so for each continuous $f$
$$ \int_0^N f(x) \, d\lfloor x \rfloor = \sum_{n = 1}^{N} f(n) . $$ {#eq:bv-floor-sum}
A sum is a Riemann-Stieltjes integral, and @sec:bv-uses uses this to turn sums into integrals.

## Smooth integrators

::: proposition prop:bv-smooth-integrator (Smooth integrators)
Let $\alpha$ have a continuous derivative on $[a, b]$, and let $f$ be Riemann integrable on $[a, b]$. Then $\int_a^b f \, d\alpha$ exists, and
$$ \int_a^b f \, d\alpha = \int_a^b f(x) \, \alpha'(x) \, dx . $$ {#eq:bv-smooth-integrator}
:::

::: proof
Let $|f| \le B$. By the mean value theorem, $\Delta \alpha_i = \alpha'(s_i) \Delta x_i$ for some $s_i \in (x_{i-1}, x_i)$. So
$$ \Big| S(f, \alpha, P, t) - \sum_{i} f(t_i) \alpha'(t_i) \Delta x_i \Big| \le B \sum_i |\alpha'(s_i) - \alpha'(t_i)| \, \Delta x_i \le B \, \omega(\operatorname{mesh}(P)) (b - a) , $$
where $\omega(\delta)$ is the supremum of $|\alpha'(u) - \alpha'(v)|$ over $|u - v| \le \delta$. It tends to $0$ with $\delta$, since $\alpha'$ is uniformly continuous. The product $f \alpha'$ is integrable (@exr:ri-product), and the second sum is its Riemann sum, which tends to $\int_a^b f \alpha'$ by @thm:riemann-sums-converge.
:::

For example, $\int_0^1 x \, d(x^2) = \int_0^1 2 x^2 \, dx = \frac23$. An integrator that is the sum of a step function and a smooth function gives the sum of the two answers, by the linearity in $\alpha$.

## Upper and lower sums

For an increasing integrator the weights $\Delta \alpha_i$ are nonnegative, and the method of Darboux from N1 works. Let $f$ be bounded, and let $M_i$ and $m_i$ be the supremum and the infimum of $f$ on $[x_{i-1}, x_i]$. The upper and lower sums are
$$ U(f, \alpha, P) = \sum_i M_i \, \Delta \alpha_i , \qquad L(f, \alpha, P) = \sum_i m_i \, \Delta \alpha_i . $$
For each choice of tags, $L(f, \alpha, P) \le S(f, \alpha, P, t) \le U(f, \alpha, P)$.

::: lemma lem:bv-darboux (Refinement for an increasing integrator)
Let $\alpha$ be increasing, and let $Q$ be a refinement of $P$. Then
$$ L(f, \alpha, P) \le L(f, \alpha, Q) \le U(f, \alpha, Q) \le U(f, \alpha, P) . $$
So $L(f, \alpha, P_1) \le U(f, \alpha, P_2)$ for any two partitions $P_1$ and $P_2$.
:::

::: proof
The proof of @lem:ri-refinement applies with $\Delta x_i$ replaced by $\Delta \alpha_i \ge 0$. If one point $y$ splits $[x_{i-1}, x_i]$, then $M_i \Delta \alpha_i = M_i (\alpha(y) - \alpha(x_{i-1})) + M_i (\alpha(x_i) - \alpha(y))$, and the suprema on the two halves are at most $M_i$. For the last claim, compare both sums with those of $P_1 \cup P_2$.
:::

::: proposition prop:bv-darboux-criterion (A criterion for existence)
Let $\alpha$ be increasing and $f$ bounded on $[a, b]$. If $U(f, \alpha, P) - L(f, \alpha, P) \to 0$ as $\operatorname{mesh}(P) \to 0$, then $\int_a^b f \, d\alpha$ exists, and
$$ |S(f, \alpha, P, t) - \textstyle\int_a^b f \, d\alpha| \le U(f, \alpha, P) - L(f, \alpha, P) $$
for each tagged partition.
:::

::: proof
By @lem:bv-darboux, the supremum $I$ of the lower sums is at most each upper sum. So $I$ and $S(f, \alpha, P, t)$ both lie in $[L(f, \alpha, P), U(f, \alpha, P)]$, and their distance is at most the length of this interval, which tends to $0$ with the mesh.
:::

## Computing the sums

::: algorithm alg:bv-rs-sum (A Riemann-Stieltjes sum)
1. given $f$, $\alpha$, a partition $x_0 < \dots < x_m$ and tags $t_1, \dots, t_m$
2. set $S = 0$ and $A = \alpha(x_0)$
3. for $i = 1, \dots, m$
4. | set $A' = \alpha(x_i)$
5. | set $S = S + f(t_i)(A' - A)$ and $A = A'$
6. return $S$
:::

The program `stieltjes` follows the algorithm, with a check that each tag lies in its piece. Steps 2 to 5 are these lines.

```go file=examples/N3/stieltjes/stieltjes.go region=rs-sum
s := 0.0
prev := alpha(x[0])
for i, ti := range t {
    if ti < x[i] || ti > x[i+1] {
        return 0, ErrTags
    }
    cur := alpha(x[i+1])
    s += f(ti) * (cur - prev)
    prev = cur
}
```

With $f(x) = x^2$ and $\alpha(x) = \lfloor x \rfloor$ on $[0, 3]$, @eq:bv-floor-sum gives $1 + 4 + 9 = 14$. The program, with $n$ equal pieces and midpoint tags, gives $13.94$ for $n = 300$ and $13.994$ for $n = 3000$. The tags miss each jump by half a piece of length $h = 3/n$, so the error is about $(1 + 2 + 3) h = 18/n$.

::: check chk:bv-stieltjes
1. Compute $\int_0^2 x \, d\alpha$ for $\alpha = 0$ on $[0, 1)$ and $\alpha = 1$ on $[1, 2]$.
2. Compute $\int_0^{\pi/2} \cos x \, d(\sin x)$.
3. Let $\alpha$ be increasing. Show that $\int_a^b 1 \, d\alpha = \alpha(b) - \alpha(a)$.
:::
