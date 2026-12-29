---
title: John's theorem
---

## Contact points

By @eq:jhne-affine we may move a convex body $K$ with interior points so that $\mathcal{E}_K = B$. Then $B \subseteq K$, and the points where the sphere meets the boundary of $K$ decide whether $B$ is the largest ellipsoid. A *contact point* of $K$ is a point $u$ with $|u| = 1$ in the boundary of $K$.

::: lemma lem:jhne-contact (Contact points) {lean="none: Mathlib has no contact points of a convex body"}
Let $K$ be a convex body with $B \subseteq K$, and let $|u| = 1$. Then $u$ is a contact point of $K$ if and only if $h_K(u) = 1$. In this case $K$ lies in the half-space $\langle x, u \rangle \le 1$.
:::

::: proof
Let $h_K(u) = 1$. Then $u \in B \subseteq K$, and $\langle (1 + t)u, u \rangle = 1 + t > h_K(u)$ for $t > 0$, so $(1 + t)u \notin K$. Thus $u$ lies in the boundary of $K$.

Conversely, let $u$ lie in the boundary of $K$. By @thm:cvxh-support there is a vector $v \ne 0$ with $\langle x, v \rangle \le \langle u, v \rangle$ for all $x \in K$. Since $B \subseteq K$, this gives $|v| = h_B(v) \le \langle u, v \rangle \le |u| |v| = |v|$. So equality holds in the inequality of Cauchy and Schwarz, and $v = |v| u$. Then $h_K(u) = h_K(v)/|v| \le \langle u, v \rangle / |v| = 1$, and $h_K(u) \ge \langle u, u \rangle = 1$. The last claim is $h_K(u) = 1$.
:::

