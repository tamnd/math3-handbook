---
title: Homomorphisms and closed subgroups
---

The determinant $\det \colon \mathrm{GL}_n(\mathbb{R}) \to \mathbb{R}^{\times}$ is smooth and multiplicative, and its derivative at $I$ is the trace (@sec:sie-level-sets). The map $e^{i\theta} \mapsto R_\theta$ from $S^1$ onto $SO(2)$ is smooth and multiplicative too. Maps of this kind carry the whole structure of this chapter along, and this section shows how. It then answers a question that @sec:lgp-matrix-groups left open: which subgroups of $\mathrm{GL}_n(\mathbb{R})$ are submanifolds.

::: definition def:lgp-homomorphism (Lie group homomorphism)
A **Lie group homomorphism** is a smooth map $F \colon G \to H$ between Lie groups with $F(gh) = F(g) F(h)$ for all $g, h \in G$. If $F$ is also a diffeomorphism, it is an isomorphism of Lie groups.
:::

::: lean def:lgp-homomorphism
:::

A one-parameter subgroup is a Lie group homomorphism $\mathbb{R} \to G$. The map $\mathbb{R} \to S^1$, $t \mapsto e^{it}$, is a homomorphism onto $S^1$ with kernel $2\pi\mathbb{Z}$. For each $g \in G$ the conjugation $C_g(h) = g h g^{-1}$ is an isomorphism of $G$ onto itself.

::: theorem thm:lgp-homomorphism (Homomorphisms and their derivatives) {lean="none: the statement uses the exponential map of a Lie group, which this library has not defined yet"}
Let $F \colon G \to H$ be a Lie group homomorphism, and let $\varphi = dF_e \colon \mathfrak{g} \to \mathfrak{h}$.

1. $F(\exp v) = \exp\big( \varphi(v) \big)$ for each $v \in \mathfrak{g}$.
2. $\varphi$ is a homomorphism of Lie algebras: $\varphi([v, w]) = [\varphi(v), \varphi(w)]$.
3. If $G$ is connected, $F$ is determined by $\varphi$.
:::

::: proof
1. The curve $t \mapsto F(\exp tv)$ is a one-parameter subgroup of $H$, as a composite of two homomorphisms. Its velocity at $0$ is $dF_e(v) = \varphi(v)$. By @thm:lgp-exponential it is $t \mapsto \exp\big( t\varphi(v) \big)$. Put $t = 1$.
2. Since $F$ is a homomorphism, $F \circ L_g = L_{F(g)} \circ F$. Differentiate at $e$ and apply it to $v$:
$$ dF_g \big( v^L(g) \big) = d(L_{F(g)})_e \, \varphi(v) = \varphi(v)^L\big( F(g) \big) . $$
So $v^L$ is $F$-related to $\varphi(v)^L$, and $w^L$ to $\varphi(w)^L$. By item 4 of @thm:vff-bracket-jacobi, $[v^L, w^L] = [v, w]^L$ is $F$-related to $[\varphi(v)^L, \varphi(w)^L] = [\varphi(v), \varphi(w)]^L$. Evaluate at $e$: $\varphi([v, w]) = [\varphi(v), \varphi(w)]$.
3. Let $F_1$ and $F_2$ be homomorphisms with the same derivative at $e$. By 1 they agree on $\exp(\mathfrak{g})$, and so on the subgroup it generates. That subgroup is $G$ by @lem:lgp-generated.
:::

Part 3 does not say that each Lie algebra homomorphism comes from a group homomorphism. The identity of $\mathbb{R}$ is the derivative of $\mathbb{R} \to S^1$, $t \mapsto e^{it}$, but no homomorphism $S^1 \to \mathbb{R}$ has the identity as its derivative. The image of a compact group in $\mathbb{R}$ would be a compact subgroup, so $\{0\}$. @sec:lgp-su2-so3 meets the same failure in $SO(3)$.

The first consequence is a formula that the homomorphism theorem gives at once.

