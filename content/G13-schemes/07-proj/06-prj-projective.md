---
title: Projective morphisms
---

## Definition and the milestone

::: definition def:prj-projective (Projective morphism) {lean="none: the definition uses projective space over a ring as a scheme, which Mathlib does not have"}
A morphism $f : X \to S$ is a **projective morphism** if for some $n \ge 0$ it is a composite
$$ X \xrightarrow{\ i\ } \mathbb{P}^n_S \xrightarrow{\ \pi\ } S $$ {#eq:prj-factor}
with a closed immersion $i$ and the projection $\pi$. We then say that $X$ is *projective over* $S$. For $S = \operatorname{Spec} A$ we say "projective over $A$".
:::

As @fig:prj-factor shows, $i$ gives coordinates on $X$. The definition asks only that such an $i$ exists. It is not a part of the data.

::: figure fig:prj-factor {fig=g13-prj-factor width=0.95}
A projective morphism. The scheme $X$ is a closed part of $\mathbb{P}^n_S$, and $f$ is the projection. The fibre of $X$ over a point $s$ is a closed subscheme of the projective space over $\kappa(s)$.
:::

::: theorem thm:prj-projective-proper (Projective morphisms are proper) {lean="none: the statement uses projective morphisms, which this library has not stated yet"}
Every projective morphism is proper.
:::

::: proof
The closed immersion $i$ is proper (@prop:vlc-finite-proper), and $\pi$ is proper (@thm:prj-space-proper). Composites of proper morphisms are proper (@prop:vlc-proper-rules).
:::

This is the main result of the first half of the volume. It gives many proper morphisms, and the test is to find homogeneous equations. By @prop:vlc-image each morphism from a projective scheme over $S$ to a separated scheme over $S$ has a closed image.

::: corollary cor:prj-projective-affine (Projective schemes over a ring) {lean="none: the statement uses projective morphisms, which this library has not stated yet"}
Consider the graded $A$-algebras $S_\bullet$ that finitely many elements of degree $1$ generate over $S_0$ and for which $A \to S_0$ is surjective. A scheme $X$ over $A$ is projective over $A$ if and only if $X \cong \operatorname{Proj} S_\bullet$ for one of them.
:::

::: proof
By @thm:prj-saturation each closed subscheme of $\mathbb{P}^n_A$ is $\operatorname{Proj} A[x_0, \dots, x_n]/I$ for a homogeneous ideal $I$. Conversely let $s_0, \dots, s_n$ generate $S_\bullet$ over $S_0$, with degree $1$. The homomorphism $A[x_0, \dots, x_n] \to S_\bullet$ with $x_i \mapsto s_i$ is surjective, and @prop:prj-maps gives a closed immersion into $\mathbb{P}^n_A$.
:::

::: remark rem:prj-wider (A wider definition)
In place of $\mathbb{P}^n_S$, Grothendieck allows projective bundles of quasi-coherent sheaves of finite type on $S$ [@grothendieck1961a, Definition 5.5.2]. For affine $S$ the two definitions agree [@grothendieck1961a, Remark 5.5.4]. In general his class is larger. Look at the definition when you use a theorem from another book.
:::

## The Segre embedding

A product of two projective spaces is in general not a projective space. But it is a closed subscheme of a larger one. Let $N = (m + 1)(n + 1) - 1$, and let $z_{ij}$ with $0 \le i \le m$ and $0 \le j \le n$ be the coordinates on $\mathbb{P}^N$.

::: proposition prop:prj-segre (Segre embedding and rules for projective morphisms) {lean="none: the statement uses projective morphisms, which this library has not stated yet"}
Let $S$ be a scheme.

1. The rule $\big( (x_i), (y_j) \big) \mapsto (x_iy_j)$ defines a closed immersion $\sigma : \mathbb{P}^m_S \times_S \mathbb{P}^n_S \to \mathbb{P}^N_S$. Its image is the closed subscheme with the equations
$$ z_{ij}z_{kl} = z_{il}z_{kj} \qquad (0 \le i, k \le m, \ 0 \le j, l \le n) . $$ {#eq:prj-segre}
2. A base change of a projective morphism is projective.
3. A composite of two projective morphisms is projective.
:::

::: proof
1. Closed immersions are kept under base change, and so are the equations. So let $S = \operatorname{Spec}\mathbb{Z}$. Let $U_i$, $V_j$ and $W_{ij}$ be the pieces $x_i \ne 0$, $y_j \ne 0$ and $z_{ij} \ne 0$. The product $U_i \times V_j$ is affine, and its ring $B_{ij}$ is the polynomial ring in the $x_k/x_i$ with $k \ne i$ and the $y_l/y_j$ with $l \ne j$. On this piece the vector of all $(x_k/x_i)(y_l/y_j)$ has an entry $1$, so it gives a morphism to $\mathbb{P}^N$ (@lem:schm-vector-map). On the intersection of two pieces the two vectors differ by a unit. So the morphisms glue to $\sigma$.

On $U_k \times V_l$ the preimage of $W_{ij}$ is the set where $(x_i/x_k)(y_j/y_l)$ is a unit, and this is the part in $U_i \times V_j$. Hence $\sigma^{-1}(W_{ij}) = U_i \times V_j$, and there $\sigma$ is given by
$$ \mathbb{Z}\Big[ \frac{z_{kl}}{z_{ij}} \Big] \to B_{ij} , \qquad \frac{z_{kl}}{z_{ij}} \mapsto \frac{x_k}{x_i} \cdot \frac{y_l}{y_j} . $$ {#eq:prj-segre-pieces}
This is surjective: take $l = j$ or $k = i$. So $\sigma$ is a closed immersion over each $W_{ij}$, hence a closed immersion. The equations @eq:prj-segre are true for $z_{ij} = x_iy_j$. On $W_{ij}$ they give $z_{kl}/z_{ij} = (z_{kj}/z_{ij})(z_{il}/z_{ij})$. Modulo these relations the ring on the left is generated by the $z_{kj}/z_{ij}$ and the $z_{il}/z_{ij}$, and these go to the independent variables of $B_{ij}$. So the equations generate the kernel.

2. For $S' \to S$ the base change of @eq:prj-factor is $X \times_S S' \to \mathbb{P}^n_{S'} \to S'$, with a closed immersion on the left (@prop:fpr-immersions).

3. Let $X \to Y$ factor through a closed immersion $X \to \mathbb{P}^m_Y$, and $Y \to S$ through a closed immersion $Y \to \mathbb{P}^n_S$. We have $\mathbb{P}^m_Y = \mathbb{P}^m_S \times_S Y$. This gives closed immersions
$$ X \to \mathbb{P}^m_S \times_S Y \to \mathbb{P}^m_S \times_S \mathbb{P}^n_S \xrightarrow{\ \sigma\ } \mathbb{P}^N_S . $$ {#eq:prj-composition}
Their composite is a closed immersion over $S$.
:::

For varieties part 1 is @prop:mrat-segre. The new part is that the equations are right over every base, so for example modulo every prime. @exr:prj-product uses the same embedding for a product $X \times_S Y$.

::: example ex:prj-diagonal (The diagonal of the line)
Let $m = n = 1$. The Segre embedding makes $\mathbb{P}^1_S \times_S \mathbb{P}^1_S$ the quadric $z_{00}z_{11} = z_{01}z_{10}$ in $\mathbb{P}^3_S$. The diagonal has the equation $x_0y_1 = x_1y_0$. On $U_0 \times V_0$ this says $x_1/x_0 = y_1/y_0$, and on $U_0 \times V_1$ it says $(x_1/x_0)(y_0/y_1) = 1$. In the coordinates $z_{ij}$ the equation is $z_{01} = z_{10}$. So the diagonal is a plane section of the quadric. It is the conic $z_{00}z_{11} = z_{01}^2$, and $(x_0 : x_1)$ goes to $(x_0^2 : x_0x_1 : x_1^2)$.
:::

::: check chk:prj-projective
1. Why is $\mathbb{A}^1_S \to S$ not projective for $S \ne \emptyset$? Use a result, not the definition.
2. How many equations @eq:prj-segre are there for $m = 1$ and $n = 2$, if we leave out repetitions and $0 = 0$?
3. Let $X$ be projective over $S$ and let $Z$ be a closed subscheme of $X$. Is $Z$ projective over $S$?
4. The ring $S_\bullet = k[x][y]$ with $\deg x = 0$ and $\deg y = 1$ is generated in degree $1$ over $S_0$. Is $\operatorname{Proj} S_\bullet$ projective over $k$?
:::
