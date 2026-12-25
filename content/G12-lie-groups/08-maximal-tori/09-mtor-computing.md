---
title: Computing
---

## The angles of a rotation

The proof of @prop:mtor-angles takes a normal form from A2. For a program there is a shorter way. The matrix $S = \frac12(Q + Q^{\mathsf T})$ is symmetric, and it commutes with $Q$. Let $Sx = cx$ with $|x| = 1$. Since $Q^{\mathsf T} = Q^{-1}$, this says $Qx + Q^{-1}x = 2cx$, and so $Q(Qx) = 2c\,Qx - x$. So $Q$ keeps the span of $x$ and $Qx$. If this span is a plane, put $s\,y = Qx - cx$ with $|y| = 1$ and $s > 0$. As $c = \langle x, Qx \rangle$, the vector $y$ is perpendicular to $x$, and $c^2 + s^2 = 1$. Then
$$ Qx = cx + sy , \qquad Qy = \tfrac1s\big( Q(Qx) - c\,Qx \big) = \tfrac1s\big( c\,Qx - x \big) = -sx + cy . $$ {#eq:mtor-plane}
So $Q$ turns this plane by the angle $\theta$ with $\cos\theta = c$ and $\sin\theta = s$.

::: algorithm alg:mtor-torus-form (The planes and the angles of a rotation)
Input: $Q \in SO(m)$ with $m = 2n$ or $m = 2n + 1$. Output: $P \in SO(m)$ and angles with $P^{\mathsf T}QP = R(\theta_1, \dots, \theta_n)$.

1. Find an orthonormal basis of eigenvectors of $\frac12(Q + Q^{\mathsf T})$. Start with an empty list $L$ of vectors.
2. Subtract from each eigenvector its projection to the span of $L$. Let $x$ be the longest result, scaled to length $1$.
3. Subtract from $Qx$ its projection to the span of $L$ and $x$. If the result is $0$, then $x$ spans a line and $Qx = \pm x$. Put $x$ into $L$. Otherwise scale the result to length $1$. This is $y$, and @eq:mtor-plane gives the angle in $(0, \pi)$. Put $x$ and $y$ into $L$.
4. Repeat steps 2 and 3 until $L$ has $m$ vectors.
5. Join the lines with $Qx = -x$ in pairs, with the angle $\pi$. Join the lines with $Qx = x$ in pairs, with the angle $0$. If a line is left, put it at the end.
6. Write the vectors into the columns of $P$. If $\det P = -1$, change the sign of the last column. For $m = 2n$ this changes the sign of $\theta_n$.
:::

The span of $L$ is invariant under $Q$ and $Q^{\mathsf T}$ after each round. So the projections in step 2 commute with $S$, and each result is an eigenvector or $0$. This is also correct if two angles are equal, when the eigenvectors of $S$ do not know the planes. In the listing `used` is $L$.

```go file=examples/G12/tori/form.go region=planes
    var used [][]float64
    for len(used) < m {
        x := largest(v, used) // of the eigenvectors, minus the part in used
        qx := apply(q, x)
        c := dot(x, qx)
        y := reduce(qx, append(used, x)) // y = sin(angle) times a unit vector
        if sin := length(y); sin > lineSine {
            y = normalize(reduce(normalize(y), append(used, x)))
            planes = append(planes, plane{x, y, math.Atan2(sin, c)})
            used = append(used, x, y)
            continue
        }
        if c > 0 {
            plus = append(plus, x)
        } else {
            minus = append(minus, x)
        }
        used = append(used, x)
    }
```

For the cyclic shift of @ex:mtor-shift the program returns $144^\circ$ and $72^\circ$. For random rotations of size at most $8$ the matrix $P^{\mathsf T}QP$ is correct up to $10^{-12}$. The weak point is an angle near $0$ or $\pi$. There $y$ is a small vector that is divided by $\sin\theta$, and rounding errors grow by this factor. The program treats a plane with $\sin\theta \le 10^{-7}$ as two lines. In the tests with such angles the error stays below $2 \cdot 10^{-7}$, and $P$ is orthogonal up to $10^{-12}$.

## The place in the triangle

For $U \in SU(n)$ an orthonormal basis of eigenvectors gives the angles, but only up to multiples of $2\pi$ and up to order. The class of $U$ is one point of the simplex $\theta_1 \ge \dots \ge \theta_n \ge \theta_1 - 2\pi$ with the sum $0$. This is @ex:mtor-su3-triangle with $n$ in the place of $3$. To find it, move all angles into $[0, 2\pi)$ and sort them. Their sum is $2\pi k$ with an integer $k$, because $\det U = 1$. Then subtract $2\pi$ from the $k$ largest ones and sort again. The function `Alcove` in the same file does this.

## A maximal torus of a Lie algebra

Now let $G$ be given only by a basis of its Lie algebra. By @prop:mtor-maximal each $X \in \mathfrak{g}$ lies in a maximal abelian subalgebra $\mathfrak{t}$. By @eq:mtor-root-spaces the null space of $\operatorname{ad} X$ is $\mathfrak{t}$ if no root is $0$ at $X$. Nearly every element has this property.

::: proposition prop:mtor-random (A random element finds the torus) {lean="none: the proof needs the conjugacy of maximal tori, which this library has not stated yet"}
Let $G$ be a compact connected Lie group. For all $X \in \mathfrak{g}$ outside a set of measure $0$ the following holds. The null space $\mathfrak{t}$ of $\operatorname{ad} X$ is a maximal abelian subalgebra, and the roots with respect to $\mathfrak{t}$ satisfy $\alpha(X) \ne 0$, and $\alpha(X) \ne \pm\beta(X)$ for $\beta \ne \pm\alpha$.
:::

::: proof
Fix a maximal torus $T_0$ with the Lie algebra $\mathfrak{t}_0$. By @thm:mtor-conjugacy and @prop:mtor-maximal each $X$ is $\operatorname{Ad}(g)H$ with $H \in \mathfrak{t}_0$, and the claim holds for $X$ exactly if it holds for $H$. For $H$ it fails only on the hyperplanes of $\mathfrak{t}_0$ where some $\alpha$, $\alpha - \beta$ or $\alpha + \beta$ is $0$. These linear functions are not $0$, so there are finitely many hyperplanes $A$ of dimension $\dim T_0 - 1$. The bad $X$ lie in the images of the smooth maps $G/T_0 \times A \to \mathfrak{g}$, $(gT_0, H) \mapsto \operatorname{Ad}(g)H$. The space on the left has the dimension $\dim G - 1$, so the images have the measure $0$ (@prop:pou-mini-sard).
:::

Choose a scalar product on $\mathfrak{g}$ that $\operatorname{Ad}(G)$ keeps. Then $\operatorname{ad} X$ is skew, and $(\operatorname{ad} X)^2$ is symmetric. For $X$ as in @prop:mtor-random the eigenspaces of $(\operatorname{ad} X)^2$ are $\mathfrak{t}$ and one plane for each pair $\pm\alpha$. If $y, z$ is an orthonormal basis of the plane, then for $H \in \mathfrak{t}$
$$ [H, y] = a(H)z , \qquad [H, z] = -a(H)y , \qquad [H, y - iz] = ia(H)(y - iz) . $$ {#eq:mtor-real-plane}
So $y - iz$ spans the root space of the root $\alpha$ with $\alpha(H) = ia(H)$, and $\alpha(-iH) = a(H)$.

::: algorithm alg:mtor-maximal-torus (A maximal torus and its roots)
Input: an orthonormal basis of $\mathfrak{g}$ for an invariant scalar product. Output: an orthonormal basis $H_1, \dots, H_r$ of a maximal abelian subalgebra $\mathfrak{t}$, and the numbers $\alpha(-iH_j)$ for all roots.

1. Choose the coordinates of $X$ as independent normal random numbers. Compute the matrix $A$ of $\operatorname{ad} X$ and the eigenvectors of $A^2$.
2. The eigenvectors with the eigenvalue $0$ are the basis $H_1, \dots, H_r$ of $\mathfrak{t}$.
3. Choose an eigenvector $y$ in the orthogonal complement of all vectors found. Let $z$ be $Ay$, scaled to length $1$.
4. Compute $a_j = \langle z, [H_j, y] \rangle$. Then $(a_1, \dots, a_r)$ and $(-a_1, \dots, -a_r)$ are two roots.
5. Repeat steps 3 and 4 until all of $\mathfrak{g}$ is used.
6. Check that the $H_j$ commute and that the sum of the squares of the entries of $\operatorname{ad} H_j$ is $\sum_\alpha \alpha(-iH_j)^2$. If not, choose a new $X$.
:::

```go file=examples/G12/tori/maximal.go region=torus
    var used [][]float64
    for k, value := range values {
        if math.Abs(value) < 1e-9 { // the null space of ad X
            used = append(used, column(k))
            t.H = append(t.H, combine(column(k), basis))
        }
    }
    for len(used) < d {
        y := largest(v, used) // a unit vector of a plane that ad X keeps
        z := apply(a, y)
        scale(z, 1/length(z))
        used = append(used, y, z)
        root := make([]float64, len(t.H))
        for j, h := range t.H {
            hy := bracket(h, combine(y, basis))
            root[j] = inner(combine(z, basis), hy) // [H_j, y] = root[j] z
        }
        t.Roots = append(t.Roots, root, negative(root))
    }
```

The numbers $a_j$ depend on the random $X$. The numbers $\beta(\alpha^\vee) = 2(\beta, \alpha)/(\alpha, \alpha)$ do not, and in the tests they are integers up to $10^{-8}$. The reflections $s_\alpha$ permute the finite set $\Phi$. An element of $W$ is determined by its permutation, because $W$ keeps each point of $i\mathfrak{z}$. So the program finds $|W|$ by a search: it starts with the identity and multiplies by reflections until nothing new appears. The results agree with @prop:mtor-classical.

| $\mathfrak{g}$ | $\dim\mathfrak{g}$ | Rank | $\lvert\Phi\rvert$ | $\lvert W\rvert$ |
| --- | --- | --- | --- | --- |
| $\mathfrak{su}(2)$ | $3$ | $1$ | $2$ | $2$ |
| $\mathfrak{su}(3)$ | $8$ | $2$ | $6$ | $6$ |
| $\mathfrak{su}(4)$ | $15$ | $3$ | $12$ | $24$ |
| $\mathfrak{so}(2)$ | $1$ | $1$ | $0$ | $1$ |
| $\mathfrak{so}(4)$ | $6$ | $2$ | $4$ | $4$ |
| $\mathfrak{so}(5)$ | $10$ | $2$ | $8$ | $8$ |
| $\mathfrak{so}(6)$ | $15$ | $3$ | $12$ | $24$ |
| $\mathfrak{sp}(2)$ | $10$ | $2$ | $8$ | $8$ |
| $\mathfrak{sp}(3)$ | $21$ | $3$ | $18$ | $48$ |

The rows of $\mathfrak{su}(4)$ and $\mathfrak{so}(6)$ agree, and so do those of $\mathfrak{so}(5)$ and $\mathfrak{sp}(2)$. By @thm:lcor-low-rank these pairs of Lie algebras are isomorphic.

::: check chk:mtor-computing
1. Do @alg:mtor-torus-form by hand for the cyclic shift of $\mathbb{R}^3$. Start with $x = \frac{1}{\sqrt3}(1, 1, 1)$.
2. Find the point of the triangle @eq:mtor-alcove for $\operatorname{diag}(-1, -1, 1)$.
3. What does step 2 of @alg:mtor-maximal-torus return for $X = \operatorname{diag}(i, i, -2i)$ in $\mathfrak{su}(3)$?
:::
