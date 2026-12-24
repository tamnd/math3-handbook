---
title: Solutions
---

## Check yourself

::: answer chk:kazh-opening
1. The largest one is $\|\pi(3)f_n - f_n\|^2 = \frac6n$. It is less than $\frac{1}{100}$ exactly for $n > 600$.
2. It moves $v$ by $|i - 1||v| = \sqrt2\,|v|$. The multiples of $4$ fix $v$.
3. The mean $\bar v$ is a finite sum. For an infinite group there is no mean over all elements in general.
:::

::: answer chk:kazh-pairs
1. In a representation without fixed vectors $\neq 0$ the element $1$ acts as $-1$. So it moves $v$ by $2\|v\|$, and the pairs are those with $\varepsilon \leq 2$. This is the number $\sqrt{2m/(m - 1)}$ for $m = 2$.
2. No vector $v$ is moved by more than $2\|v\|$. So for $\varepsilon > 2$ each vector $\neq 0$ is $(S, \varepsilon)$-invariant, and each representation on a space $\neq 0$ would have a fixed vector $\neq 0$. But in $\ell^2(G)$ with the action by translations, the complement of the fixed vectors is a representation without one, and it is not $0$ since $\delta_1$ is not fixed for $G \neq 1$.
3. By @lem:kazh-near with $\varepsilon = 1$ and $\delta = \frac{1}{10}$ we have $\|v - Pv\| \leq \frac{1}{10}$. So $\|Pv\|^2 = 1 - \|v - Pv\|^2 \geq \frac{99}{100}$, and $\|Pv\| \geq 0.994$.
:::

::: answer chk:kazh-first
1. Only finitely many primes divide the denominators of the entries of finitely many matrices and their inverses. The same primes are enough for all products, so the matrix $e_{12}(\frac1p)$ with another prime $p$ is not a product of them. By @thm:kazh-generated the group does not have property (T).
2. It is $\mathbb{Z}/2 \times \mathbb{Z}/3$, with $6$ elements.
3. It is finite. As a finitely generated subgroup of a group of polynomial growth it has polynomial growth, so it is amenable, and it has property (T) as a quotient of $G$.
:::

::: answer chk:kazh-affine
1. $b(k) = kw$. The point $x$ is fixed if $x + kw = x$ for all $k$, so there is a fixed point exactly if $w = 0$. Then all points are fixed.
2. The centre is the midpoint, and there $r = 1 = \varrho$. At $a$ we have $r(a) = 2$, and $r(b) = 2$. The inequality says $4 \leq 8 + 8 - 4 = 12$.
3. $\|u(x) - u(y)\|^2 = 2 - 2e^{-\ln 2} = 1$, so the distance is $1$. For $\|x - y\| \to \infty$ the inner product $e^{-\|x - y\|^2/2}$ is positive and goes to $0$.
:::

::: answer chk:kazh-zuk
1. $1 - (-1) = 2$ is not in $S$, so the graph has two vertices and no edge. It is not connected.
2. $2(2 - \frac{1}{\lambda_1}) = 1$ gives $\lambda_1 = \frac23$.
3. The edges are $\{ a^{-1}, a \}$, $\{ a^{-1}, b \}$ and $\{ b^{-1}, a \}$. So the graph is the path $b, a^{-1}, a, b^{-1}$ with $\lambda_1 = \frac12$. The relation says $b = a^{-2}$, so the group is $\mathbb{Z}$. This is the second case of @ex:kazh-zuk-first.
:::

::: answer chk:kazh-sl3
1. If $\mathbb{Z}^2$ fixes $v$, then $\mu_v$ has the mass $\|v\|^2$ at the point $0$ and nothing elsewhere. For the eigenvector the mass is at $\theta_0$.
2. Then only $\mu(lE_+) = \mu_{\pi(u)v}(E_+)$ is compared with $\mu(E_+)$, and there is no second disjoint image. No proof can exist: the matrices $u^k$ and $\mathbb{Z}^2$ form an infinite solvable group $G$. By the proof of @thm:kazh-amenable $\ell^2(G)$ has almost invariant vectors. Extended by $0$ they are almost invariant for the same elements in $\ell^2(\mathbb{Z}^2 \rtimes SL(2, \mathbb{Z}))$. But $\mathbb{Z}^2$ is infinite and fixes no function $\neq 0$ there.
3. The matrix is $ul$. It sends $E_+$ into $W_+$, since $l$ and $u$ map $W_+$ into itself.
:::

