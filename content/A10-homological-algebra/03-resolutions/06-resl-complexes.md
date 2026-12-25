---
title: Resolving a complex
---

## A whole complex at once

An injective resolution $\eta\colon M \to I$ is a quasi-isomorphism from a complex with one term. We now do the same for a complex $C$ with many terms. If we embed each $C^i$ in an injective object, the new terms bring new cohomology. So the proof adds one term at a time, and a pushout makes the correct term (@fig:resl-complex).

::: lemma lem:resl-pushout (Pushout of a mono) {lean="none: the proof is long and is left to a later pass"}
In an abelian category let $v\colon Y \to X$ be mono and $e\colon Y \to C$ a morphism. Let $S$ be the cokernel of $(v, -e)\colon Y \to X \oplus C$, with the morphisms $j_X\colon X \to S$ and $j_C\colon C \to S$. Then

1. $j_Xv = j_Ce$, and $j_C$ is mono;
2. $v$ induces an isomorphism $\ker e \to \ker j_X$;
3. $j_C$ induces an isomorphism $C/\operatorname{im} e \to S/\operatorname{im} j_X$.
:::

::: proof
The equation in part 1 is the definition of $S$. We chase with covers (@prop:chcx-covers). Let $(x, c)$ be a pair with $j_Xx + j_Cc = 0$. After a cover it is $(vy, -ey)$ for some $y$, since $Y \to X \oplus C \to S$ is exact at $X \oplus C$. If $x = 0$, then $y = 0$, since $v$ is mono, and $c = 0$. So $j_C$ is mono. If $c = 0$, then $ey = 0$ and $x = vy$. So $\ker e \to \ker j_X$ is epi, and it is mono because $v$ is mono. For part 3, both $S/\operatorname{im} j_X$ and $C/\operatorname{im} e$ are the quotient of $X \oplus C$ by $X$ and the image of $(v, -e)$.
:::

::: theorem thm:resl-complex-injective (Injective resolution of a complex) {lean="none: the proof is long and is left to a later pass"}
Let $\mathcal{A}$ be an abelian category with enough injectives, and let $C$ be a complex with $C^i = 0$ for all $i < m$. There is a complex $I$ of injective objects with $I^i = 0$ for $i < m$, and a quasi-isomorphism $u\colon C \to I$ that is mono in each degree.
:::

::: figure fig:resl-complex {fig=a10-resl-complex width=0.95}
The staircase of the proof. The colored step makes $I^{n+1}$ from the pushout $S$ of $I^n/B^n(I)$ and $C^{n+1}$ over $C^n/B^n(C)$. The differential of $I$ and the new vertical arrow both go through $S$.
:::

::: proof
We use induction. Suppose that we have $I^i$, $u^i$ and $d^{i-1}\colon I^{i-1} \to I^i$ for all $i \leq n$, such that $u$ commutes with $d$, each $u^i$ is mono, and

- (a) $H^i(u)$ is an isomorphism for $i < n$;
- (b) $u^n$ induces a mono $v\colon C^n/B^n(C) \to I^n/B^n(I)$.

For $n = m - 1$ all objects are $0$. For the next step put $Y = C^n/B^n(C)$ and $X = I^n/B^n(I)$. Let $e\colon Y \to C^{n+1}$ be induced by $d$. Then $\ker e = H^n(C)$ and $\operatorname{im} e = B^{n+1}(C)$. Let $S$ be as in @lem:resl-pushout, and choose a mono $S \to I^{n+1}$ into an injective object. Define $d^n$ and $u^{n+1}$ as the composites
$$ I^n \to X \xrightarrow{j_X} S \to I^{n+1}, \qquad C^{n+1} \xrightarrow{j_C} S \to I^{n+1} . $$
Then $d^nd^{n-1} = 0$, and $u^{n+1}$ is mono. From $j_Xv = j_Ce$ we get $d^nu^n = u^{n+1}d$. The kernel of $X \to I^{n+1}$ is $H^n(I)$, and it is $\ker j_X$. So part 2 of the lemma says that $H^n(u)$ is an isomorphism, and (a) holds for $n + 1$. The image of $d^n$ is $\operatorname{im} j_X$, so part 3 gives $C^{n+1}/B^{n+1}(C) \cong S/\operatorname{im} j_X \subseteq I^{n+1}/B^{n+1}(I)$, which is (b) for $n + 1$.
:::

## Complexes of injective objects

Between bounded below complexes of injective objects, a quasi-isomorphism is a homotopy equivalence. The reason is a second form of the comparison theorem.

::: lemma lem:resl-acyclic-maps (Maps from an acyclic complex) {lean="none: the proof is long and is left to a later pass"}
Let $A$ be an acyclic complex, and let $I$ be a complex of injective objects that is bounded below. Then every morphism $f\colon A \to I$ is homotopic to $0$.
:::

::: proof
We construct $s^i\colon A^i \to I^{i-1}$ with $f^i = ds^i + s^{i+1}d$ for all $i$. For small $i$ we have $I^i = 0$ and $I^{i-1} = 0$, and we take $s^i = 0$. Suppose that $s^i$ is given for $i \leq n$, with the equation for $i < n$. Let $g = f^n - ds^n\colon A^n \to I^n$. Then $gd = df^{n-1} - ds^nd = df^{n-1} - d(f^{n-1} - ds^{n-1}) = 0$. So $g$ is defined on $A^n/B^n(A) = A^n/Z^n(A)$, which is a subobject of $A^{n+1}$ through $d$. Since $I^n$ is injective, $g$ extends to $s^{n+1}\colon A^{n+1} \to I^n$ with $s^{n+1}d = g$.
:::

