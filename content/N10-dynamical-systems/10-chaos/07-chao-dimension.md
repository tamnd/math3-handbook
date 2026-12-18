---
title: Dimensions of attractors
---

The Hénon attractor has area $0$, and yet it is more than a curve. A dimension between $1$ and $2$ describes it. The idea is to count how many boxes of side $\varepsilon$ the set needs. A segment needs about $\varepsilon^{-1}$, a square about $\varepsilon^{-2}$, and a set of dimension $D$ about $\varepsilon^{-D}$.

::: definition def:chao-box-dimension (Box-counting dimension)
Let $X \subseteq \mathbb{R}^d$ be bounded and nonempty, and let $N(\varepsilon)$ be the least number of cubes of side $\varepsilon$ that cover $X$. If the limit
$$ \dim_B X = \lim_{\varepsilon \to 0} \frac{\log N(\varepsilon)}{\log (1/\varepsilon)} $$
exists, it is the **box-counting dimension** of $X$.
:::

Two remarks make the definition usable. First, $N$ decreases as $\varepsilon$ grows, so it is enough to let $\varepsilon$ run through a sequence $r^k$ with $0 < r < 1$. For $r^{k+1} < \varepsilon \le r^k$ the quotient lies between its values at the two ends, up to the factors $k/(k+1)$ and $(k+1)/k$. Second, a cube of side $\varepsilon$ meets at most $2^d$ cubes of the grid $\varepsilon \mathbb{Z}^d$. So the number of grid cubes that meet $X$ lies between $N(\varepsilon)$ and $2^d N(\varepsilon)$, and it gives the same limit.

::: proposition prop:chao-box-cantor (The Cantor set)
The middle-thirds Cantor set $C$ of @def:cpt-cantor-set has $\dim_B C = \log 2 / \log 3 = 0.6309$.
:::

::: proof
The set $C$ lies in the $2^k$ intervals of length $3^{-k}$ of the $k$-th stage of the construction, so $N(3^{-k}) \le 2^k$. Two of these intervals are separated by a gap of length at least $3^{-k}$. So an interval of length $3^{-k-1}$ meets at most one of them, and each of them contains points of $C$. Hence $N(3^{-k-1}) \ge 2^k$, and
$$ \frac{k \log 2}{(k + 1) \log 3} \le \frac{\log N(3^{-k-1})}{\log 3^{k+1}} \le \frac{(k + 1) \log 2}{(k + 1) \log 3} . $$
Both bounds tend to $\log 2 / \log 3$, and the first remark finishes the proof.
:::

For a computed set, the limit is replaced by a fit over a range of sizes.

::: algorithm alg:chao-box (Box-counting dimension of a set of points)
1. input: a finite set $P$ of points in the plane and sizes $\varepsilon_1 > \cdots > \varepsilon_m$
2. for each $j$: $N_j \leftarrow$ the number of distinct pairs $(\lfloor x/\varepsilon_j \rfloor, \lfloor y/\varepsilon_j \rfloor)$ for $(x, y) \in P$
3. return the slope of the least-squares line through the points $(\log(1/\varepsilon_j), \log N_j)$
:::

The function `BoxDimension` of the package `chaos` follows the algorithm, with `BoxCount` for step 2.

```go file=examples/N10/chaos/chaos.go region=box
var sx, sy, sxx, sxy float64
for _, eps := range sizes {
    x := math.Log(1 / eps)
    y := math.Log(float64(BoxCount(pts, eps)))
    sx, sy, sxx, sxy = sx+x, sy+y, sxx+x*x, sxy+x*y
}
m := float64(len(sizes))
return (m*sxy - sx*sy) / (m*sxx - sx*sx)
```

@fig:chao-box-counting shows the fit for both sets. For the Hénon attractor, $10^6$ points and the boxes of side $2^{-3}$ to $2^{-10}$ give the counts $63, 148, 349, 833, 1930, 4548, 10551, 25457$ and the slope $1.23$.

::: figure fig:chao-box-counting {fig=n10-chao-box-counting panels=1 width=0.8}
$\log N(\varepsilon)$ against $\log(1/\varepsilon)$. Lower line: the Cantor set, from the left ends of the $2^{14}$ intervals of its $14$th stage, with the triadic boxes of side $3^{-k}$ for $k = 1, \ldots, 8$. The counts are $2^k$, on a line of slope $0.6309$. Upper line: the Hénon attractor, from $10^6$ points, with the boxes of side $2^{-k}$ for $k = 3, \ldots, 10$; the fitted slope is $1.23$.
:::

::: pitfall pit:chao-box-range
A finite set of points has the box-counting dimension $0$. The fit only means something over a range of sizes where the boxes are large compared with the spacing of the points and small compared with the set. With $10^6$ points, the counts grow by the factors $2.1$ and $1.7$ from the side $2^{-12}$ to $2^{-13}$ and on to $2^{-14}$, not by $2^{1.23} = 2.3$. The orbit has not yet visited many cells that the attractor meets, and the slope falls.
:::

Kaplan and Yorke proposed a dimension computed from the Lyapunov exponents [@kaplan1979]. Let $\lambda_1 \ge \cdots \ge \lambda_d$, and let $j$ be the largest index with $\lambda_1 + \cdots + \lambda_j \ge 0$. If $j = d$, then $D_{KY} = d$. Otherwise
$$ D_{KY} = j + \frac{\lambda_1 + \cdots + \lambda_j}{|\lambda_{j+1}|} . $$ {#eq:chao-kaplan-yorke}
The reason in the plane is as follows. A small square of side $\varepsilon$ on the attractor becomes after $n$ steps a thin strip of length $e^{n\lambda_1} \varepsilon$ and width $e^{n\lambda_2} \varepsilon$. The attractor is invariant, so its cover by $N(\varepsilon)$ squares becomes a cover by strips, and so by $N(\varepsilon) e^{n(\lambda_1 - \lambda_2)}$ boxes of side $e^{n\lambda_2} \varepsilon$. If $N(\varepsilon) \approx \varepsilon^{-D}$, comparing the counts gives $D = 1 + \lambda_1/|\lambda_2|$. For the Hénon attractor $D_{KY} = 1 + 0.4195/1.6235 = 1.258$, near the box count. For the Lorenz attractor $D_{KY} = 2 + 0.908/14.57 = 2.06$: the attractor is nearly a surface. The function `KaplanYorke` computes @eq:chao-kaplan-yorke.

The attractors of N3 fit the same picture. Let $f_1, \ldots, f_m$ be an iterated function system with the Hutchinson operator $H$ (@def:cmap-ifs). By @thm:cmap-hutchinson, $H$ is a contraction of the space of nonempty compact sets with the Hausdorff distance, and its attractor $F$ attracts every compact set: $H^n(B) \to F$. So $F$ is an attracting fixed point of the map $H$, one level up from the points. The Cantor set is the attractor for $f_1(x) = x/3$ and $f_2(x) = x/3 + \frac23$. In the same way, the attractor of $m$ similarities of ratio $r$ whose images are disjoint has the box-counting dimension $\log m / \log(1/r)$.

::: check chk:chao-dimension
1. Find $\dim_B$ of a segment, of a square, and estimate $N(\varepsilon)$ for the set $\{ 0, 1, \frac12, \frac13, \ldots \}$ and $\varepsilon = 1/(k(k+1))$.
2. Find $D_{KY}$ for the exponents $(0.5, 0, -2)$ and for the exponents of the cat map.
3. Which dimension does the attractor of the four maps $f_i(x) = x/4 + i/4$, $i = 0, 1, 2, 3$, of $[0, 1]$ have?
:::