::: answer chk:kazh-expanders
1. $\cos\frac{2\pi}{n} > 0.99$ means $\frac{2\pi}{n} < 0.14154$, so $n \geq 45$.
2. At least $\frac42 \cdot 0.1 \cdot 500 = 100$ edges.
3. $\mathbb{Z}$ has no Kazhdan pair. The functions on $\mathbb{Z}/n$ with the sum $0$ have no fixed vector $\neq 0$, but no $\varepsilon > 0$ works for all $n$.
:::

::: answer chk:kazh-computer
1. $\Delta = 1 - s$ and $\Delta^2 = 1 - 2s + s^2 = 2\Delta$. So $\Delta^2 - \varepsilon\Delta = (2 - \varepsilon)\Delta = \frac{2 - \varepsilon}{2}\Delta^*\Delta$. This is a sum of squares for $\varepsilon \leq 2$. For $\varepsilon > 2$ it is negative in the representation with $s \mapsto -1$.
2. In the representation in which each $g$ acts as $1$ the element $b + R\Delta$ is the sum of the $b_g$. If the sum is negative, $b + R\Delta$ is no sum of squares. It is never positive, since it is minus the sum of the squares of the coefficient sums of the $\xi_i$. So it is $0$ only if each $\xi_i$ has the coefficient sum $0$.
3. $R \leq 10^{-6} \cdot 4^2 \cdot 10^4 = 0.16$.
:::

## Exercises

::: solution exr:kazh-integers
Let $M \geq 1$ be larger than all $|k|$ with $k \in S$. Since $|e^{ix} - 1| \leq |x|$, each $k \in S$ moves $1$ by at most $M|\theta|$. Take $\theta = \min(1, \frac{\varepsilon}{2M})$. Then $M|\theta| < \varepsilon$, so $v = 1$ is $(S, \varepsilon)$-invariant. Since $0 < \theta < 2\pi$, we have $e^{i\theta} \neq 1$, and $1 \in \mathbb{Z}$ fixes only $0$. So no pair $(S, \varepsilon)$ is a Kazhdan pair of $\mathbb{Z}$.
:::

::: solution exr:kazh-free
*A quotient.* The map $F_2 \to \mathbb{Z}$ with $a \mapsto 1$ and $b \mapsto 0$ is surjective. By @cor:kazh-abelian $F_2$ does not have property (T).

*A tree.* $F_2$ acts from the left on its Cayley graph, which is a tree. An edge from $x$ to $xs$ with $s \in \{ a, b \}$ goes to the edge from $gx$ to $gxs$, so the direction is kept and there are no inversions. Only $1$ fixes a vertex. So $F_2$ does not have property FA, and by @cor:kazh-fa it does not have property (T).
:::

::: solution exr:kazh-complete
Let $f$ have the sum $0$. Then $(Af)(x) = \frac{1}{n - 1}\sum_{y \neq x} f(y) = -\frac{f(x)}{n - 1}$. So all eigenvalues of $1 - A$ except the simple eigenvalue $0$ are $1 + \frac{1}{n - 1} = \frac{n}{n - 1}$, and this is the gap. It is more than $1$ for all $n$. But the number $n - 1$ of edges at a vertex is not bounded, and in an expander family it is a fixed number $d$.
:::

::: solution exr:kazh-constant-one
$\varepsilon = \sqrt{2(2 - 1)} = \sqrt2$. In the complete bipartite graph $(Af)(x)$ is the mean of $f$ over the other side. So $A$ has rank $2$, and it is $0$ on the functions with the mean $0$ on each side. The constant function has the eigenvalue $1$ of $A$. The function that is $1$ on one side and $-1$ on the other has the eigenvalue $-1$. So $1 - A$ has the eigenvalues $0$, $1$ (with the multiplicity $2m - 2 \geq 2$) and $2$, and $\lambda_1 = 1$.
:::

