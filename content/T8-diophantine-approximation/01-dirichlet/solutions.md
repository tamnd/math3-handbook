---
title: Solutions
---

## Check yourself

::: answer chk:dgeo-opening
1. We have $12\sqrt2 = 16.970\ldots$ and $12\sqrt3 = 20.784\ldots$, so $E(12) = 0.215\ldots$. This is more than $E(7) = 0.124\ldots$.
2. The errors for $q = 1, \dots, 6$ are $\frac12, \frac13, \frac12, \frac13, \frac12, 0$. So the best denominators are $1$, $2$ and $6$.
3. Let $a$ and $b$ be integers nearest to $x$ and $y$. Then $\lVert x + y \rVert \leq |x + y - a - b| \leq \lVert x \rVert + \lVert y \rVert$. And $\lVert kx \rVert \leq |kx - ka| = |k| \, \lVert x \rVert$.
:::

::: answer chk:dgeo-systems
1. There are $q \in \mathbb{Z}^3$, $q \neq 0$, and $p \in \mathbb{Z}^2$ with $|q|_\infty \leq 8$ and $|Aq - p|_\infty < 8^{-3/2} = 0.044\ldots$.
2. It is $\infty$, since $3 \cdot \sqrt2 - 1 \cdot 3\sqrt2 = 0$ is a relation.
3. It is $q = 12$, with $\lVert 12\sqrt2 \rVert = 0.029\ldots$. For $q < 12$ the smallest value is $\lVert 5\sqrt2 \rVert = 0.071\ldots$. The theorem with $Q = 20$ gives $q \leq 20$.
:::

::: answer chk:dgeo-bad
1. If all coordinates are rational with the common denominator $d$, then $\max_i\lVert d\alpha_i \rVert = 0$. This is not at least $cd^{-1/n}$.
2. The other conjugate of $\sqrt2$ is $-\sqrt2$, so $C = 1 + 2\sqrt2$. With $d = 1$ and $n = 1$ we get $c = \frac1{1 + 2\sqrt2} = 0.261\ldots$.
3. No. For $q = (1, 1)$ the form has the value $1$, so its distance to the nearest integer is $0$.
:::

::: answer chk:dgeo-minima
1. The lattice is the set of all $(x, y) \in \mathbb{Z}^2$ with $x - y$ divisible by $3$. The points with $|(x, y)|_\infty = 1$ in it are $\pm(1, 1)$. With $(2, -1)$ we get a second direction. So $\lambda_1 = 1$ and $\lambda_2 = 2$.
2. Yes. In the lattice $\mathbb{Z}(1, 0) + \mathbb{Z}(\frac12, \frac{\sqrt3}2)$ of the equilateral triangles both minima are $1$.
3. The vectors $(\pm\frac12, \pm\frac12, \pm\frac12)$ are in the lattice and have the length $\frac{\sqrt3}2 < 1$. Three of them are independent, for example those with at most one minus sign, in the first or the second place. All other nonzero vectors are longer. So all three minima are $\frac{\sqrt3}2$.
:::

::: answer chk:dgeo-second
1. Here $\lambda_1 = \frac1s$ and $\lambda_2 = s$, so $\lambda_1\lambda_2\operatorname{vol} K = \pi$. The bounds are $2$ and $4$.
2. From $\delta^{n-1}\lambda_n2^n \leq \lambda_1 \cdots \lambda_n\operatorname{vol} K \leq C_n$ we get $\lambda_n \leq C_n/(2^n\delta^{n-1})$.
3. For $i = n$ the computation gives $|Sx|_2 \geq |x|_2/\lambda_n$. This is at least $1$ only if $|x|_2 \geq \lambda_n$, and shorter vectors such as $v_1$ do not satisfy it.
:::

