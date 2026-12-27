---
title: The area of discs
---

If a Lagrangian submanifold of $\mathbb{R}^{2n}$ is not exact, we can measure how far it is from being exact. This gives a class in $H^1(L)$. The tangent spaces give a second class. Together they tell some tori apart that look the same nearby.

## Two classes

Let $L$ be a Lagrangian submanifold of $\mathbb{R}^{2n}$. The form $-\lambda$ is closed on $L$. Its class $[-\lambda|_L] \in H^1(L)$ is the *area class* of $L$. The name comes from discs. Let $D$ be the closed unit disc, and let $u \colon D \to \mathbb{R}^{2n}$ be smooth with $u(\partial D) \subset L$. Give the boundary loop $\gamma = u|_{\partial D}$ the counterclockwise direction. Then
$$ \int_\gamma -\lambda = \int_D u^*(-d\lambda) = \int_D u^*\omega_0 . $$ {#eq:lagr-area-class}
So the area class takes the loop $\gamma$ to the symplectic area of each disc that it bounds. Each smooth loop in $L$ bounds such a disc in $\mathbb{R}^{2n}$. The submanifold $L$ is exact exactly if its area class is $0$.

For the second class we follow the tangent space along a loop $\gamma \colon \mathbb{R}/\mathbb{Z} \to L$. The map $t \mapsto T_{\gamma(t)}L$ is a loop in the [[lagrangian-grassmannian|Lagrangian Grassmannian]] $\Lambda(n)$. By @thm:slin-maslov it has an index, the degree of $\rho(T_{\gamma(t)}L)$, where $\rho(u\mathbb{R}^n) = \det(u)^2$ for a unitary matrix $u$.

::: definition def:lagr-maslov-class (Maslov class) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Let $G \colon L \to S^1$ be the map $G(x) = \rho(T_xL)$, and let $\theta$ be the angle on $S^1$. The class $\mu_L = [G^*(\frac{1}{2\pi}d\theta)] \in H^1(L)$ is the **Maslov class** of $L$. Its integral over a loop $\gamma$ is the integer $\mu_L(\gamma)$, the Maslov index of the loop of the tangent spaces.
:::

The number $\mu_L(\gamma)$ depends only on the homotopy class of $\gamma$, because the index is a degree. For an oriented $L$ it is even, since $\det u$ is then a continuous function on $L$ if we use positive orthonormal bases. Arnold described the class in this way in 1967 [@arnold1967].

::: example ex:lagr-torus-classes (The two classes of a product torus)
At a point $z$ of $T(a_1, \dots, a_n)$ the tangent space is the sum of the lines $iz_k\mathbb{R}$. So we can take the diagonal matrix $u$ with the entries $iz_k/|z_k|$, and
$$ \rho(T_zL) = \prod_{k=1}^n \Bigl( \frac{iz_k}{|z_k|} \Bigr)^2 = (-1)^n \prod_{k=1}^n \frac{z_k^2}{|z_k|^2} . $$
Let $e_j$ be the loop on which $z_j$ runs around its circle once counterclockwise, while the other coordinates are fixed. It bounds a disc of the area $a_j$ in the plane of $z_j$. Along $e_j$ one factor $e^{4\pi it}$ changes, so the Maslov index is $2$. This agrees with the third rule in @prop:slin-maslov-rules, since the loop $e^{2\pi it}$ in $\operatorname{Sp}(2)$ has the index $1$. On $T(1, 1)$ the loops $e_1$ and $e_2$ both have the area $1$ and the index $2$. The loop $e_1 - e_2$ has the area $0$ and the index $0$.
:::

@fig:lagr-torus-discs shows the discs. The following program computes both numbers for a loop in the plane that is given by many points. The area is a sum of triangles from $0$, and $\rho$ is the square of the unit tangent vector.

```go file=examples/G16/lagrangian/lagrangian.go region=loop
// AreaAndIndex takes the points of a closed curve in the plane. It returns
// the integral of -p dq and the Maslov index.
func AreaAndIndex(z []complex128) (area float64, index int) {
    n, turn := len(z), 0.0
    for k := range z {
        a, b, c := z[k], z[(k+1)%n], z[(k+2)%n]
        area += imag(cmplx.Conj(a)*b) / 2
        u, v := b-a, c-b
        turn += cmplx.Phase((v * v) / (u * u))
    }
    return area, int(math.Round(turn / (2 * math.Pi)))
}
```

::: figure fig:lagr-torus-discs {fig=g16-lagr-torus-discs width=0.95}
The torus $T(a, b)$ with $a = 1$ and $b = 2$, as a circle in each of the two coordinate planes. (a) The loop $e_1$ in the plane of $z_1$ bounds a disc of the area $1$. The tangent line is drawn at eight points. (b) The loop $e_2$ in the plane of $z_2$ bounds a disc of the area $2$. In both planes the tangent line makes two half turns while the point runs around once, and each half turn counts $1$ in the Maslov index.
:::

## Which tori are equivalent?

::: proposition prop:lagr-product-tori (Product tori in dimension four) {lean="none: Mathlib has no symplectomorphisms"}
Let $\varphi$ be a symplectomorphism of $\mathbb{R}^4$ that maps $T(a, b)$ onto $T(a', b')$. Then $|a - b| = |a' - b'|$, and with this number $d$ the difference $a' - a$ is an integer multiple of $d$. In particular $a = b$ implies $a = b = a' = b'$.
:::

::: proof
*The map $\varphi$ keeps both numbers of a loop.* Let $\gamma$ be a loop in $L = T(a, b)$, and let $L' = T(a', b')$. The form $\varphi^*\lambda - \lambda$ is closed on $\mathbb{R}^4$, so it is exact by @thm:drc-poincare-lemma. Hence $\int_{\varphi \circ \gamma}\lambda = \int_\gamma\varphi^*\lambda = \int_\gamma\lambda$, and the areas are equal. For the index let $P(t) = d\varphi_{\gamma(t)}$, a loop in $\operatorname{Sp}(4)$. Then $T_{\varphi(\gamma(t))}L' = P(t)\,T_{\gamma(t)}L$. The loop $\gamma$ is contractible in $\mathbb{R}^4$, so $P$ is contractible in $\operatorname{Sp}(4)$ and $\mu(P) = 0$. By @prop:slin-maslov-rules the two loops of tangent spaces have the same index.

*The matrix on loops.* The group $\pi_1(L) \cong \mathbb{Z}^2$ has the basis $e_1, e_2$, and $\pi_1(L')$ has the basis $e_1', e_2'$. The map $\varphi \colon L \to L'$ is a diffeomorphism. So $\varphi_*e_1 = ke_1' + le_2'$ and $\varphi_*e_2 = re_1' + se_2'$ with $ks - lr = \pm1$. All basis loops have the index $2$. So $2k + 2l = 2$ and $2r + 2s = 2$, that is, $l = 1 - k$ and $s = 1 - r$. The determinant becomes $k(1 - r) - (1 - k)r = k - r$, so $k - r = \pm1$.

*The areas.* We have $a = ka' + (1 - k)b'$ and $b = ra' + (1 - r)b'$. The difference is $a - b = (k - r)(a' - b') = \pm(a' - b')$. This is the first claim. Moreover $a' - a = (1 - k)(a' - b')$ is an integer multiple of $a' - b'$. If $a = b$, then $a' = b'$ and $a' = a$.
:::

So $T(1, 1)$, $T(2, 2)$ and $T(1, 2)$ are three different tori, although by @thm:lagr-weinstein they have the same neighborhoods. The proposition does not say if a symplectomorphism maps $T(1, 2)$ onto $T(2, 3)$, since the two classes allow it. Chekanov gave the full answer in all dimensions [@chekanov1996], and we state it. For $a = (a_1, \dots, a_n)$ let $m$ be the minimum of the $a_j$. A symplectomorphism of $\mathbb{R}^{2n}$ maps $T(a)$ onto $T(a')$ exactly if three data agree: the number $m$, how often it occurs among the $a_j$, and the subgroup of $\mathbb{R}$ that the differences $a_j - m$ generate. So $T(1, 2)$ and $T(2, 3)$ are different. But $T(1, 2, 2)$ and $T(1, 2, 3)$ are equivalent, although the areas are not a permutation of each other.

The number $2$ in the example is not an accident. Audin asked if each Lagrangian torus in $\mathbb{C}^n$ has a loop with the Maslov index $2$. Cieliebak and Mohnke proved that it does [@cieliebakmohnke2018]. We only state this.

## A great circle and a smaller circle

On the sphere $S^2$ with the area form $\sigma$ of total area $4\pi$ the areas of discs decide which circles can be moved off themselves. An *equator* is a great circle, for example $\{ h = 0 \}$ for the height $h$.

::: proposition prop:lagr-equator (An equator meets its images) {lean="none: Mathlib has no area forms on manifolds"}
1. Let $E \subset S^2$ be an equator, and let $\varphi$ be a diffeomorphism of $S^2$ with $\varphi^*\sigma = \sigma$ or $\varphi^*\sigma = -\sigma$. Then $\varphi(E) \cap E \ne \emptyset$.
2. Let $C$ be the circle $\{ h = c \}$ with $0 < |c| < 1$. There is a $\varphi \in \operatorname{Ham}(S^2)$ with $\varphi(C) \cap C = \emptyset$.
:::

::: proof
1. The equator divides the sphere into two open half spheres $B_1$ and $B_2$ of the area $2\pi$. Suppose that $\varphi(E) \cap E = \emptyset$. Since $\varphi(E)$ is connected, it lies in one half sphere, say in $B_1$. Let $D = B_2 \cup E$ be the other closed half sphere. It does not meet $\varphi(E)$, so it lies in the union of the disjoint open sets $\varphi(B_1)$ and $\varphi(B_2)$. As $D$ is connected, $D \subseteq \varphi(B)$ for one of the two half spheres $B$. The set $\varphi(B) \setminus D$ is open, and its area is $2\pi - 2\pi = 0$. So it is empty, and $D = \varphi(B)$ is open and closed in $S^2$. This contradicts the connectedness of $S^2$.

2. Let $\varphi$ be the rotation by the angle $\pi$ around a horizontal axis. It takes $\{ h = c \}$ to $\{ h = -c \}$. By @ex:hflw-sphere-height, applied to the horizontal axis $e_1$, it is the map $\varphi_H$ for the function $H(u) = \pi u_1$.
:::

The proof compares areas of whole discs. The circle $\{ h = c \}$ bounds discs of the areas $2\pi(1 - c)$ and $2\pi(1 + c)$, and the smaller one has room in the larger one. @fig:lagr-equator shows an equator and an image. Each smooth closed curve that halves the area is such an image, which we state without a proof.

::: figure fig:lagr-equator {fig=g16-lagr-equator width=0.95}
Circles on the sphere. (a) An equator $E$ and its image $\varphi(E)$ under a map that keeps the area. The two shaded regions between the curves have the same area, one above $E$ and one below. (b) The circle at the height $\frac12$ and its image under the rotation by $\pi$ around a horizontal axis. They do not meet.
:::

In higher dimensions an argument with areas is not enough, and one needs Floer homology for Lagrangian submanifolds, which is in G36.

::: check chk:lagr-area-class
1. Compute the area class and the Maslov class of a circle of radius $r$ in the plane on a loop that runs around three times clockwise.
2. Find the Maslov index of the figure eight of @ex:lagr-figure-eight.
3. Can a symplectomorphism of $\mathbb{R}^4$ map $T(1, 3)$ onto $T(2, 4)$? Which of the two results do you need?
4. Where does the proof of the first part of @prop:lagr-equator fail for the circle $\{ h = c \}$ with $c \ne 0$?
:::