::: definition def:jhne-decomposition (John decomposition of the identity) {lean="none: Mathlib has Matrix.vecMulVec for the matrices u u^T, and no such decompositions"}
Let $u_1, \dots, u_m$ be unit vectors in $\mathbb{R}^n$ and let $c_1, \dots, c_m > 0$. They form a **John decomposition of the identity** if
$$ \sum_{i=1}^m c_i u_i = 0 \qquad \text{and} \qquad \sum_{i=1}^m c_i u_i u_i^T = I . $$ {#eq:jhne-decomposition}
:::

The second identity applied to $x$ and paired with $x$ gives $|x|^2 = \sum_i c_i \langle x, u_i \rangle^2$. The trace of $u_i u_i^T$ is $|u_i|^2 = 1$, so the trace of the second identity gives $\sum_i c_i = n$. With $x = u_j$ we get $1 = \sum_i c_i \langle u_j, u_i \rangle^2 \ge c_j$, so each $c_j \le 1$.

## The theorem

::: theorem thm:jhne-john (John's theorem) {lean="none: Mathlib has no John ellipsoid"}
Let $K \subseteq \mathbb{R}^n$ be a convex body with $B \subseteq K$. Then $\mathcal{E}_K = B$ if and only if some contact points $u_1, \dots, u_m$ of $K$ and some weights $c_1, \dots, c_m > 0$ form a John decomposition of the identity. In this case $m \le n(n + 3)/2$ points are enough. If $K = -K$, the points can be taken in pairs $\pm u_j$, with at most $n(n + 1)/2$ pairs.
:::

The plan of the proof:

1. A decomposition gives $\operatorname{tr} A \le n$ for each ellipsoid $AB + b$ in $K$, so $\det A \le 1$.
2. If no decomposition exists, separation in the space of pairs $(G, w)$ gives a matrix $H$ with $\operatorname{tr} H = 0$ and a vector $v$ with $\langle Hu, u \rangle + \langle v, u \rangle < 0$ at all contact points.
3. The ellipsoids $(I + tH)B + tv$, made larger by a factor $1 + O(t)$, then lie in $K$ and have a larger volume than $B$ for small $t > 0$.
4. Carathéodory's theorem bounds the number of points.

::: proof
*Step 1.* Let $u_i$ and $c_i$ form a decomposition with contact points, and let $AB + b \subseteq K$ with $A$ positive definite. By @eq:jhne-support and @lem:jhne-contact, $|Au_i| + \langle b, u_i \rangle \le h_K(u_i) = 1$, and $\langle Au_i, u_i \rangle \le |Au_i|$. Multiply by $c_i$ and add:
$$ \operatorname{tr} A = \operatorname{tr}\Big( A \sum_i c_i u_i u_i^T \Big) = \sum_i c_i \langle Au_i, u_i \rangle \le \sum_i c_i - \Big\langle b, \sum_i c_i u_i \Big\rangle = n . $$
The inequality of the means for the eigenvalues of $A$ gives $\det A \le (\operatorname{tr} A / n)^n \le 1$. So no ellipsoid in $K$ has a larger volume than $B$, and $\mathcal{E}_K = B$.

*Step 2.* Let $\mathcal{E}_K = B$, and let $C$ be the set of contact points. If $K \subseteq RB$, then $\langle x, u \rangle \le \langle x, v \rangle + R|u - v|$ for $x \in K$, so $h_K$ is continuous. By @lem:jhne-contact, $C = \{ u \in S^{n-1} : h_K(u) = 1 \}$, a compact set. If $C$ were empty, then $h_K > 1$ on the compact sphere, so $h_K \ge 1 + \delta$ there for some $\delta > 0$, and $(1 + \delta)B \subseteq K$, which is impossible. Let $W$ be the space of pairs $(G, w)$ of a symmetric $n \times n$ matrix and a vector, with the scalar product $\operatorname{tr}(GG') + \langle w, w' \rangle$. Its dimension is $n(n + 1)/2 + n = n(n + 3)/2$. Let $\varphi(u) = (u u^T, u)$. The set $\varphi(C)$ is compact, so its hull $\Gamma$ is compact (@cor:cvxh-hull-compact). If $(I/n, 0) = \sum_i \lambda_i \varphi(u_i)$ with $\lambda_i > 0$, $\sum_i \lambda_i = 1$ and $u_i \in C$, then the $u_i$ with $c_i = n\lambda_i$ form a decomposition. So suppose that $(I/n, 0) \notin \Gamma$. By @thm:cvxh-separation there is $(H, v) \in W$ with
$$ \frac{\operatorname{tr} H}{n} > \max_{u \in C} \big( \operatorname{tr}(H u u^T) + \langle v, u \rangle \big) = \max_{u \in C} \big( \langle Hu, u \rangle + \langle v, u \rangle \big) . $$
For a unit vector $u$, $\langle (H - \tau I) u, u \rangle = \langle Hu, u \rangle - \tau$. So with $\tau = \operatorname{tr} H/n$ we may replace $H$ by $H - \tau I$ and get $\operatorname{tr} H = 0$ and $g(u) = \langle Hu, u \rangle + \langle v, u \rangle \le -2\eta$ on $C$ for some $\eta > 0$.

*Step 3.* The set $U = \{ u \in S^{n-1} : g(u) < -\eta \}$ is open in the sphere and contains $C$. On the compact set $S^{n-1} \setminus U$ we have $h_K > 1$, so $h_K \ge 1 + \delta$ there for some $\delta > 0$. Let $\|H\| = \max_{|u| = 1} |Hu|$ and $0 < t \le 1/(2\|H\| + 1)$. Then $I + tH$ is positive definite. Let $\mathcal{E}_t = (I + tH)B + tv$. For a unit vector $u$, $|(I + tH)u|^2 = 1 + 2t \langle Hu, u \rangle + t^2 |Hu|^2$ and $\sqrt{1 + y} \le 1 + y/2$ give
$$ h_{\mathcal{E}_t}(u) = |(I + tH)u| + t \langle v, u \rangle \le 1 + t g(u) + \tfrac{1}{2} t^2 \|H\|^2 . $$ {#eq:jhne-perturb}
Let $\lambda = (1 - t\eta/2)^{-1}$. For $u \in U$ and $t \le \eta/\|H\|^2$, @eq:jhne-perturb gives $h_{\mathcal{E}_t}(u) \le 1 - t\eta/2$, so $\lambda h_{\mathcal{E}_t}(u) \le 1 \le h_K(u)$. For $u \notin U$, $\lambda h_{\mathcal{E}_t}(u) \le \lambda (1 + t(\|H\| + |v| + \|H\|^2))$, which is at most $1 + \delta \le h_K(u)$ for small $t$. So $\lambda \mathcal{E}_t \subseteq K$ for small $t > 0$. Its volume is $\kappa_n \lambda^n \det(I + tH)$. Let $\mu_1, \dots, \mu_n$ be the eigenvalues of $H$, with $\sum_j \mu_j = 0$ and $|t\mu_j| \le 1/2$. For $|x| \le 1/2$ we have $\log(1 + x) \ge x - x^2$: the difference $g_0(x) = \log(1 + x) - x + x^2$ has $g_0(0) = 0$ and $g_0'(x) = x(1 + 2x)/(1 + x)$, which has the sign of $x$. Hence
$$ \log\big(\lambda^n \det(I + tH)\big) = -n \log\Big(1 - \frac{t\eta}{2}\Big) + \sum_j \log(1 + t\mu_j) \ge \frac{nt\eta}{2} - t^2 \sum_j \mu_j^2 , $$
which is positive for small $t > 0$. Then $\lambda \mathcal{E}_t$ is an ellipsoid in $K$ with a larger volume than $B$. This is impossible, so $(I/n, 0) \in \Gamma$.

*Step 4.* The points $\varphi(u)$ lie in the affine hyperplane $\operatorname{tr} G = 1$ of $W$, of dimension $n(n + 3)/2 - 1$. By @thm:cvxh-caratheodory, $(I/n, 0)$ is a convex combination of at most $n(n + 3)/2$ points of $\varphi(C)$. If $K = -K$, then $C = -C$. The matrices $u u^T$ with $u \in C$ lie in the affine hyperplane $\operatorname{tr} G = 1$ of the symmetric matrices, of dimension $n(n + 1)/2 - 1$, and $I/n$ is in their hull. So $I = \sum_j c_j u_j u_j^T$ with at most $n(n + 1)/2$ points $u_j \in C$. The points $\pm u_j$ with the weights $c_j/2$ satisfy both identities of @eq:jhne-decomposition.
:::

Step 1 also proves uniqueness once more. If $\det A = 1$, then all eigenvalues of $A$ equal $1$, so $A = I$. Then $1 + \langle b, u_i \rangle \le 1$ for all $i$, and $\sum_i c_i \langle b, u_i \rangle = 0$, so $\langle b, u_i \rangle = 0$ for all $i$, and $b = \sum_i c_i \langle b, u_i \rangle u_i = 0$.

The same computation works for the least ellipsoid around a body.

::: proposition prop:jhne-lowner-test (A test for the least ellipsoid) {lean="none: Mathlib has no Löwner ellipsoid"}
Let $K \subseteq B$ be a convex body, and let $u_1, \dots, u_m \in K$ be unit vectors with weights $c_i > 0$ that form a John decomposition of the identity. Then each ellipsoid that contains $K$ has volume at least $\kappa_n$. So $B$ is the Löwner ellipsoid of $K$.
:::

::: proof
Let $\{ x : |Ax - b| \le 1 \}$ contain $K$, with $A$ positive definite. Then $|Au_i - b| \le 1$, so $\langle Au_i, u_i \rangle - \langle b, u_i \rangle \le 1$. Multiply by $c_i$ and add: $\operatorname{tr} A \le n$. So $\det A \le 1$, and the volume $\kappa_n / \det A$ is at least $\kappa_n$. By the second identity the $u_i$ span $\mathbb{R}^n$, and $0 = \sum_i (c_i/n) u_i$ lies in their hull, so $K$ has interior points, and @cor:jhne-lowner applies.
:::

## Examples

@fig:jhne-contact shows a body with $\mathcal{E}_K = B$: a regular triangle around $B$ with one corner cut off away from $B$. The three contact points are the middle points of the sides, and the weights $2/3$ of Section 9.1 form a decomposition.

::: figure fig:jhne-contact {fig=g26-jhne-contact width=0.7}
A regular triangle around the unit circle with one corner cut off. The circle is its largest ellipse. The three contact points $u_1, u_2, u_3$ with the tangent lines $\langle x, u_i \rangle = 1$ carry the weights $2/3$.
:::

*The cube.* Let $K = [-1, 1]^n$. Then $h_K(u) = \sum_i |u_i| \ge |u|$, with equality for a unit vector only at $\pm e_i$. These $2n$ contact points with the weights $1/2$ give $\sum_i \frac{1}{2}(e_i e_i^T + e_i e_i^T) = I$ and $\sum_i \frac{1}{2}(e_i - e_i) = 0$. So $\mathcal{E}_K = B$.

*The regular simplex.* Let $u_1, \dots, u_{n+1}$ be unit vectors with $\langle u_i, u_j \rangle = -1/n$ for $i \ne j$, for example the vertices of a regular simplex centered at $0$, scaled to length $1$. Then $|\sum_i u_i|^2 = (n + 1) - (n + 1)n/n = 0$. Let $M = \sum_i u_i u_i^T$. For each $j$,
$$ M u_j = \sum_i \langle u_i, u_j \rangle u_i = u_j - \frac{1}{n} \sum_{i \ne j} u_i = \Big(1 + \frac{1}{n}\Big) u_j . $$
The vectors $u_1, \dots, u_n$ have the Gram matrix $\frac{n+1}{n} I - \frac{1}{n} J$, with $J$ the matrix of ones, and its eigenvalues $1/n$ and $(n + 1)/n$ are positive. So the $u_j$ span $\mathbb{R}^n$, and $M = \frac{n+1}{n} I$. The weights $c_i = n/(n + 1)$ give a decomposition. The set $P = \{ x : \langle x, u_i \rangle \le 1 \text{ for all } i \}$ contains $B$, and each $u_i$ is a contact point of $P$. So $\mathcal{E}_P = B$. In fact $P$ is the regular simplex with the vertices $-nu_j$. These points lie in $P$, since $\langle -nu_j, u_i \rangle$ is $1$ for $i \ne j$ and $-n$ for $i = j$. Conversely, for $x \in P$ let $t_j = (1 - \langle x, u_j \rangle)/(n + 1) \ge 0$. Then $\sum_j t_j = 1$, and $\sum_j t_j (-nu_j) = \frac{n}{n+1} \sum_j \langle x, u_j \rangle u_j = \frac{n}{n+1} M x = x$.

*The cross-polytope.* Let $P = \{ x : \sum_i |x_i| \le \sqrt{n} \}$. Then $h_P(u) = \sqrt{n} \max_i |u_i|$, and for a unit vector this equals $1$ only when all $|u_i| = 1/\sqrt{n}$. So the contact points are the $2^n$ points $\varepsilon/\sqrt{n}$ with $\varepsilon \in \{-1, 1\}^n$. With the weights $n/2^n$,
$$ \sum_\varepsilon \frac{n}{2^n} \frac{\varepsilon \varepsilon^T}{n} = \frac{1}{2^n} \sum_\varepsilon \varepsilon \varepsilon^T = I , $$
since the mean of $\varepsilon_j \varepsilon_k$ over all signs is $1$ for $j = k$ and $0$ for $j \ne k$. The sum of the $\varepsilon$ is $0$. So $\mathcal{E}_P = B$.

*The regular pentagon.* Let $P$ be the regular pentagon around $B$ with the contact points $u_k = (\cos(2\pi k/5), \sin(2\pi k/5))$. The sums of $\cos(4\pi k/5)$ and $\sin(4\pi k/5)$ over $k = 0, \dots, 4$ are $0$, so $\sum_k u_k u_k^T = \frac{5}{2} I$, and the weights $2/5$ give a decomposition.

::: check chk:jhne-john

1. Which unit vectors are contact points of the square $[-1, 1]^2$?
2. Check the decomposition of the cross-polytope for $n = 2$, with the four points $(\pm 1, \pm 1)/\sqrt{2}$.
3. Let $K = [-1, 1] \times [-2, 2]$. Is $\mathcal{E}_K = B$?
:::
