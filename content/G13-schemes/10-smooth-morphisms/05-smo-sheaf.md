---
title: The sheaf of differentials
---

## The conormal sheaf

On a scheme we use the second construction, by the diagonal. It needs no gluing. First we give a name to the quotient $J/J^2$.

::: definition def:smo-conormal (Conormal sheaf) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $i : Y \to X$ be an immersion of schemes. So $i$ is a closed immersion into an open subscheme $O$ of $X$. Let $\mathcal{I} \subseteq \mathcal{O}_O$ be its quasi-coherent sheaf of ideals (@thm:qcoh-closed). The **conormal sheaf** of $Y$ in $X$ is the quasi-coherent sheaf $i^\ast\mathcal{I}$ on $Y$. We write it $\mathcal{I}/\mathcal{I}^2$, because it is the module $J/J^2$ on $\operatorname{Spec} B/J \subseteq \operatorname{Spec} B$.
:::

A smaller open set $O'$ with $i(Y) \subseteq O'$ gives the same sheaf, since the pullback uses only the stalks at points of $Y$. So for two choices of $O$ we compare on their intersection. For a morphism $X \to S$ the diagonal $\Delta : X \to X \times_S X$ is an immersion (@prop:vlc-diagonal).

::: definition def:smo-sheaf (Sheaf of differentials) {lean="none: Mathlib has no the sheaf of differentials of a morphism of schemes"}
Let $X \to S$ be a morphism of schemes. The **sheaf of differentials** $\Omega_{X/S}$ is the conormal sheaf of the diagonal $\Delta : X \to X \times_S X$. For a function $b \in \mathcal{O}_X(U)$ let $db \in \Omega_{X/S}(U)$ be the class of $q^\flat(b) - p^\flat(b)$, where $p$ and $q$ are the two projections of $X \times_S X$.
:::

For $S = \operatorname{Spec} A$ we write $\Omega_{X/A}$. The next proposition says that the sheaf is glued from the modules of Section 10.2. So a definition by gluing gives the same sheaf.

