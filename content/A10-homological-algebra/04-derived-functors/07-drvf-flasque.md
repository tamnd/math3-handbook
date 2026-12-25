---
title: Flasque sheaves and gluing
---

## Sections that always extend

To compute $H^i(X, \mathcal{F})$ we need acyclic sheaves that we can recognize on sight.

::: definition def:drvf-flasque (Flasque sheaf)
A sheaf $\mathcal{F}$ on $X$ is a **flasque sheaf** when the restriction $\mathcal{F}(X) \to \mathcal{F}(U)$ is onto for every open set $U \subseteq X$.
:::

::: lean def:drvf-flasque
:::

If $\mathcal{F}$ is flasque, then so is $\mathcal{F}|_U$ for each open set $U$: a section on $V \subseteq U$ extends to $X$, and so to $U$. Every sheaf is contained in a flasque one. The sheaf $\prod_{x \in X} x_\ast\mathcal{F}_x$ has the sections $\prod_{x \in U} \mathcal{F}_x$ on $U$, and a section over $U$ extends by $0$. The germs give a mono from $\mathcal{F}$ into it. So every sheaf has a flasque resolution, that is, a resolution as in @thm:drvf-acyclic whose terms are flasque sheaves. The name is French for "slack".

::: lemma lem:drvf-flasque-sequence (Flasque kernels)
Let $0 \to \mathcal{F} \to \mathcal{G} \xrightarrow{p} \mathcal{H} \to 0$ be an exact sequence of sheaves on $X$ with $\mathcal{F}$ flasque.

1. For each open set $U$ the map $\mathcal{G}(U) \to \mathcal{H}(U)$ is onto.
2. If $\mathcal{G}$ is flasque, then $\mathcal{H}$ is flasque.
3. Every injective sheaf is flasque.
:::

