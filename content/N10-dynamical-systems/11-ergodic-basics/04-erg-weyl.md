---
title: Equidistribution
---

Take $x = 0$ in @thm:erg-rotation. The points $n\alpha \bmod 1$ fill the circle evenly, as @fig:erg-rotation shows for the golden $\alpha$. Ten points cut it into arcs of the three lengths $0.0557$, $0.0902$ and $0.1459$, and the largest is the sum of the other two. Two hundred points leave arcs of $0.0031$, $0.0050$ and $0.0081$. No arc is much longer than the others, and each arc of the circle gets its share of points.

::: figure fig:erg-rotation {fig=n10-erg-rotation panels=2 width=1.0}
The points $k\alpha \bmod 1$, $\alpha = \frac{\sqrt5 - 1}{2}$, on the circle. (a)~$k = 0, \ldots, 9$, labelled by $k$; the arcs between neighbours have the three lengths $0.0557$, $0.0902$ and $0.1459$. (b)~$k = 0, \ldots, 199$; the arcs have the lengths $0.0031$, $0.0050$ and $0.0081$.
:::

::: definition def:erg-equidistributed (Equidistributed sequence)
A sequence $x_1, x_2, \ldots$ in $[0, 1)$ is **equidistributed** when for all $0 \le a < b \le 1$
$$ \frac{\#\{ n \le N : a \le x_n < b \}}{N} \to b - a \qquad (N \to \infty) . $$
A real sequence is equidistributed modulo $1$ when its fractional parts are.
:::

::: theorem thm:erg-weyl (Weyl's criterion)
For a sequence $x_1, x_2, \ldots$ in $[0, 1)$ the following are equivalent.
1. The sequence is equidistributed.
2. $\frac1N \sum_{n=1}^N \varphi(x_n) \to \int_0^1 \varphi \, dx$ for every $\varphi \in C(\mathbb{S})$.
3. $\frac1N \sum_{n=1}^N e^{2\pi i k x_n} \to 0$ for every integer $k \ne 0$.
:::

::: proof
(1) implies (2). By @thm:heine-cantor, $\varphi$ is uniformly continuous on $[0, 1]$. Given $\varepsilon > 0$ choose $m$ with $|\varphi(x) - \varphi(y)| < \varepsilon$ when $|x - y| \le 1/m$. The step function $g$ equal to $\varphi(j/m)$ on $[j/m, (j+1)/m)$ satisfies $|\varphi - g| < \varepsilon$. By (1) and linearity, the averages of $g$ along the sequence tend to $\int_0^1 g \, dx$, which is within $\varepsilon$ of $\int_0^1 \varphi \, dx$. So the averages of $\varphi$ end within $2\varepsilon$ of $\int_0^1 \varphi \, dx$.

(2) implies (3). Apply (2) to $\cos 2\pi k x$ and $\sin 2\pi k x$, whose integrals are $0$.

(3) implies (1). By (3) and linearity, (2) holds for every trigonometric polynomial. The density argument of @thm:erg-rotation extends it to every $\varphi \in C(\mathbb{S})$. Now fix $0 \le a < b \le 1$ and $\delta > 0$. On the circle there are continuous $g^- \le \mathbf{1}_{[a, b)} \le g^+$, linear on short arcs, as follows. Let $g^+ = 1$ on $[a, b]$ and $0$ at distance $\ge \delta$ from it. Let $g^- = 1$ on $[a + \delta, b - \delta]$ and $0$ off $(a, b)$. Take $g^- = 0$ when $b - a \le 2\delta$. Then $\int g^+ \le b - a + \delta$ and $\int g^- \ge b - a - 2\delta$. The counting ratio of (1) lies between the averages of $g^-$ and of $g^+$, so its limits lie in $[b - a - 2\delta, b - a + \delta]$, for every $\delta$.
:::

By @eq:erg-rotation-sum the sums in (3) for $x_n = n\alpha$ are at most $1/(N |\sin \pi k \alpha|)$ in absolute value. So $n\alpha$ is equidistributed modulo $1$ for every irrational $\alpha$, the theorem of Bohl, Sierpiński and Weyl. For rational $\alpha = p/q$ it is not: all the points lie in $\{0, \frac1q, \ldots, \frac{q-1}q\}$.

How evenly does a finite sequence fill $[0, 1)$? The star discrepancy of $x_1, \ldots, x_N$ is
$$ D_N^* = \sup_{0 < t \le 1} \Bigl| \frac{\#\{ n \le N : x_n < t \}}{N} - t \Bigr| . $$ {#eq:erg-discrepancy}
A sequence is equidistributed exactly when $D_N^* \to 0$. The counting function is monotone in $t$, so it suffices to control $t = j/m$ for a fixed $m$, at the cost $1/m$. Sorting computes $D_N^*$. Let $x_{(1)} \le \cdots \le x_{(N)}$ be the sorted points. Between two of them the count is constant and $t$ grows, so the supremum is approached at the points themselves:
$$ D_N^* = \max_{1 \le i \le N} \max\Bigl( \frac iN - x_{(i)} , \ x_{(i)} - \frac{i - 1}N \Bigr) . $$ {#eq:erg-sorted}
Each inner maximum is at least $\frac1{2N}$, so $D_N^* \ge \frac1{2N}$ always, with equality for the midpoints $x_{(i)} = \frac{2i - 1}{2N}$.

::: algorithm alg:erg-discrepancy (Star discrepancy by sorting)
1. input: points $x_1, \ldots, x_N$ in $[0, 1)$
2. sort them into $x_{(1)} \le \cdots \le x_{(N)}$
3. $D \leftarrow 0$; for $i = 1, \ldots, N$: $D \leftarrow \max\bigl(D, \frac iN - x_{(i)}, x_{(i)} - \frac{i-1}N\bigr)$
4. return $D$
:::

The function `Discrepancy` of the package `ergodic` follows the algorithm, in $O(N \log N)$ steps.

```go file=examples/N10/ergodic/ergodic.go region=discrepancy
s := append([]float64(nil), xs...)
sort.Float64s(s)
n := float64(len(s))
d := 0.0
for i, x := range s { // x is x_(i+1)
    d = math.Max(d, math.Max(float64(i+1)/n-x, x-float64(i)/n))
}
return d
```

A long gap forces a large discrepancy. If no point lies in an arc of length $g$ between $x_{(i)}$ and $x_{(i+1)}$, the difference in @eq:erg-discrepancy changes by $g$ across the arc, so it is at least $g/2$ at one end. The arc through $0$ gives the same bound, since $D_N^* \ge \max(x_{(1)}, 1 - x_{(N)})$. So $D_N^* \ge g_{\max}/2$. By the three distance theorem (@prop:rotn-three-distance), the points $k\alpha$, $k = 0, \ldots, N - 1$, cut the circle into arcs of at most three lengths. The tests take the golden $\alpha$ and every $N \le 3000$. They check that the arcs have at most three lengths, that the largest is the sum of the others when there are three, and that $D_N^* \ge g_{\max}/2$. They also check @eq:erg-sorted against a direct evaluation of the supremum, for $\alpha = \sqrt2$ and $N$ up to $300$.

For the golden $\alpha$ and $k = 0, \ldots, N - 1$ the code gives $D_N^* = 0.10983$, $0.020776$, $0.0013475$, $0.00029076$ and $0.000026133$ at $N = 10, 10^2, \ldots, 10^5$. The ratio $N D_N^* / \log N$ stays between $0.19$ and $0.48$. For $\alpha = \sqrt2$ and $N = 10^5$ it is $0.000028207$. @fig:erg-weyl starts at $n = 1$ instead of $0$, which gives $3.01 \times 10^{-5}$ for the golden $\alpha$ at $N = 10^5$. A bound $D_N^* \le C \log N / N$ holds for every $\alpha$ whose continued fraction has bounded partial quotients [@kuipers1974, Chapter 2].

::: figure fig:erg-weyl {fig=n10-erg-weyl panels=1 width=1.0}
The star discrepancy $D_N^*$ of $x_1, \ldots, x_N$ against $N$ on logarithmic axes. The sequences are $n\alpha$ and $n^2\alpha$ modulo $1$ with $\alpha = \frac{\sqrt5 - 1}2$, and the fractional parts of $\sqrt n$. The dashed lines are $1/N$ and $1/\sqrt N$. At $N = 10^5$ the three values are $3.01 \times 10^{-5}$, $0.0016006$ and $0.00316$.
:::

@fig:erg-weyl compares three sequences. The sequence $n^2 \alpha$ is equidistributed modulo $1$ for irrational $\alpha$, and we sketch the reason. Van der Corput's inequality bounds $|\frac1N \sum_{n \le N} u_n|^2$, for $|u_n| \le 1$, by averages over $h \le H$ of $\frac1N \sum_n u_{n+h} \overline{u_n}$, plus a term of order $1/H$. With $u_n = e^{2\pi i k n^2 \alpha}$ the products are $e^{2\pi i k (2hn\alpha + h^2 \alpha)}$, a linear sequence in $n$. Their averages tend to $0$ by the case of $n\alpha$, and (3) of @thm:erg-weyl follows. The details are in [@kuipers1974, Chapter 1].

The fractional parts of $\sqrt n$ are equidistributed too, by a count between consecutive squares (@exr:erg-sqrt-n). In @fig:erg-weyl their discrepancy falls like $1/\sqrt N$, with $\sqrt N D_N^*$ between $0.8$ and $1.1$, far slower than for $n\alpha$. The values of $\sqrt n - m$ for $m^2 \le n < (m + 1)^2$ sweep $[0, 1)$ once, nearly evenly. A block that is half swept puts about $\sqrt N/2$ extra points into $[0, \frac12)$, out of about $N$, so the discrepancy is of order $1/\sqrt N$. Equidistribution says nothing about the rate.

::: check chk:erg-weyl
1. Compute $D_3^*$ for the points $0$, $\frac13$, $\frac23$ by @eq:erg-sorted.
2. Is the sequence $x_n = \frac1n$ equidistributed? Check condition 3 of @thm:erg-weyl.
3. Why does @eq:erg-sorted not need the points to be distinct?
:::
