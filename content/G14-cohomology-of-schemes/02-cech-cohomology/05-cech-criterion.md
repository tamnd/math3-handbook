---
title: Serre's criterion
---

## From cohomology to functions

By @thm:cech-affine an affine scheme has no higher cohomology with values in quasi-coherent sheaves. We now prove the converse. The vanishing of $H^1$ gives functions with prescribed values, and enough functions make a scheme affine.

We first see on $X = \operatorname{Spec} \mathbb{Z}$ how an ideal sheaf gives a function. Take the open set $U = D(6)$ and the closed point $P = (5) \in U$. We want a function that is $0$ outside $U$ and $1$ at $P$. The ideal of $X \setminus U = \{(2), (3)\}$ is $6\mathbb{Z}$, and the ideal of $\{(2), (3), (5)\}$ is $30\mathbb{Z}$. The sequence
$$ 0 \to 30\mathbb{Z} \to 6\mathbb{Z} \to \mathbb{F}_5 \to 0 $$ {#eq:cech-thirty}
is exact. So some element of $6\mathbb{Z}$ goes to $1 \in \mathbb{F}_5$, for example $f = 6$. On a general scheme the map to the value at $P$ is onto on global sections if $H^1$ of the first sheaf is $0$. The set $X_f$ where $f$ is invertible then lies in $U$ and contains $P$ (@fig:cech-criterion).

::: figure fig:cech-criterion {fig=g14-cech-criterion width=0.95}
The closed point $P$ in the affine open set $U$. The function $f$ is $0$ at all points of $Y = X \setminus U$ and has the value $1$ at $P$. So $P \in X_f \subseteq U$, and $X_f$ is a basic open set of $U$.
:::

::: theorem thm:cech-serre-criterion (Serre's criterion) {lean="none: Mathlib does not have the cohomological criterion for affine schemes"}
Let $X$ be a quasi-compact scheme. The following are equivalent.

1. $X$ is affine.
2. $H^i(X, \mathcal{F}) = 0$ for all $i > 0$ and all quasi-coherent sheaves $\mathcal{F}$ on $X$.
3. $H^1(X, \mathcal{I}) = 0$ for all quasi-coherent sheaves of ideals $\mathcal{I} \subseteq \mathcal{O}_X$.
:::

This is **Serre's criterion for affine schemes**. On a Noetherian scheme every quasi-coherent sheaf of ideals is coherent, so in condition 3 the coherent sheaves of ideals are enough.

::: proof
Condition 1 implies condition 2 by @thm:cech-affine, and condition 3 is a special case of condition 2. Now assume condition 3, and let $A = \Gamma(X, \mathcal{O}_X)$. The plan is to find finitely many $f_i \in A$ for which the sets $X_{f_i}$ are affine and cover $X$, then to show that the $f_i$ generate the ideal $A$, and to use @thm:schm-affine-criterion.

*Closed points.* Every nonempty closed set $Z \subseteq X$ contains a closed point of $X$. Since $X$ is quasi-compact, the intersection of a decreasing chain of nonempty closed subsets is not empty. So by Zorn's lemma $Z$ contains a minimal nonempty closed set $Z_0$. The closure of each point of $Z_0$ is $Z_0$. By @prop:schm-generic $Z_0$ has only one such point.

*Functions.* Let $P$ be a closed point of $X$, let $U$ be an affine open neighborhood of $P$, and $Y = X \setminus U$. Let $\mathcal{I}_Y$ and $\mathcal{I}_P$ be the ideal sheaves of the reduced closed subschemes $Y$ and $P$. The sheaf $\mathcal{I}' = \mathcal{I}_Y \cap \mathcal{I}_P$ is quasi-coherent (@prop:qcoh-operations). The composite $\mathcal{I}_Y \to \mathcal{O}_X \to \mathcal{O}_X/\mathcal{I}_P$ has the kernel $\mathcal{I}'$. The last sheaf is the skyscraper sheaf $\kappa(P)$ at $P$. The composite is onto, since the stalk of $\mathcal{I}_Y$ at $P \notin Y$ is $\mathcal{O}_{X,P}$. So
$$ 0 \to \mathcal{I}' \to \mathcal{I}_Y \to \kappa(P) \to 0 $$ {#eq:cech-point-sequence}
is exact. Since $H^1(X, \mathcal{I}') = 0$, there is $f \in \Gamma(X, \mathcal{I}_Y) \subseteq A$ with the value $1$ at $P$. At each point $x \in Y$ the germ of $f$ lies in the maximal ideal. So $P \in X_f \subseteq U$, and $X_f = D(f|_U)$ is affine.

*Finitely many functions.* The union of all these sets $X_f$ contains all closed points of $X$. Its complement is closed and contains no closed point, so it is empty. Since $X$ is quasi-compact, $X = X_{f_1} \cup \dots \cup X_{f_n}$ for finitely many of them.

*The ideal of the functions.* The morphism $\varphi : \mathcal{O}_X^n \to \mathcal{O}_X$, $(a_1, \dots, a_n) \mapsto \sum a_if_i$, is onto, since at each point one $f_i$ is a unit. Let $\mathcal{K}$ be its kernel, and $\mathcal{K}_s = \mathcal{K} \cap \mathcal{O}_X^s$, where $\mathcal{O}_X^s \subseteq \mathcal{O}_X^n$ belongs to the first $s$ coordinates. These sheaves are quasi-coherent. The coordinate number $s$ gives an injective map $\mathcal{K}_s/\mathcal{K}_{s-1} \to \mathcal{O}_X$. So $\mathcal{K}_s/\mathcal{K}_{s-1}$ is isomorphic to a quasi-coherent sheaf of ideals, and its $H^1$ is $0$. From the sequences $0 \to \mathcal{K}_{s-1} \to \mathcal{K}_s \to \mathcal{K}_s/\mathcal{K}_{s-1} \to 0$ we get $H^1(X, \mathcal{K}_s) = 0$ by induction on $s$. For $s = n$ this means that $A^n \to A$, $(a_i) \mapsto \sum a_if_i$, is onto. So the $f_i$ generate $A$, and $X$ is affine by @thm:schm-affine-criterion.
:::

## What the criterion uses

::: example ex:cech-criterion-punctured (Where the punctured plane fails)
Let $X = \mathbb{A}^2_k \setminus \{0\}$, $f_1 = x$ and $f_2 = y$. The sets $X_x$ and $X_y$ are affine and cover $X$. So the first three steps of the proof work, although $X$ is not affine. The kernel of $\varphi : \mathcal{O}_X^2 \to \mathcal{O}_X$, $(a_1, a_2) \mapsto a_1x + a_2y$, consists of the multiples of $(y, -x)$, so it is isomorphic to $\mathcal{O}_X$. The function $1$ is not of the form $a_1x + a_2y$ with $a_1, a_2 \in \Gamma(X, \mathcal{O}_X) = k[x, y]$. Locally we have $1 = \frac{1}{x} \cdot x$ on $X_x$ and $1 = \frac{1}{y} \cdot y$ on $X_y$. The difference of the two solutions is
$$ (0, \tfrac{1}{y}) - (\tfrac{1}{x}, 0) = -\tfrac{1}{xy}(y, -x) . $$ {#eq:cech-koszul}
So the obstruction is the class of $-\frac{1}{xy}$ in $H^1(X, \mathcal{O}_X)$, the element that we met on the first page of this chapter.
:::

::: pitfall pit:cech-one-ideal
The vanishing of $H^1(X, \mathcal{O}_X)$ is not enough. We have $H^1(\mathbb{P}^1_k, \mathcal{O}) = 0$, and $\mathbb{P}^1_k$ is not affine. The ideal sheaf of two points of degree $1$ is isomorphic to $\mathcal{O}(-2)$, and its $H^1$ has dimension $1$. In fact no function on $\mathbb{P}^1_k$ has the value $0$ at one point and $1$ at the other one.
:::

A first use of the criterion is that nilpotent functions do not matter for being affine.

::: corollary cor:cech-reduced (Nilpotent functions and affine schemes) {lean="none: the proof uses the cohomological criterion for affine schemes, which Mathlib does not have"}
Let $X$ be a scheme, $\mathcal{J}$ a quasi-coherent sheaf of ideals with $\mathcal{J}^r = 0$ for some $r \geq 1$, and $X_0$ the closed subscheme of $\mathcal{J}$. Then $X$ is affine exactly when $X_0$ is affine. In particular a Noetherian scheme $X$ is affine exactly when $X_{\mathrm{red}}$ is affine.
:::

::: proof
A closed subscheme of an affine scheme is affine. Conversely let $X_0$ be affine. The schemes $X$ and $X_0$ have the same topological space, so $X$ is quasi-compact. By @thm:cech-affine $H^1(X_0, \mathcal{G}) = 0$ for all quasi-coherent $\mathcal{G}$ on $X_0$. By @prop:shfc-thickening with $i = 1$ we get $H^1(X, \mathcal{F}) = 0$ for all quasi-coherent $\mathcal{F}$ on $X$. So $X$ is affine by @thm:cech-serre-criterion. The nilradical of a Noetherian ring is nilpotent, and a Noetherian scheme is a finite union of spectra of such rings. So $\mathcal{J}^r = 0$ for its sheaf of nilpotent functions $\mathcal{J}$ and some $r$.
:::

Without cohomology this is not easy to see. The functions on $X_0$ must lift to $X$, and the obstruction to this is a class in $H^1(X, \mathcal{J})$.

::: check chk:cech-criterion

1. In $\operatorname{Spec} \mathbb{Z}$ let $U = D(15)$ and $P = (7)$. Find $f \in 15\mathbb{Z}$ with the value $1$ at $P$, and describe $X_f$. Is it equal to $U$?
2. Where does the proof use that $X$ is quasi-compact? Find both places.
3. Let $X$ be the line with a doubled origin over $k$. Find a quasi-coherent sheaf of ideals $\mathcal{I}$ with $H^1(X, \mathcal{I}) \neq 0$.
:::
