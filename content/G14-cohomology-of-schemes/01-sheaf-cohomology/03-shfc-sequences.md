---
title: Working with the long exact sequence
---

Most computations with sheaf cohomology start with a short exact sequence $0 \to \mathcal{F} \to \mathcal{G} \to \mathcal{H} \to 0$. You place the sheaf that you want to know next to two sheaves that you know better. This section shows how to read the long exact sequence, and it collects the three places where the short sequences come from.

## Reading the sequence

@fig:shfc-sequence shows the long exact sequence as a staircase. Exactness gives four rules, and each of them needs only a few of the groups.

::: figure fig:shfc-sequence {fig=g14-shfc-sequence width=0.95}
The long exact sequence of $0 \to \mathcal{F} \to \mathcal{G} \to \mathcal{H} \to 0$. Each row is one degree, and the connecting maps $\delta$ go from the end of a row to the start of the next. The marked step is the one that decides whether a section of $\mathcal{H}$ lifts to a section of $\mathcal{G}$.
:::

1. *Lifting.* The cokernel of $H^0(X, \mathcal{G}) \to H^0(X, \mathcal{H})$ is a submodule of $H^1(X, \mathcal{F})$. It is all of $H^1(X, \mathcal{F})$ if $H^1(X, \mathcal{G}) = 0$.
2. *Between two zeros.* If $H^i(X, \mathcal{F}) = 0$ and $H^i(X, \mathcal{H}) = 0$, then $H^i(X, \mathcal{G}) = 0$.
3. *Shifting.* If $H^i(X, \mathcal{G}) = 0$ and $H^{i+1}(X, \mathcal{G}) = 0$, then $\delta : H^i(X, \mathcal{H}) \to H^{i+1}(X, \mathcal{F})$ is an isomorphism. This is [[dimension-shifting|dimension shifting]].
4. *Two of three.* If two of the three sheaves have no cohomology in all degrees $i > 0$, then the third has none in the degrees $i > 1$. For $\mathcal{G}$ and $\mathcal{H}$ this holds in the degrees $i > 0$ too. For $\mathcal{F}$ the group $H^1(X, \mathcal{F})$ is the cokernel of rule 1, and it can be nonzero.

Rule 2 looks at one degree only. We shall use it with one fixed $i$ and with no knowledge of the other degrees.

## First source: closed subschemes