::: proposition prop:lgp-det-exp (Determinant and trace) {lean="none: Mathlib has the matrix exponential, but not this formula"}
For each $A \in M(n, \mathbb{R})$,
$$ \det e^A = e^{\operatorname{tr} A} . $$ {#eq:lgp-det-exp}
:::

::: proof
The map $\det \colon \mathrm{GL}_n(\mathbb{R}) \to \mathrm{GL}_1(\mathbb{R}) = \mathbb{R}^{\times}$ is a Lie group homomorphism with $d\det_I = \operatorname{tr}$ (@sec:sie-level-sets). The exponential map of $\mathbb{R}^{\times}$ is the ordinary $e^x$, by @prop:lgp-exp-local applied to $1 \times 1$ matrices. Part 1 of @thm:lgp-homomorphism gives $\det e^A = e^{\operatorname{tr} A}$.
:::

For a diagonal $A$ the formula is $\prod e^{a_{ii}} = e^{\sum a_{ii}}$, and for a triangular $A$ the diagonal of $e^A$ is $e^{a_{ii}}$. The proof above needs neither. It shows again that $\exp$ maps the matrices of trace $0$ into $SL(n, \mathbb{R})$, and that $\det e^A > 0$, so that $e^A$ always lies in the identity component of $\mathrm{GL}_n(\mathbb{R})$.

Apply part 1 to the conjugation $C_g$ of a matrix group. Its derivative at $I$ is $X \mapsto gXg^{-1}$, called $\operatorname{Ad}(g)$, and part 1 reads $g e^X g^{-1} = e^{gXg^{-1}}$, which also follows from the series. In $SO(3)$, $\operatorname{Ad}(R) \hat{\mathbf{w}} = R \hat{\mathbf{w}} R^{\mathsf{T}} = \widehat{R\mathbf{w}}$ (@chk:lgp-closed-subgroups). So $R \, R(\mathbf{n}, \theta) R^{\mathsf{T}} = R(R\mathbf{n}, \theta)$: conjugating a rotation moves its axis and keeps its angle.

## The closed subgroup theorem

Each matrix group in @prop:lgp-dimensions is a closed subset of $\mathrm{GL}_n(\mathbb{R})$, cut out by equations, and each one is a submanifold. The next theorem says that the first property gives the second for free, with no equations to differentiate. It is due to von Neumann for matrix groups [@vonneumann1929] and to Cartan in general [@cartan1930].

::: theorem thm:lgp-closed-subgroup (Closed subgroups of matrix groups) {lean="none: Mathlib has no closed subgroup theorem"}
Let $H$ be a subgroup of $\mathrm{GL}_n(\mathbb{R})$ that is a closed subset. Then $H$ is an embedded submanifold, so a matrix Lie group, and its Lie algebra is
$$ \mathfrak{h} = \{ X \in M(n, \mathbb{R}) : e^{tX} \in H \text{ for all } t \in \mathbb{R} \} . $$ {#eq:lgp-closed-algebra}
:::

The statement is called the **closed subgroup theorem**. Its version for a closed subgroup of any Lie group has the same proof, with the exponential map of @def:lgp-exponential in place of $e^X$. In the proof $\lVert \cdot \rVert$ is a norm on $M(n, \mathbb{R})$, and $\log$ is the inverse of $\exp$ near $I$ in $\mathrm{GL}_n(\mathbb{R})$ from @prop:lgp-exp-local.

::: proof
*Step 1: $\mathfrak{h}$ is a Lie subalgebra of $M(n, \mathbb{R})$.* If $X \in \mathfrak{h}$, then $sX \in \mathfrak{h}$ for each $s$. Let $X, Y \in \mathfrak{h}$. For large $k$,
$$ e^{X/k} e^{Y/k} = \Big( I + \frac{X}{k} + O(k^{-2}) \Big) \Big( I + \frac{Y}{k} + O(k^{-2}) \Big) = I + \frac{X + Y}{k} + O(k^{-2}) , $$
which lies in the domain of $\log$, and $\log(e^{X/k} e^{Y/k}) = (X + Y)/k + O(k^{-2})$. So
$$ \big( e^{X/k} e^{Y/k} \big)^k = \exp\big( k \log(e^{X/k} e^{Y/k}) \big) = \exp\big( X + Y + O(k^{-1}) \big) \longrightarrow e^{X + Y} . $$ {#eq:lgp-lie-product}
The left side is in $H$ for each $k$, and $H$ is closed, so $e^{X + Y} \in H$. The same with $tX$ and $tY$ gives $X + Y \in \mathfrak{h}$. So $\mathfrak{h}$ is a linear subspace, and a closed subset of $M(n, \mathbb{R})$. For the bracket, $e^{tX} e^{sY} e^{-tX} = e^{s \, e^{tX} Y e^{-tX}}$ lies in $H$ for all $s$, so $e^{tX} Y e^{-tX} \in \mathfrak{h}$. Then the difference quotients $\frac{1}{t}\big( e^{tX} Y e^{-tX} - Y \big)$ lie in $\mathfrak{h}$, and so does their limit $XY - YX$ as $t \to 0$.

*Step 2: small exponentials off $\mathfrak{h}$ miss $H$.* Choose a complement $\mathfrak{m}$ with $M(n, \mathbb{R}) = \mathfrak{h} \oplus \mathfrak{m}$. We claim that some $\varepsilon > 0$ has $e^Y \notin H$ for $Y \in \mathfrak{m}$ with $0 < \lVert Y \rVert < \varepsilon$. If not, there are $Y_k \in \mathfrak{m}$, $Y_k \ne 0$, $Y_k \to 0$ and $e^{Y_k} \in H$. Pass to a subsequence with $Y_k / \lVert Y_k \rVert \to Y$, so $Y \in \mathfrak{m}$ and $\lVert Y \rVert = 1$. Fix $t$ and let $m_k$ be the integer part of $t / \lVert Y_k \rVert$. Then $e^{m_k Y_k} = (e^{Y_k})^{m_k} \in H$, and $m_k Y_k \to tY$, since $\big| m_k \lVert Y_k \rVert - t \big| \le \lVert Y_k \rVert$. As $H$ is closed, $e^{tY} \in H$. This holds for each $t$, so $Y \in \mathfrak{h} \cap \mathfrak{m} = \{0\}$, against $\lVert Y \rVert = 1$.

*Step 3: a slice chart.* Let $\Phi \colon \mathfrak{h} \times \mathfrak{m} \to \mathrm{GL}_n(\mathbb{R})$, $\Phi(X, Y) = e^X e^Y$. Its derivative at $(0, 0)$ is $(X, Y) \mapsto X + Y$, an isomorphism onto $M(n, \mathbb{R})$. By the inverse function theorem $\Phi$ maps a neighbourhood $U_{\mathfrak{h}} \times U_{\mathfrak{m}}$ of $(0, 0)$ diffeomorphically onto an open $W \ni I$, and we take $U_{\mathfrak{m}}$ inside the ball of radius $\varepsilon$ of Step 2. Let $g = e^X e^Y \in W$ with $X \in U_{\mathfrak{h}}$, $Y \in U_{\mathfrak{m}}$. If $g \in H$, then $e^Y = e^{-X} g \in H$, so $Y = 0$ by Step 2. Conversely $e^X \in H$. So
$$ H \cap W = \Phi(U_{\mathfrak{h}} \times \{0\}) . $$
With bases of $\mathfrak{h}$ and $\mathfrak{m}$, $\Phi^{-1}$ is a slice chart for $H$ at $I$ (@def:sie-slice-chart). At $h \in H$, the left translation $L_h$ is a diffeomorphism of $\mathrm{GL}_n(\mathbb{R})$ that maps $H$ onto $H$, so $L_h \circ \Phi$ gives a slice chart at $h$. By @thm:sie-slice-chart, $H$ is an embedded submanifold, and its tangent space at $I$ is the image of $d\Phi_{(0, 0)}$ on $\mathfrak{h} \times \{0\}$, which is $\mathfrak{h}$.
:::

The limit @eq:lgp-lie-product is the **Lie product formula**. It says that a flow along $X + Y$ is the limit of short alternating flows along $X$ and $Y$, the same idea as the square of flows in @prop:vff-bracket-gap.

Some consequences are worth stating. The centre of $SU(2)$, the stabilizer of a vector under $SO(3)$, and the group of matrices that commute with a given matrix are all closed subgroups, and so all are Lie groups.

Closedness cannot be dropped. In the torus $T^2 = S^1 \times S^1$, viewed as the diagonal matrices $\operatorname{diag}(e^{it}, e^{is})$ in $\mathrm{GL}_2(\mathbb{C})$, the set $\{ (e^{it}, e^{i\sqrt{2}t}) : t \in \mathbb{R} \}$ is a subgroup. It is the dense line of @prop:sie-dense-line, an immersed submanifold that is not embedded. Its closure is all of $T^2$, a closed subgroup of larger dimension. The line of slope $2/3$, by contrast, closes up into a circle (@fig:lgp-dense-subgroup).

::: figure fig:lgp-dense-subgroup {fig=g4-lgp-dense-subgroup width=1.0}
Two one-parameter subgroups of the torus $T^2$. (a) The slope $2/3$: the curve $(e^{3it}, e^{2it})$ closes up after $t = 2\pi$, a closed subgroup, so a circle embedded in $T^2$. (b) The slope $\sqrt{2}$: the curve $(e^{it}, e^{i\sqrt{2}t})$ for $0 \le t \le 40$ never closes, and in the end it comes near each point of $T^2$.
:::

## Subgroups from subalgebras

A closed subgroup has a Lie subalgebra, and @thm:lgp-homomorphism part 2 says that the inclusion carries brackets to brackets. The converse goes through the Frobenius theorem of Chapter 11, which predicted it.

::: proposition prop:lgp-subalgebra (Subalgebras give subgroups) {lean="none: the proof needs the Frobenius theorem, which Mathlib does not have"}
Let $G$ be a Lie group and let $\mathfrak{h} \subseteq \mathfrak{g}$ be a Lie subalgebra. Then the leaf through $e$ of the distribution $D_g = \{ v^L(g) : v \in \mathfrak{h} \}$ is a subgroup $H$, and an immersed submanifold that is a Lie group with Lie algebra $\mathfrak{h}$.
:::

We give a sketch. The distribution $D$ is spanned by the fields $v^L$ for $v$ in a basis of $\mathfrak{h}$, and $[v^L, w^L] = [v, w]^L$ with $[v, w] \in \mathfrak{h}$, so $D$ is involutive. @thm:frb-global-frobenius gives the leaves. Each $L_g$ maps $D$ to itself, so it maps leaves to leaves. For $h \in H$, $L_{h^{-1}}$ maps the leaf $H$ to a leaf through $h^{-1}h = e$, which is $H$ again. So $h^{-1}H = H$ for each $h \in H$, and $H$ is a subgroup. The smoothness of the group operations on the leaf needs a property of leaves that Chapter 11 did not prove [@lee2013]. In $T^2$ with $\mathfrak{h}$ spanned by $(1, \sqrt{2})$, the leaves are the lines of @prop:frb-kronecker-leaves, and $H$ is the dense line.

::: check chk:lgp-closed-subgroups
1. Show $R \hat{\mathbf{w}} R^{\mathsf{T}} = \widehat{R\mathbf{w}}$ for $R \in SO(3)$, from $R(\mathbf{a} \times \mathbf{b}) = R\mathbf{a} \times R\mathbf{b}$.
2. Use @eq:lgp-closed-algebra to find the Lie algebra of the closed subgroup of $\mathrm{GL}_2(\mathbb{R})$ of the upper triangular matrices with $1$ on the diagonal.
3. Is $e^{i\theta} \mapsto R_{2\theta}$ a Lie group homomorphism from $S^1$ to $SO(2)$? What is its derivative at $1$, and what is its kernel?
:::
