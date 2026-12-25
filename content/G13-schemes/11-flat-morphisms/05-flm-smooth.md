---
title: Flat and smooth
---

In Chapter 10 a morphism was smooth if it is locally given by $r$ equations with an invertible $r \times r$ minor. The fibres of such a morphism are smooth, but smooth fibres were not enough: the inclusion of the origin in the line has smooth fibres. We now show that flatness is the missing condition.

## Dividing by a function

Suppose that a family is flat and that a function is a nonzerodivisor on one fibre. Then its zeros are again a flat family near this fibre.

::: lemma lem:flm-slicing (Slicing a flat family) {lean="none: the proof is long and is left to a later pass"}
Let $(A, \mathfrak{m}) \to (B, \mathfrak{n})$ be a local homomorphism of Noetherian local rings, and let $M$ be a finitely generated $B$-module that is flat over $A$. Let $b \in B$ be such that the multiplication by $b$ is injective on $M/\mathfrak{m}M$. Then it is injective on $M$, and $M/bM$ is flat over $A$.
:::

::: proof
*Injective on $M$.* Since $M$ is flat, the inclusion $\mathfrak{m}^n \to A$ gives $\mathfrak{m}^n \otimes_A M \cong \mathfrak{m}^nM$, and so
$$ \mathfrak{m}^nM/\mathfrak{m}^{n + 1}M \cong \mathfrak{m}^n/\mathfrak{m}^{n + 1} \otimes_{A/\mathfrak{m}} M/\mathfrak{m}M . $$
This is a direct sum of copies of $M/\mathfrak{m}M$, so $b$ is injective on it. Let $u \in M$ with $bu = 0$. If $u \in \mathfrak{m}^nM$, then $u \in \mathfrak{m}^{n + 1}M$. So $u \in \bigcap_n \mathfrak{m}^nM \subseteq \bigcap_n \mathfrak{n}^nM$. This intersection is $0$ by @thm:acmp-krull-intersection.

*The same modulo an ideal.* Let $I \subseteq \mathfrak{m}$ be an ideal. Then $M/IM$ is flat over $A/I$ (@prop:flt-base-change), it is finitely generated over $B/IB$, and it has the same quotient $M/\mathfrak{m}M$. By the first step $b$ is injective on $M/IM$.

*Flat.* We use the ideal criterion (@thm:flt-ideal-criterion). Let $I \subseteq \mathfrak{m}$ be an ideal and $z \in I \otimes_A M/bM$ an element with image $0$ in $M/bM$. Lift $z$ to $w \in I \otimes_A M$. The image of $w$ in $M$ lies in $IM$, and it is $bu$ for some $u \in M$. By the second step $u \in IM$. So $u$ is the image of some $w' \in I \otimes_A M$. The elements $w$ and $bw'$ have the same image $bu$ in $M$. Since $M$ is flat, $I \otimes_A M \to M$ is injective, and $w = bw'$. So $z = 0$.
:::

The hypothesis is on the fibre and not on $M$. For $A = k[t]_{(t)}$, $B = M = k[t, x]_{(t, x)}$ and $b = tx$, the multiplication by $b$ is injective on $M$. But $b = 0$ on the fibre, and $M/bM$ has torsion.

## Smooth morphisms are flat

::: theorem thm:flm-smooth (Smooth means flat with smooth fibres)
Let $S$ be a locally Noetherian scheme and $f : X \to S$ a morphism locally of finite type. Let $x \in X$ and $s = f(x)$. Then $f$ is smooth at $x$ if and only if $f$ is flat at $x$ and the fibre $X_s$ is smooth over the field $\kappa(s)$ at $x$. In this case the relative dimensions of $f$ and of $X_s$ at $x$ agree.
:::

::: proof
We may assume that $S = \operatorname{Spec} A$ with $A$ Noetherian and $X = \operatorname{Spec} P/J$ with $P = A[x_1, \dots, x_n]$. Let $\mathfrak{q} \supseteq J$ be the prime of $x$ in $P$ and $\mathfrak{p}$ the prime of $s$ in $A$. The ring $R = P_{\mathfrak{q}}$ is flat over $A_{\mathfrak{p}}$, since $P$ is free over $A$. The ring $\bar{R} = R/\mathfrak{p}R$ is the local ring of $\mathbb{A}^n_{\kappa(s)}$ at $x$, and it is regular (@prop:rlr-polynomial). We write $\bar{g} \in \bar{R}$ for the image of $g \in R$.

*A sequence of equations.* Let $f_1, \dots, f_r \in \mathfrak{q}$ be such that some $r \times r$ minor of $(\partial f_i/\partial x_j)$ is not $0$ in $\kappa(x)$. We claim that $R/(f_1, \dots, f_r)R$ is flat over $A_{\mathfrak{p}}$. As in the proof of @thm:smo-regular, the vectors of the derivatives at $x$ depend only on the classes of the $\bar{f}_i$ in $\bar{\mathfrak{m}}/\bar{\mathfrak{m}}^2$, where $\bar{\mathfrak{m}}$ is the maximal ideal of $\bar{R}$. So these classes are linearly independent. By @prop:rlr-quotient each ring $\bar{R}/(\bar{f}_1, \dots, \bar{f}_i)$ is regular, so it is a domain (@thm:rlr-domain), and $\bar{f}_{i + 1}$ is not $0$ in it. We apply @lem:flm-slicing $r$ times. In step $i + 1$ we take the ring $R$, the module $R/(f_1, \dots, f_i)R$ and the element $f_{i + 1}$.

