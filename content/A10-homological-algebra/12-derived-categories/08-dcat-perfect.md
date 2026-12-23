---
title: Perfect complexes
---

## Small objects in a large category

The objects of $\mathsf{D}(R)$ can be large. Which of them are finite? There are two answers, one with modules and one with morphisms only.

::: definition def:dcat-perfect (Perfect complex) {lean="none: Mathlib has no perfect complexes"}
A **perfect complex** is an object of $\mathsf{D}(R)$ that is isomorphic to a bounded complex of finitely generated projective $R$-modules.
:::

The answer with morphisms is the compact object of @def:tria-compact. It does not mention modules, so every equivalence $\mathsf{D}(R) \to \mathsf{D}(S)$ preserves it. We shall see that both answers agree (@thm:dcat-perfect). Two lemmas prepare the harder half.

::: lemma lem:dcat-cells (Cells) {lean="none: the statement uses perfect complexes, which Mathlib does not have"}
Every $X$ in $\mathsf{D}(R)$ is isomorphic to a complex $P$ of free modules with subcomplexes $0 = F_0 \subseteq F_1 \subseteq F_2 \subseteq \cdots$ whose union is $P$, such that each $F_n/F_{n-1}$ is a complex of free modules with zero differential.
:::

::: proof
We build $F_n$ with morphisms $f_n\colon F_n \to X$ of complexes, where $f_{n+1}$ extends $f_n$. Let $C$ be the cone of $f_n$. For each $i$ take one basis element $e_c$ for each cocycle $c = (z, x) \in Z^{i-1}(C) \subseteq F_n^i \oplus X^{i-1}$, that is with $dz = 0$ and $f_n(z) + dx = 0$. Put $e_c$ into degree $i - 1$ of $F_{n+1}$, with $de_c = -z$ and $f_{n+1}(e_c) = x$. For $n = 0$ all cocycles $x$ of $X$ occur, so $f_1$ is onto on cohomology, and so are all later $f_n$. If the class of $z \in Z^i(F_n)$ goes to $0$ in $H^i(X)$, then $f_n(z) = -dx$ for some $x$, and $z = -de_c$ is a coboundary in $F_{n+1}$. So the union $P \to X$ is injective on cohomology, and it is a quasi-isomorphism.
:::

The basis elements $e_c$ are the *cells* of $P$. Since $de$ is a combination of finitely many cells from lower layers, induction on the layer shows that each cell lies in a subcomplex that is spanned by finitely many cells. We call such a subcomplex finite. It is a bounded complex of finitely generated free modules.

::: lemma lem:dcat-summand (Direct summands) {lean="none: the statement uses perfect complexes, which Mathlib does not have"}
A direct summand of a perfect complex in $\mathsf{D}(R)$ is perfect.
:::

::: proof
Let $X \oplus Y \cong P$, where $P$ is a complex of finitely generated projective modules in the degrees $a, \dots, m$. We use induction on $m - a$. If $m = a$, then $X \cong H^m(X)[-m]$, and $H^m(X)$ is a direct summand of $P^m$. So $X$ is perfect.

Let $m > a$. The module $H^m(P) = H^m(X) \oplus H^m(Y)$ is a quotient of $P^m$. So there are maps $R^s \to H^m(X)$ and $R^t \to H^m(Y)$ that are onto. They are morphisms $R^s[-m] \to X$ and $R^t[-m] \to Y$, with third objects $X_1$ and $Y_1$. The sum $X_1 \oplus Y_1$ is the cone of a morphism $R^{s+t}[-m] \to P$ of complexes. This cone is
$$ P^a \to \cdots \to P^{m-2} \to P^{m-1} \oplus R^{s+t} \to P^m , $$
and its last map is onto. So this map splits, and its kernel $K$ is finitely generated and projective. The cone is quasi-isomorphic to $P^a \to \cdots \to P^{m-2} \to K$, which ends in degree $m - 1$. By induction $X_1$ is perfect. Now $X$ is the third object of a morphism $X_1[-1] \to R^s[-m]$ between perfect complexes. By @prop:dcat-hom this is a morphism of complexes of projective modules, and its cone is perfect.
:::

::: theorem thm:dcat-perfect (Perfect means compact) {lean="none: the statement uses perfect complexes, which Mathlib does not have"}
A complex $X$ is perfect exactly when it is a compact object of $\mathsf{D}(R)$.
:::

::: proof
*A perfect complex is compact.* We have $\operatorname{Hom}_{\mathsf{D}(R)}(R, X) = H^0(X)$, and cohomology commutes with direct sums. So $R$ is compact, and so are its shifts, the finite sums of these and their direct summands. By the five lemma the third object of a distinguished triangle is compact if the other two are. A bounded complex of finitely generated projective modules is made from its terms by finitely many such triangles.

