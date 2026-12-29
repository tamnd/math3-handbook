---
title: Kinematic and Crofton formulas
---

Move a convex body $L$ at random and intersect it with a fixed body $K$. What is the mean of $V_j(K \cap gL)$? Hadwiger's theorem answers this question twice, once in $K$ and once in $L$, and balls give the constants. A limit then gives **Crofton's formula** for random planes, and the problem of **Buffon's needle** is its first case.

## The measure on the motions

Let $G_n$ be the group of proper rigid motions $g(x) = \rho x + t$ of $\mathbb{R}^n$, with $\rho \in SO(n)$ and $t \in \mathbb{R}^n$. We identify $g$ with the pair $(\rho, t)$. Let $\nu$ be the invariant probability measure on $O(n)$ of @lem:mixv-rotation-measure.

::: lemma lem:vltn-motion-measure (The motion measure) {lean="none: Mathlib has haarMeasure, but not this measure on the motions"}
We have $\nu(SO(n)) = 1/2$. So $\nu_+ = 2\nu$, restricted to the Borel sets of $SO(n)$, is a probability measure on $SO(n)$. It does not change under $\rho \mapsto \sigma\rho$, $\rho \mapsto \rho\sigma$ for $\sigma \in SO(n)$, and $\rho \mapsto \rho^{-1}$. The product measure $dg = d\nu_+(\rho)\, dt$ on $G_n$ does not change under $g \mapsto hg$, $g \mapsto gh$ for $h \in G_n$, and $g \mapsto g^{-1}$.
:::

::: proof
Let $r$ be the diagonal matrix with entries $-1, 1, \dots, 1$. Then $r\,SO(n) = O(n) \setminus SO(n)$, so the two sets have the same measure $1/2$. The left and right invariance of $\nu_+$ follow from those of $\nu$. The measure $\tilde\nu(E) = \nu(E^{-1})$ is a Borel probability measure on $O(n)$ with $\tilde\nu(gE) = \nu(E^{-1}g^{-1}) = \nu(E^{-1}) = \tilde\nu(E)$. By the uniqueness in @lem:mixv-rotation-measure, $\tilde\nu = \nu$, and this gives the invariance of $\nu_+$ under $\rho \mapsto \rho^{-1}$.

Let $h = (\sigma, s)$ and let $F \ge 0$ be a Borel function on $G_n$. Then $hg = (\sigma\rho, \sigma t + s)$, $gh = (\rho\sigma, \rho s + t)$ and $g^{-1} = (\rho^{-1}, -\rho^{-1} t)$. Lebesgue measure does not change under orthogonal maps and translations. So for fixed $\rho$ the inner integral $\int F \, dt$ does not change when we replace $t$ by $\sigma t + s$, $\rho s + t$ or $-\rho^{-1}t$. Then the invariance of $\nu_+$ and @thm:fub-tonelli give $\int F(hg)\, dg = \int F(gh)\, dg = \int F(g^{-1})\, dg = \int F(g)\, dg$.
:::

Thus $\nu_+$ is the Haar measure of $SO(n)$ with mass $1$. For $n = 1$ it is the unit mass at the identity.

::: lemma lem:vltn-sections (Random sections) {lean="none: Mathlib has no convex bodies of this kind"}
Let $K, L, M \in \mathcal{K}^n$ and $0 \le j \le n$, and put $f(g) = V_j(K \cap gL)$, with $V_j(\varnothing) = 0$.

1. The function $f$ is upper semicontinuous, $0 \le f \le V_j(K)$, and $f = 0$ outside a set of finite measure. So $f$ is integrable for $dg$.
2. If $C_i \to C$ in $\mathcal{K}^n$ and $C \cap \operatorname{int} M \ne \varnothing$, then $C_i \cap M \to C \cap M$.
3. Let $\rho \in SO(n)$ and $T = \{t : K \cap (\rho L + t) \ne \varnothing\}$. If $\operatorname{int} K \ne \varnothing$, then the set of $t \in T$ with $\operatorname{int} K \cap (\rho L + t) = \varnothing$ is a null set. If $\operatorname{int} L \ne \varnothing$, the same holds for the set of $t \in T$ with $K \cap (\rho \operatorname{int} L + t) = \varnothing$.
:::