::: solution exr:kazh-generators
Each $s \in S$ is a product of elements of $S'$ and their inverses. Let $m \geq 1$ be a number such that at most $m$ factors are enough for every $s \in S$. Take $\varepsilon' = \frac{\varepsilon}{m}$. Let $v$ be an $(S', \varepsilon')$-invariant vector of a representation $\pi$. An inverse moves $v$ by the same length: $\|\pi(t^{-1})v - v\| = \|v - \pi(t)v\|$. For a product $\|\pi(gh)v - v\| \leq \|\pi(g)v - v\| + \|\pi(h)v - v\|$. So each $s \in S$ moves $v$ by less than $m\varepsilon'\|v\| = \varepsilon\|v\|$. Hence $\pi$ has a fixed vector $\neq 0$.
:::

::: solution exr:kazh-plane
Let $B$ be the matrix with a row for each point and a column for each line, with the entry $1$ if the point is on the line. The entry of $BB^{\mathsf T}$ for two points is the number of the lines through both. So $BB^{\mathsf T} = qI + J$, where all entries of $J$ are $1$. Its eigenvalues are $q + (q^2 + q + 1) = (q + 1)^2$, once, for the constant vector, and $q$, with the multiplicity $q^2 + q$.

All vertices have $q + 1$ neighbours, so $A = \frac{1}{q + 1}\begin{pmatrix} 0 & B \\ B^{\mathsf T} & 0 \end{pmatrix}$. The matrix $B$ is square and invertible. If $BB^{\mathsf T}x = \sigma^2x$ with $\sigma > 0$ and $x \neq 0$, then $\big( x, \pm\frac1\sigma B^{\mathsf T}x \big)$ are eigenvectors of the block matrix for $\pm\sigma$. An orthonormal basis of eigenvectors $x$ gives in this way as many independent vectors as the graph has vertices. So the eigenvalues of $A$ are $\pm1$, once each, and $\pm\frac{\sqrt q}{q + 1}$. The eigenvalue $1$ is simple, so the graph is connected, and
$$ \lambda_1 = 1 - \frac{\sqrt q}{q + 1} . $$
The inequality $\frac{\sqrt q}{q + 1} < \frac12$ is equivalent to $(\sqrt q - 1)^2 > 0$, which holds for all $q \geq 2$.
:::

::: solution exr:kazh-index
By @thm:kazh-generated $G$ is finitely generated, so $H$ is too (@thm:wmet-finite-index). By @thm:kazh-delorme-guichardet it is enough to show that $H$ has property (FH). Let $\alpha$ be an affine isometric action of $H$ on a real Hilbert space $\mathcal{H}$.

Let $\mathcal{K}$ be the set of the maps $f \colon G \to \mathcal{H}$ with $f(gh) = \alpha(h)^{-1}f(g)$ for all $g \in G$ and $h \in H$. Choose $g_1, \dots, g_n$ with $G = g_1H \sqcup \dots \sqcup g_nH$. A map $f \in \mathcal{K}$ is fixed by the values $f(g_1), \dots, f(g_n)$, and these can be arbitrary. So $\mathcal{K}$ is a copy of the Hilbert space $\mathcal{H}^n$.

$G$ acts on $\mathcal{K}$ by $(\gamma f)(x) = f(\gamma^{-1}x)$. In the coordinates of $\mathcal{H}^n$ write $\gamma^{-1}g_i = g_jh$ with $h \in H$. Then $(\gamma f)(g_i) = f(g_jh) = \alpha(h)^{-1}f(g_j)$. The map $i \mapsto j$ is a permutation. So $\gamma$ permutes the $n$ coordinates and applies an affine isometry to each. This is an affine isometric action of $G$ on $\mathcal{H}^n$. Since $G$ has property (FH), some $f \in \mathcal{K}$ is fixed by $G$. Then $f$ is a constant map with a value $z$, and $z = f(h) = \alpha(h)^{-1}f(1) = \alpha(h)^{-1}z$ for all $h \in H$. So $z$ is a fixed point of $\alpha$.
:::

::: solution exr:kazh-one-end
Let $G$ be infinite with property (T). It is finitely generated, so by @thm:gend-number it has one, two or infinitely many ends. An infinite group does not have $0$ ends.