*A compact complex is perfect.* Let $X$ be compact and let $F_n$ and $P \cong X$ be as in @lem:dcat-cells. The sequence $0 \to \bigoplus F_n \to \bigoplus F_n \to P \to 0$ as in @eq:dcat-telescope shows that $P$ is the homotopy colimit of the $F_n$. By @prop:tria-hocolim the isomorphism $X \to P$ factors through some $F_n$. We claim: *every morphism $g\colon X \to F_n$ factors through a finite subcomplex of $F_n$*. This holds for each complex with $n$ layers of cells, and we use induction on $n$. For $n = 0$ it is clear.

The composite $X \to F_n \to F_n/F_{n-1}$ goes into a direct sum of shifts of $R$. Since $X$ is compact, finitely many summands are enough. Let $E \subseteq F_n$ be a finite subcomplex that contains the cells of these summands, and put $E' = E \cap F_{n-1}$. The composite $X \to F_n/E \to F_n/(E + F_{n-1})$ is $0$. So $X \to F_n/E$ factors through $(E + F_{n-1})/E \cong F_{n-1}/E'$. This is a complex with $n - 1$ layers of cells. By induction the morphism to it factors through $E''/E'$ for a finite subcomplex $E''$ of $F_{n-1}$ that contains $E'$. So the composite $X \to F_n \to F_n/(E + E'')$ is $0$, and $g$ factors through the finite subcomplex $E + E''$.

So the isomorphism $X \to P$ factors through a finite subcomplex $E$ of $P$, and $1_X$ factors as $X \to E \to X$. By @prop:tria-mono-splits and @exr:tria-split, $X$ is a direct summand of $E$, and by @lem:dcat-summand it is perfect.
:::

@fig:dcat-perfect shows the place of the perfect complexes among all complexes of abelian groups.

::: figure fig:dcat-perfect {fig=a10-dcat-perfect width=0.95}
Three sizes of complexes of abelian groups, with examples. The perfect complexes are those with finitely many cohomology groups that are not $0$, all of them finitely generated. The next region allows large groups in finitely many degrees, and the last one all complexes.
:::

::: example ex:dcat-perfect (The group of order two over two rings)
Over $\mathbb{Z}$ the module $\mathbb{Z}/2$ is perfect, since it is isomorphic to $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$. Over $\mathbb{Z}/4$ it is not. If $P$ is a bounded complex of projective modules, then $\operatorname{Hom}(P, \mathbb{Z}/2[n]) = 0$ for all large $n$. But $\operatorname{Ext}_{\mathbb{Z}/4}^n(\mathbb{Z}/2, \mathbb{Z}/2) \neq 0$ for all $n \geq 0$. The complex $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$ of @ex:dcat-z4-complex is perfect, and its two cohomology modules are not.
:::

Over a left Noetherian ring such an example needs infinite global dimension.

::: proposition prop:dcat-perfect-finite (Rings of finite global dimension) {lean="none: the statement uses perfect complexes, which Mathlib does not have"}
Let $R$ be left Noetherian with finite global dimension. A complex $X$ is perfect exactly when $\bigoplus_i H^i(X)$ is finitely generated.
:::

::: proof
The cohomology of a perfect complex is bounded and finitely generated, because $R$ is Noetherian. Conversely let $P \to X$ be the resolution of @prop:dcat-finitely-generated, with $H^i(P) = 0$ for $i < n$. The complex $\cdots \to P^{n-1} \to P^n$ is a resolution of $M = P^n/B^n(P)$. Let $g$ be the global dimension. By @thm:resl-syzygy the module $L = P^{n-g}/B^{n-g}(P)$ is projective. So $P \to (L \to P^{n-g+1} \to \cdots)$ is a quasi-isomorphism to a bounded complex of finitely generated projective modules.
:::

This applies to $\mathbb{Z}$, and to $k[x_1, \dots, x_n]$ by the syzygy theorem of Chapter 5. For $\mathbb{Z}/4$ it fails, and the Verdier quotient of $\mathsf{D}^b(\mathsf{mod}_{\mathbb{Z}/4})$ by the perfect complexes is not $0$.

::: check chk:dcat-perfect
1. Is $\bigoplus_{n \geq 0} \mathbb{Z}[n]$ a perfect complex of abelian groups?
2. Let $R$ be a field. Which complexes are perfect?
3. Let $X$ be perfect and let $Y$ be a module. Why is $\operatorname{Hom}_{\mathsf{D}(R)}(X, Y[n]) = 0$ for all but finitely many $n$?
:::