::: proof
Part 1. By @thm:mixv-steiner and @def:mixv-intrinsic-volume, $V_j$ is a positive multiple of a mixed volume, so it is monotone under inclusion by part 6 of @thm:mixv-rules. This gives $f \le V_j(K)$. Let $g_i = (\rho_i, t_i) \to g$, and pass to a subsequence along which $f(g_i)$ tends to $\limsup f(g_i)$. If infinitely many $K \cap g_i L$ are empty, the limit is $0 \le f(g)$. Otherwise @thm:cbod-blaschke gives a further subsequence with $K \cap g_iL \to D$. Each $x \in D$ is a limit of points $x_i \in K \cap g_iL$, so $x \in K$, and $\rho_i^{-1}(x_i - t_i) \in L$ tends to $\rho^{-1}(x - t)$, so $x \in gL$. Thus $D \subseteq K \cap gL$, and by @prop:vltn-intrinsic and the monotonicity, $\lim f(g_i) = V_j(D) \le f(g)$. If $K, L \subseteq RB$, then $f(g) \ne 0$ forces $|t| \le 2R$.

Part 2. Pick $z \in C$ and $r > 0$ with $z + rB \subseteq M$, and let $x \in C \cap M$ and $0 < s \le 1$. The point $y = (1 - s)x + sz$ lies in $C$, and $y + srB = (1-s)x + s(z + rB) \subseteq M$. If $d_H(C_i, C) < sr$, there is $y_i \in C_i$ with $|y_i - y| < sr$, so $y_i \in C_i \cap M$ and $|y_i - x| \le s \operatorname{diam} C + d_H(C_i, C)$. So each point of $C \cap M$ is within $s \operatorname{diam} C + d_H(C_i, C)$ of $C_i \cap M$, for all $s$ and all large $i$. Conversely, if points $w_i \in C_i \cap M$ had distance at least $\varepsilon$ from $C \cap M$ for infinitely many $i$, a limit point $w$ of them would lie in $C \cap M$, which is false.

Part 3. Put $Q = K - \rho L$, a convex body, so $T = Q$. Let $q \in \operatorname{int} Q$, and pick $z \in \operatorname{int} K$ and $y_0 \in L$. For small $\varepsilon > 0$ the point $q' = q + \varepsilon(q - z + \rho y_0)$ lies in $Q$, say $q' = k' - \rho y'$. Then $q = \frac{1}{1+\varepsilon} q' + \frac{\varepsilon}{1+\varepsilon}(z - \rho y_0)$, and @lem:cvxh-segment puts $\frac{1}{1+\varepsilon} k' + \frac{\varepsilon}{1+\varepsilon} z$ in $\operatorname{int} K$. So $q \in \operatorname{int} K - \rho L$, and the set in question lies in $\partial Q$. The case of $\operatorname{int} L$ is the same. Finally, $\operatorname{vol}(\partial Q) = 0$. This holds if $Q$ lies in a hyperplane. Otherwise let $z \in \operatorname{int} Q$. By @lem:cvxh-segment, $z + (1-\varepsilon)(Q - z) \subseteq \operatorname{int} Q$, so $\partial Q$ lies in $(z + (1+\varepsilon)(Q - z)) \setminus (z + (1 - \varepsilon)(Q - z))$, a set of volume $((1+\varepsilon)^n - (1-\varepsilon)^n) \operatorname{vol} Q$.
:::

## The kinematic formula