::: proposition prop:smo-affine-sheaf (Differentials on affine sets) {lean="none: the statement uses the sheaf of differentials of a morphism of schemes, which Mathlib does not have"}
Let $f : X \to S$ be a morphism, and let $U = \operatorname{Spec} B \subseteq X$ and $V = \operatorname{Spec} A \subseteq S$ be affine open sets with $f(U) \subseteq V$. Then $\Omega_{X/S}|_U$ is the sheaf of the $B$-module $\Omega_{B/A}$, and $d$ is the universal derivation. For smaller affine sets $U' \subseteq U$ and $V' \subseteq V$ with $f(U') \subseteq V'$ the restriction $\Omega_{B/A} \to \Omega_{B'/A'}$ sends $db$ to $d(b|_{U'})$.
:::

::: proof
The fibre product $U \times_V U = \operatorname{Spec}(B \otimes_A B)$ is an open subscheme of $X \times_S X$ (@lem:fpr-open), and $\Delta^{-1}(U \times_V U) = U$ (@prop:vlc-diagonal). Over it, $\Delta$ is the closed immersion of the multiplication $B \otimes_A B \to B$. So $\Omega_{X/S}|_U$ is the sheaf of $I/I^2$. Now use @prop:smo-diagonal. The class of $q^\flat(b) - p^\flat(b)$ is the class of $1 \otimes b - b \otimes 1$. This description of $db$ does not depend on $U$ and $V$, which gives the last claim.
:::

::: proposition prop:smo-sheaf-rules (Rules for the sheaf of differentials) {lean="none: the statement uses the sheaf of differentials of a morphism of schemes, which Mathlib does not have"}
Let $f : X \to Y$ be a morphism of schemes over $S$.

1. The sequence $f^\ast\Omega_{Y/S} \to \Omega_{X/S} \to \Omega_{X/Y} \to 0$ is exact, where $db \mapsto d(f^\flat(b))$ in the first map.
2. Let $f$ be a closed immersion with the ideal $\mathcal{I}$. Then the sequence $\mathcal{I}/\mathcal{I}^2 \to f^\ast\Omega_{Y/S} \to \Omega_{X/S} \to 0$ is exact, where $b \mapsto db$ in the first map.
3. Let $S' \to S$ be a morphism and $g : X \times_S S' \to X$ the projection. Then $g^\ast\Omega_{X/S} \cong \Omega_{X \times_S S'/S'}$.
4. If $X \to S$ is locally of finite type, then $\Omega_{X/S}$ is of finite type. If $X \to S$ is locally of finite presentation, then $\Omega_{X/S}$ is locally the cokernel of a map $\mathcal{O}^m \to \mathcal{O}^n$.
:::

::: proof
For part 1 cover $X$ by affine open sets $U$ that lie over affine open sets of $Y$ and of $S$. For part 2 take $U = f^{-1}(V)$ with $V$ affine and open in $Y$, over an affine open set of $S$. For part 3 let $U$ lie over $V$ in $S$, and take the products $U \times_V V'$ with $V'$ affine and open in $S'$ over $V$. On these sets the maps are those of @thm:smo-sequences and @prop:smo-base-change. They are given by formulas on the elements $db$. So the maps on two such sets agree on each such set in their intersection, and they glue to morphisms of sheaves (@lem:lrs-glue-maps). Exactness and "isomorphism" are local. Part 4 is @prop:smo-jacobian.
:::

## Projective space

Let $A$ be a ring and $P = \mathbb{P}^1_A$, with $t = x_1/x_0$ on $U_0$ and $s = 1/t$ on $U_1$. The sheaf $\Omega_{P/A}$ is free on $U_0$ with the basis $dt$, and on $U_1$ with the basis $ds$. On the intersection $ds = -t^{-2}dt$. The sheaf $\mathcal{O}(-2)$ has the bases $x_0^{-2}$ and $x_1^{-2} = t^{-2}x_0^{-2}$ (@eq:qcoh-twist-basis). So $dt \mapsto x_0^{-2}$ and $ds \mapsto -x_1^{-2}$ give an isomorphism $\Omega_{P/A} \cong \mathcal{O}(-2)$. A differential on the projective line without poles is $0$.

In higher dimension there is no single power of a coordinate. Lift a function from $\mathbb{P}^n$ to the space of the coordinates $x_0, \dots, x_n$. There its differential is $\sum_j (\partial g/\partial x_j)\,dx_j$. It gives $0$ along each line through the origin, because $g$ is constant on such a line (@fig:smo-euler).

::: figure fig:smo-euler {fig=g13-smo-euler width=0.8}
The plane without the origin over the projective line. The lines through the origin are the fibres. The vector $(x_0, x_1)$ at a point is the direction along the fibre, and a differential that comes from $\mathbb{P}^1$ is $0$ on it.
:::

::: theorem thm:smo-euler (Euler sequence) {lean="none: the statement uses the sheaf of differentials of a morphism of schemes, which Mathlib does not have"}
Let $A$ be a ring, $n \ge 0$ and $P = \mathbb{P}^n_A$. There is an exact sequence of $\mathcal{O}_P$-modules
$$ 0 \to \Omega_{P/A} \xrightarrow{\ \theta\ } \mathcal{O}(-1)^{n + 1} \xrightarrow{\ \varphi\ } \mathcal{O} \to 0, \qquad \varphi(g_0, \dots, g_n) = \sum_j x_jg_j, \qquad \theta(dg) = \Bigl(\frac{\partial g}{\partial x_0}, \dots, \frac{\partial g}{\partial x_n}\Bigr) , $$ {#eq:smo-euler}
the **Euler sequence**. On each $U_i = D_+(x_i)$ all three terms are free, and the sequence splits.
:::

::: proof
Let $U_i = \operatorname{Spec} A_i$ with $A_i = A[x_0/x_i, \dots, x_n/x_i]$. The sections of $\mathcal{O}(-1)$ over $U_i$ are $x_i^{-1}A_i$, the elements of degree $-1$ of $A[x_0, \dots, x_n]_{x_i}$. Let $e_0, \dots, e_n$ be the standard basis.

*The kernel of $\varphi$.* The section $x_i^{-1}e_i$ has the image $1$. So $\varphi$ is onto on $U_i$, and it splits. If $\sum_j x_jg_j = 0$, then $g_i = -\sum_{j \neq i} (x_j/x_i)g_j$. So $(g_j) = \sum_{j \neq i} (x_ig_j)v_j$ with
$$ v_j = \frac{1}{x_i}\,e_j - \frac{x_j}{x_i^2}\,e_i . $$ {#eq:smo-euler-basis}
Conversely $\varphi(v_j) = 0$. Hence the $v_j$ with $j \neq i$ are a basis of $(\ker\varphi)(U_i)$ over $A_i$.

*The map $\theta$.* For $g \in A_i$ the derivatives $\partial g/\partial x_j$ in $A[x_0, \dots, x_n]_{x_i}$ have the degree $-1$. A monomial $x_0^{m_0} \cdots x_n^{m_n}$ with integer exponents satisfies $\sum_j x_j\,\partial/\partial x_j(x_0^{m_0} \cdots x_n^{m_n}) = (m_0 + \dots + m_n)\,x_0^{m_0} \cdots x_n^{m_n}$. This is Euler's formula. For $g \in A_i$ it gives $\sum_j x_j\,\partial g/\partial x_j = 0$. So $g \mapsto (\partial g/\partial x_j)_j$ is an $A$-derivation $A_i \to (\ker\varphi)(U_i)$. It gives a linear map $\theta_i$ on $\Omega_{A_i/A}$ with $\theta_i(d(x_j/x_i)) = v_j$. The $d(x_j/x_i)$ with $j \neq i$ are a basis of $\Omega_{A_i/A}$, so $\theta_i$ is an isomorphism onto $(\ker\varphi)(U_i)$.

*Gluing.* On $U_i \cap U_l$ both $\theta_i$ and $\theta_l$ send $dg$ to the vector of the derivatives of $g$. So they agree, and they glue to $\theta$.
:::

For $n = 0$ we have $P = \operatorname{Spec} A$, $\Omega_{P/A} = 0$, and $\varphi$ is the isomorphism $g \mapsto x_0g$. For $n \ge 1$ the sheaf $\mathcal{O}(-1)$ has no sections except $0$ (@thm:qcoh-sections). So $\Gamma(\mathbb{P}^n_A, \Omega_{P/A}) = 0$ for all $n$: no differential except $0$ exists on all of projective space.

::: check chk:smo-sheaf
1. Let $X \to S$ be an open immersion, or a closed immersion. What is $\Omega_{X/S}$?
2. Write $\theta$ for $n = 1$ on $U_0$, and compare it with $\Omega_{P/A} \cong \mathcal{O}(-2)$.
3. Let $X = Y \times_S Z$ with the projections $p$ and $q$. Which map $p^\ast\Omega_{Y/S} \to \Omega_{X/S}$ do you have? Compute the cokernel.
4. Find the conormal sheaf of the closed point $(0, 0)$ in $\mathbb{A}^2_k$, and its dimension.
:::