Let $i : Z \to X$ be a closed subscheme with the ideal sheaf $\mathcal{I}_Z$. The first source is the sequence @eq:qcoh-ideal-sequence, $0 \to \mathcal{I}_Z \to \mathcal{O}_X \to i_\ast\mathcal{O}_Z \to 0$. It compares functions on $X$ with functions on $Z$. The third sheaf lives on $X$, but its cohomology is that of $Z$. By @prop:drvf-closed there is for each $\mathcal{O}_Z$-module $\mathcal{G}$ a natural isomorphism
$$ H^i(X, i_\ast\mathcal{G}) \cong H^i(Z, \mathcal{G}) \qquad (i \geq 0) . $$ {#eq:shfc-closed}
It is linear over $\Gamma(X, \mathcal{O}_X)$. To see this take a resolution of $\mathcal{G}$ by flasque $\mathcal{O}_Z$-modules. The functor $i_\ast$ is exact for a closed subset, it keeps flasque sheaves, and $\Gamma(X, i_\ast\mathcal{G}^n) = \Gamma(Z, \mathcal{G}^n)$. So both sides are the cohomology of the same complex. For this reason we often write $\mathcal{G}$ for $i_\ast\mathcal{G}$.

The sequence stays exact after the tensor product with an [[invertible-sheaf|invertible sheaf]] $\mathcal{L}$, since $\mathcal{L}$ is locally isomorphic to $\mathcal{O}_X$. So we also have $0 \to \mathcal{I}_Z \otimes \mathcal{L} \to \mathcal{L} \to \mathcal{L}|_Z \to 0$, where $\mathcal{L}|_Z = i_\ast i^\ast\mathcal{L}$. It compares the sections of a line bundle on $X$ with those on $Z$.

## Second source: a section of a line bundle

Let $\mathcal{L}$ be invertible on $X$, and let $s \in \Gamma(X, \mathcal{L})$ be *regular*: locally $s = f \cdot e$ with a basis $e$ and a function $f$ that is no zero divisor. Let $D = Z(s)$ be the closed subscheme of the zeros of $s$. By @prop:lbd-zeros it is an effective Cartier divisor, and its ideal sheaf is isomorphic to $\mathcal{L}^{-1}$ by multiplication with $s$. We get two sequences:
$$ 0 \to \mathcal{L}^{-1} \xrightarrow{\ s\ } \mathcal{O}_X \to \mathcal{O}_D \to 0 , \qquad 0 \to \mathcal{O}_X \xrightarrow{\ s\ } \mathcal{L} \to \mathcal{L}|_D \to 0 . $$ {#eq:shfc-section}
The second one is the first one after the tensor product with $\mathcal{L}$. The sequences of Section 1.1 are of this kind, with $s = xy$ and $\mathcal{L} = \mathcal{O}(2)$.

::: example ex:shfc-points (Values at r points of the line)
Let $X = \mathbb{P}^1_k$, and let $Z$ be a set of $r \geq 1$ different points with coordinates in $k$. A product $s$ of $r$ linear forms vanishes at these points, each time to the first order. For every integer $d$ the section $s$ gives the sequence
$$ 0 \to \mathcal{O}(d - r) \xrightarrow{\ s\ } \mathcal{O}(d) \to \mathcal{O}(d)|_Z \to 0 . $$ {#eq:shfc-points}
The sheaf on the right has the sections $k^r$, one value for each point. By @thm:qcoh-sections the space $\Gamma(X, \mathcal{O}(d))$ of the forms of degree $d$ has the dimension $d + 1$ for $d \geq 0$, and it is $0$ for $d < 0$.

Let $0 \leq d < r$. A nonzero form of degree $d$ has at most $d$ zeros, so the map $\Gamma(X, \mathcal{O}(d)) \to k^r$ is injective. By rule 1 the space $H^1(X, \mathcal{O}(d - r))$ contains a subspace of the dimension $r - d - 1$. For $d = 0$ this is the count of Section 1.1: two points miss $1$ dimension and three points miss $2$. For $d = r - 1$ nothing is missing. There is exactly one form of degree $r - 1$ with $r$ given values, which is the interpolation formula of Lagrange. For $d = -1$ there are no forms, and $H^1(X, \mathcal{O}(-1 - r))$ contains $k^r$.
:::

With $H^1(\mathbb{P}^1_k, \mathcal{O}) = 0$ the example would give the exact dimension of $H^1(X, \mathcal{O}(-r))$, by rule 1. We do not know this group yet, and Chapter 2 computes it.

## Third source: a filtration

A sheaf is often built from layers. Then the layers control its cohomology.

::: lemma lem:shfc-filtration (Layers) {lean="none: the statement is left to a later pass, with the results that use it"}
Let $\mathcal{F}$ be a sheaf of abelian groups on a space $X$ with a finite filtration by subsheaves
$$ 0 = \mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \cdots \subseteq \mathcal{F}_m = \mathcal{F} . $$ {#eq:shfc-filtration}
Fix one integer $i \geq 0$.

1. If $H^i(X, \mathcal{F}_j/\mathcal{F}_{j-1}) = 0$ for $j = 1, \dots, m$, then $H^i(X, \mathcal{F}) = 0$.
2. Let the $\mathcal{F}_j$ be sheaves of vector spaces over a field $k$, with $k$-linear inclusions. Then $\dim_k H^i(X, \mathcal{F}) \leq \sum_{j=1}^m \dim_k H^i(X, \mathcal{F}_j/\mathcal{F}_{j-1})$.
:::

::: proof
We use the sequences
$$ 0 \to \mathcal{F}_{j-1} \to \mathcal{F}_j \to \mathcal{F}_j/\mathcal{F}_{j-1} \to 0 \qquad (j = 1, \dots, m) $$ {#eq:shfc-layers}
one after the other. The part $H^i(X, \mathcal{F}_{j-1}) \to H^i(X, \mathcal{F}_j) \to H^i(X, \mathcal{F}_j/\mathcal{F}_{j-1})$ is exact. So $H^i(X, \mathcal{F}_j) = 0$ if the two outer groups are $0$, and in part 2 its dimension is at most the sum of theirs. The start is $H^i(X, \mathcal{F}_0) = 0$, and induction on $j$ ends with $\mathcal{F}_m = \mathcal{F}$. In part 2 the sequences are sequences of modules over the constant sheaf $\underline{k}$, so all maps are $k$-linear.
:::

@fig:shfc-filtration shows the induction for three layers.

::: figure fig:shfc-filtration {fig=g14-shfc-filtration width=0.95}
A sheaf $\mathcal{F}$ with three layers, and the two sequences that build it. First $\mathcal{F}_1$ and the second layer give $\mathcal{F}_2$, then $\mathcal{F}_2$ and the third layer give $\mathcal{F}$. If all layers have $H^i = 0$ for one fixed $i$, then the zero moves up through both sequences.
:::

In part 2 the sign $\leq$ cannot be replaced by $=$. A connecting map between two layers can cancel a class in degree $i$ against a class in degree $i + 1$, and an exercise builds such a sheaf.

The main use of the lemma is a scheme with nilpotent functions. Let $\mathcal{J}$ be a quasi-coherent sheaf of ideals on $X$ with $\mathcal{J}^r = 0$ for some $r \geq 1$. Its closed subscheme $X_0$ has the same points as $X$, since a nilpotent function lies in every prime ideal. Only the functions differ. On a Noetherian scheme $X$ the ideal sheaf of all nilpotent functions is of this form, and then $X_0 = X_{\mathrm{red}}$. Indeed $X$ is covered by finitely many affine open sets, and on each of them the ideal has finitely many generators.

::: proposition prop:shfc-thickening (Nilpotent functions) {lean="none: the statement uses the cohomology of quasi-coherent sheaves, which Mathlib does not have"}
Let $X$ be a scheme, $\mathcal{J}$ a quasi-coherent sheaf of ideals with $\mathcal{J}^r = 0$ for some $r \geq 1$, and $X_0$ the closed subscheme of $\mathcal{J}$. Fix one integer $i > 0$. The following are equivalent.

1. $H^i(X_0, \mathcal{G}) = 0$ for every quasi-coherent sheaf $\mathcal{G}$ on $X_0$.
2. $H^i(X, \mathcal{F}) = 0$ for every quasi-coherent sheaf $\mathcal{F}$ on $X$.

If $X$ is Noetherian, the same holds with "coherent" in place of "quasi-coherent" in both statements.
:::

::: proof
Let $\iota : X_0 \to X$ be the closed immersion. Assume 2, and let $\mathcal{G}$ be quasi-coherent on $X_0$. Then $\iota_\ast\mathcal{G}$ is quasi-coherent on $X$, and it is coherent if $X$ is Noetherian and $\mathcal{G}$ is coherent. By @eq:shfc-closed we get $H^i(X_0, \mathcal{G}) = H^i(X, \iota_\ast\mathcal{G}) = 0$.

Assume 1, and let $\mathcal{F}$ be quasi-coherent on $X$. For $m \geq 0$ let $\mathcal{J}^m\mathcal{F}$ be the image of $\mathcal{J}^{\otimes m} \otimes \mathcal{F} \to \mathcal{F}$. It is quasi-coherent (@prop:qcoh-operations). On an affine open set $\operatorname{Spec} A$ with $\mathcal{F} = \widetilde{M}$ and $\mathcal{J} = \widetilde{J}$ it is the sheaf of $J^mM$. We get the filtration
$$ 0 = \mathcal{J}^r\mathcal{F} \subseteq \mathcal{J}^{r-1}\mathcal{F} \subseteq \cdots \subseteq \mathcal{J}\mathcal{F} \subseteq \mathcal{F} . $$ {#eq:shfc-powers}
Its layers $\mathcal{Q}_m = \mathcal{J}^m\mathcal{F}/\mathcal{J}^{m+1}\mathcal{F}$ are quasi-coherent, and $\mathcal{J}\mathcal{Q}_m = 0$. So $\mathcal{O}_X$ acts on $\mathcal{Q}_m$ through $\mathcal{O}_X/\mathcal{J} = \iota_\ast\mathcal{O}_{X_0}$. The spaces $X_0$ and $X$ are the same, so $\mathcal{Q}_m = \iota_\ast\mathcal{G}_m$ for an $\mathcal{O}_{X_0}$-module $\mathcal{G}_m$. Over $\operatorname{Spec} A$ it is the sheaf of the $A/J$-module $J^mM/J^{m+1}M$ on $\operatorname{Spec} A/J$, so it is quasi-coherent. By 1 and @eq:shfc-closed we have $H^i(X, \mathcal{Q}_m) = H^i(X_0, \mathcal{G}_m) = 0$ for all $m$. Now @lem:shfc-filtration gives $H^i(X, \mathcal{F}) = 0$.

If $X$ is Noetherian and $\mathcal{F}$ is coherent, then $M$ is finitely generated over the Noetherian ring $A$. So are its submodules and their quotients, and all sheaves in the proof are coherent.
:::

The proof needs the zero for all sheaves $\mathcal{G}$ on $X_0$, and not only for $\mathcal{O}_{X_0}$. Let $X_0$ be a scheme with an invertible sheaf $\mathcal{L}$, and let $X$ be the same space with the sheaf of rings $\mathcal{O}_{X_0} \oplus \mathcal{L}\varepsilon$, where $\varepsilon^2 = 0$. Then $H^i(X, \mathcal{O}_X) = H^i(X_0, \mathcal{O}_{X_0}) \oplus H^i(X_0, \mathcal{L})$. For $X_0 = \mathbb{P}^1_k$ and $\mathcal{L} = \mathcal{O}(-2)$ the second summand is nonzero, whatever the first one is.

## Two open sets

A fourth tool does not change the sheaf but cuts the space. For $X = U \cup V$ with $U$ and $V$ open we have the Mayer-Vietoris sequence of @thm:drvf-mayer-vietoris.

::: example ex:shfc-two-origins (The line with two origins)
Let $X$ be the line with two origins over a field $k$ (@ex:schm-two-origins). It is the union of two open sets $U_1$ and $U_2$, both equal to $\mathbb{A}^1_k = \operatorname{Spec} k[t]$, and $U_1 \cap U_2$ is the line without its origin. The start of the Mayer-Vietoris sequence for $\mathcal{O}_X$ is
$$ 0 \to \Gamma(X, \mathcal{O}_X) \to k[t] \oplus k[t] \xrightarrow{\ (f, g) \mapsto f - g\ } k[t, t^{-1}] \xrightarrow{\ \delta\ } H^1(X, \mathcal{O}_X) . $$ {#eq:shfc-two-origins}
So $\Gamma(X, \mathcal{O}_X) = k[t]$, and no function separates the two origins. The image of the middle map is $k[t]$. So $H^1(X, \mathcal{O}_X)$ contains the space $k[t, t^{-1}]/k[t]$, which has the infinite basis $t^{-1}, t^{-2}, \dots$.

Compare the line $\mathbb{P}^1_k$. Its two open sets are glued by $t \mapsto t^{-1}$, so the middle map is $k[t] \oplus k[t^{-1}] \to k[t, t^{-1}]$. It is onto, and we see no class. The same two pieces, glued in another way, have another $H^1$.
:::

In both cases the next term of the sequence is $H^1(\mathbb{A}^1_k, \mathcal{O})^2$. Chapter 2 proves that this group is $0$. So the classes that we see are all classes, and the example becomes a method.

::: check chk:shfc-sequences
1. Let $H^i(X, \mathcal{F}) = 0$ for all $i > 0$. What do you know about the map $H^i(X, \mathcal{G}) \to H^i(X, \mathcal{H})$ for $i = 0$ and for $i > 0$?
2. In @ex:shfc-points take $r = 4$ and $d = 1$. Give a vector of $k^4$ that is no value vector of a linear form, for the points $(1 : 0)$, $(1 : 1)$, $(1 : -1)$, $(0 : 1)$ and characteristic other than $2$. Use the values of $\alpha x + \beta y$ at these coordinates.
3. Let $X = \operatorname{Spec} k[t]/(t^3)$ and $\mathcal{J}$ the sheaf of the ideal $(t)$. Write the filtration @eq:shfc-powers for $\mathcal{F} = \mathcal{O}_X$ and give its layers.
:::
