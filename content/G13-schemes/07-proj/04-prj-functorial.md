---
title: Maps and base change
---

## Homomorphisms of graded rings

Three forms $F_0, F_1, F_2$ of the same degree in two variables define a map $(s : t) \mapsto (F_0 : F_1 : F_2)$ from the line to the plane, where they are not all $0$. In terms of rings this is a homomorphism $x_i \mapsto F_i$ which multiplies degrees by a constant.

::: proposition prop:prj-maps (Morphisms from homomorphisms) {lean="none: Mathlib has the morphism only for elements of degree one, and not the uniqueness"}
Let $\varphi : S_\bullet \to T_\bullet$ be a homomorphism of rings and $d \ge 1$ with $\varphi(S_n) \subseteq T_{dn}$ for all $n$. Let $U$ be the set of the $\mathfrak{q} \in \operatorname{Proj} T_\bullet$ with $\varphi(S_+) \not\subseteq \mathfrak{q}$.

1. $U$ is open, and there is exactly one morphism $\psi : U \to \operatorname{Proj} S_\bullet$ with the following property. For all homogeneous $f \in S_\bullet$ of positive degree, $\psi^{-1}(D_+(f)) = D_+(\varphi(f))$, and on this set $\psi$ is given by $S_{(f)} \to T_{(\varphi(f))}$, $a/f^m \mapsto \varphi(a)/\varphi(f)^m$.
2. If $d = 1$ and $\varphi$ is surjective, then $U = \operatorname{Proj} T_\bullet$, and $\psi$ is a closed immersion with the image $V_+(\ker\varphi)$.
:::

::: proof
1. The set $U$ is the union of the $D_+(\varphi(f))$. The given homomorphisms commute with the maps of fractions $S_{(f)} \to S_{(fg)}$. So on $D_+(\varphi(f)) \cap D_+(\varphi(g))$ the morphisms for $f$ and $g$ agree, and they glue (@prop:lrs-glue-morphisms). On points $\psi$ is $\mathfrak{q} \mapsto \varphi^{-1}(\mathfrak{q})$, and this gives the preimage of $D_+(f)$.
2. Here $\varphi(S_+) = T_+$, and $T_\bullet = S_\bullet/\ker\varphi$ as a graded ring. The rest is @eq:prj-ideal-pieces.
:::