::: answer chk:dgeo-transference
1. The ellipse is $SB$ for the unit disc $B$ and the diagonal matrix $S$ with the entries $2$ and $1$. So $K^* = S^{-1}B$ is the ellipse $4x^2 + y^2 \leq 1$.
2. The points $(y_1, y_2)$ of $\Lambda^*$ have $2y_1 \in \mathbb{Z}$ and $y_1 + y_2 \in \mathbb{Z}$. A basis is $(\frac12, -\frac12), (0, 1)$, and the covolume is $\frac12$.
3. We get $\frac35 \leq \lambda(\alpha) \leq 1$.
:::

::: answer chk:dgeo-kronecker
1. An integer $a$ has $\frac34a \in \mathbb{Z}$ exactly when $4$ divides $a$. So by @cor:dgeo-kronecker-relations they are the $\beta$ with $4\beta \in \mathbb{Z}$.
2. The condition $a_1\sqrt2 + 2a_2\sqrt2 \in \mathbb{Z}$ means $a_1 = -2a_2$. So they are the points with $2\beta_1 - \beta_2 \in \mathbb{Z}$.
3. In step 1. The number $\lVert a \cdot \alpha \rVert$ is positive only if $a \cdot \alpha$ is not an integer. Independence of $\alpha_1, \dots, \alpha_n$ would exclude only the integer $0$.
:::

::: answer chk:dgeo-lll
1. No. Here $\mu_{21} = \frac12$ and $\hat b_2 = (0, 1)$. Condition 2 asks for $1 \geq (\frac34 - \frac14) \cdot 4 = 2$, which is false.
2. The factor is $\sqrt2$.
3. They are the coefficients $a_1, \dots, a_n$ of the relation. If the vector is short, then they are small.
:::

::: answer chk:dgeo-link-lattices
1. Here $\Lambda_A = \mathbb{Z}^2$, and $g_t(1, 0) = (e^{-t}, 0)$ tends to $0$. This agrees with @thm:dgeo-dani, since $0$ is not badly approximable.
2. This is @cor:dgeo-bad-transpose, together with @thm:dgeo-dani for $A$ and for $A^{\mathsf T}$.
:::

## Exercises

::: solution exr:dgeo-sqrt2-sqrt5
The errors for $q = 1, 3, 5, 12, 17$ are $0.4142\ldots$, $0.2917\ldots$, $0.1803\ldots$, $0.1671\ldots$ and $0.0416\ldots$. Each other $q \leq 50$ has an error that is not smaller than all errors before it. So these five are the best denominators. For $q = 17$ we have $17\sqrt2 = 24.041\ldots$ and $17\sqrt5 = 38.013\ldots$, and the fractions are $\frac{24}{17}$ and $\frac{38}{17}$.
:::

::: solution exr:dgeo-ellipse
Here $|(x, y)|_K^2 = \frac{x^2}9 + 4y^2$. The smallest value on a nonzero point of $\mathbb{Z}^2$ is $\frac19$ at $\pm(1, 0)$, so $\lambda_1 = \frac13$. A point outside the first axis has $y \neq 0$ and the value at least $4$, and $(0, 1)$ has the value $4$. So $\lambda_2 = 2$. The half axes of $K$ are $3$ and $\frac12$, so $\operatorname{vol} K = \frac{3\pi}2$ and $\lambda_1\lambda_2\operatorname{vol} K = \pi$. The bounds are $\frac{2^2}{2!} = 2$ and $2^2 = 4$.
:::

::: solution exr:dgeo-square-polar
The largest value of $x_1y_1 + x_2y_2$ for $|x|_\infty \leq 1$ is $|y_1| + |y_2|$, with $x_i = \pm1$. So the polar body is the square $|y_1| + |y_2| \leq 1$.

The function $x_1y_1 + x_2y_2$ of $y$ has on this square at most the value $\max(|x_1|, |x_2|)$, and it has this value at one of the vertices $\pm e_1, \pm e_2$. So the polar body of the result is the first square $|x|_\infty \leq 1$.
:::