::: theorem thm:vltn-kinematic (The kinematic formula) {lean="none: Mathlib has no intrinsic volumes"}
Let $K, L \in \mathcal{K}^n$ and $0 \le j \le n$. Then
$$ \int_{G_n} V_j(K \cap gL) \, dg = \sum_{k=j}^{n} c_{njk} V_k(K) V_{n+j-k}(L), \qquad c_{njk} = \frac{\binom{k}{j} \kappa_k \kappa_{n+j-k}}{\binom{n}{k-j} \kappa_n \kappa_j} . $$ {#eq:vltn-kinematic}
:::

::: proof
Let $\Phi(K, L)$ be the left side, which is finite by @lem:vltn-sections.

Step 1: two uses of Hadwiger's theorem. If $K \cup K'$ is convex, then so is $(K \cup K') \cap gL = (K \cap gL) \cup (K' \cap gL)$, and $(K \cap K') \cap gL = (K \cap gL) \cap (K' \cap gL)$. So $\Phi$ is a valuation in $K$ and, in the same way, in $L$. Since $V_j(hK \cap gL) = V_j(K \cap h^{-1}gL)$, @lem:vltn-motion-measure gives $\Phi(hK, L) = \Phi(K, L) = \Phi(K, hL)$. Let $\operatorname{int} L \ne \varnothing$ and $K_i \to K$. If $K \cap gL = \varnothing$, then $K_i \cap gL = \varnothing$ for large $i$, since disjoint compact sets have a positive distance. If $K \cap \operatorname{int}(gL) \ne \varnothing$, then $V_j(K_i \cap gL) \to V_j(K \cap gL)$ by part 2 of @lem:vltn-sections. The other $g$ with $K \cap gL \ne \varnothing$ form a Borel set, a closed set minus an open set, and it is a null set by part 3 and @thm:fub-tonelli. For large $i$ we have $K_i \subseteq K + B$, so $V_j(K_i \cap gL)$ is at most $V_j(K + B)$ times the indicator of $\{g : (K + B) \cap gL \ne \varnothing\}$. By @thm:mct-dominated, $\Phi(K_i, L) \to \Phi(K, L)$. So @thm:vltn-hadwiger gives numbers $a_k(L)$ with $\Phi(K, L) = \sum_k a_k(L) V_k(K)$ for all $K$. In the same way, with $M = K$ in part 2, for each $K$ with interior points there are numbers $b_m(K)$ with $\Phi(K, L) = \sum_m b_m(K) V_m(L)$ for all $L$.

Step 2: a polynomial in both bodies. Fix radii $0 < r_0 < \dots < r_n$. The matrix $(r_i^k V_k(B))_{i,k}$ is invertible, because it is a Vandermonde matrix times a diagonal matrix with positive entries. Let $(w_{ki})$ be its inverse. For $\operatorname{int} L \ne \varnothing$, Step 1 gives $a_k(L) = \sum_i w_{ki} \Phi(r_iB, L) = \sum_m c_{km} V_m(L)$ with $c_{km} = \sum_i w_{ki} b_m(r_iB)$. So $\Phi(K, L) = \sum_{k,m} c_{km} V_k(K) V_m(L)$. For a general $L$, the bodies $K \cap g(L + \varepsilon B)$ decrease to $K \cap gL$ as $\varepsilon \downarrow 0$. If $K \cap gL = \varnothing$, they are empty for small $\varepsilon$, by compactness. Otherwise they tend to $K \cap gL$, since points of them at distance at least $\delta$ from $K \cap gL$ would have a limit point in every one of them, and so in $K \cap gL$. With the bound $V_j(K)$ on the set $\{g : K \cap g(L + B) \ne \varnothing\}$, @thm:mct-dominated gives $\Phi(K, L + \varepsilon B) \to \Phi(K, L)$, and $V_m(L + \varepsilon B) \to V_m(L)$. So the formula holds for all $K$ and $L$.

Step 3: degrees. For $s > 0$ we have $sK \cap (\rho sL + t) = s(K \cap (\rho L + t/s))$, and $V_j$ is homogeneous of degree $j$. With $t = st'$ this gives $\Phi(sK, sL) = s^{n+j} \Phi(K, L)$. Put $K = rB$ and $L = B$:
$$ \sum_{k,m} c_{km} V_k(B) V_m(B) \, r^k (s^{k+m} - s^{n+j}) = 0 \quad \text{for all } r, s > 0 . $$
For fixed $k$, the coefficient of $r^k s^{k+m}$ with $k + m \ne n + j$ is $c_{km} V_k(B) V_m(B)$, so $c_{km} = 0$ unless $m = n + j - k$. This needs $k \ge j$. Write $c_{njk} = c_{k, n+j-k}$.

Step 4: the constants. Steiner's formula for $B^{(p)} + tB^{(p)} = (1+t)B^{(p)}$ in $\mathbb{R}^p$ gives
$$ V_i(B^{(p)}) = \binom{p}{i} \frac{\kappa_p}{\kappa_{p-i}}, \qquad \int_{\{b \in \mathbb{R}^p : |b| \le 1\}} (1 - |b|^2)^{i/2} \, db = \frac{\kappa_{p+i}}{\kappa_i} ; $$ {#eq:vltn-balls}
the integral follows from @thm:fub-fubini for the unit ball of $\mathbb{R}^p \times \mathbb{R}^i$, whose section at $b$ is a ball of radius $(1 - |b|^2)^{1/2}$. Fix $k \ge j$, let $B^{(k)} = B \cap (\mathbb{R}^k \times \{0\})$, and let $0 < s < 1$. By @prop:mixv-intrinsic, $V_i(B^{(k)}) = 0$ for $i > k$ and $V_k(B^{(k)}) = \kappa_k$. So the right side of @eq:vltn-kinematic for $(B^{(k)}, sB)$ is a polynomial in $s$ whose lowest term is $c_{njk} \kappa_k V_{n+j-k}(B) s^{n+j-k}$.

On the left, $\rho sB = sB$. Write $t = (a, b)$ with $a \in \mathbb{R}^k$ and $b \in \mathbb{R}^{n-k}$. If $|b| \le s$ and $|a| \le 1 - s$, then $B^{(k)} \cap (sB + t)$ is a $k$-ball of radius $(s^2 - |b|^2)^{1/2}$. If $|b| > s$, it is empty. The remaining $t$ have $1 - s < |a| \le 1 + s$ and $|b| \le s$, and there $V_j \le s^j V_j(B)$. With @eq:vltn-balls, the left side is
$$ \kappa_k (1-s)^k \, V_j(B^{(k)}) \, \frac{\kappa_{n-k+j}}{\kappa_j} \, s^{n+j-k} + O(s^{n+j-k+1}) . $$
Compare the terms with $s^{n+j-k}$ and use @eq:vltn-balls for $V_j(B^{(k)})$ and $V_{n+j-k}(B)$. This gives the value of $c_{njk}$ in @eq:vltn-kinematic.
:::

The constants satisfy $c_{njj} = c_{njn} = 1$. In the plane, $c_{2,0,1} = 2/\pi$. In space, $c_{3,0,1} = c_{3,0,2} = 1/2$ and $c_{3,1,2} = \pi/4$. Our program checks these values, the case $j = 0$ for two balls up to $n = 5$, where the left side is $\kappa_n (r + s)^n$, and the integrals in @eq:vltn-balls.

For $j = 0$, $V_0(K \cap gL)$ is $1$ if $K$ meets $gL$ and $0$ if not. So @eq:vltn-kinematic measures the set of motions that bring $L$ into contact with $K$. This case is the **principal kinematic formula**.

::: corollary cor:vltn-principal (The principal kinematic formula) {lean="none: Mathlib has no intrinsic volumes"}
For $K, L \in \mathcal{K}^n$,
$$ \int_{G_n} V_0(K \cap gL) \, dg = \sum_{k=0}^n \frac{\kappa_k \kappa_{n-k}}{\binom{n}{k} \kappa_n} V_k(K) V_{n-k}(L) . $$
In the plane, let $K$ and $L$ have areas $A, A'$ and perimeters $p, p'$, and measure the rotations by the angle, so that $SO(2)$ has total measure $2\pi$. Then the measure of the motions $g$ with $K \cap gL \ne \varnothing$ is $2\pi(A + A') + pp'$.
:::

::: proof
Put $j = 0$ in @eq:vltn-kinematic. In the plane, @eq:mixv-first-intrinsic and @eq:cbod-perimeter give $V_1 = p/2$, so the sum is $A + A' + (2/\pi)(p/2)(p'/2)$. Multiply by $2\pi$.
:::

## Crofton's formula

Let $0 \le q \le n - 1$, let $E_0 = \mathbb{R}^q \times \{0\}$, and let $E_0^\perp = \{0\} \times \mathbb{R}^{n-q}$. Each affine subspace $E$ of dimension $q$ has the form $\rho(E_0 + b)$ with $\rho \in SO(n)$ and $b \in E_0^\perp$. For a function $F \ge 0$ of $E$, put
$$ \int F(E) \, d\mu_q(E) = \int_{SO(n)} \int_{E_0^\perp} F(\rho(E_0 + b)) \, db \, d\nu_+(\rho) . $$
So $\mu_q$ is the image of $\nu_+$ times Lebesgue measure under $(\rho, b) \mapsto \rho(E_0 + b)$. The measure $\mu_q$ is motion invariant. For $g(x) = \sigma x + t$ we have $g(\rho(E_0 + b)) = \sigma\rho(E_0 + b + b')$, where $b'$ is the projection of $(\sigma\rho)^{-1} t$ to $E_0^\perp$. For fixed $\rho$, the shift by $b'$ keeps Lebesgue measure on $E_0^\perp$, and $\nu_+$ is invariant under $\rho \mapsto \sigma\rho$.

::: theorem thm:vltn-crofton (Crofton's formula) {lean="none: Mathlib has no intrinsic volumes"}
Let $K \in \mathcal{K}^n$ and $0 \le j \le q \le n - 1$. Then
$$ \int V_j(K \cap E) \, d\mu_q(E) = c_{n,j,n+j-q} V_{n+j-q}(K) . $$ {#eq:vltn-crofton}
:::

::: proof
The integrand is upper semicontinuous in $(\rho, b)$ by the argument of part 1 of @lem:vltn-sections. Let $K \subseteq RB$, let $B_0 = B \cap E_0$, and let $s > R$. In $\Phi(K, sB_0)$, write $t = \rho(a + b)$ with $a \in E_0$ and $b \in E_0^\perp$. The map $t \mapsto \rho^{-1}t$ keeps Lebesgue measure, so @thm:fub-tonelli gives
$$ \Phi(K, sB_0) = \int_{SO(n)} \int_{E_0^\perp} \int_{E_0} V_j(K \cap \rho(sB_0 + a + b)) \, da \, db \, d\nu_+(\rho) . $$
Put $D = K \cap \rho(E_0 + b)$. A point $\rho(x + b)$ with $x \in E_0$ lies in $RB$ only if $|x| \le R$, so $D \subseteq \rho(RB_0 + b)$. If $|a| \le s - R$, the integrand is $V_j(D)$; if $|a| > s + R$, it is $0$; and it is never above $V_j(D)$. So the inner integral lies between $\kappa_q (s - R)^q V_j(D)$ and $\kappa_q (s+R)^q V_j(D)$. By @thm:vltn-kinematic, $\Phi(K, sB_0) = \sum_k c_{njk} V_k(K) V_{n+j-k}(B_0) s^{n+j-k}$, and the terms with $n + j - k > q$ vanish. Divide by $\kappa_q s^q$ and let $s \to \infty$. Since $V_q(B_0) = \kappa_q$, only $k = n + j - q$ remains.
:::

For $j = 0$ and $q = n - 1$, the constant times $V_1$ is the mean width, by @eq:mixv-first-intrinsic: the measure of the hyperplanes that meet $K$ is $w(K)$. For $n = 2$ and $q = 1$, the measure of the lines that meet $K$ is $(2/\pi) V_1(K) = \operatorname{per}(K)/\pi$. @fig:vltn-lines shows such lines.

::: figure fig:vltn-lines {fig=g26-vltn-lines width=0.6}
Random lines and a convex body. Sixteen lines that meet a disc (dashed); those that meet the body are in colour. The measure of the lines that meet the body is its perimeter divided by $\pi$.
:::

## Buffon's needle

::: corollary cor:vltn-buffon (Buffon's needle) {lean="none: Mathlib has the case of a short needle as BuffonsNeedle.buffon_short, outside the main library"}
Let $d, \ell > 0$, let $N = [0, \ell e_1]$, and draw the lines $y = md$, $m \in \mathbb{Z}$, in the plane. Let $\rho$ have the law $\nu_+$ and let $t$ be uniform in $[0,1] \times [0, d]$, independent of $\rho$. Then the mean number of lines that meet $\rho N + t$ is $2\ell/(\pi d)$. If $\ell \le d$, this number is also the probability that the needle meets a line.
:::

::: proof
Let $X$ be the number of these lines. The $x$-coordinate of $t$ has no effect. For a fixed $\rho$, the intervals $[-md, -md + d)$ tile $\mathbb{R}$, so @thm:fub-tonelli gives
$$ \mathbb{E} X = \frac{1}{d} \int_{SO(2)} \int_{\mathbb{R}} \mathbf{1}[(\rho N + s e_2) \cap \mathbb{R} e_1 \ne \varnothing] \, ds \, d\nu_+(\rho) . $$
Now $\rho N + se_2$ meets $\mathbb{R}e_1$ if and only if $N$ meets $\rho^{-1}(E_0 - se_2)$. Since $\nu_+$ does not change under $\rho \mapsto \rho^{-1}$, $\mathbb{E}X$ is $1/d$ times the $\mu_1$-measure of the lines that meet $N$. By @eq:vltn-crofton this is $c_{2,0,1} V_1(N)/d = 2\ell/(\pi d)$. If $\ell \le d$ and $X \ge 2$, then $\ell = d$ and $\rho N$ is vertical. This happens for two rotations only, a null set, since the invariant measure $\nu_+$ gives the same mass to infinitely many disjoint points. So $X \in \{0, 1\}$ almost surely, and $\mathbb{P}(X = 1) = \mathbb{E}X$.
:::

For $\ell = d$ the probability is $2/\pi \approx 0.6366$. Our program throws $10^6$ needles with a fixed seed and finds $0.636699$; for $\ell = 3d$ it finds the mean $1.910182$, against $6/\pi \approx 1.909859$. @fig:vltn-buffon shows a few throws.

```go file=examples/G26/valuations/valuations.go region=needle
// Needle throws n needles of length l on lines at distance d, with a fixed
// seed. It returns the share of needles that meet a line and the mean
// number of crossings.
func Needle(n int, l, d float64, seed int64) (hit, mean float64) {
    rng := rand.New(rand.NewSource(seed))
    hits, total := 0, 0
    for i := 0; i < n; i++ {
        y := rng.Float64() * d        // height of one end
        th := rng.Float64() * math.Pi // direction
        y2 := y + l*math.Sin(th)      // height of the other end
        c := int(math.Floor(y2 / d))  // lines y = kd crossed, k = 1..c
        if c > 0 {
            hits++
        }
        total += c
    }
    return float64(hits) / float64(n), float64(total) / float64(n)
}
```

::: figure fig:vltn-buffon {fig=g26-vltn-buffon width=0.75}
Forty needles of length $\ell = d$, thrown at random on lines with distance $d$. The needles that meet a line are green, and the others are grey. We chose the seed of the random numbers for legibility, so that no needle ends close to a line. Here $26$ of $40$ needles meet a line; in the long run the fraction tends to $2/\pi$.
:::

::: check chk:vltn-kinematic

1. Let $K = L$ be the unit disc. Use @cor:vltn-principal to find the measure of the motions with $K \cap gL \ne \varnothing$, with total rotation measure $2\pi$, and check it directly.
2. Find the $\mu_1$-measure of the lines in $\mathbb{R}^3$ that meet the unit cube.
3. A needle has length $\ell = 2d$. Find the mean number of lines that it meets. Why is this number not a probability?
:::
