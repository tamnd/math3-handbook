---
title: A short exact sequence is a cone
---

## The comparison

Let $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ be a short exact sequence of complexes. Then $C$ is the cokernel of $f$. It is related to the cone of $f$ by the morphism
$$ \varphi\colon \operatorname{cone}(f) \to C, \qquad \varphi(a, b) = gb . $$ {#eq:lexh-phi}
It commutes with the differentials, because $g(fa + db) = dgb$.

::: proposition prop:lexh-ses-cone (The cone and the quotient) {lean="none: the proof is long and is left to a later pass"}
For a short exact sequence of complexes in an abelian category, $\varphi\colon \operatorname{cone}(f) \to C$ is a quasi-isomorphism.
:::

::: proof
$\varphi$ is epi, because $g$ is. Its kernel consists of the $(a, b)$ with $gb = 0$, that is $b = fa'$ for a unique $a'\colon X \to A^i$. So $(a, a') \mapsto (a, fa')$ is an isomorphism from $\operatorname{cone}(1_A)$ to $\ker \varphi$, and it commutes with the differentials since $d(a, fa') = (-da,\ f(a + da'))$. By @ex:lexh-cones, $\operatorname{cone}(1_A)$ is contractible, so $\ker \varphi$ is acyclic. The long exact sequence of $0 \to \ker\varphi \to \operatorname{cone}(f) \to C \to 0$ shows that $\varphi$ is a quasi-isomorphism.
:::

For $n\colon C \to C$ this is the claim of @ex:lexh-cones that $\operatorname{cone}(n)$ has the cohomology of $C/nC$.

## A sign

Now $H^i(C)$ has two morphisms to $H^{i+1}(A)$: the connecting morphism $\delta$, and $H^i(\pi) H^i(\varphi)^{-1}$ through the cone. They are not equal.