::: solution exr:dgeo-independent
Let $a + b\sqrt2 + c\sqrt3 = 0$ with rational $a, b, c$. Then $(a + b\sqrt2)^2 = 3c^2$, so $a^2 + 2b^2 + 2ab\sqrt2$ is rational. As $\sqrt2$ is irrational, $ab = 0$. If $b = 0$, then $a = -c\sqrt3$, so $c = 0$ and $a = 0$. If $a = 0$, then $2b = -c\sqrt6$. The number $\sqrt6$ is irrational, so $c = 0$ and $b = 0$.
:::

::: solution exr:dgeo-pigeonhole
There are $(M + 1)^m$ points $q' \in \mathbb{Z}^m$ with coordinates from $0$ to $M$. For each of them reduce the coordinates of $Aq'$ modulo $1$ to $[0, 1)$. Cut the cube $[0, 1)^n$ into $k^n$ cubes with half open sides of length $\frac1k$. Since $(M + 1)^m > k^n$, two different points $q'$ and $q''$ give the same small cube. Let $q = q' - q''$, and let $p$ be the difference of the integer parts of $Aq'$ and $Aq''$. Then $q \neq 0$, $|q|_\infty \leq M$ and $|Aq - p|_\infty < \frac1k$.
:::

::: solution exr:dgeo-plane-basis
By rule 2 of @prop:dgeo-minima-rules we may assume that $K$ is the unit disc. Let $x \in \Lambda$, and write $x = sv_1 + tv_2$ with real $s, t$. After we subtract integer multiples of $v_1$ and $v_2$ from $x$, we have $|s| \leq \frac12$ and $|t| \leq \frac12$. We show $x = 0$.

Suppose that $t \neq 0$. If $s = 0$, then $|x|_2 = |t|\lambda_2 < \lambda_2$. If $s \neq 0$, then $sv_1$ and $tv_2$ are not parallel, so $|x|_2 < |s|\lambda_1 + |t|\lambda_2 \leq \lambda_2$. But $v_1$ and $x$ are independent, so $\max(\lambda_1, |x|_2) \geq \lambda_2$. For $\lambda_1 < \lambda_2$ this gives $|x|_2 \geq \lambda_2$. For $\lambda_1 = \lambda_2$ the same is true, as $x \neq 0$. This is a contradiction. So $t = 0$ and $|x|_2 = |s|\lambda_1 \leq \frac12\lambda_1$. Therefore $x = 0$, and $\Lambda = \mathbb{Z}v_1 + \mathbb{Z}v_2$.

Let $K$ be the square $|x| + |y| \leq 1$ and $h = (\frac12, \frac12)$. The norm $|x| + |y|$ is at least $1$ on every nonzero point of $\mathbb{Z}^2$, and also on $\mathbb{Z}^2 + h$, where both coordinates are at least $\frac12$ in absolute value. So $\lambda_1 = \lambda_2 = 1$. The vectors $e_1, e_2$ attain the minima, and they generate $\mathbb{Z}^2$, which does not contain $h$. The proof for the disc fails, since the triangle inequality for this norm can be an equality for vectors that are not parallel.
:::

::: solution exr:dgeo-four
Let $h = (\frac12, \frac12, \frac12, \frac12)$. A nonzero vector of $\mathbb{Z}^4$ has at least the length $1$. A vector of $\mathbb{Z}^4 + h$ has at least the length $(4 \cdot \frac14)^{1/2} = 1$. So all minima are $1$. The vectors $e_1, e_2, e_3, e_4$ attain them, but they generate $\mathbb{Z}^4$, which has the index $2$ in $\Lambda$. The vectors $h, e_1, e_2, e_3$ also have the length $1$. They generate $e_4 = 2h - e_1 - e_2 - e_3$, so they are a basis of $\Lambda$.
:::

::: solution exr:dgeo-double-dual
Let $\Lambda = B\mathbb{Z}^n$. By @eq:dgeo-dual-lattice $\Lambda^*$ has the matrix $(B^{\mathsf T})^{-1}$. The same step for this matrix gives the matrix $B$, so $(\Lambda^*)^* = \Lambda$.