Suppose that $G$ has two ends. By @thm:gend-two it has a subgroup of finite index that is isomorphic to $\mathbb{Z}$. By @exr:kazh-index $\mathbb{Z}$ would have property (T), a contradiction.

Suppose that $G$ has infinitely many ends. By @thm:bsth-stallings $G$ is an amalgam $A *_C B$ with $C \neq A$ and $C \neq B$, or it is an HNN extension. In the first case @thm:bsth-fa shows that $G$ does not have property FA. An HNN extension has a surjective homomorphism to $\mathbb{Z}$ that sends the stable letter to $1$, so the same theorem applies. Both cases contradict @cor:kazh-fa.
:::

::: solution exr:kazh-extension
Both groups are finitely generated by @thm:kazh-generated. Generators of $N$ together with one element of $G$ for each generator of $G/N$ generate $G$. By @thm:kazh-delorme-guichardet it is enough to show that $G$ has property (FH).

Let $\alpha$ be an affine isometric action of $G$ on $\mathcal{H}$ with the linear part $\pi$. The group $N$ has property (FH), so the set $\mathcal{F}$ of the points that $N$ fixes is not empty. Let $z \in \mathcal{F}$. For $y \in \mathcal{H}$ and $n \in N$ we have $\alpha(n)y - \alpha(n)z = \pi(n)(y - z)$. So $y \in \mathcal{F}$ exactly if $y - z$ is in the closed subspace $\mathcal{H}^N$ of the vectors that $\pi(N)$ fixes, and $\mathcal{F} = z + \mathcal{H}^N$.

Since $N$ is normal, $G$ maps $\mathcal{F}$ onto itself: for $y \in \mathcal{F}$ we have $\alpha(n)\alpha(g)y = \alpha(g)\alpha(g^{-1}ng)y = \alpha(g)y$. The subgroup $N$ acts on $\mathcal{F}$ as the identity, so $G/N$ acts on $\mathcal{F}$. We take $z$ as the origin of $\mathcal{F}$. Then $\mathcal{F}$ is the Hilbert space $\mathcal{H}^N$, and $G/N$ acts on it by $x \mapsto \pi(g)x + (\alpha(g)z - z)$, an affine isometric action. It has a fixed point by property (FH) of $G/N$, and this is a fixed point of $G$.
:::

::: solution exr:kazh-embedding
Let $V$ be the set of the vertices, $\varphi \colon V \to \mathcal{H}$, and $m = \frac1n\sum_x \varphi(x)$. We may take the finite-dimensional span of the values for $\mathcal{H}$, with orthonormal coordinates. For each coordinate, and so for $\varphi$ itself,
$$ \lambda_1 \sum_x \|\varphi(x) - m\|^2 \leq \frac1d \sum_{\{x,y\}} \|\varphi(x) - \varphi(y)\|^2 , $$
with the sum over the edges on the right. There are $\frac{dn}{2}$ edges, and each one has at most the length $b$ in $\mathcal{H}$. So the right side is at most $\frac{nb^2}{2}$. The mean over all pairs $(x, y) \in V \times V$ is therefore
$$ \frac{1}{n^2} \sum_{x,y} \|\varphi(x) - \varphi(y)\|^2 = \frac2n \sum_x \|\varphi(x) - m\|^2 \leq \frac{b^2}{\lambda_1} . $$

At a distance of at most $r$ from a vertex there are at most $1 + d + \dots + d^r < d^{r+1} \leq \frac n2$ vertices. So for at least half of all pairs $d(x, y) > r$, and for these $\|\varphi(x) - \varphi(y)\| \geq ar$. The mean is at least $\frac12a^2r^2$. Hence $\frac12a^2r^2 \leq b^2/\lambda_1$, which is the inequality $\frac ba \geq r\sqrt{\lambda_1/2}$.

In an expander family $\lambda_1 \geq c$ and $d$ is fixed. The largest $r$ is about $\log n/\log d$, so the ratio $\frac ba$ grows at least like a constant times $\log n$. No number is large enough for all graphs of the family.
:::

::: solution exr:kazh-free-pair
We follow the proof of @thm:kazh-relative with the square $Q$ of the points with $|x|, |y| < \frac16$. For $|x| \geq \frac16$ we have $|e(x) - 1|^2 = 4\sin^2\pi x \geq 1$. So $\mu(|x| \geq \frac16) \leq \varepsilon^2$, and the complement of $Q$ has at most the measure $2\varepsilon^2$.