::: theorem thm:resl-injective-qis (Quasi-isomorphisms of injective complexes) {lean="none: the proof is long and is left to a later pass"}
Let $I$ and $J$ be complexes of injective objects that are bounded below. Then every quasi-isomorphism $f\colon I \to J$ is a homotopy equivalence.
:::

::: proof
The cone $E$ of $f$ has the terms $I^{i+1} \oplus J^i$. They are injective, and $E$ is bounded below. By @cor:lexh-cone-qis $E$ is acyclic, so its identity is homotopic to $0$ by @lem:resl-acyclic-maps. Hence $E$ is contractible, and $f$ is a homotopy equivalence (@thm:lexh-cone-contractible).
:::

::: proposition prop:resl-qis-hom (Maps into a complex of injective objects) {lean="none: the proof is long and is left to a later pass"}
Let $s\colon A \to B$ be a quasi-isomorphism of complexes, and let $I$ be a complex of injective objects that is bounded below. Then the map $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(B, I) \to \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(A, I)$ with $g \mapsto gs$ is bijective.
:::

::: proof
The long exact sequence of homotopy classes for the cone $E$ of $s$ (@cor:lexh-hom-sequence) has the given map between $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(E, I)$ and $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(E, I[1])$. The cone $E$ is acyclic (@cor:lexh-cone-qis), so both groups are $0$ by @lem:resl-acyclic-maps.
:::

Now let $u\colon C \to I$ and $u'\colon C \to I'$ be two quasi-isomorphisms to bounded below complexes of injective objects. The proposition gives one class $g\colon I \to I'$ in $\mathsf{K}(\mathcal{A})$ with $gu = u'$, and it is an isomorphism in $\mathsf{K}(\mathcal{A})$. A morphism $C \to C'$ gives in the same way one class $I \to I'$. Chapter 12 builds the derived category from these two facts.

::: example ex:resl-two-term (A complex with two terms)
Let $C$ be $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the degrees $0$ and $1$. We follow the proof.

1. In degree $0$ take $I^0 = \mathbb{Q}$, with $u^0$ the inclusion.
2. The pushout is $S = (\mathbb{Q} \oplus \mathbb{Z})/\langle (1, -2) \rangle$. The map $(x, c) \mapsto (2x + c,\ c + 2\mathbb{Z})$ is an isomorphism from $S$ to $\mathbb{Q} \oplus \mathbb{Z}/2$. We embed it in $I^1 = \mathbb{Q} \oplus \mathbb{Q}/\mathbb{Z}$, and get $d^0(x) = (2x, 0)$ and $u^1(c) = (c, \tfrac{c}{2})$.
3. Now $X = I^1/\operatorname{im} d^0 = \mathbb{Q}/\mathbb{Z}$ and $C^2 = 0$. So $S$ is the quotient of $\mathbb{Q}/\mathbb{Z}$ by $\{0, \tfrac12\}$. It is $\mathbb{Q}/\mathbb{Z}$ again, with $j_X = 2$. So $I^2 = \mathbb{Q}/\mathbb{Z}$ and $d^1(q, r) = 2r$, and $d^1$ is onto.

The result is $\mathbb{Q} \to \mathbb{Q} \oplus \mathbb{Q}/\mathbb{Z} \to \mathbb{Q}/\mathbb{Z}$. Its only cohomology is $\{r : 2r = 0\} \cong \mathbb{Z}/2$ in degree $1$, as for $C$. The first map splits off a contractible complex $\mathbb{Q} \to \mathbb{Q}$. What is left is the injective resolution $\mathbb{Q}/\mathbb{Z} \xrightarrow{2} \mathbb{Q}/\mathbb{Z}$ of $\mathbb{Z}/2$, moved to degree $1$.
:::

## The dual statements

In $\mathcal{A}^{\mathrm{op}}$ the statements of this section say the following.

::: corollary cor:resl-complex-projective (Projective resolution of a complex) {lean="none: the proof is long and is left to a later pass"}
Let $\mathcal{A}$ be an abelian category.

1. If $\mathcal{A}$ has enough projectives and $C^i = 0$ for all $i > m$, there is a complex $P$ of projective objects with $P^i = 0$ for $i > m$, and a quasi-isomorphism $P \to C$ that is epi in each degree.
2. Let $P$ be a complex of projective objects that is bounded above. Every morphism from $P$ to an acyclic complex is homotopic to $0$. For every quasi-isomorphism $s\colon A \to B$ the map $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, A) \to \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, B)$ is bijective.
3. A quasi-isomorphism between complexes of projective objects that are bounded above is a homotopy equivalence.
:::

The bounds are needed. The acyclic complex of @prop:chcx-not-contractible has the term $\mathbb{Z}/4$ in every degree and all maps $2$. Over $\mathbb{Z}/4$ this module is projective and injective (@exr:resl-zn-injective). The morphism to $0$ is a quasi-isomorphism, but no homotopy equivalence, because the complex is not contractible.

::: check chk:resl-complexes
1. Let $C$ be acyclic and bounded below. What can you say about the complex $I$ of @thm:resl-complex-injective?
2. Where does the proof of @lem:resl-acyclic-maps use that $I$ is bounded below?
3. Deduce @cor:resl-unique for injective resolutions from @prop:resl-qis-hom.
:::
