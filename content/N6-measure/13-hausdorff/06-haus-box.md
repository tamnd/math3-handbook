---
title: Box-counting dimension
---

The Hausdorff dimension takes the infimum over all covers, so a computer cannot find it from data. A simpler count uses one grid. For $\delta > 0$, the grid cubes of side $\delta$ in $\mathbb{R}^n$ are the sets $[k_1 \delta, (k_1 + 1)\delta) \times \dots \times [k_n \delta, (k_n + 1)\delta)$ with $k_1, \dots, k_n \in \mathbb{Z}$.

::: definition def:haus-box-dimension (Box-counting dimension)
Let $E \subseteq \mathbb{R}^n$ be nonempty and bounded, and let $N_\delta(E)$ be the number of grid cubes of side $\delta$ that meet $E$. The **lower and upper box-counting dimensions** of $E$ are
$$ \underline{\dim}_B E = \liminf_{\delta \to 0} \frac{\log N_\delta(E)}{\log(1/\delta)} , \qquad \overline{\dim}_B E = \limsup_{\delta \to 0} \frac{\log N_\delta(E)}{\log(1/\delta)} . $$
If they are equal, their common value is the box-counting dimension $\dim_B E$.
:::

So $N_\delta(E)$ grows roughly like $\delta^{-\dim_B E}$. It is enough to take $\delta = \rho^k$ for one $\rho \in (0, 1)$. Indeed, if $\delta' \le \delta$, a cube of side $\delta'$ meets at most $2^n$ cubes of side $\delta$, so $N_\delta(E) \le 2^n N_{\delta'}(E)$. For $\rho^{k+1} \le \delta < \rho^k$ this gives $2^{-n} N_{\rho^k}(E) \le N_\delta(E) \le 2^n N_{\rho^{k+1}}(E)$. Since $\log(1/\delta)/\log(\rho^{-k}) \to 1$, the factors $2^{\pm n}$ do not change the limits.

::: theorem thm:haus-box-compare (Hausdorff and box dimension)
For every nonempty bounded $E \subseteq \mathbb{R}^n$,
$$ \dim_H E \le \underline{\dim}_B E \le \overline{\dim}_B E \le n . $$
:::

::: proof
The $N_\delta(E)$ cubes cover $E$, and each has diameter $\sqrt n \, \delta$. So $\mathcal{H}^s_{\sqrt n \delta}(E) \le N_\delta(E) (\sqrt n \, \delta)^s$. Let $s > t > \underline{\dim}_B E$. There are $\delta_k \to 0$ with $N_{\delta_k}(E) \le \delta_k^{-t}$, and then $\mathcal{H}^s_{\sqrt n \delta_k}(E) \le n^{s/2} \delta_k^{s - t} \to 0$. So $\mathcal{H}^s(E) = 0$ and $\dim_H E \le s$. For the last inequality, if $E$ lies in a cube of side $R$, then $N_\delta(E) \le (R/\delta + 2)^n$.
:::

The first inequality can be strict. Each grid interval that meets $[0, 1]$ holds a rational number of $[0, 1]$, so $N_\delta(\mathbb{Q} \cap [0, 1]) = N_\delta([0, 1]) \ge 1/\delta$. The set $\mathbb{Q} \cap [0, 1]$ has box-counting dimension $1$, but Hausdorff dimension $0$, since it is countable. So box-counting dimension is not countably stable: $\mathbb{Q} \cap [0, 1]$ is a countable union of points of box-counting dimension $0$.

For self-similar sets the two dimensions agree. Let $F$ be the attractor of $q$ similarities of ratio $r$. The proof of @thm:haus-self-similar covers $F$ by $q^k$ sets of diameter $\delta = r^k \operatorname{diam} F$, and a set of diameter at most $\delta$ meets at most $2^n$ grid cubes of side $\delta$. So $N_\delta(F) \le 2^n q^k$, and $\overline{\dim}_B F \le \log q/\log(1/r) = s$. With the open set condition, @thm:haus-self-similar and @thm:haus-box-compare give $\dim_H F = \dim_B F = s$. The same holds for unequal ratios [@falconer2014, Chapter 9].

## Counting boxes from points

The chaos game of N3 (@alg:cmap-chaos-game) gives many points of an attractor. We count the grid squares that hold a point, for several $\delta$, and fit a line to $\log N_\delta$ against $\log(1/\delta)$.

::: algorithm alg:haus-box-count (Box-counting dimension from points)
1. given points $(x_1, y_1), \dots, (x_N, y_N)$ of the chaos game, a base $\beta > 1$ and a list of levels $k$
2. for each level $k$
3. | set $\delta = \beta^{-k}$ and let $N_\delta$ be the number of distinct pairs $(\lfloor x_i/\delta \rfloor, \lfloor y_i/\delta \rfloor)$
4. return the slope of the least squares line through the points $(\log(1/\delta), \log N_\delta)$
:::

```go file=examples/N6/hausdorff/hausdorff.go region=count
seen := make(map[[2]int64]bool)
for _, p := range pts {
    i := int64(math.Floor(p.X / delta))
    j := int64(math.Floor(p.Y / delta))
    seen[[2]int64{i, j}] = true
}
return len(seen)
```

A set of $P$ points has $N_\delta \le P$, so the levels must stop while each box of the attractor still holds many points. The Go tests use $2 \times 10^5$ to $10^6$ points. They find the slopes $0.6309$ for the Cantor set ($\delta = 3^{-k}$, $k = 2, \dots, 7$) and $1.6091$ for the Sierpiński triangle ($\delta = 2^{-k}$, $k = 3, \dots, 8$). The slope is $1.2956$ for the Koch curve and $1.8928$ for the Sierpiński carpet of @exr:haus-carpet. Each is within $0.05$ of the similarity dimension. @fig:haus-box-loglog shows such fits.

::: figure fig:haus-box-loglog {fig=n6-haus-box-loglog width=0.8}
$\log N_\delta$ against $\log(1/\delta)$ for $2 \times 10^5$ points of the chaos game, with $\delta = 3^{-k}$ for the Cantor set and the Koch curve and $\delta = 2^{-k}$ for the Sierpiński triangle. This run uses another random generator than the Go tests. The fits leave out the first levels and use $k \ge 2$ for the Cantor set and the Koch curve and $k \ge 3$ for the Sierpiński triangle. The fitted slopes are $0.63$, $1.29$ and $1.60$, against the dimensions $0.6309$, $1.2619$ and $1.5850$.
:::

@fig:haus-dimensions collects the dimensions of the chapter.

::: figure fig:haus-dimensions {fig=n6-haus-dimensions width=0.8}
The Hausdorff dimensions of the sets of the chapter (bars, or a filled dot at $0$ for the three countable sets). Circles mark the box-counting dimension where it differs: $\{1/n : n \ge 1\}$ has box-counting dimension $\frac12$ (@exr:haus-one-over-n) and $\mathbb{Q} \cap [0, 1]$ has $1$.
:::

::: check chk:haus-box
1. Find $N_{1/4}$ of the segment $[0, 1] \times \{0\}$ in $\mathbb{R}^2$.
2. What is the box-counting dimension of a finite set?
3. Why can the chaos game not be used for small $\delta$?
:::
