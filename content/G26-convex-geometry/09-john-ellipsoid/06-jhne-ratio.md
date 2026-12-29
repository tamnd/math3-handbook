---
title: Volume ratio
---

## The ratio

::: definition def:jhne-volume-ratio (Volume ratio) {lean="none: Mathlib has no John ellipsoid"}
The **volume ratio** of a convex body $K$ with interior points is $\operatorname{vr}(K) = \operatorname{vol}(K) / \operatorname{vol}(\mathcal{E}_K)$.
:::

Many texts take the $n$-th root of this number, for example [@ball1991]. In this book the volume ratio has no root. For an invertible affine map $T$, @eq:jhne-affine and @thm:det-volume multiply both volumes by $|\det T|$, so $\operatorname{vr}(TK) = \operatorname{vr}(K)$. To bound $\operatorname{vr}(K)$, we may thus assume $\mathcal{E}_K = B$. Then $\operatorname{vr}(K) = \operatorname{vol}(K) / \kappa_n$, and @thm:jhne-john gives contact points $u_i$ and weights $c_i$. By @lem:jhne-contact, $h_K(u_i) = 1$, so $K$ lies in the set of $x$ with $\langle x, u_i \rangle \le 1$ for all $i$.

## Symmetric bodies

::: theorem thm:jhne-ball-symmetric (The cube has the largest ratio) {lean="none: Mathlib has no John ellipsoid"}
Let $K = -K$ be a convex body with $\mathcal{E}_K = B$. Then $\operatorname{vol}(K) \le 2^n$. So $\operatorname{vr}(K) \le 2^n / \kappa_n$ for every symmetric convex body $K$, with equality for the cube.
:::

::: proof
Since $K = -K$ and $B = -B$, each $-u_i$ is a contact point too, so $K$ lies in the set of $x$ with $|\langle x, u_i \rangle| \le 1$ for all $i$. Let $f_i$ be the indicator function of $[-1, 1]$. Then $\mathbf{1}_K(x) \le \prod_i f_i(\langle x, u_i \rangle)^{c_i}$, and @thm:jhne-brascamp-lieb with $\sum_i c_i = n$ gives
$$ \operatorname{vol}(K) \le \prod_i \Big( \int f_i \Big)^{c_i} = 2^{\sum_i c_i} = 2^n . $$
The cube $[-1, 1]^n$ has the John ellipsoid $B$ (Section 9.3) and the volume $2^n$.
:::

## All bodies

The bound for all bodies comes from a lift to $\mathbb{R}^{n+1}$, after [@ball1991]. @fig:jhne-lift shows the idea for a triangle.

