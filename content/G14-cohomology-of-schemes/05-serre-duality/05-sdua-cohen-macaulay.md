---
title: Cohen-Macaulay local rings
---

## As many equations as the dimension

Let $(B, \mathfrak{n})$ be a Noetherian local ring of dimension $n$. A sequence $x_1, \dots, x_s \in \mathfrak{n}$ is regular on a $B$-module $M$ if each $x_i$ is a nonzerodivisor on $M/(x_1, \dots, x_{i-1})M$. If the sequence is regular on $B$, each step lowers the dimension by $1$ (@prop:hsam-hypersurface). So $s \leq n$. The best rings reach $s = n$.

::: definition def:sdua-cohen-macaulay (Cohen-Macaulay) {lean="none: not in Mathlib at the pinned version; RingTheory.Sequence.IsRegular is there"}
A Noetherian local ring $B$ of dimension $n$ is *Cohen-Macaulay* if its maximal ideal contains a regular sequence of length $n$. A locally Noetherian scheme $X$ is a **Cohen-Macaulay scheme** if all its local rings $\mathcal{O}_{X, x}$ are Cohen-Macaulay.
:::

A local ring of dimension $0$ is Cohen-Macaulay, with the empty sequence. So is a regular local ring $A$: for a regular system of parameters the quotients $A/(x_1, \dots, x_{i-1})$ are regular by @prop:rlr-quotient, so they are domains (@thm:rlr-domain), and $x_i$ is not $0$ in them.

::: example ex:sdua-two-planes-depth (The common point of two planes)
Let $B$ be the local ring of $X = Y_1 \cup Y_2$ at $P$, that is, of $k[x_0, x_1, x_2, x_3]/(x_0x_2, x_0x_3, x_1x_2, x_1x_3)$ at the origin. Its dimension is $2$. The element $u = x_0 + x_2$ is a nonzerodivisor, because it is not $0$ on either plane and $B$ is reduced. In $B/uB$ we have $x_0 = -x_2$. So $x_0$ annihilates all four coordinates: $x_0^2 = -x_0x_2 = 0$, $x_0x_1 = -x_2x_1 = 0$, and $x_0x_2 = x_0x_3 = 0$. But $x_0 \neq 0$ in $B/uB$. So no element of the maximal ideal is a nonzerodivisor on $B/uB$, and the sequence $u$ stops after one step.

Could another first element do better? The next lemma says no.
:::

::: lemma lem:sdua-depth (Regular sequences and Ext) {lean="none: part 1 is ModuleCat.exists_isRegular_tfae in Mathlib, the theorem of Rees; part 2 was not found at the pinned version"}
Let $(B, \mathfrak{n})$ be a Noetherian local ring with the residue field $\kappa$, let $M \neq 0$ be a finitely generated $B$-module and $s \geq 0$.

1. There is a sequence of length $s$ in $\mathfrak{n}$ that is regular on $M$ if and only if $\operatorname{Ext}^i_B(\kappa, M) = 0$ for all $i < s$.
2. In this case each sequence in $\mathfrak{n}$ of length at most $s$ that is regular on $M$ is the beginning of a regular sequence of length $s$.
:::

::: proof
The group $\operatorname{Hom}_B(\kappa, M)$ is not $0$ exactly when some $m \neq 0$ in $M$ has the annihilator $\mathfrak{n}$, that is, when $\mathfrak{n} \in \operatorname{Ass} M$. If $\mathfrak{n} \notin \operatorname{Ass} M$, then $\mathfrak{n}$ is not contained in the union of the finitely many associated primes (@prop:pdec-ass-finite, @prop:kpit-avoidance), so $\mathfrak{n}$ contains a nonzerodivisor on $M$ (@thm:pdec-zero-divisors). Conversely, a nonzerodivisor in $\mathfrak{n}$ excludes $\mathfrak{n} \in \operatorname{Ass} M$.