::: example ex:prj-projection (Linear projection)
For $0 \le r < n$ the inclusion $A[x_0, \dots, x_r] \to A[x_0, \dots, x_n]$ gives the morphism
$$ \mathbb{P}^n_A \setminus V_+(x_0, \dots, x_r) \to \mathbb{P}^r_A , \qquad (a_0 : \dots : a_n) \mapsto (a_0 : \dots : a_r) . $$ {#eq:prj-projection}
The closed subscheme $V_+(x_0, \dots, x_r)$ is the *centre* of the projection. It is a projective space of dimension $n - r - 1$ over $A$. For $r = 0$ the target is $\operatorname{Spec} A$, and the morphism extends. For $r \ge 1$ and $A \ne 0$ there is no extension to all of $\mathbb{P}^n_A$. Indeed, work over a residue field $\kappa$ of $A$, and fix a point of the centre with coordinates in $\kappa$. The projection is constant on each line through it that is not in the centre, and these lines do not all have the same value. If the centre is one point, different lines have different values.
:::

The set $U$ can be smaller than the set on which a morphism exists. For $x \mapsto x^2$ and $y \mapsto xy$ on $k[x, y]$ we have $U = D_+(x)$, but the morphism $(x^2 : xy) = (x : y)$ is the identity there, and it extends to $\mathbb{P}^1_k$.

## Base change

A ring homomorphism $A \to S_0$ makes $S_\bullet$ a graded $A$-algebra. Each $S_n$ is then an $A$-module. The ring $S_0$ may be different from $A$.

::: proposition prop:prj-base-change (Proj commutes with base change) {lean="none: the proof is long and is left to a later pass"}
Let $S_\bullet$ be a graded $A$-algebra and let $A \to B$ be a homomorphism of rings. Give $S_\bullet \otimes_A B$ the part $S_n \otimes_A B$ in degree $n$. Then
$$ \operatorname{Proj}(S_\bullet \otimes_A B) \cong \operatorname{Proj} S_\bullet \times_{\operatorname{Spec} A} \operatorname{Spec} B , $$ {#eq:prj-base-change}
and $D_+(f \otimes 1)$ is the preimage of $D_+(f)$ for each homogeneous $f$ of positive degree.
:::

::: proof
Let $T_\bullet = S_\bullet \otimes_A B$. We have $T_{f \otimes 1} = S_f \otimes_A B$. The tensor product keeps direct sums, so the part of degree $0$ is
$$ T_{(f \otimes 1)} = S_{(f)} \otimes_A B . $$ {#eq:prj-base-change-pieces}
The images of the homogeneous elements of $S_+$ generate the ideal $T_+$. So the sets $D_+(f \otimes 1)$ cover $\operatorname{Proj} T_\bullet$. The fibre product is covered by the open sets $D_+(f) \times_{\operatorname{Spec} A} \operatorname{Spec} B$ (@lem:fpr-open), which are the spectra of the rings $S_{(f)} \otimes_A B$ (@lem:fpr-affine). The isomorphisms @eq:prj-base-change-pieces respect fractions, so they glue.
:::

In particular the fibre of $\operatorname{Proj} S_\bullet$ over a point $\mathfrak{p}$ of $\operatorname{Spec} A$ is $\operatorname{Proj}(S_\bullet \otimes_A \kappa(\mathfrak{p}))$. For equations with integer coefficients we reduce the coefficients modulo $p$.

::: example ex:prj-conic (A conic over the integers)
Let $C = \operatorname{Proj} \mathbb{Z}[x, y, z]/(x^2 + y^2 - z^2)$. Its fibre over an odd prime $p$ is the conic $x^2 + y^2 = z^2$ over $\mathbb{F}_p$. The substitution $u = z - x$, $v = y$, $w = z + x$ has the determinant $\pm 2$, a unit modulo $p$, and gives $uw = v^2$. So this fibre is isomorphic to $\mathbb{P}^1_{\mathbb{F}_p}$ by @eq:prj-weighted without $w$, and it has $p + 1$ points over $\mathbb{F}_p$. Over $2$ we have
$$ x^2 + y^2 - z^2 = (x + y + z)^2 \quad \text{in } \mathbb{F}_2[x, y, z] . $$ {#eq:prj-double-line}
This fibre is a double line. As a set it is a line with $3$ points over $\mathbb{F}_2$, and every piece has nonzero nilpotent functions (@fig:prj-conic-over-z).
:::

::: figure fig:prj-conic-over-z {fig=g13-prj-conic-over-z width=0.95}
The conic $x^2 + y^2 = z^2$ over $\operatorname{Spec}\mathbb{Z}$. Over $3$, $5$ and $7$ the fibre is a smooth conic. Over $2$ it is a double line, drawn with two strokes. The numbers count the points over $\mathbb{F}_p$.
:::

For a scheme $S$ that is not affine we do not define a Proj over $S$ here. A family of graded algebras on the affine open sets of $S$ would be the input, and the language for it comes in Chapter 8. Projective space over $S$ we have already from @eq:fpr-spaces.

::: check chk:prj-functorial
1. Which morphism belongs to $k[x_0, x_1, x_2] \to k[s, t]$ with $x_0 \mapsto s^2$, $x_1 \mapsto st$, $x_2 \mapsto t^2$? What are $U$ and the image?
2. Describe the fibres of $\operatorname{Proj}\mathbb{Z}[x, y]/(x^2 - 5y^2)$ over $2$, $3$, $5$ and $11$.
3. Let $S_\bullet = \mathbb{Z}[x, y]/(2x, 2y)$. Find all fibres of $\operatorname{Proj} S_\bullet \to \operatorname{Spec}\mathbb{Z}$. What is $S_0$?
4. Why does the projection of $\mathbb{P}^2_k$ from the point $(0 : 0 : 1)$ not extend to this point?
:::
