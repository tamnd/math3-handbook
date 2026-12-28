---
title: The index theorem
---

## Numerical equivalence

Let $X$ be a surface. A divisor $D$ is *numerically trivial* if $D \cdot C = 0$ for each curve $C$ on $X$. Then $D \cdot D' = 0$ for all divisors $D'$, because each $D'$ is a difference of two effective divisors.

::: definition def:rrsf-numerical (Numerical equivalence) {lean="none: Mathlib has no Picard group of a scheme"}
Two divisors $D$ and $D'$ on a surface are in **numerical equivalence** if $D - D'$ is numerically trivial. We write $D \equiv D'$. The group $\operatorname{Num} X$ is $\operatorname{Pic} X$ modulo the numerically trivial classes.
:::

The pairing is defined on $\operatorname{Num} X$, and there only $0$ is orthogonal to everything. The group has no torsion: if $nD \equiv 0$ with $n \neq 0$, then $n(D \cdot C) = 0$ for each curve $C$, so $D \equiv 0$.

Fibres are the first example. Let $f : X \to T$ be a surjective morphism to a smooth projective connected curve $T$, and let $\mathfrak{a}$ be a divisor on $T$. For a curve $C$ on $X$ either $f(C)$ is a point, or $C \to T$ is finite (@lem:rrcv-finite). By @prop:rrcv-pullback
$$ f^\ast\mathfrak{a} \cdot C = \deg(C \to T)\deg\mathfrak{a} , $$ {#eq:rrsf-fibres}
where the degree of a constant map is $0$. So the class of $f^\ast\mathfrak{a}$ in $\operatorname{Num} X$ depends only on $\deg\mathfrak{a}$, and all fibres of $f$ are numerically equivalent. Linear equivalence is finer. Let $X = T' \times T$ for two such curves, where $T$ is not rational, let $f$ be the second projection, and let $P \neq Q$ be points of $T$. Then $f^\ast P \not\sim f^\ast Q$, since the restrictions to $\{x\} \times T \cong T$ are $P$ and $Q$, and $P - Q$ is no divisor of a function on $T$.

## The theorem

A hyperplane section is positive. The next statement, the **Hodge index theorem**, says that everything orthogonal to it is negative.

::: theorem thm:rrsf-hodge-index (Hodge index theorem) {lean="none: Mathlib has no intersection pairing on a surface"}
Let $H$ be an ample divisor on a surface $X$, and let $D$ be a divisor with $D \cdot H = 0$. Then $D^2 \leq 0$. If $D^2 = 0$, then $D$ is numerically trivial.
:::

::: proof
*The case $D^2 > 0$ is impossible.* For large $n$ the divisor $H' = D + nH$ is ample. Indeed $\mathcal{O}_X(D + n_1H)$ is globally generated for some $n_1$, and $\mathcal{O}_X(n_2H)$ is very ample for some $n_2$. The two families of sections give a morphism to a product of two projective spaces, and it is a closed immersion because its second component is one. By the Segre embedding (@prop:prj-segre) the tensor product is very ample. Now $D \cdot H' = D^2 > 0$. By @cor:rrsf-effective some multiple $mD$ with $m \geq 1$ is linearly equivalent to an effective divisor $C \neq 0$. By @cor:rrsf-positive $mD \cdot H = C \cdot H > 0$. This contradicts $D \cdot H = 0$.

*The case $D^2 = 0$.* Suppose that $D \cdot G \neq 0$ for some divisor $G$. Put $G' = (H^2)G - (G \cdot H)H$. Then $G' \cdot H = 0$, and $D \cdot G' = H^2(D \cdot G) \neq 0$. For each integer $n$ the divisor $nD + G'$ is orthogonal to $H$, and
$$ (nD + G')^2 = 2n(D \cdot G') + G'^2 . $$
For some $n$ this is positive, and by the first case this cannot be.
:::

::: corollary cor:rrsf-hodge-inequality (The inequality) {lean="none: Mathlib has no intersection pairing on a surface"}
Let $H$ be ample and $D$ any divisor on a surface $X$.

1. We have $(D \cdot H)^2 \geq D^2H^2$. Equality holds exactly if $(H^2)D \equiv (D \cdot H)H$.
2. Let $V$ be a subspace of $\operatorname{Num} X \otimes \mathbb{R}$, spanned by the classes of finitely many divisors, with $H$ among them. Then the form on $V$ has the signature $(1, \dim V - 1)$.
3. If $M$ is a divisor with $M^2 > 0$, then $M \cdot D = 0$ implies $D^2 \leq 0$, with $D^2 = 0$ only for $D \equiv 0$.
:::

::: proof

1. The divisor $D' = (H^2)D - (D \cdot H)H$ is orthogonal to $H$, and $D'^2 = H^2\bigl(H^2D^2 - (D \cdot H)^2\bigr)$. The theorem says that this is at most $0$, and $0$ only for $D' \equiv 0$. Divide by $H^2 > 0$.
2. Let $V_{\mathbb{Q}}$ be the span over $\mathbb{Q}$. By the theorem the form is negative definite on the orthogonal complement of $H$ in $V_{\mathbb{Q}}$. An orthogonal basis of this complement and $H$ are together an orthogonal basis over $\mathbb{Q}$ with one positive square, and all other squares are negative. It is also a basis over $\mathbb{R}$: a rational form with a nonzero determinant stays nondegenerate.
3. Let $D \not\equiv 0$ and $D^2 \geq 0$. The classes of $M$ and $D$ span a plane, and $(xM + yD)^2 = x^2M^2 + y^2D^2 \geq 0$ for all $x, y \in \mathbb{R}$. One of these vectors is not $0$ and is orthogonal to $H$. By part 2, for the span $V$ of $H$, $M$ and $D$, its square is negative. This is a contradiction.
:::

So $\operatorname{Num} X \otimes \mathbb{R}$ has one positive direction (@fig:rrsf-index). The classes with $D^2 > 0$ form a cone with two halves, and $D \cdot H$ is positive on one half and negative on the other. By @cor:rrsf-effective each divisor with its class in the first half has an effective multiple.

::: figure fig:rrsf-index {fig=g14-rrsf-index width=0.95}
The cone $D^2 = 0$ in a space $\operatorname{Num} X \otimes \mathbb{R}$ of dimension $3$. The class $H$ is inside one half. The plane $H^\perp$ meets the cone only in $0$, and all its other classes have negative squares. The dashed parts are hidden.
:::

::: example ex:rrsf-index (One positive square)
On the quadric the form is $2ab$ in the coordinates of $\mathcal{O}(a, b)$, with the signature $(1, 1)$. For $H = \mathcal{O}(1, 1)$ and $D = \mathcal{O}(a, b)$ the inequality is $(a + b)^2 \geq 4ab$. On the plane with $r$ points blown up the form is $a^2 - \sum_i b_i^2$, with the signature $(1, r)$.
:::

## The theorem of Néron and Severi

Two invertible sheaves on $X$ are *algebraically equivalent* if a chain of families joins them. Each family is an invertible sheaf on $X \times T$ with a connected scheme $T$ of finite type over $k$. Each step goes from its restriction at one closed point of $T$ to its restriction at another. The classes that are algebraically equivalent to $0$ form a subgroup $\operatorname{Pic}^0 X$.

::: definition def:rrsf-neron-severi (Néron-Severi group) {lean="none: Mathlib has no Picard group of a scheme"}
The **Néron-Severi group** of a surface $X$ is $\operatorname{NS}(X) = \operatorname{Pic} X/\operatorname{Pic}^0 X$.
:::

::: theorem thm:rrsf-neron-severi (Néron and Severi) {lean="none: stated here, not proved"}
The group $\operatorname{NS}(X)$ is finitely generated.
:::

We state this theorem and do not prove it. It is Theorem 2 on page 145 of [@neron1952], for projective varieties of any dimension and in every characteristic. Two algebraically equivalent sheaves are numerically equivalent, and $D \equiv 0$ if and only if some multiple $mD$ with $m \geq 1$ is algebraically equivalent to $0$ [@kleiman2005, Theorem 6.3]. We quote this too. So $\operatorname{Num} X$ is $\operatorname{NS}(X)$ modulo torsion, and with the theorem it is a free group of finite rank. The rank is called the Picard number. No proof in this chapter uses these facts: part 2 of @cor:rrsf-hodge-inequality speaks of finitely many divisors for this reason.

For some surfaces we can see the whole group.

::: example ex:rrsf-neron-severi (Plane, quadric and blow-ups)
Let the pairing on $\operatorname{Pic} X$ be nondegenerate. Then $\operatorname{Pic} X = \operatorname{Num} X$, and by the first quoted fact $\operatorname{NS}(X)$ lies between them. So all three groups agree.

This holds for $\mathbb{P}^2_k$ with $\operatorname{Pic} = \mathbb{Z}L$ and $L^2 = 1$. On the quadric the complement of $F \cup G$ is $\mathbb{A}^2_k$, with class group $0$, so $F$ and $G$ generate $\operatorname{Pic}$ (@prop:lbd-open). By @eq:rrsf-quadric they are independent, and the pairing has the matrix $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. If it holds for $X$, then it holds for the blow-up of $X$ in a point, by @thm:rrsf-blow-up: the matrix gets one more diagonal entry $-1$. So the plane with $r$ points blown up has the Picard number $r + 1$.
:::

::: check chk:rrsf-index

1. Let $D$ be a divisor on the quadric with $D \cdot \mathcal{O}(1, 1) = 0$. Which class has $D$, and what is $D^2$?
2. Let $H$ be ample and $C$ an effective divisor with $C^2 = 0$ and $C \neq 0$. Can $C \cdot H$ be $0$?
3. On a surface let $D^2 > 0$ and $D'^2 > 0$. Show that $D \cdot D' \neq 0$.
:::