::: theorem thm:jhne-ball-general (The simplex has the largest ratio) {lean="none: Mathlib has no John ellipsoid"}
Let $K$ be a convex body with $\mathcal{E}_K = B$. Then
$$ \operatorname{vol}(K) \le \frac{n^{n/2} (n + 1)^{(n+1)/2}}{n!} , $$ {#eq:jhne-simplex-volume}
and the right side is the volume of the regular simplex $P$ with $\mathcal{E}_P = B$. So the regular simplex has the largest volume ratio among all convex bodies in $\mathbb{R}^n$.
:::

::: proof
In $\mathbb{R}^{n+1} = \mathbb{R}^n \times \mathbb{R}$ let
$$ v_i = \sqrt{\frac{n}{n+1}} \Big( -u_i, \frac{1}{\sqrt{n}} \Big) , \qquad d_i = \frac{n + 1}{n} c_i . $$
Then $|v_i|^2 = \frac{n}{n+1} (1 + \frac{1}{n}) = 1$. With $\sum_i c_i u_i u_i^T = I$, $\sum_i c_i u_i = 0$ and $\sum_i c_i = n$,
$$ \sum_i d_i v_i v_i^T = \sum_i c_i \begin{pmatrix} u_i u_i^T & -u_i / \sqrt{n} \\ -u_i^T / \sqrt{n} & 1/n \end{pmatrix} = I , \qquad \sum_i d_i v_i = \big( 0, \sqrt{n + 1} \big) . $$
Let $f(t) = e^{-t}$ for $t \ge 0$ and $f(t) = 0$ for $t < 0$, so $\int f = 1$. For $y = (x, r)$, $\langle y, v_i \rangle = \sqrt{n/(n+1)} \, (r/\sqrt{n} - \langle x, u_i \rangle)$. If $r \ge 0$ and $x \in (r/\sqrt{n}) K$, then $\langle x, u_i \rangle \le r/\sqrt{n}$ for all $i$, and
$$ \prod_i f(\langle y, v_i \rangle)^{d_i} = e^{-\langle y, \sum_i d_i v_i \rangle} = e^{-\sqrt{n+1} \, r} . $$
So @thm:jhne-brascamp-lieb in $\mathbb{R}^{n+1}$ and @thm:fub-tonelli give
$$ 1 \ge \int_0^\infty e^{-\sqrt{n+1} \, r} \operatorname{vol}\Big( \frac{r}{\sqrt{n}} K \Big) dr = \frac{\operatorname{vol}(K)}{n^{n/2}} \int_0^\infty r^n e^{-\sqrt{n+1} \, r} \, dr = \frac{\operatorname{vol}(K) \, n!}{n^{n/2} (n+1)^{(n+1)/2}} , $$
since $\int_0^\infty r^n e^{-ar} dr = n!/a^{n+1}$ by integration by parts. This is @eq:jhne-simplex-volume.

Now let $u_0, \dots, u_n$ be the corners of a regular simplex on the unit sphere, so $\langle u_i, u_j \rangle = -1/n$ for $i \ne j$. By Section 9.3, $P = \{ x : \langle x, u_j \rangle \le 1 \}$ has $\mathcal{E}_P = B$ and the corners $w_j = -n u_j$. The Gram matrix of $w_1 - w_0, \dots, w_n - w_0$ has the entries $n^2 (\langle u_i, u_j \rangle + 2/n + 1)$, that is $n(n+1)(I + J)$ with $J$ the matrix of ones. Since $\det(I + J) = n + 1$, the matrix $A$ with these columns has $(\det A)^2 = (n(n+1))^n (n+1)$ by @thm:det-product. Now $P = w_0 + A(\Delta)$ for the simplex $\Delta = \{ t : t_j \ge 0, \ \sum_j t_j \le 1 \}$, which has the volume $1/n!$ by @thm:fub-tonelli and induction on $n$. So @thm:det-volume gives $\operatorname{vol}(P) = |\det A| / n!$, the right side of @eq:jhne-simplex-volume.
:::

::: figure fig:jhne-lift {fig=g26-jhne-lift width=0.8}
The lift for $n = 2$. The three contact points $u_i$ of a regular triangle $K$ become unit vectors $v_i$ in space. The slices of the cone $\{ (x, r) : x \in (r/\sqrt{2}) K \}$ are scaled copies of $K$, and the weight $e^{-\sqrt{3} r}$ falls with the height $r$.
:::

The program computes the two bounds of the volume ratio.

```go file=examples/G26/john/john.go region=ratios
// Ball returns the volume kappa_n of the unit ball of R^n.
func Ball(n int) float64 {
    return math.Pow(math.Pi, float64(n)/2) / math.Gamma(float64(n)/2+1)
}

// Ratios returns the volume ratios of the cube, 2^n / kappa_n, and of the
// regular simplex, n^{n/2} (n + 1)^{(n + 1)/2} / (n! kappa_n).
func Ratios(n int) (cube, simplex float64) {
    f := float64(n)
    cube = math.Pow(2, f) / Ball(n)
    vol := math.Pow(f, f/2) * math.Pow(f+1, (f+1)/2) / math.Gamma(f+1)
    simplex = vol / Ball(n)
    return cube, simplex
}
```

| $n$ | cube $2^n / \kappa_n$ | regular simplex |
|---|---|---|
| 2 | $4/\pi \approx 1.2732$ | $3\sqrt{3}/\pi \approx 1.6540$ |
| 3 | $6/\pi \approx 1.9099$ | $6\sqrt{3}/\pi \approx 3.3080$ |
| 4 | $32/\pi^2 \approx 3.2423$ | $\approx 7.5520$ |

## Surface area

Let $S(K) = n V(K[n-1], B)$ be the surface area of $K$ (@def:mixv-quermassintegral). The quotient $S(K)^n / \operatorname{vol}(K)^{n-1}$ does not change under scaling. The isoperimetric inequality of Chapter 8 says that balls make it least. No body makes it largest, since flat boxes make it as large as we want. An affine image of the body can always make it small, by the next result.

::: corollary cor:jhne-reverse (Reverse isoperimetric inequality) {lean="none: Mathlib has no mixed volumes"}
Let $K$ be a convex body with $\mathcal{E}_K = B$. Then $S(K) \le n \operatorname{vol}(K)$, and so
$$ \frac{S(K)^n}{\operatorname{vol}(K)^{n-1}} \le n^n \operatorname{vol}(K) \le n^n \frac{n^{n/2} (n+1)^{(n+1)/2}}{n!} , $$
with $n^n 2^n$ at the end if $K = -K$. All these are equalities for the regular simplex $P$ with $\mathcal{E}_P = B$ and, if $K = -K$, for the cube $[-1, 1]^n$. Each convex body has an affine image $TK$ with $\mathcal{E}_{TK} = B$, so these bounds hold for $TK$.
:::

The bound on $S(TK)^n / \operatorname{vol}(TK)^{n-1}$ in @cor:jhne-reverse is the **reverse isoperimetric inequality**.

::: proof
Since $B \subseteq K$, parts 1 and 6 of @thm:mixv-rules give $V(K[n-1], B) \le V(K[n-1], K)$, and $V(K[n-1], K) = \operatorname{vol}(K)$ by parts 2 and 3 of @prop:mixv-alternating. Raise $S(K) \le n \operatorname{vol}(K)$ to the power $n$, divide by $\operatorname{vol}(K)^{n-1}$, and use @thm:jhne-ball-general or @thm:jhne-ball-symmetric.

For equality, let $Q$ be a polytope with $\mathcal{E}_Q = B$ whose facets all touch $B$, so $h_Q(u) = 1$ for each outer unit normal $u$ of a facet. The cube and $P$ are such polytopes. Let $Q_0$ be the hull of these normals. Then $Q_0 \subseteq B$ and $h_{Q_0}(u) = 1$ for each normal $u$. By @lem:mixv-first-variation and @prop:mixv-cone-formula, $nV(Q[n-1], Q_0)$ and $n \operatorname{vol}(Q)$ both equal the sum of the areas of the facets. So part 6 of @thm:mixv-rules gives $S(Q) \ge nV(Q[n-1], Q_0) = n \operatorname{vol}(Q)$.
:::

For the square $[-1, 1]^2$ the quotient is $8^2/4 = 16 = 2^2 \cdot 2^2$, and for the regular triangle with side $2\sqrt{3}$ it is $(6\sqrt{3})^2 / (3\sqrt{3}) = 12\sqrt{3} = 4 \cdot 3\sqrt{3}$.

::: check chk:jhne-ratio

1. Compute the volume ratio of the disc and of the rectangle $[0, 2] \times [0, 1]$.
2. Check @eq:jhne-simplex-volume for $n = 1$.
3. Why is $\sum_i d_i = n + 1$ in the proof of @thm:jhne-ball-general?
:::