::: proposition prop:lexh-triangle-sign (The sign of the triangle) {lean="none: the proof is long and is left to a later pass"}
For a short exact sequence of complexes in an abelian category,
$$ \delta \circ H^i(\varphi) = -H^i(\pi) . $$ {#eq:lexh-sign}
So the composite $H^i(C) \cong H^i(\operatorname{cone}(f)) \to H^{i+1}(A)$ is $-\delta$.
:::

::: proof
Let $(a, b)\colon X \to \operatorname{cone}(f)^i$ be a cocycle. Then $da = 0$ and $fa + db = 0$. The cocycle $\varphi(a, b) = gb$ of $C$ has the lift $b$, and $db = f(-a)$. By @prop:lexh-delta-formula, $\delta[gb] = -[a] = -H^i(\pi)[(a, b)]$. After a cover every morphism to $H^i(\operatorname{cone}(f))$ is the class of a cocycle.
:::

::: example ex:lexh-sign (The sign over the field with three elements)
Let $A = \mathbb{F}_3[-1]$, let $B$ be $\mathbb{F}_3 \xrightarrow{1} \mathbb{F}_3$ in the degrees $0$ and $1$, and let $C = \mathbb{F}_3$ in degree $0$. The inclusion $f$ in degree $1$ and the quotient $g$ in degree $0$ make a short exact sequence. Let $c = 1$. Its lift is $b = 1$, and $db = 1$, so $\delta[1] = [1]$. A cocycle of $\operatorname{cone}(f)$ in degree $0$ is a pair $(a, b)$ with $a + b = 0$. The one that goes to $c = 1$ is $(-1, 1)$, and $\pi(-1, 1) = -1$. In $\mathbb{F}_3$ we have $-1 \neq 1$.
:::

This book keeps $\pi$ and puts the sign into the comparison. @exr:lexh-negative studies the other choice, $-\pi$.

## Sequences that split in each degree

When is $\varphi$ a homotopy equivalence? In @ex:chcx-no-inverse it is not: for the sequence $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ in degree $0$ the morphism $\varphi$ is the quasi-isomorphism $P \to \mathbb{Z}/2$, and it has no inverse in $\mathsf{K}(\mathsf{Ab})$.

::: definition def:lexh-split (Degreewise split sequence) {lean="none: the definition is left to a later pass, with the results that use it"}
A **degreewise split sequence** in an additive category consists of morphisms of complexes $A \xrightarrow{f} B \xrightarrow{g} C$ and morphisms $s^i\colon C^i \to B^i$ and $r^i\colon B^i \to A^i$ for every $i$, with
$$ rf = 1, \qquad gs = 1, \qquad gf = 0, \qquad rs = 0, \qquad fr + sg = 1 . $$ {#eq:lexh-split}
:::

So each $B^i$ is the biproduct $A^i \oplus C^i$, but $s$ and $r$ need not commute with the differentials. A short exact sequence of complexes in an abelian category is of this kind when each $g^i$ has a section $s^i$. Then $r^i$ is determined by $fr = 1 - sg$. This is always the case when the $C^i$ are projective, or when the $A^i$ are injective. The sequence @eq:lexh-cone-ses of a cone splits in each degree, with $s(a) = (a, 0)$ and $r(a, b) = b$.

::: theorem thm:lexh-split-cone (Degreewise split sequences and cones) {lean="none: the proof is long and is left to a later pass"}
Let $A \xrightarrow{f} B \xrightarrow{g} C$ with $s$ and $r$ be a degreewise split sequence in an additive category. Put
$$ \theta = r\,d\,s\colon C^i \to A^{i+1} . $$ {#eq:lexh-theta}

1. $\theta\colon C \to A[1]$ is a morphism of complexes. In an abelian category $H^i(\theta) = \delta$.
2. $\varphi\colon \operatorname{cone}(f) \to C$ is a homotopy equivalence. An inverse is $\psi(c) = (-\theta c,\ sc)$, and $\varphi\psi = 1$.
3. $\varphi\iota = g$ and $\pi\psi = -\theta$.
:::

::: proof
First we compare $d$ with $s$ and $r$. We have $g(ds - sd) = dgs - d = 0$. So $ds - sd = (fr + sg)(ds - sd) = fr(ds - sd) = frds$, since $rs = 0$. That is
$$ ds = sd + f\theta . $$ {#eq:lexh-ds}
In the same way $(rd - dr)f = 0$, so $rd - dr = (rd - dr)sg = rdsg$, and
$$ rd = dr + \theta g . $$ {#eq:lexh-rd}

*Part 1.* Apply $d$ to @eq:lexh-ds. Then $0 = d^2s = dsd + f d\theta = (sd + f\theta)d + fd\theta = f(\theta d + d\theta)$. Since $rf = 1$, $\theta d = -d\theta$, and $-d$ is the differential of $A[1]$. If $c$ is a cocycle, then $sc$ is a lift of $c$, and $dsc = f\theta c$. So $\delta[c] = [\theta c]$ by @prop:lexh-delta-formula.

*Part 2.* The morphism $\psi$ commutes with the differentials:
$$ d\psi(c) = \bigl(d\theta c,\ -f\theta c + dsc\bigr) = \bigl(-\theta dc,\ sdc\bigr) = \psi(dc) . $$
Also $\varphi\psi = gs = 1$. For the other composite put $h(a, b) = (rb, 0)$. Then
$$ \begin{aligned} (dh + hd)(a, b) &= (-drb,\ frb) + \bigl(r(fa + db),\ 0\bigr) \\ &= (a + \theta gb,\ frb) = (a, b) - (-\theta gb,\ sgb) = (1 - \psi\varphi)(a, b) , \end{aligned} $$
where we used @eq:lexh-rd and $frb = b - sgb$.

*Part 3.* Both equations follow from the definitions.
:::

So in $\mathsf{K}(\mathcal{A})$ the sequence $A \to B \to C$ together with $-\theta\colon C \to A[1]$ is isomorphic to the sequence $A \to B \to \operatorname{cone}(f) \to A[1]$. The sign is the one of @prop:lexh-triangle-sign. @exr:lexh-not-split shows how $\theta$ decides if the sequence splits as a sequence of complexes.

## The cylinder

Every morphism becomes the first morphism of a degreewise split sequence, if we replace its target by a homotopy equivalent complex.

::: definition def:lexh-cylinder (Cylinder of a morphism) {lean="none: Mathlib has no the mapping cylinder of a morphism of complexes"}
Let $f\colon A \to B$ be a morphism of complexes in an additive category. The **cylinder of a morphism** $f$ is the complex $\operatorname{cyl}(f)$ with
$$ \operatorname{cyl}(f)^i = A^i \oplus A^{i+1} \oplus B^i, \qquad d(a, a', b) = (da - a',\ -da',\ fa' + db) . $$ {#eq:lexh-cylinder}
:::

::: proposition prop:lexh-cylinder (Cylinder and cone) {lean="none: the statement uses the mapping cylinder of a morphism of complexes, which Mathlib does not have"}
Put $k(a) = (a, 0, 0)$, $j(b) = (0, 0, b)$ and $q(a, a', b) = fa + b$. Then $d^2 = 0$ in $\operatorname{cyl}(f)$, and $k$, $j$ and $q$ are morphisms of complexes with $qk = f$ and $qj = 1$. The morphism $q\colon \operatorname{cyl}(f) \to B$ is a homotopy equivalence with the inverse $j$. There is a degreewise split sequence
$$ A \xrightarrow{\ k\ } \operatorname{cyl}(f) \xrightarrow{\ (a, a', b) \mapsto (a', b)\ } \operatorname{cone}(f) . $$ {#eq:lexh-cylinder-sequence}
:::

::: proof
The first component of $d^2(a, a', b)$ is $d(da - a') + da' = 0$, and the other two are those of the cone. Also $qd(a, a', b) = fda - fa' + fa' + db = dq(a, a', b)$, and the statements on $k$ and $j$ are direct. Put $h(a, a', b) = (0, -a, 0)$. Then
$$ (dh + hd)(a, a', b) = (a,\ da,\ -fa) + (0,\ -da + a',\ 0) = (a,\ a',\ -fa) = (1 - jq)(a, a', b) . $$
The sequence splits by $s(a', b) = (0, a', b)$ and $r(a, a', b) = a$.
:::

@fig:lexh-cylinder draws the three complexes. For the sequence @eq:lexh-cylinder-sequence, $\theta(a', b) = rds(a', b) = -a'$. So $-\theta = \pi$, in agreement with the sign above. In topology the cylinder of a map $X \to Y$ glues $X \times [0, 1]$ to $Y$ along one end, and the cone collapses the other end to a point.

::: figure fig:lexh-cylinder {fig=a10-lexh-cylinder width=0.95}
The cylinder of $f$ and its quotients, for a morphism from a segment $A$ to a segment $B$. Left: the cylinder contains $A$ at the top and $B$ at the bottom. Right: the quotient by $A$ is the cone.
:::

::: check chk:lexh-ses-cone
1. Let $f\colon A \to B$ be mono in $\mathsf{Ch}(\mathcal{A})$ and a quasi-isomorphism, with $\mathcal{A}$ abelian. What is the cohomology of $B/f(A)$?
2. In @thm:lexh-split-cone let $s$ commute with the differentials. What are $\theta$ and $\delta$?
3. Describe $\operatorname{cyl}(f)$ for $f\colon 0 \to B$ and for $f\colon A \to 0$.
:::