If $x \cdot y$ is an integer for all $x \in \Lambda$, then it is one for all $x \in \Lambda'$. So $\Lambda^* \subseteq \Lambda'^*$. The index of a sublattice is the quotient of the covolumes (T2, @prop:geon-index). So $\operatorname{covol}(\Lambda') = k\operatorname{covol}(\Lambda)$, and the index of $\Lambda^*$ in $\Lambda'^*$ is
$$ \frac{\operatorname{covol}(\Lambda^*)}{\operatorname{covol}(\Lambda'^*)} = \frac{\operatorname{covol}(\Lambda')}{\operatorname{covol}(\Lambda)} = k . $$
:::

::: solution exr:dgeo-box
The vectors $e_1, \dots, e_i$ are in $\frac1{c_i}K$, because $\frac{c_j}{c_i} \geq 1$ for $j \leq i$. So $\lambda_i \leq \frac1{c_i}$. Let $t < \frac1{c_i}$. An integer point $x$ in $tK$ has $|x_j| \leq tc_j \leq tc_i < 1$ for $j \geq i$, so these coordinates are $0$. So $tK$ has at most $i - 1$ independent integer points, and $\lambda_i = \frac1{c_i}$. The product is $\frac{1}{c_1 \cdots c_n} \cdot 2^nc_1 \cdots c_n = 2^n$.
:::

::: solution exr:dgeo-digits
Let $\alpha = (\log_{10}2, \log_{10}3)$. Suppose that $a\log_{10}2 + b\log_{10}3 = c$ with integers $a, b, c$. Then $2^a3^b = 10^c = 2^c5^c$. By unique factorization $c = 0$, then $a = 0$ and $b = 0$. So $1, \log_{10}2, \log_{10}3$ are independent.

The two conditions say that $k\log_{10}2$ modulo $1$ is in $[\log_{10}3.1, \log_{10}3.2)$ and $k\log_{10}3$ modulo $1$ is in $[\log_{10}2.7, \log_{10}2.8)$. Let $\beta$ be the pair of the midpoints and $\varepsilon$ half the length of the shorter interval. By @thm:dgeo-kronecker there are such $k$ above every bound. A search with exact integers finds the first one at $k = 3390$, with $2^{3390} = 3102\ldots$ and $3^{3390} = 2760\ldots$.
:::

::: solution exr:dgeo-line
We have $a \cdot \alpha = (a_1 - a_2)\sqrt2 + a_2$. This is an integer exactly when $a_1 = a_2$. By @cor:dgeo-kronecker-relations the points that are approached are those with $k(\beta_1 + \beta_2) \in \mathbb{Z}$ for all $k \in \mathbb{Z}$, so those with $\beta_1 + \beta_2 \in \mathbb{Z}$.
:::

::: solution exr:dgeo-equality
Let $K$ be the octahedron $|x_1| + \dots + |x_n| \leq 1$, with the volume $\frac{2^n}{n!}$. For a nonzero $x \in \mathbb{Z}^n$ we have $|x|_K = |x_1| + \dots + |x_n| \geq 1$, and $|e_i|_K = 1$ for all $i$. So all minima are $1$, and the product is $\frac{2^n}{n!}$.
:::

::: solution exr:dgeo-lambda-one
*Independence.* Let $a + b\sqrt2 + c\beta = 0$ with rational $a, b, c$. The number $\beta$ is transcendental (A5, @cor:aclo-liouville-transcendental), so $c = 0$. Then $a = b = 0$, because $\sqrt2$ is irrational.

*The exponent $\omega$.* Let $w \geq 1$. For each integer $k \geq w + 1$ there are $p$ and $q \geq 2$ with $|\beta - \frac pq| < q^{-k}$, so $\lVert q\beta \rVert < q^{1-k} \leq q^{-w}$. For a fixed $q$ the number $\lVert q\beta \rVert$ is positive, and $q^{1-k} \to 0$ for $k \to \infty$. So infinitely many different $q$ occur. The vectors $(0, q)$ show $\omega(\alpha) \geq w$ for every $w$.

*The exponent $\lambda$.* By @thm:dgeo-khinchin-transference with $n = 2$ and $\omega = \infty$ we get $\lambda(\alpha) \geq 1$. If $\max(\lVert q\sqrt2 \rVert, \lVert q\beta \rVert) \leq q^{-l}$ for infinitely many $q$, then $\lVert q\sqrt2 \rVert \leq q^{-l}$ for infinitely many $q$. So $\lambda(\alpha) \leq \lambda(\sqrt2) = 1$.
:::

::: solution exr:dgeo-plane-second
If we replace $K$ by $\lambda_1K$, then the product does not change, and the first minimum becomes $1$. A linear map brings $v_1$ to $e_1 = (1, 0)$. So let $\lambda_1 = 1 = |e_1|_K$ and let $s = \lambda_2 \geq 1$.

*The new body.* Let $K$ have the heights $y$ with $|y| \leq H$. At the height $y$ it is a segment with a center $c(y)$ and a half length $m(y)$. Both functions are continuous, because the two end points are a convex and a concave function of $y$ and $K$ is compact. By symmetry $c(-y) = -c(y)$ and $m(-y) = m(y)$. By convexity $m(0) \geq \frac12(m(y) + m(-y)) = m(y)$. As $|e_1|_K = 1$, we have $m(0) = 1$, so $m(y) \leq 1$ for all $y$. Let
$$ M = \{ (x, sy) : |y| \leq H, \ |x - s\,c(y)| \leq m(y) \} . $$
This is a compact set between two graphs, so it has a volume. It is symmetric, and its area is $s\operatorname{vol} K$. It lies in $sK$: for a point $(x, sy)$ of $M$ the distance from $\frac xs$ to $c(y)$ is at most $\frac1sm(y) \leq m(y)$, so $(\frac xs, y) \in K$.

*The contradiction.* Suppose that $s\operatorname{vol} K > 4\operatorname{covol}(\Lambda)$. Choose $t < 1$ such that $\frac{t^2}4s\operatorname{vol} K > \operatorname{covol}(\Lambda)$. By Blichfeldt's lemma for the set $\frac t2M$ there are two different points $z, z'$ of $\frac t2M$ with $z - z' \in \Lambda$. Both are in the convex symmetric body $\frac{ts}2K$, so $|z - z'|_K \leq ts < \lambda_2$. By @prop:dgeo-minima-attained $z - z'$ is a multiple of $e_1$. So $z$ and $z'$ have the same second coordinate $\frac t2sy$. Both are on the segment of $\frac t2M$ at this height, and its length is $t\,m(y) \leq t$. So $|z - z'|_K \leq t < 1 = \lambda_1$. This is impossible for a nonzero vector of $\Lambda$.
:::

::: solution exr:dgeo-quantitative
Let $N = n + 1$ and let $\Lambda$ be the lattice of @eq:dgeo-two-lattices. For $T \geq 1$ let $K_T$ be the box $|x_0| \leq T^n$, $|x_i| \leq \frac1T$ for $i = 1, \dots, n$, with the volume $2^N$. By @lem:dgeo-bad-box for the column $\alpha$ there is $\delta > 0$ with $\lambda_1(K_T, \Lambda) \geq \delta$ for all $T \geq 1$. By @cor:dgeo-second-general
$$ \lambda_N(K_T, \Lambda) \leq M , \qquad M = \frac{C_N}{2^N\delta^n} . $$
Let $\kappa = \max(1, \frac N2M)$. By @lem:dgeo-round for the point $(2\kappa T^n, \beta)$ there are $q$ and $p$ with
$$ |2\kappa T^n - q| \leq \kappa T^n , \qquad |\beta - q\alpha + p|_\infty \leq \frac\kappa T . $$
So $\kappa T^n \leq q \leq 3\kappa T^n$. Take $T = \frac\kappa\varepsilon$, which is at least $1$. Then $q \geq 1$, the errors are at most $\varepsilon$, and $q \leq C\varepsilon^{-n}$ with $C = 3\kappa^{n+1}$. This constant depends on $n$ and $\delta$ only.
:::

::: solution exr:dgeo-khinchin-ends
*Part 1.* For $\alpha = (\sqrt[3]2, \sqrt[3]4)$ we have $\omega = 2$ by @thm:dgeo-perron and $\lambda = \frac12$ by @cor:dgeo-bad-transpose. Both ends are $\frac12$.

For $\omega = \infty$ the left end is $1$. The point $(\sqrt2, \beta)$ with a Liouville number $\beta$ has $\lambda = 1$ (@exr:dgeo-lambda-one).

The right end is $\infty$. A rational point has it, but there are also points with $1, \alpha_1, \alpha_2$ independent. Let $\alpha_1$ be the sum of $10^{-k!}$ over all $k \geq 1$, and let $\alpha_2$ be the sum over all even $k$. For $q = 10^{K!}$ the parts of $q\alpha_1$ and $q\alpha_2$ after the terms with $k \leq K$ are at most $2 \cdot 10^{K!-(K+1)!} = 2q^{-K}$, and the other terms are integers. So $\lambda = \infty$, and then $\omega = \infty$ by the right inequality.

Now let $a + b\alpha_1 + c\alpha_2 = 0$ with integers $a, b, c$. Multiply by $10^{K!}$, and let $\eta_K$ and $\eta'_K$ be the two parts above. Then $b\eta_K + c\eta'_K$ is an integer, and it tends to $0$. So it is $0$ for all large $K$. Let $K$ be even. Then $\eta_K \geq 10^{K!-(K+1)!}$ and $\eta'_K \leq 2 \cdot 10^{K!-(K+2)!}$, so $\eta'_K/\eta_K \to 0$. This gives $b = 0$. As $\eta'_K > 0$, also $c = 0$, and then $a = 0$.

*Part 2, the number $\alpha_1$.* Let $a_1 = 2$ and $a_{k+1} = \lceil q_k^{w-1} \rceil$ for the denominators $q_k$ of the convergents. Then $q_k^w \leq q_{k+1} \leq (q_k^{w-1} + 1)q_k + q_{k-1} \leq 3q_k^w$. By the error formula (T1, @thm:cfr-error)
$$ \frac{1}{6q_k^w} \leq \frac{1}{2q_{k+1}} \leq \lVert q_k\alpha_1 \rVert \leq \frac{1}{q_{k+1}} \leq \frac{1}{q_k^w} . $$
Let $q_k \leq q < q_{k+1}$ with $k \geq 1$. Since convergents are best approximations (T1, @thm:cfr-best-approximation), $\lVert q\alpha_1 \rVert \geq \lVert q_k\alpha_1 \rVert$. So
$$ \lVert q\alpha_1 \rVert \geq \tfrac16q^{-w} \quad \text{for all } q \geq 1 . $$
For $q = 1$ this holds because $\alpha_1$ is between $\frac13$ and $\frac12$.

*The exponent $\omega$.* The vectors $(q_k, 0)$ show $\omega(\alpha) \geq w$ for every $\alpha_2$. Let $w' > w$. By the last bound finitely many $a = (a_1, 0)$ have $\lVert a \cdot \alpha \rVert \leq |a|_\infty^{-w'}$. Let $a_2 \neq 0$ and $h = |a|_\infty$. The set of all $\alpha_2 \in [0, 1]$ with $\lVert a_1\alpha_1 + a_2\alpha_2 \rVert \leq h^{-w'}$ has at most the measure $2h^{-w'}$. There are at most $8h$ vectors $a$ with $|a|_\infty = h$, and the sum of $16h^{1-w'}$ over $h$ converges, since $w' > 2$. By the lemma of Borel and Cantelli (N6, @prop:mct-borel-cantelli) almost every $\alpha_2$ satisfies finitely many of the inequalities. Take $w' = w + \frac1j$ for $j = 1, 2, \dots$. So $\omega(\alpha) = w$ for almost every $\alpha_2$.

*The exponent $\lambda$.* Let $\frac w{w+2} < l < 1$. For $H = 2^j$ with $j \geq 1$ let $N(H)$ be the number of all $q$ with $H \leq q < 2H$ and $\lVert q\alpha_1 \rVert \leq H^{-l}$. If $\max_i\lVert q\alpha_i \rVert \leq q^{-l}$ for such a $q$, then $q$ is counted, and $\lVert q\alpha_2 \rVert \leq H^{-l}$. The set of all $\alpha_2 \in [0, 1]$ for which this happens has at most the measure $2N(H)H^{-l}$. We show that the sum of $N(H)H^{-l}$ over all $H$ converges. Then the lemma of Borel and Cantelli gives $\lambda(\alpha) \leq l$ for almost every $\alpha_2$.

Let $\Lambda$ be the lattice of all $(q, q\alpha_1 - p)$ in the plane, and let $K$ be the box $|x| \leq 2H$, $|y| \leq H^{-l}$ with the area $8H^{1-l}$. Then $N(H)$ is at most the number of points of $\Lambda$ in $K$. As the area is more than $4$, we have $\lambda_1 \leq 1$. Let $v_1, v_2$ attain the minima.

- If $\lambda_2 > 1$, then all points of $\Lambda$ in $K$ are integer multiples of $v_1$. Their number is at most $1 + 2/\lambda_1$.
- If $\lambda_2 \leq 1$, let $r$ be the index of $\Lambda' = \mathbb{Z}v_1 + \mathbb{Z}v_2$ in $\Lambda$. The parallelogram of all $sv_1 + tv_2$ with $0 \leq s, t < 1$ has the area $r$ and lies in $2K$. Its translates by the points of one coset of $\Lambda'$ in $K$ are disjoint, and they lie in $3K$. So a coset has at most $\frac9r\operatorname{vol} K$ points in $K$, and the $r$ cosets together have at most $72H^{1-l}$.

It remains to bound $\lambda_1$ from below. Let $v_1 = (q, y)$. If $q = 0$, then $|y| \geq 1 > H^{-l}$, which contradicts $\lambda_1 \leq 1$. So $q \neq 0$ and $|y| \geq \frac16|q|^{-w}$. Then $\lambda_1 \geq \frac{|q|}{2H}$ and $\lambda_1 \geq \frac16H^l|q|^{-w}$. Multiply the power $w$ of the first bound by the second one. This gives $\lambda_1^{w+1} \geq cH^{l-w}$, where $c > 0$ depends only on $w$. So there is a number $C$ that depends only on $w$ with
$$ N(H)H^{-l} \leq C\bigl(H^{-l} + H^{(w-l)/(w+1) - l} + H^{1-2l}\bigr) . $$
The second exponent is $\frac{w - l(w+2)}{w+1} < 0$. The third is negative, since $l > \frac w{w+2} > \frac12$. So the sum over all $H = 2^j$ converges.

Take a sequence of such $l$ with the limit $\frac w{w+2}$. For almost every $\alpha_2$ we get $\omega(\alpha) = w$ and $\lambda(\alpha) \leq \frac w{w+2}$. By @thm:dgeo-khinchin-transference equality holds. For the right end with a finite $\omega > 2$ we refer to Jarník's paper.
:::

::: solution exr:dgeo-cube-roots
The program in `examples/T8/lattices` finds the following list.

| $q$ | $1$ | $3$ | $7$ | $12$ | $46$ | $177$ | $681$ | $858$ | $2620$ | $5921$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| error | $0.4126$ | $0.2378$ | $0.1806$ | $0.1191$ | $0.0436$ | $0.0300$ | $0.0201$ | $0.0123$ | $0.0092$ | $0.0075$ |
| $\sqrt q \cdot \text{error}$ | $0.413$ | $0.412$ | $0.478$ | $0.412$ | $0.296$ | $0.399$ | $0.525$ | $0.359$ | $0.473$ | $0.574$ |

The smallest product is $0.2959\ldots$ at $q = 46$. By @cor:dgeo-bad-transpose the products of all $q$ are above one positive bound.
:::

::: solution exr:dgeo-lean
Write `Int.fract t` for the part of $t$ after the decimal point. The number of the square is the pair of the integer parts of $N$ times this part. The lemma `box_lt` says that such a number is below $N$. The lemma `close` says that two numbers with the same box differ by an integer up to less than $\frac1N$. The $N^2 + 1$ values of $k$ go into $N^2$ squares, so two of them share a square. Their difference is $q$.

```lean
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic

theorem box_lt {N : ℕ} (hN : 0 < N) (t : ℝ) :
    ⌊(N : ℝ) * Int.fract t⌋₊ < N := by
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have h0 := Int.fract_nonneg t
  rw [Nat.floor_lt (by positivity)]
  nlinarith [Int.fract_lt_one t]

theorem close {N : ℕ} (hN : 0 < N) (s t : ℝ)
    (h : ⌊(N : ℝ) * Int.fract s⌋₊ = ⌊(N : ℝ) * Int.fract t⌋₊) :
    |t - s - ((⌊t⌋ - ⌊s⌋ : ℤ) : ℝ)| < 1 / N := by
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have a := Nat.floor_le (mul_nonneg hN'.le (Int.fract_nonneg s))
  have b := Nat.lt_floor_add_one ((N : ℝ) * Int.fract s)
  have c := Nat.floor_le (mul_nonneg hN'.le (Int.fract_nonneg t))
  have d := Nat.lt_floor_add_one ((N : ℝ) * Int.fract t)
  rw [h] at a b
  have e : t - s - ((⌊t⌋ - ⌊s⌋ : ℤ) : ℝ) = Int.fract t - Int.fract s := by
    push_cast [Int.fract]; ring
  rw [e, abs_lt, neg_lt, lt_div_iff₀ hN', lt_div_iff₀ hN']
  constructor <;> linarith

theorem dirichlet_two (x y : ℝ) (N : ℕ) (hN : 0 < N) :
    ∃ q : ℕ, ∃ a b : ℤ, 0 < q ∧ q ≤ N ^ 2 ∧
      |q * x - a| < 1 / N ∧ |q * y - b| < 1 / N := by
  let f : ℕ → ℕ × ℕ := fun k =>
    (⌊(N : ℝ) * Int.fract (k * x)⌋₊, ⌊(N : ℝ) * Int.fract (k * y)⌋₊)
  have hc : (Finset.range N ×ˢ Finset.range N).card
      < (Finset.range (N ^ 2 + 1)).card := by
    simp [Finset.card_product, sq]
  have hm : ∀ k ∈ Finset.range (N ^ 2 + 1),
      f k ∈ Finset.range N ×ˢ Finset.range N := fun k _ => by
    simp only [f, Finset.mem_product, Finset.mem_range]
    exact ⟨box_lt hN _, box_lt hN _⟩
  obtain ⟨k, hk, l, hl, hne, he⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to hc hm
  wlog hkl : k < l generalizing k l
  · exact this l hl k hk hne.symm he.symm (by omega)
  have h1 := close hN _ _ (congrArg Prod.fst he)
  have h2 := close hN _ _ (congrArg Prod.snd he)
  have hq : ((l - k : ℕ) : ℝ) = l - k := by
    rw [Nat.cast_sub hkl.le]
  have hl' := Finset.mem_range.mp hl
  refine ⟨l - k, ⌊(l : ℝ) * x⌋ - ⌊(k : ℝ) * x⌋,
    ⌊(l : ℝ) * y⌋ - ⌊(k : ℝ) * y⌋, by omega, by omega, ?_, ?_⟩
  · rw [hq, sub_mul]; exact h1
  · rw [hq, sub_mul]; exact h2
```
:::