The coordinates of $u^2(x, y) = (x + 2y, y)$ and $l^2(x, y) = (x, 2x + y)$ for $(x, y) \in Q$ are less than $\frac36 = \frac12$ in absolute value, so there is no wrapping around the torus. For $x > 0$, $y \geq 0$ the first image has a first coordinate that is larger than its second one, and in the second image it is the other way. So $u^2E_+$ and $l^2E_+$ are disjoint subsets of $W_+$. For $x \leq 0$, $y > 0$ the images under the inverses are $(x - 2y, y)$ and $(x, y - 2x)$. They are in $W_-$, the first one with $|x - 2y| > |y|$ and the second one with $|y - 2x| > |x|$. So these images are disjoint too.

The transposed matrix of $u^2$ is $l^2$, so @eq:kazh-transpose and @lem:kazh-measure give as before $\mu(E_\pm) \leq 2\varepsilon + r_\pm$, now with $r_+ + r_- \leq 2\varepsilon^2$. Together
$$ 1 \leq 4\varepsilon + r_+ + r_- + 2\varepsilon^2 \leq 4\varepsilon + 4\varepsilon^2 . $$
For $\varepsilon = \frac15$ the right side is $0.96$, a contradiction.
:::

::: solution exr:kazh-explicit
*Projections for Borel sets.* By polarization @lem:kazh-measure gives complex measures $\mu_{v,w}$ on $\mathbb{T}^2$ with $\langle \pi(m)v, w \rangle = \int e(m \cdot \theta) \, d\mu_{v,w}(\theta)$. They are the only ones, so $\mu_{v,w}$ is linear in $v$ and conjugate linear in $w$, and $\mu_{v,v} = \mu_v$ has the total mass $\|v\|^2$. Hence each bounded Borel function $f$ on $\mathbb{T}^2$ gives a bounded operator $E(f)$ with $\langle E(f)v, w \rangle = \int f \, d\mu_{v,w}$, and $E(\bar f) = E(f)^*$.

We have $E(fh) = E(f)E(h)$ if $f$ and $h$ are combinations of the functions $e(m \cdot \theta)$. For fixed $h$ this says that the measures $h\mu_{v,w}$ and $\mu_{E(h)v,w}$ have the same integrals of these functions $f$. So they are equal, and the formula holds for all bounded Borel functions $f$. Now fix such an $f$. The formula says that $f\mu_{v,w}$ and $\mu_{v,E(f)^*w}$ agree on the combinations $h$, so they are equal too, and the formula holds for all $f$ and $h$.

For a Borel set $B$ let $E(B)$ be the operator of its indicator function. Then $E(B)^2 = E(B) = E(B)^*$, so $E(B)$ is an orthogonal projection, and $\|E(B)v\|^2 = \mu_v(B)$. For disjoint sets the product of the projections is $0$, so the parts of a vector in them are orthogonal. By @eq:kazh-transpose
$$ E(B)\pi(g) = \pi(g)E(g^{\mathsf T}B) , \qquad \text{so} \qquad \|E(B)\pi(g)v\| = \|E(g^{\mathsf T}B)v\| . $$