*Smooth implies flat.* Let $f$ be smooth at $x$. After we shrink $X$ and $S$ we have a standard form, $J = (f_1, \dots, f_r)$ with an $r \times r$ minor that is not $0$ at $x$. By the claim $\mathcal{O}_{X,x} = R/JR$ is flat over $A_{\mathfrak{p}}$. The fibre is smooth by @prop:smo-permanence, with the same relative dimension $n - r$.

*The converse.* Let $f$ be flat at $x$ and $X_s$ smooth at $x$. By the proof of @thm:smo-regular for the fibre there are $f_1, \dots, f_r \in J$ such that an $r \times r$ minor of the derivatives is not $0$ at $x$, and
$$ J\bar{R} = (\bar{f}_1, \dots, \bar{f}_r) . $$ {#eq:flm-fibre-equations}
Here $n - r$ is the relative dimension of $X_s$ at $x$. We show that $JR = (f_1, \dots, f_r)R$. Let $R' = R/(f_1, \dots, f_r)R$ and $J' = JR/(f_1, \dots, f_r)R$. So $R'/J' = \mathcal{O}_{X,x}$ is flat over $A_{\mathfrak{p}}$. By @eq:flm-fibre-equations, $J' \subseteq \mathfrak{p}R'$.

We claim that $J' = \mathfrak{p}J'$. Let $g = \sum_i p_iu_i \in J'$ with $p_i \in \mathfrak{p}A_{\mathfrak{p}}$ and $u_i \in R'$. Then $\sum_i p_iu_i = 0$ in $R'/J'$. This relation is trivial (@thm:flt-equational): there are $a_{ij} \in A_{\mathfrak{p}}$ and $v_j \in R'$ with $\sum_i p_ia_{ij} = 0$ for all $j$ and $u_i - \sum_j a_{ij}v_j \in J'$. So
$$ g = \sum_i p_i\Bigl( u_i - \sum_j a_{ij}v_j \Bigr) \in \mathfrak{p}J' . $$

The ideal $J'$ is finitely generated over the local ring $R'$, and $\mathfrak{p}R'$ lies in the maximal ideal. So $J' = 0$ by Nakayama's lemma. Since $J$ is finitely generated, $J$ and $(f_1, \dots, f_r)$ agree after we invert one element $h \in P \setminus \mathfrak{q}$. So near $x$ the scheme $X$ is an open subscheme of $\operatorname{Spec} P/(f_1, \dots, f_r)$, and $f$ is smooth at $x$ of relative dimension $n - r$ by @lem:smo-minor.
:::

::: lean thm:flm-smooth
:::

For a base that is not Noetherian the theorem holds for morphisms that are locally of finite presentation [@grothendieck1967, Théorème 17.5.1].

For relative dimension $0$ the theorem gives the definition of étale morphisms in many books: with $S$ and $f$ as above, $f$ is étale at $x$ exactly when it is flat and unramified at $x$. Indeed $\Omega_{X/S} \otimes \kappa(x)$ depends only on the fibre, and over a field unramified and étale are the same (@prop:smo-unramified).

::: example ex:flm-smooth (Both conditions are needed)
1. The family $xy = t$ is flat over the $t$-line. All fibres are smooth except the one over $0$, which is not smooth at the origin. So $(x, y) \mapsto xy$ is smooth exactly outside the origin (compare @exr:smo-product-map).
2. The inclusion of the origin in $\mathbb{A}^1_k$ has smooth fibres. It is not flat, since $k = k[t]/(t)$ is torsion.
:::

## Consequences

::: corollary cor:flm-smooth-locus (Where the fibres are smooth) {lean="none: this library has not stated the parts on the smooth locus yet"}
Let $S$ be locally Noetherian and $f : X \to S$ locally of finite type.

1. If $f$ is smooth, then $f$ is flat, and it is open.
2. If $f$ is flat, then the set of all $x \in X$ such that $X_{f(x)}$ is smooth at $x$ is open in $X$.
3. Let $S$ be integral and Noetherian with the generic point $\eta$, let $f$ be of finite type and $X_\eta$ smooth over $\kappa(\eta)$. Then there is a nonempty open set $V \subseteq S$ such that $X_V \to V$ is smooth.
:::

::: proof
1. This is the theorem and @thm:flm-open.
2. By the theorem this is the set of points at which $f$ is smooth, and that set is open by definition.
3. The local ring of $S$ at $\eta$ is a field. So $f$ is flat at each point of $X_\eta$, and it is smooth there by the theorem. The set $Z$ of the points at which $f$ is not smooth is closed and does not meet $X_\eta$. We apply part 2 of @cor:mph-generic-image to $Z \to S$ and get $V$ with $Z \cap f^{-1}(V) = \varnothing$.
:::

Part 3 is an example of spreading out, as in @prop:mph-spreading: a property of the generic fibre holds over an open set. For a smooth curve over $\mathbb{Q}$ with integral equations it says that the fibre over $p$ is smooth for all but finitely many primes $p$. Chapter 10 computed these primes for plane curves (@alg:smo-bad-primes).

::: check chk:flm-smooth
1. Let $A = k[t]_{(t)}$ and $B = k[t, x]_{(t, x)}$. For which of $b = x$, $b = x - t$, $b = t$ does @lem:flm-slicing apply to $M = B$?
2. Is $\operatorname{Spec}\mathbb{Z}[i] \to \operatorname{Spec}\mathbb{Z}$ flat? At which points is it smooth?
3. Where does the proof of the converse use that $f$ is flat at $x$? What goes wrong for the origin in the line?
4. Let $f$ be flat and of finite type over $\mathbb{A}^1_k$, and let the fibre over $0$ be smooth. Must the fibres near $0$ be smooth? Try $\operatorname{Spec} k[t, x]/(x(tx - 1)^2)$.
:::
