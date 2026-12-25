---
title: Continuous maps and open covers
---

## The spectral sequence of a map

Let $f\colon X \to Y$ be a continuous map. The direct image $f_\ast\mathcal{F}$ of a sheaf $\mathcal{F}$ on $X$ has $f_\ast\mathcal{F}(V) = \mathcal{F}(f^{-1}(V))$. For $V = Y$ this says $\Gamma(Y, f_\ast\mathcal{F}) = \Gamma(X, \mathcal{F})$. So again a functor is a composite.

::: theorem thm:grss-leray (Leray spectral sequence) {lean="none: the statement uses the derived direct image of sheaves, which Mathlib does not have"}
Let $\mathcal{F}$ be a sheaf of abelian groups on $X$. There is a natural first quadrant spectral sequence
$$ E_2^{p,q} = H^p(Y, R^qf_\ast\mathcal{F}) \Rightarrow H^{p+q}(X, \mathcal{F}) , $$ {#eq:grss-leray}
and $R^qf_\ast\mathcal{F}$ is the sheaf associated with the presheaf $V \mapsto H^q(f^{-1}(V), \mathcal{F})$.
:::

::: proof
The functor $f_\ast$ has the left adjoint $f^{-1}$, which is exact, since it does not change stalks. So $f_\ast$ is left exact and sends injective sheaves to injective sheaves (@prop:resl-adjoint). Now use @thm:grss-grothendieck.

Let $\mathcal{F} \to \mathcal{I}$ be an injective resolution. The cohomology sheaf $R^qf_\ast\mathcal{F}$ of $f_\ast\mathcal{I}$ is associated with the presheaf that sends $V$ to the cohomology of $\mathcal{I}(f^{-1}(V))$ in degree $q$. Injective sheaves are flasque, so this is $H^q(f^{-1}(V), \mathcal{F})$ by @thm:drvf-flasque.
:::

In the **Leray spectral sequence** the stalk of $R^qf_\ast\mathcal{F}$ at $y$ is the direct limit of the groups $H^q(f^{-1}(V), \mathcal{F})$ over the neighborhoods $V$ of $y$. So it says how the cohomology near the fiber changes with $y$ (@fig:grss-fibers).

::: figure fig:grss-fibers {fig=a10-grss-fibers width=0.95}
The height function from a sphere to an interval, with the height drawn from left to right. Over an inner point the fiber is a circle, and over an end it is one point. Below: the stalks of $f_\ast\mathbb{Z}$ and of $R^1f_\ast\mathbb{Z}$.
:::

::: example ex:grss-maps (A sphere and a double cover)
*The height function.* Let $f\colon S^2 \to Y = [-1, 1]$ send a point to its last coordinate, and let $\mathcal{F} = \mathbb{Z}$. For a small interval $V$ the set $f^{-1}(V)$ is a disc if $V$ contains an end of $Y$, and an open annulus otherwise. We use that a disc has the cohomology of a point and an annulus that of a circle, as in algebraic topology. So $f_\ast\mathbb{Z} = \mathbb{Z}$. The sheaf $R^1f_\ast\mathbb{Z}$ has the stalk $\mathbb{Z}$ on $U = (-1, 1)$ and $0$ at the two ends, and it is $j_!\mathbb{Z}$ for the inclusion $j\colon U \to Y$. For on $U$ it is locally constant, so it is constant on this interval. The other $R^qf_\ast\mathbb{Z}$ are $0$. By @thm:drvf-interval the row $q = 0$ is $\mathbb{Z}$ at $p = 0$. By @exr:drvf-extension-by-zero the row $q = 1$ is $\mathbb{Z}$ at $p = 1$. So
$$ H^0(S^2, \mathbb{Z}) = \mathbb{Z} , \qquad H^1(S^2, \mathbb{Z}) = 0 , \qquad H^2(S^2, \mathbb{Z}) = \mathbb{Z} . $$

*The double cover.* Let $f\colon S^1 \to S^1$ be $z \mapsto z^2$. A small arc has two disjoint arcs as its inverse image, so $R^qf_\ast\mathbb{Z} = 0$ for $q > 0$. Hence $H^n(S^1, f_\ast\mathbb{Z}) \cong H^n(S^1, \mathbb{Z})$. The stalks of $f_\ast\mathbb{Z}$ are $\mathbb{Z}^2$, but the sheaf is not the constant sheaf $\mathbb{Z}^2$, since its group of global sections is $\mathbb{Z}$. One turn around the circle exchanges the two arcs.
:::

## The Čech complex

Now let $\mathcal{U} = (U_i)_{i \in S}$ be an open cover of $X$ with a totally ordered index set $S$. We write $U_{i_0 \dots i_p} = U_{i_0} \cap \dots \cap U_{i_p}$. The **Čech complex** of $\mathcal{U}$ with values in a presheaf $\mathcal{G}$ is
$$ \check{C}^p(\mathcal{U}, \mathcal{G}) = \prod_{i_0 < \dots < i_p} \mathcal{G}(U_{i_0 \dots i_p}) , \qquad (dc)_{i_0 \dots i_{p+1}} = \sum_{k=0}^{p+1} (-1)^k \, c_{i_0 \dots \widehat{i_k} \dots i_{p+1}} \big|_{U_{i_0 \dots i_{p+1}}} . $$ {#eq:grss-cech}
The hat means that the index is left out. The cohomology of this complex is $\check{H}^p(\mathcal{U}, \mathcal{G})$. For a sheaf $\mathcal{F}$ the axiom of gluing says $\check{H}^0(\mathcal{U}, \mathcal{F}) = \mathcal{F}(X)$. Let $\mathcal{H}^q(\mathcal{F})$ be the presheaf $V \mapsto H^q(V, \mathcal{F})$.

::: theorem thm:grss-cech (From Čech to derived functors) {lean="none: Mathlib has no the comparison of Čech cohomology with sheaf cohomology"}
Let $\mathcal{F}$ be a sheaf of abelian groups on $X$ and $\mathcal{U}$ an open cover.

1. If $\mathcal{F}$ is flasque, then $\check{H}^p(\mathcal{U}, \mathcal{F}) = 0$ for $p > 0$.
2. There is a natural first quadrant spectral sequence
$$ E_2^{p,q} = \check{H}^p(\mathcal{U}, \mathcal{H}^q(\mathcal{F})) \Rightarrow H^{p+q}(X, \mathcal{F}) . $$ {#eq:grss-cech-spectral}
:::

::: proof
*Part 1.* For $V \subseteq X$ open let $\mathcal{C}^p(V)$ be the group $\check{C}^p$ for the cover of $V$ by the sets $U_i \cap V$. Then $\mathcal{C}^p$ is a sheaf, and it is the product of the direct images of the sheaves $\mathcal{F}|_{U_{i_0 \dots i_p}}$. If $\mathcal{F}$ is flasque, so is each factor, and so is $\mathcal{C}^p$.

We show that $0 \to \mathcal{F} \to \mathcal{C}^0 \to \mathcal{C}^1 \to \cdots$ is exact. Let $V \subseteq U_j$ for some $j$. Put $(hc)_{i_0 \dots i_{p-1}} = c_{j i_0 \dots i_{p-1}}$, where $c$ is extended to all sequences of indices as an alternating function. This makes sense because $V \cap U_j = V$. A direct computation gives $dh + hd = 1$ on the sections over $V$, with $h\colon \mathcal{C}^0(V) \to \mathcal{F}(V)$ the component $c_j$. So the sequence is exact over each such $V$. These sets are a basis of the topology, so the sequence of sheaves is exact.

By @thm:drvf-flasque the complex $\mathcal{C}(X)$ has the cohomology $H^p(X, \mathcal{F})$, and this is $0$ for $p > 0$.

*Part 2.* Let $\mathcal{F} \to \mathcal{I}$ be an injective resolution, and consider the double complex $K^{p,q} = \check{C}^p(\mathcal{U}, \mathcal{I}^q)$. By Part 1 its rows have cohomology only at $p = 0$, and there it is $\mathcal{I}^q(X)$. So one of the two spectral sequences of @thm:dbcx-double has only one row, and $H^n(\operatorname{Tot}(K)) \cong H^n(X, \mathcal{F})$. For the other one we take the cohomology of the columns first. Products of abelian groups are exact, so the column $p$ has the cohomology $\prod H^q(U_{i_0 \dots i_p}, \mathcal{F}) = \check{C}^p(\mathcal{U}, \mathcal{H}^q(\mathcal{F}))$. The next step gives $\check{H}^p(\mathcal{U}, \mathcal{H}^q(\mathcal{F}))$.
:::

This is the **Čech-to-derived spectral sequence**. Its best case is a cover by sets without cohomology.

::: corollary cor:grss-leray-cover (Covers without cohomology) {lean="none: the statement uses the comparison of Čech cohomology with sheaf cohomology, which Mathlib does not have"}
Let $H^q(U_{i_0 \dots i_p}, \mathcal{F}) = 0$ for all $q > 0$ and all $i_0 < \dots < i_p$. Then $\check{H}^p(\mathcal{U}, \mathcal{F}) \cong H^p(X, \mathcal{F})$ for all $p$.
:::

For a cover by two sets the page has the two columns $0$ and $1$, and we get the Mayer-Vietoris sequence of @thm:drvf-mayer-vietoris.

::: example ex:grss-three-arcs (Three arcs)
Cover $S^1$ by three open arcs such that each two of them meet in one arc, and all three have no common point (@fig:grss-cover). By @thm:drvf-interval arcs have no cohomology in positive degrees. So the Čech complex of the constant sheaf $\mathbb{Z}$ computes $H^\ast(S^1, \mathbb{Z})$. It is
$$ \mathbb{Z}^3 \to \mathbb{Z}^3 , \qquad (c_0, c_1, c_2) \mapsto (c_1 - c_0,\ c_2 - c_0,\ c_2 - c_1) $$
with the coordinates $01$, $02$, $12$. The kernel is $\mathbb{Z}$. The image is the set of all $(u, v, w)$ with $u - v + w = 0$, so the cokernel is $\mathbb{Z}$. This is @prop:drvf-circle again. The complex is the cochain complex of a triangle without its interior.
:::

::: figure fig:grss-cover {fig=a10-grss-cover width=0.95}
Left: three arcs that cover a circle. Right: each arc is a corner of a triangle, and each overlap is an edge. The three arcs have no common point, so the triangle is not filled.
:::

If all nonempty intersections are connected, the Čech complex of a constant sheaf depends only on the list of the nonempty intersections, the *nerve* of the cover. The function `Nerve` builds this complex from the maximal intersections.

```go file=examples/A10/grss/cech.go region=nerve
func Nerve(n int, facets []uint) chcx.Complex {
    basis := make([][]uint, n) // basis[p]: the sets of p+1 indices
    number := map[uint]int{}
    for s := uint(1); s < 1<<n; s++ {
        for _, f := range facets {
            if s&^f == 0 {
                p := bits.OnesCount(s) - 1
                number[s] = len(basis[p])
                basis[p] = append(basis[p], s)
                break
            }
        }
    }
    c := chcx.Complex{Dims: []int{len(basis[0])}}
    for p := 1; p < n && len(basis[p]) > 0; p++ {
        d := chcx.Zero(len(basis[p]), len(basis[p-1]))
        for row, s := range basis[p] {
            sign := int64(1)
            for rest := s; rest != 0; rest &= rest - 1 {
                i := rest & -rest // the next index of s
                d[row][number[s&^i]] = sign
                sign = -sign
            }
        }
        c.Dims = append(c.Dims, len(basis[p]))
        c.Diff = append(c.Diff, d)
    }
    return c
}
```

For the four sets of a cover of $S^2$ that meet as the faces of a tetrahedron the complex that it returns has the cohomology $\mathbb{Z}$, $0$, $\mathbb{Z}$.

## The first cohomology group

The Čech groups of one cover can be too small. For a sheaf $\mathcal{F}$ the five terms of @eq:grss-cech-spectral begin with
$$ 0 \to \check{H}^1(\mathcal{U}, \mathcal{F}) \to H^1(X, \mathcal{F}) \to \check{H}^0(\mathcal{U}, \mathcal{H}^1(\mathcal{F})) \subseteq \prod_i H^1(U_i, \mathcal{F}) . $$ {#eq:grss-cech-h1}
So $\check{H}^1(\mathcal{U}, \mathcal{F})$ consists of the classes that become $0$ on each $U_i$.

::: proposition prop:grss-cech-h1 (Čech classes in degree one) {lean="none: the statement uses the comparison of Čech cohomology with sheaf cohomology, which Mathlib does not have"}
$H^1(X, \mathcal{F})$ is the union of the subgroups $\check{H}^1(\mathcal{U}, \mathcal{F})$ over all open covers $\mathcal{U}$. It is the direct limit of these groups under refinement of covers.
:::

The proof is @exr:grss-cech-h1. In higher degrees the direct limit can differ from $H^n(X, \mathcal{F})$, but for paracompact Hausdorff spaces the two agree in all degrees [@godement1958].

::: check chk:grss-leray
1. Let $Y$ be one point. What does @eq:grss-leray say?
2. Let $i\colon Z \to X$ be the inclusion of a closed subset. Show that $R^qi_\ast = 0$ for $q > 0$. Which statement of Chapter 4 follows?
3. Let the cover consist of one set, $U_0 = X$. What are $\check{H}^p(\mathcal{U}, \mathcal{F})$ and @eq:grss-cech-spectral?
:::