*The inequality.* Let $v$ be a unit vector that $e_1, e_2, u, l$ move by at most $\varepsilon < \frac12$, and suppose that $\mathbb{Z}^2$ fixes no vector $\neq 0$. We use $Q$ and $E_\pm = W_\pm \cap Q$ as in the text. Let $p_\pm = \|E(E_\pm)v\|$. The complement of $Q$ has at most the measure $\varepsilon^2$, so
$$ p_+^2 + p_-^2 \geq 1 - \varepsilon^2 . $$
Let $w = \pi(l)v - v$, so $\|w\| \leq \varepsilon$. Since $l^{\mathsf T} = u$, the formula above with $B = E_+$ and with $B = u^{-1}E_-$ gives
$$ \begin{aligned} \|E(uE_+)v\| &= \|E(E_+)(v + w)\| \geq p_+ - \|E(E_+)w\| , \\ p_- = \|E(E_-)v\| &= \|E(u^{-1}E_-)(v + w)\| \leq \|E(u^{-1}E_-)v\| + \|E(u^{-1}E_-)w\| . \end{aligned} $$
The sets $E_+ \subseteq W_+$ and $u^{-1}E_- \subseteq W_-$ are disjoint, so the parts of $w$ in them are orthogonal, and the sum of the squares of their lengths is at most $\varepsilon^2$. By the triangle inequality in $\mathbb{R}^2$
$$ \big( \|E(uE_+)v\|^2 + \|E(u^{-1}E_-)v\|^2 \big)^{1/2} \geq (p_+^2 + p_-^2)^{1/2} - \varepsilon \geq \sqrt{1 - \varepsilon^2} - \varepsilon > 0 . $$
The same holds for $lE_+$ and $l^{-1}E_-$ with $\pi(u)$. The four sets $uE_+$, $lE_+$, $u^{-1}E_-$, $l^{-1}E_-$ are disjoint. So
$$ 1 \geq 2\big( \sqrt{1 - \varepsilon^2} - \varepsilon \big)^2 . $$

*The angle.* Let $\varepsilon = \sin\varphi$ with $0 \leq \varphi < 30^\circ$. Then $\sqrt{1 - \varepsilon^2} - \varepsilon = \cos\varphi - \sin\varphi = \sqrt2\cos(\varphi + 45^\circ)$. The inequality says $\cos(\varphi + 45^\circ) \leq \frac12$, so $\varphi \geq 15^\circ$.

Now let $v$ be an $(S, \sin 15^\circ)$-invariant unit vector. The finitely many elements of $S$ move it by at most some $\varepsilon < \sin 15^\circ$. So $\mathbb{Z}^2$ fixes a vector $\neq 0$. The number in [@shalom1999] is $\frac{1}{10}$.
:::

::: solution exr:kazh-frobenius
*The best number.* The matrix of the multiplication by $\Delta$ on $\mathbb{R}[G]$ is symmetric and commutes with the multiplications from the other side. If $\varepsilon$ is at most its least positive eigenvalue $\varepsilon_0$, then the matrix of $c = \Delta^2 - \varepsilon\Delta$ is positive semidefinite. Its square root is a polynomial in this matrix, so it is the multiplication by an element $q = q^*$ of $\mathbb{R}[G]$, and $c = q^*q$. If $\varepsilon > \varepsilon_0$, then $c$ has a negative eigenvalue in this representation, so it is no sum of squares. The program gives $\varepsilon_0 = 1.835752$.

We can check this by hand. Besides the representations with $a \mapsto 1$, which give $0$ and $4 - 2 - 2\cos\frac{2\pi}{3} = 3$, there are two of dimension $3$. There $a$ is diagonal with the entries $\zeta, \zeta^2, \zeta^4$, for $\zeta = e^{2\pi i/7}$ or its inverse, and $t$ permutes the coordinates. So $t + t^{-1} = J - I$, and $\Delta = 5 - (C + J)$ with the diagonal matrix $C$ of the numbers $2\cos\frac{2\pi j}{7}$ for $j = 1, 2, 4$. These numbers are the roots of $h(y) = y^3 + y^2 - 2y - 1$. The characteristic polynomial of $C + J$ is $h(y) - h'(y) = y^3 - 2y^2 - 4y + 1$. Its largest root is $3.164248$, and $\varepsilon_0 = 5 - 3.164248$.

*The certificates.* The function `Certificate` gives

| denominator | $10^2$ | $10^3$ | $10^6$ |
|---|---|---|---|
| $\varepsilon'$ | 0.0864 | 1.6859 | 1.8348 |

All three are proofs with exact fractions. So even two decimal places prove property (T), but with a poor constant. A finite group has the property anyway. The same steps with a program for the search work for infinite groups.
:::

::: solution exr:kazh-lean-gap
The inequality is equivalent to $\sqrt2 < \frac32$, and this holds since $(\frac32)^2 = \frac94 > 2$.

```lean
theorem seven_generators_gap : (1 : ℝ) / 2 < 1 - √2 / 3 := by
  have h : √2 < 3 / 2 := (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
  linarith
```
:::