Let $x \in \mathfrak{n}$ be a nonzerodivisor on $M$. Then $M/xM \neq 0$ by @thm:jrad-nakayama. The element $x$ acts as $0$ on $\operatorname{Ext}^i_B(\kappa, M)$, because it acts as $0$ on $\kappa$. So the long exact sequence of $0 \to M \xrightarrow{x} M \to M/xM \to 0$ falls into pieces
$$ 0 \to \operatorname{Ext}^{i-1}_B(\kappa, M) \to \operatorname{Ext}^{i-1}_B(\kappa, M/xM) \to \operatorname{Ext}^i_B(\kappa, M) \to 0 . $$ {#eq:sdua-depth}
So for $s \geq 1$ the groups $\operatorname{Ext}^i_B(\kappa, M)$ vanish for all $i < s$ if and only if the groups $\operatorname{Ext}^i_B(\kappa, M/xM)$ vanish for all $i < s - 1$. Here $\operatorname{Hom}_B(\kappa, M) = 0$ because of $x$.

Both parts follow by induction on $s$. If the groups vanish for $i < s$ and $s \geq 1$, then there is a nonzerodivisor $x \in \mathfrak{n}$. We may take any one, for instance the first element of a given sequence, and go on with $M/xM$ and $s - 1$. Conversely, if $x_1, \dots, x_s$ is regular on $M$, then the groups for $M/x_1M$ vanish for $i < s - 1$ by induction, and so those for $M$ vanish for $i < s$. $\square$
:::

So all regular sequences on $M$ that cannot be extended have the same length. It is called the *depth* of $M$. In @ex:sdua-two-planes-depth the depth is $1$ and the dimension is $2$, so $B$ is not Cohen-Macaulay.

## The test from outside

The rings that we need are quotients $B = A/I$ of a regular local ring $A$, for example of a local ring of $\mathbb{P}^N_k$. Over $A$ there is a second test, with $B$ in the first place of $\operatorname{Ext}$. This one fits to duality.

::: theorem thm:sdua-cm-ext (The test by Ext over a regular ring) {lean="none: not in Mathlib at the pinned version"}
Let $(A, \mathfrak{m})$ be a regular local ring of dimension $N$, let $M \neq 0$ be a finitely generated $A$-module and $s \geq 0$. There is a sequence of length $s$ in $\mathfrak{m}$ that is regular on $M$ if and only if $\operatorname{Ext}^i_A(M, A) = 0$ for all $i > N - s$.

In particular, let $B = A/I$ have the dimension $n$. Then $B$ is Cohen-Macaulay if and only if $\operatorname{Ext}^i_A(B, A) = 0$ for all $i > N - n$.
:::

::: proof
Let $\kappa = A/\mathfrak{m}$, and let $x_1, \dots, x_N$ be a regular system of parameters. We saw that it is a regular sequence. So the [[koszul-complex|Koszul complex]] $K$ of $x_1, \dots, x_N$ is a free resolution of $\kappa$ (@thm:exto-koszul-regular). We need two facts about it.

*Bound.* For each finitely generated $M$ we have $\operatorname{Ext}^i_A(M, A) = 0$ for $i > N$. Indeed $\operatorname{Tor}_i^A(M, \kappa) = H_i(M \otimes K) = 0$ for $i > N$. We build a free resolution $F_\bullet$ of $M$ in which each $F_j$ maps a basis to a minimal set of generators of the next kernel. Then the matrices of the differentials have entries in $\mathfrak{m}$, by @thm:jrad-nakayama. So $F_\bullet \otimes \kappa$ has the differential $0$, and $\operatorname{rank} F_i = \dim_\kappa\operatorname{Tor}_i^A(M, \kappa)$. This is $0$ for $i > N$.

*The residue field.* We have $\operatorname{Ext}^i_A(\kappa, A) = 0$ for $i < N$ and $\operatorname{Ext}^N_A(\kappa, A) \cong \kappa$. The first claim is @lem:sdua-depth for $A$ and $s = N$. The last map of the complex $\operatorname{Hom}_A(K, A)$ is $A^N \to A$ with the entries $\pm x_1, \dots, \pm x_N$, so its cokernel is $\kappa$.

*From the sequence to Ext.* Let $y_1, \dots, y_s$ be regular on $M$, and $M_j = M/(y_1, \dots, y_j)M$. We show that $\operatorname{Ext}^i_A(M_j, A) = 0$ for $i > N - s + j$, by descending induction on $j$. For $j = s$ this is the bound. For $j < s$ the sequence $0 \to M_j \xrightarrow{y_{j+1}} M_j \to M_{j+1} \to 0$ gives the exact sequence
$$ \operatorname{Ext}^i_A(M_j, A) \xrightarrow{y_{j+1}} \operatorname{Ext}^i_A(M_j, A) \to \operatorname{Ext}^{i+1}_A(M_{j+1}, A) . $$
For $i > N - s + j$ the last group is $0$. So $y_{j+1}$ maps the finitely generated module $\operatorname{Ext}^i_A(M_j, A)$ onto itself, and by @thm:jrad-nakayama it is $0$. The case $j = 0$ is the claim.

*From Ext to the sequence.* We use induction on $s$. For $s = 0$ there is nothing to show. Let $s \geq 1$. If $\mathfrak{m} \in \operatorname{Ass} M$, then $\kappa \subseteq M$, and the sequence $\operatorname{Ext}^N_A(M, A) \to \operatorname{Ext}^N_A(\kappa, A) \to \operatorname{Ext}^{N+1}_A(M/\kappa, A) = 0$ is exact. The first group is $0$ by hypothesis and the second is $\kappa$, a contradiction. So $\mathfrak{m} \notin \operatorname{Ass} M$, and as in the proof of @lem:sdua-depth there is a nonzerodivisor $y \in \mathfrak{m}$ on $M$. The exact sequence $\operatorname{Ext}^{i-1}_A(M, A) \to \operatorname{Ext}^i_A(M/yM, A) \to \operatorname{Ext}^i_A(M, A)$ shows that $\operatorname{Ext}^i_A(M/yM, A) = 0$ for $i > N - (s - 1)$. By induction $M/yM$ has a regular sequence of length $s - 1$, and together with $y$ it is a regular sequence on $M$ of length $s$.

The last claim is the case $M = B$ and $s = n$, because a sequence in $\mathfrak{m}$ acts on $B$ through its image in the maximal ideal of $B$. $\square$
:::

::: example ex:sdua-three-axes (Three lines through a point)
Let $X \subset \mathbb{P}^3_k$ be the union of three lines through $P = (0 : 0 : 0 : 1)$ that do not lie in a plane. In suitable coordinates $X$ has the ideal $(x_0x_1, x_1x_2, x_2x_0)$. Near $P$ this is the union of the three axes in $\mathbb{A}^3$. The three generators have two relations:
$$ x_2 \cdot (x_0x_1) - x_0 \cdot (x_1x_2) = 0 , \qquad x_0 \cdot (x_1x_2) - x_1 \cdot (x_2x_0) = 0 . $$
They generate all relations. Let $a \cdot x_0x_1 + b \cdot x_1x_2 + c \cdot x_2x_0 = 0$. Modulo $x_2$, $x_0$ and $x_1$ we see that $x_2 \mid a$, $x_0 \mid b$ and $x_1 \mid c$. So $a = x_2a'$, $b = x_0b'$, $c = x_1c'$ with $a' + b' + c' = 0$. This leaves two free parameters. On $P' = \mathbb{P}^3_k$ we get the resolution
$$ 0 \to \mathcal{O}(-3)^2 \to \mathcal{O}(-2)^3 \to \mathcal{O} \to \mathcal{O}_X \to 0 . $$ {#eq:sdua-three-axes}
So $\mathcal{E}xt^i(\mathcal{O}_X, \omega_{P'}) = 0$ for $i \geq 3$, and $X$ is Cohen-Macaulay by the theorem. The dualizing sheaf is the cokernel of $\mathcal{O}(-2)^3 \to \mathcal{O}(-1)^2$, given by the transposed matrix. All entries of this matrix vanish at $P$. So $\omega^\circ_X$ needs two generators at $P$, and it is not invertible. For three lines through $P$ in one plane $\omega^\circ_X$ is $\mathcal{O}_X$, by @eq:sdua-hypersurface with $N = 2$ and $d = 3$.
:::

The program `examples/G14/duality` computes the graded modules $\operatorname{Ext}^i_A(A/I, A)$ for ideals of monomials in $A = k[x_0, \dots, x_N]$. For the three axes only $\operatorname{Ext}^2$ is not $0$. For the ideal of the two planes it also finds $\operatorname{Ext}^3$, with the dimension $1$ in each degree $\geq -4$. This is @eq:sdua-planes-omega again: it is the module of $k(P)$ in the degrees where it lives.

## Rules

::: proposition prop:sdua-cm-rules (Rules for Cohen-Macaulay rings) {lean="none: not in Mathlib at the pinned version"}
Let $(B, \mathfrak{n})$ be a Noetherian local ring of dimension $n$.

1. Let $x \in \mathfrak{n}$ be a nonzerodivisor on $B$. Then $B$ is Cohen-Macaulay if and only if $B/xB$ is.
2. If $B$ is Cohen-Macaulay, then $\dim B/\mathfrak{p} = n$ for each associated prime $\mathfrak{p}$ of $B$. So $B$ has no embedded primes, and all components of $\operatorname{Spec} B$ have the dimension $n$.
3. Let $B$ be Cohen-Macaulay, and let $x_1, \dots, x_r \in \mathfrak{n}$ with $\dim B/(x_1, \dots, x_r) = n - r$. Then $x_1, \dots, x_r$ is a regular sequence, and $B/(x_1, \dots, x_r)$ is Cohen-Macaulay.
4. If $B$ is reduced and $n = 1$, then $B$ is Cohen-Macaulay. If $B$ is a normal domain and $n \geq 2$, then $\mathfrak{n}$ contains a regular sequence of length $2$. So normal local domains of dimension $2$ are Cohen-Macaulay.
5. A scheme that is locally of finite type over a field is Cohen-Macaulay if its local rings at the closed points are.
:::

::: proof

1. By @prop:hsam-hypersurface we have $\dim B/xB = n - 1$. A regular sequence of length $n - 1$ on $B/xB$ gives one of length $n$ on $B$ that begins with $x$. Conversely, if $B$ is Cohen-Macaulay, then by part 2 of @lem:sdua-depth the sequence $x$ is the beginning of a regular sequence of length $n$.
2. We show more: if $\mathfrak{n}$ contains a regular sequence $x_1, \dots, x_s$ on $B$, then $\dim B/\mathfrak{p} \geq s$ for each $\mathfrak{p} \in \operatorname{Ass} B$. For $s = 0$ this is trivial. Let $s \geq 1$, $x = x_1$, and let $J = \{b \in B : \mathfrak{p}b = 0\}$, which is not $0$. If $J \subseteq xB$, then each $b \in J$ is $xc$, and $\mathfrak{p}xc = 0$ gives $\mathfrak{p}c = 0$. So $J = xJ$, and $J = 0$ by @thm:jrad-nakayama, a contradiction. So some $b \in J$ has a nonzero image in $B/xB$. The annihilator of this image contains $\mathfrak{p}$ and $x$, and it lies in an associated prime $\mathfrak{q}$ of $B/xB$ (@prop:pdec-ass-nonempty). We have $x \notin \mathfrak{p}$, because $x$ is a nonzerodivisor. So $\mathfrak{p} \subsetneq \mathfrak{q}$ and $\dim B/\mathfrak{p} \geq \dim B/\mathfrak{q} + 1 \geq (s - 1) + 1$ by induction.
3. By @prop:hsam-hypersurface each of the $r$ elements lowers the dimension by at most $1$, so each lowers it by exactly $1$. In particular $x_1$ lies in no prime $\mathfrak{p}$ with $\dim B/\mathfrak{p} = n$. By part 2 it lies in no associated prime, so it is a nonzerodivisor by @thm:pdec-zero-divisors. By part 1 the ring $B/x_1B$ is Cohen-Macaulay. Go on with $x_2, \dots, x_r$.
4. If $B$ is reduced, its associated primes are the minimal primes: if $\mathfrak{p}$ is the annihilator of $b \neq 0$, then a minimal prime $\mathfrak{p}'$ with $b \notin \mathfrak{p}'$ contains $\mathfrak{p}$. For $n = 1$ the ideal $\mathfrak{n}$ is not minimal, so it contains a nonzerodivisor. Now let $B$ be a normal domain with $n \geq 2$, and $x \neq 0$ in $\mathfrak{n}$. By @lem:lbd-associated the associated primes of $B/xB$ have height $1$. So $\mathfrak{n}$ is not one of them, and it contains a nonzerodivisor on $B/xB$.
5. The question is local, so let $X = \operatorname{Spec} R$ be a closed subscheme of $\mathbb{A}^N_k$. Let $y \in X$. The closure of $y$ contains a closed point $x$ (@prop:mph-closed-points). Let $A$ be the local ring of $\mathbb{A}^N$ at $x$, a regular ring of dimension $N$ (@prop:rlr-polynomial-local). Let $B = \mathcal{O}_{X, x}$ have the dimension $n$, and let $\mathfrak{q} \subset A$ and $\mathfrak{p} \subset B$ be the primes of $y$. Then $A_\mathfrak{q}$ is regular by @prop:rlr-polynomial. By @thm:sdua-cm-ext and localization $\operatorname{Ext}^i_{A_\mathfrak{q}}(B_\mathfrak{p}, A_\mathfrak{q}) = 0$ for $i > N - n$. By @prop:nlst-catenary all maximal chains of primes between two given primes of $A$ have the same length. So $\dim A_\mathfrak{q} = N - \dim A/\mathfrak{q}$, and $\dim B_\mathfrak{p} \leq n - \dim B/\mathfrak{p}$ always holds. Since $A/\mathfrak{q} = B/\mathfrak{p}$, we get $\dim A_\mathfrak{q} - \dim B_\mathfrak{p} \geq N - n$. So the groups vanish for all $i > \dim A_\mathfrak{q} - \dim B_\mathfrak{p}$, and $B_\mathfrak{p}$ is Cohen-Macaulay by @thm:sdua-cm-ext. $\square$
:::

Part 3 for a regular ring $A$ covers *complete intersections*: if $\dim A/(f_1, \dots, f_r) = \dim A - r$, then $f_1, \dots, f_r$ is a regular sequence and the quotient is Cohen-Macaulay. So there is a ladder of conditions on a quotient of a regular local ring (@fig:sdua-ladder).

::: figure fig:sdua-ladder {fig=g14-sdua-ladder width=0.95}
Each condition implies the next one. Below each step there is a local ring that has the right property and not the left one: the cusp $y^2 = x^3$, the three axes in $\mathbb{A}^3$, and two planes in $\mathbb{A}^4$ with one common point.
:::

The cusp $k[x, y]/(y^2 - x^3)$ is a complete intersection, but at the origin it is not regular. The three axes are Cohen-Macaulay by part 4. They are no complete intersection: their ideal $I$ has height $2$, but $I/\mathfrak{m}I$ has dimension $3$, so two elements do not generate $I$. The two planes form a reduced scheme, so there are no embedded primes, and still the common point is bad. Equal dimensions and no embedded primes are necessary, but not enough.

::: check chk:sdua-cohen-macaulay

1. Let $B = k[x, y]/(x^2, xy)$, localized at the origin. Which part of @prop:sdua-cm-rules shows that $B$ is not Cohen-Macaulay?
2. Find a regular sequence of length $1$ on the local ring of the three axes at the origin, and the dimension over $k$ of the quotient.
3. Two planes in $\mathbb{A}^3$ always meet in a line if they are not parallel. Is their union Cohen-Macaulay?
:::