::: proof
*Part 1.* Let $h \in \mathcal{H}(U)$. Consider the pairs $(V, g)$ with $V \subseteq U$ open and $g \in \mathcal{G}(V)$ such that $p(g) = h|_V$. Order them by extension. The sections of a chain glue to a section on the union, so every chain has an upper bound. By [[zorn-lemma|Zorn's lemma]] there is a maximal pair $(V, g)$. Suppose that there is a point $x \in U \setminus V$. Since $p$ is onto on stalks, there are an open set $W \subseteq U$ with $x \in W$ and $g' \in \mathcal{G}(W)$ with $p(g') = h|_W$. On $V \cap W$ the difference $g - g'$ is in the kernel of $p$, so it is a section of $\mathcal{F}$. Because $\mathcal{F}$ is flasque, it extends to $e \in \mathcal{F}(W)$. Then $g' + e$ is a lift of $h|_W$ that agrees with $g$ on $V \cap W$. So the two glue to a lift on $V \cup W$, and $(V, g)$ was not maximal. So $V = U$. @fig:drvf-flasque shows this step.

*Part 2.* The composite $\mathcal{G}(X) \to \mathcal{G}(U) \to \mathcal{H}(U)$ is onto by part 1. It factors through $\mathcal{H}(X)$, so $\mathcal{H}(X) \to \mathcal{H}(U)$ is onto.

*Part 3.* Let $\mathcal{I}$ be injective, and let $u\colon \mathcal{I} \to \mathcal{P}$ be a mono into a flasque sheaf. Since $\mathcal{I}$ is injective, there is $r\colon \mathcal{P} \to \mathcal{I}$ with $ru = 1$. For $s \in \mathcal{I}(U)$ extend $u(s)$ to $t \in \mathcal{P}(X)$. Then $r(t)|_U = r(u(s)) = s$.
:::

::: lean lem:drvf-flasque-sequence
:::

::: figure fig:drvf-flasque {fig=a10-drvf-flasque width=0.95}
Extending a lift in two steps. Left: the lift $g$ on $V$ and the local lift $g'$ on $W$ differ on $V \cap W$ by a section of $\mathcal{F}$. Middle: this section extends to $e$ on $W$. Right: $g$ and $g' + e$ agree on $V \cap W$, and they glue.
:::

::: theorem thm:drvf-flasque (Flasque sheaves are acyclic) {lean="none: the statement uses sheaf cohomology of a topological space as derived functors of global sections, which Mathlib does not have"}
1. If $\mathcal{F}$ is flasque, then $H^i(X, \mathcal{F}) = 0$ for all $i > 0$.
2. Let $\mathcal{F} \to \mathcal{G}$ be a resolution by flasque sheaves $\mathcal{G}^n$. Then $H^i(U, \mathcal{F}) \cong H^i(\mathcal{G}(U))$ for every open set $U$ and every $i$. For open sets $U \subseteq V$ the restriction of the sections of $\mathcal{G}$ induces the map $\alpha \mapsto \alpha|_U$ from $H^i(V, \mathcal{F})$ to $H^i(U, \mathcal{F})$.
:::

::: proof
*Part 1.* Let $0 \to \mathcal{F} \to \mathcal{I} \to \mathcal{Q} \to 0$ be exact with $\mathcal{I}$ injective. By @lem:drvf-flasque-sequence, $\mathcal{I}$ and $\mathcal{Q}$ are flasque, and $\mathcal{I}(X) \to \mathcal{Q}(X)$ is onto. So $H^1(X, \mathcal{F}) = 0$ by @eq:drvf-sheaf-long, and $H^{i+1}(X, \mathcal{F}) \cong H^i(X, \mathcal{Q})$ for $i \geq 1$. This is $0$ by induction, since $\mathcal{Q}$ is flasque.

*Part 2.* The sheaves $\mathcal{G}^n|_U$ are flasque, so they are acyclic by part 1. They form a resolution of $\mathcal{F}|_U$, and @thm:drvf-acyclic gives the isomorphism. For the restriction we may take $V = X$. The functor $\mathcal{F} \mapsto \mathcal{F}|_U$ is exact, and it sends injective sheaves to flasque ones. By @prop:drvf-exact-composite the functors $\mathcal{F} \mapsto H^i(U, \mathcal{F})$ are the derived functors of $\mathcal{F} \mapsto \mathcal{F}(U)$ on $\mathsf{Sh}(X, \mathsf{Ab})$. The natural transformation $\mathcal{F}(X) \to \mathcal{F}(U)$ induces maps between the derived functors. On an injective resolution $\mathcal{I}$ of $\mathcal{F}$ these are the maps $H^i(\mathcal{I}(X)) \to H^i(\mathcal{I}(U))$, and they commute with $\delta$. By the uniqueness in @prop:drvf-pullback they are the maps $\alpha \mapsto \alpha|_U$. The isomorphisms $H^i(\mathcal{I}(U)) \cong H^i(U, \mathcal{F})$ of @thm:drvf-acyclic are natural in $\mathcal{F}$, commute with $\delta$, and are the identity in degree $0$. So they are the isomorphisms of @prop:drvf-exact-composite. A lift $\mathcal{G} \to \mathcal{I}$ of the identity of $\mathcal{F}$ commutes with restriction, so the claim holds for $\mathcal{G}$ as well.
:::

## Two open sets

::: theorem thm:drvf-mayer-vietoris (Mayer-Vietoris for two open sets)
Let $X = U \cup V$ with $U$ and $V$ open, and let $\mathcal{F}$ be a sheaf of abelian groups on $X$. There is a long exact sequence
$$ \cdots \to H^i(X, \mathcal{F}) \to H^i(U, \mathcal{F}) \oplus H^i(V, \mathcal{F}) \to H^i(U \cap V, \mathcal{F}) \xrightarrow{\ \delta\ } H^{i+1}(X, \mathcal{F}) \to \cdots . $$ {#eq:drvf-mayer-vietoris}
The first map is $\alpha \mapsto (\alpha|_U, \alpha|_V)$, and the second map is $(\beta, \gamma) \mapsto \beta|_{U \cap V} - \gamma|_{U \cap V}$.
:::

::: proof
Let $\mathcal{F} \to \mathcal{G}$ be a flasque resolution. The sequences
$$ 0 \to \mathcal{G}^n(X) \to \mathcal{G}^n(U) \oplus \mathcal{G}^n(V) \to \mathcal{G}^n(U \cap V) \to 0 , $$
with the maps $s \mapsto (s|_U, s|_V)$ and $(s, t) \mapsto s|_{U \cap V} - t|_{U \cap V}$, are exact. At the first two places this is the sheaf condition for the cover by $U$ and $V$. At the last place each section extends to $U$, since $\mathcal{G}^n$ is flasque. So we have a short exact sequence of complexes. Its long exact sequence is the claim, by @thm:drvf-flasque.
:::

::: lean thm:drvf-mayer-vietoris
:::

This is the **Mayer-Vietoris sequence for sheaves**.

::: example ex:drvf-finite-circle (A circle with four points)
Let $X = \{a, b, c, d\}$ with the smallest open neighborhoods $U_a = \{a\}$, $U_b = \{b\}$, $U_c = \{a, b, c\}$ and $U_d = \{a, b, d\}$. Take $U = U_c$ and $V = U_d$. By @ex:drvf-one-point both have no cohomology in positive degrees. Their intersection $\{a, b\}$ is discrete. Its global sections are the product of the stalks, so it has no cohomology in positive degrees either. For the constant sheaf of a group $A$, @eq:drvf-mayer-vietoris is
$$ 0 \to H^0(X, A) \to A \oplus A \to A \oplus A \to H^1(X, A) \to 0 , \qquad (x, y) \mapsto (x - y, x - y) , $$
and $H^i(X, A) = 0$ for $i \geq 2$. So $H^0(X, A) \cong A$ and $H^1(X, A) \cong A$. Four points are enough for a class of degree $1$.
:::

## Two closed sets

Let $i\colon Z \to X$ be the inclusion of a closed subset. The direct image $i_\ast\mathcal{G}$ of a sheaf on $Z$ has the stalk $\mathcal{G}_x$ at $x \in Z$. At $x \notin Z$ the stalk is $0$, since the open set $X \setminus Z$ does not meet $Z$. So $i_\ast$ is exact.

::: proposition prop:drvf-closed (The cohomology of a closed subset) {lean="none: the statement uses sheaf cohomology of a topological space as derived functors of global sections, which Mathlib does not have"}
Let $i\colon Z \to X$ be the inclusion of a closed subset. For sheaves $\mathcal{G}$ on $Z$ there are natural isomorphisms $H^n(X, i_\ast\mathcal{G}) \cong H^n(Z, \mathcal{G})$. For a sheaf $\mathcal{F}$ on $X$ the composite $H^n(X, \mathcal{F}) \to H^n(X, i_\ast(\mathcal{F}|_Z)) \cong H^n(Z, \mathcal{F})$ is the map $\alpha \mapsto \alpha|_Z$.
:::

::: proof
If $\mathcal{G}$ is flasque, so is $i_\ast\mathcal{G}$, since $i_\ast\mathcal{G}(U) = \mathcal{G}(U \cap Z)$. So $i_\ast$ is exact and sends injective sheaves to acyclic ones, and $\Gamma(X, i_\ast\mathcal{G}) = \Gamma(Z, \mathcal{G})$. Now @prop:drvf-exact-composite gives the isomorphisms, and they commute with $\delta$. The composite is natural in $\mathcal{F}$ and commutes with $\delta$, because $\mathcal{F} \mapsto i_\ast(\mathcal{F}|_Z)$ is exact. In degree $0$ it is the restriction of sections. By @prop:drvf-pullback it is $\alpha \mapsto \alpha|_Z$.
:::

::: proposition prop:drvf-mayer-vietoris-closed (Mayer-Vietoris for two closed sets) {lean="none: the statement uses sheaf cohomology of a topological space as derived functors of global sections, which Mathlib does not have"}
Let $X = Z_1 \cup Z_2$ with $Z_1$ and $Z_2$ closed. For every sheaf $\mathcal{F}$ of abelian groups on $X$ there is a long exact sequence
$$ \cdots \to H^i(X, \mathcal{F}) \to H^i(Z_1, \mathcal{F}) \oplus H^i(Z_2, \mathcal{F}) \to H^i(Z_1 \cap Z_2, \mathcal{F}) \xrightarrow{\ \delta\ } H^{i+1}(X, \mathcal{F}) \to \cdots $$ {#eq:drvf-mayer-vietoris-closed}
with the same formulas for the maps as in @thm:drvf-mayer-vietoris.
:::

::: proof
For a closed set $Z$ with the inclusion $e\colon Z \to X$ put $\mathcal{F}_Z = e_\ast(\mathcal{F}|_Z)$, and let $D = Z_1 \cap Z_2$. The restrictions form a sequence
$$ 0 \to \mathcal{F} \to \mathcal{F}_{Z_1} \oplus \mathcal{F}_{Z_2} \to \mathcal{F}_D \to 0 $$
with a difference as the second map. On the stalk at $x \in D$ it is $0 \to \mathcal{F}_x \to \mathcal{F}_x \oplus \mathcal{F}_x \to \mathcal{F}_x \to 0$ with $s \mapsto (s, s)$ and $(s, t) \mapsto s - t$. At a point of only one of the two sets it is $0 \to \mathcal{F}_x \to \mathcal{F}_x \to 0 \to 0$. So it is exact. Its long exact sequence with the isomorphisms of @prop:drvf-closed is the claim. The first map consists of restrictions, by the same proposition. The map $H^i(Z_k, \mathcal{F}) \to H^i(D, \mathcal{F})$ from the sequence is natural in $\mathcal{F}|_{Z_k}$, commutes with $\delta$, and is the restriction in degree $0$. So it is $\beta \mapsto \beta|_D$, by @prop:drvf-pullback.
:::

## Finite spaces

On a finite space all this can be computed. Let $X$ be finite, and assume that different points $x$ have different smallest open neighborhoods $U_x$. We write $y < x$ when $y \in U_x$ and $y \neq x$. By @prop:shv-finite a sheaf $\mathcal{F}$ is a family of groups $\mathcal{F}_x = \mathcal{F}(U_x)$ with restriction maps $\mathcal{F}_x \to \mathcal{F}_y$ for $y < x$. For $z < y < x$ the composite $\mathcal{F}_x \to \mathcal{F}_y \to \mathcal{F}_z$ is the restriction $\mathcal{F}_x \to \mathcal{F}_z$. Let
$$ C^n(X, \mathcal{F}) = \prod_{x_0 > x_1 > \cdots > x_n} \mathcal{F}_{x_n} , $$ {#eq:drvf-finite-complex}
$$ (dc)(x_0 > \cdots > x_{n+1}) = \sum_{j=0}^{n} (-1)^j c(\cdots > \widehat{x_j} > \cdots) + (-1)^{n+1} c(x_0 > \cdots > x_n)|_{x_{n+1}} , $$
where the hat removes a point.

::: proposition prop:drvf-finite-space (The cohomology of a finite space) {lean="none: the statement uses sheaf cohomology of a topological space as derived functors of global sections, which Mathlib does not have"}
Let $X$ be a finite space as above. Then $H^n(X, \mathcal{F}) \cong H^n(C(X, \mathcal{F}))$ for every sheaf $\mathcal{F}$ of abelian groups and every $n$.
:::

::: proof
Each value of $ddc$ is a sum over the pairs of removed points. Each pair occurs twice, with opposite signs, so $dd = 0$. For the last two points this uses that restrictions compose. The groups $\mathcal{G}^n(U) = C^n(U, \mathcal{F}|_U)$ form a sheaf on $X$. It is the product, over all chains, of the skyscraper sheaves at $x_0$ with the group $\mathcal{F}_{x_n}$, because $x_0 \in U$ implies that the whole chain is in $U$. So $\mathcal{G}^n$ is flasque, and $\mathcal{G}^n(X) = C^n(X, \mathcal{F})$. We show that $\mathcal{F} \to \mathcal{G}$, $s \mapsto (s|_{x_0})$, is a resolution. The stalk at $x$ is the complex of $U_x$, with $\mathcal{F}_x$ in front of it. For a cochain $c$ of degree $n$ let
$$ (hc)(x_0 > \cdots > x_{n-1}) = \begin{cases} c(x > x_0 > \cdots > x_{n-1}) & \text{if } x_0 \neq x, \\ 0 & \text{if } x_0 = x, \end{cases} $$
and $hc = c(x) \in \mathcal{F}_x$ if $n = 0$. We check $dh + hd = 1$. For a chain with $x_0 \neq x$, the first term of $(dc)(x > x_0 > \cdots)$ is $c(x_0 > \cdots)$, and its other terms are those of $-(dhc)(x_0 > \cdots)$. For $x_0 = x$ the value of $hdc$ is $0$. In $dhc$ only the term without $x_0$ is left, and it is $c(x > x_1 > \cdots)$, or $c(x)$ if $n = 0$. So the stalks are exact, and @thm:drvf-flasque gives the claim.
:::

::: algorithm alg:drvf-finite-space (Cohomology of a sheaf on a finite space)
Input: a finite partial order, and a sheaf of finite dimensional vector spaces over $\mathbb{F}_p$, given by matrices $\mathcal{F}_x \to \mathcal{F}_y$ for $y < x$ that are compatible with composition. Output: the dimensions of all $H^n(X, \mathcal{F})$.

1. List the chains $x_0 > \cdots > x_n$ for each $n$, and give each chain a block of $\dim \mathcal{F}_{x_n}$ coordinates.
2. Write the matrix of $d\colon C^n \to C^{n+1}$ of @eq:drvf-finite-complex, block by block, and find its rank $r_n$ over $\mathbb{F}_p$.
3. Return $\dim C^n - r_n - r_{n-1}$ for each $n$.
:::

The program puts the sign of the removed point into each block.

```go file=examples/A10/drvf/drvf.go region=differential
for k, c := range dst {
    sign, end := int64(1), len(c)-1
    for j := range c {
        face := slices.Delete(slices.Clone(c), j, j+1)
        block := chcx.Identity(f.Dim[c[end]])
        if j == end { // the last point goes, so restrict to it
            block = f.Res[[2]int{c[end-1], c[end]}]
        }
        l := slices.IndexFunc(src, func(s []int) bool { return slices.Equal(s, face) })
        for r, row := range block {
            for s, v := range row {
                d[to[k]+r][from[l]+s] += sign * v
            }
        }
        sign = -sign
    }
}
```

For the circle with four points there are four chains with one point and four chains with two. The rank of $d$ is $3$, so $H^0$ and $H^1$ have dimension $1$, as in @ex:drvf-finite-circle.

::: check chk:drvf-flasque
1. Is the constant sheaf $\underline{\mathbb{Z}}$ on $\mathbb{R}$ flasque?
2. Let $X = U \cup V$ with disjoint open sets $U$ and $V$. What does @thm:drvf-mayer-vietoris say?
3. In @prop:drvf-closed, which step fails for an open set $Z$ that is not closed?
:::
