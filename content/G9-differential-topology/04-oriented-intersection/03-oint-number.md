---
title: The number
---

Now we count points with their signs. The proofs follow Chapter 3, and @eq:oint-sum-zero replaces the even number of end points.

## The definition

::: definition def:oint-intersection-number (Oriented intersection number) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $X$ be a compact oriented manifold and $N$ a manifold, both without boundary. Let $Z \subseteq N$ be a submanifold without boundary that is a closed subset of $N$, with an oriented normal bundle, and let $\dim X + \dim Z = \dim N$. Let $f \colon X \to N$ be continuous. Choose a smooth map $g$ that is homotopic to $f$ and transverse to $Z$. The **oriented intersection number** of $f$ and $Z$ is
$$ I(f, Z) = \sum_{x \in g^{-1}(Z)} \operatorname{sign}(x) \in \mathbb{Z} , $$ {#eq:oint-number}
where $\operatorname{sign}(x)$ is the preimage orientation of the point $x$. For a compact oriented submanifold $S \subseteq N$ with $\dim S + \dim Z = \dim N$ and its inclusion $i$, we write $S \cdot Z = I(i, Z)$.
:::

Such a $g$ exists, and $g^{-1}(Z)$ is a finite set, for the reasons given after @def:mint-intersection-number. If it is empty, the sum is $0$. Modulo $2$ the signs disappear, so $I(f, Z) \equiv I_2(f, Z)$. A new orientation of $X$ changes the sign of the number, and so does a new orientation of the normal bundle.

*What must be oriented?* The definition needs $X$ and the normal bundle of $Z$, and no orientation of $N$. In most cases $N$ and $Z$ are oriented. Then the normal bundle has the orientation of @def:oint-preimage-orientation, and the sign is the one of @eq:oint-sign.

::: theorem thm:oint-homotopy (The number is a homotopy invariant) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $X$, $N$ and $Z$ be as in @def:oint-intersection-number.

1. If $g_0, g_1 \colon X \to N$ are smooth, homotopic and transverse to $Z$, then the sums @eq:oint-number for $g_0$ and $g_1$ are equal.
2. So $I(f, Z)$ is well defined, and homotopic continuous maps have the same number.
:::

::: proof
The proof of @thm:mint-homotopy gives a smooth map $H \colon [0, 1] \times X \to N$ with $H \pitchfork Z$ that equals $g_0$ on $\{0\} \times X$ and $g_1$ on $\{1\} \times X$. The set $W = H^{-1}(Z)$ is a compact manifold of dimension $1$, and by @def:oint-preimage-orientation it is oriented. As an oriented boundary, $\partial([0, 1] \times X) = \{1\} \times X - \{0\} \times X$. So by @lem:oint-boundary-sign and @eq:oint-sum-zero
$$ 0 = \sum_{x \in (\partial H)^{-1}(Z)} \operatorname{sign}(x) = \sum_{x \in g_1^{-1}(Z)} \operatorname{sign}(x) - \sum_{x \in g_0^{-1}(Z)} \operatorname{sign}(x) . $$
Part 2 follows as in Chapter 3: two maps that the definition allows for $f$ are homotopic.
:::

@fig:oint-cancel shows the curve $W$. An arc from one side to the other joins two points of the same sign. An arc that returns to its side joins two points of opposite signs. So points can only cancel in pairs $+1$, $-1$.

::: figure fig:oint-cancel {fig=g9-oint-cancel width=0.85}
The curve $W = H^{-1}(Z)$ in $[0, 1] \times X$, where $X$ is an arc of a circle and $Z$ has codimension $1$. It is directed such that the normal vector, which points up at a point $+1$ and down at a point $-1$, and the direction of $W$ form a positive basis. The points $+1$ and $-1$ of the lower arc cancel.
:::

::: theorem thm:oint-boundary (Maps that extend) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $V$ be a compact oriented manifold with boundary $X = \partial V$, which has the boundary orientation. Let $N$ and $Z$ be as in @def:oint-intersection-number. If $f \colon X \to N$ extends to a continuous map $F \colon V \to N$, then $I(f, Z) = 0$.
:::

::: proof
As in the proof of @thm:mint-boundary, $F$ is homotopic to a smooth $H \colon V \to N$ with $H \pitchfork Z$ and $\partial H \pitchfork Z$, and $\partial H$ is homotopic to $f$. The set $H^{-1}(Z)$ is a compact oriented manifold of dimension $1$. By @lem:oint-boundary-sign and @eq:oint-sum-zero the signs of the points of $(\partial H)^{-1}(Z)$ have the sum $0$.
:::

::: example ex:oint-torus (Straight curves on the torus)
Let $f$ be a loop of the class $(a, b)$ on $T^2 = \mathbb{R}^2/\mathbb{Z}^2$, and $Z_{(c, d)}$ the image of the line through $\mathbf{0}$ and $(c, d)$ with this direction, as in @ex:mint-torus. For $ad - bc \neq 0$ the straight loop has $|ad - bc|$ crossings with $Z_{(c, d)}$. At each of them the sign is that of $\det \begin{pmatrix} a & c \\ b & d \end{pmatrix}$. If $ad - bc = 0$, a translate of the loop misses $Z_{(c, d)}$. So
$$ I(f, Z_{(c, d)}) = ad - bc . $$ {#eq:oint-torus}
The bent parallel of @fig:oint-opening (b) has the class $(1, 0)$, and the meridian has the class $(0, 1)$. The number is $1$, as we counted.
:::

## Two maps and the exchange of the factors

We often want to exchange the two objects that meet. The rule needs one line for subspaces: $B \oplus A = (-1)^{ab} A \oplus B$. For homotopy classes of maps we pass to the diagonal, as in Chapter 3. The diagonal $\Delta \subset N \times N$ has the orientation of $N$ by $z \mapsto (z, z)$.

::: proposition prop:oint-symmetry (Two maps, and the exchange) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $X$ and $Y$ be compact and $N$ a manifold, all oriented and without boundary, with $\dim X = p$, $\dim Y = q$ and $p + q = \dim N = n$. For continuous maps $f \colon X \to N$ and $g \colon Y \to N$ let
$$ I(f, g) = (-1)^{q} \, I(f \times g, \Delta) . $$ {#eq:oint-two-maps}

1. The number depends only on the homotopy classes of $f$ and $g$. If $f$ and $g$ are smooth and $f \times g \pitchfork \Delta$, it is the sum over the pairs $(x, y)$ with $f(x) = g(y) = z$ of the sign of $df_x(T_xX) \oplus dg_y(T_yY)$ in $T_zN$.
2. $I(g, f) = (-1)^{pq} I(f, g)$.
3. If $g$ is the inclusion of a compact oriented submanifold $Z$, then $I(f, g) = I(f, Z)$. So $Z \cdot S = (-1)^{pq} S \cdot Z$ for compact oriented submanifolds of the dimensions $p$ and $q$.
4. If $S$ is a compact oriented submanifold of odd dimension $p$ and $n = 2p$, then $S \cdot S = 0$.
:::

::: proof
1. The first claim is @thm:oint-homotopy. Let $A$ and $B$ be the matrices of $df_x$ and $dg_y$ in positive bases. By @eq:oint-sign the sign of $(x, y)$ in $I(f \times g, \Delta)$ is that of the determinant of the matrix with the columns $(A, \mathbf{0})$, $(\mathbf{0}, B)$ and $(I, I)$. Subtract the lower $n$ rows from the upper ones:
$$ \det \begin{pmatrix} A & 0 & I \\ 0 & B & I \end{pmatrix} = \det \begin{pmatrix} A & -B & 0 \\ 0 & B & I \end{pmatrix} = \det \begin{pmatrix} A & -B \end{pmatrix} = (-1)^q \det \begin{pmatrix} A & B \end{pmatrix} . $$ {#eq:oint-diagonal-det}
The factor $(-1)^q$ in the definition cancels this sign.

2. Let $\tau(u, v) = (v, u)$ on $N \times N$ and $\sigma(x, y) = (y, x)$ on $X \times Y$. Then $\tau \circ (f \times g) = (g \times f) \circ \sigma$. The map $\tau$ is the identity on $\Delta$, and it multiplies the orientation of $N \times N$ by $(-1)^{n^2} = (-1)^n$. So it multiplies the orientation of the normal bundle of $\Delta$ by $(-1)^n$, and $I(\tau \circ (f \times g), \Delta) = (-1)^n I(f \times g, \Delta)$. The map $\sigma$ multiplies orientations by $(-1)^{pq}$, so $I((g \times f) \circ \sigma, \Delta) = (-1)^{pq} I(g \times f, \Delta)$. Together
$$ I(g, f) = (-1)^p I(g \times f, \Delta) = (-1)^{p + pq + n} I(f \times g, \Delta) = (-1)^{p + q + n + pq} I(f, g) , $$
and $p + q + n = 2n$ is even.

3. Make $f$ transverse to $Z$. By the proof of @prop:mint-symmetry $f \times g$ is transverse to $\Delta$, and the points $(x, z)$ correspond to the points of $f^{-1}(Z)$. By part 1 and @eq:oint-sign the signs agree too. The second claim is part 2 for the two inclusions.

4. By part 2 the number $S \cdot S = I(i, i)$ is equal to $(-1)^{p^2} S \cdot S = - S \cdot S$.
:::

The number $S \cdot S$ is the self-intersection of $S$. To compute it, move one copy of $S$ until it is transverse to the other one. Part 4 needs all its hypotheses. A closed curve in an oriented surface has $C \cdot C = 0$. The core of a Möbius band has the number $1$ modulo $2$ by @prop:mint-one-sided, and there the integer is not defined. In dimension $4$ the self-intersection of a surface can be any integer.

::: example ex:oint-projective-plane (Lines and conics in the complex projective plane)
Complex vector spaces have a natural orientation: for a basis $v_1, \dots, v_m$ over $\mathbb{C}$ the basis $v_1, iv_1, \dots, v_m, iv_m$ is positive. A complex change of basis $A$ has the real determinant $|\det A|^2 > 0$, so this does not depend on the basis. If $A \oplus B$ is a sum of complex subspaces, then the orientations fit. So *transverse complex submanifolds of complementary dimensions meet with the sign $+1$ at each point*.

In $\mathbb{C}P^2$ let $L$ be the line $y = 0$ and $L'$ the line $x = 0$, in the coordinates $[x, y, z]$. They meet in $[0, 0, 1]$ only, and they are transverse there. The group $\mathrm{GL}(3, \mathbb{C})$ is path-connected, so the inclusion of $L$ is homotopic to a map with the image $L'$. Hence $L \cdot L = L \cdot L' = 1$. Let $C$ be the conic $xz = y^2$. It is a smooth curve: near $z \neq 0$ it is the graph $x = y^2$ for $z = 1$, and near $x \neq 0$ the graph $z = y^2$. It meets $L$ in $[1, 0, 0]$ and $[0, 0, 1]$. The tangents there are the lines $z = 0$ and $x = 0$, which are not $L$. So $C \cdot L = 2$.
:::

## The degree as an intersection number

Let $X$ be compact and oriented without boundary, and let $N$ be connected and oriented, with $\dim X = \dim N = n$. For $y \in N$ with the sign $+1$ we have the number $I(f, \{y\})$. It is the sum of the signs of $\det df_x$ over the points $x$ with $f(x) = y$, if $f$ is smooth with the regular value $y$. By part 3 of @prop:oint-symmetry it is $I(f, c_y)$ for the map $c_y$ from one point to $y$. A path in $N$ from $y$ to $y'$ is a homotopy from $c_y$ to $c_{y'}$, so the number does not depend on $y$. We call it the [[degree-of-smooth-map|degree]] $\deg f$. The next lemma says that this is the degree that we know from G4 and from G5.

::: lemma lem:oint-degree-homology (Three definitions of the degree) {lean="none: Mathlib has no degree of maps between manifolds"}
Let $M$ and $N$ be compact connected oriented manifolds without boundary of dimension $n \geq 1$, and let $f \colon M \to N$ be continuous.

1. If $f$ is smooth, then $\deg f$ is the degree of @def:drc-degree, so $\int_M f^* \omega = \deg f \int_N \omega$ for all $n$-forms $\omega$ on $N$.
2. In $H_n(N)$ we have $f_*[M] = \deg f \cdot [N]$, for the fundamental classes of the orientations.
:::

::: proof
1. By @thm:pou-sard there is a regular value $y$. By @prop:drc-degree-count the degree of G4 is the sum of the signs of $\det df_x$ over $f^{-1}(y)$, and this is $I(f, \{y\})$.

2. Both sides depend only on the homotopy class of $f$, so let $f$ be smooth, with a regular value $y$ and $f^{-1}(y) = \{x_1, \dots, x_r\}$. Choose disjoint open balls $B_i$ around the $x_i$ that $f$ maps diffeomorphically onto open sets. As in the proof of @lem:cell-local-sum for spheres, $H_n(M, M \setminus f^{-1}(y))$ is the direct sum of the groups $H_n(M \mid x_i)$, and $[M]$ goes to the sum of the local orientations $\mu_{x_i}$, which positive charts give. In charts $f$ is homotopic to the linear map $df_{x_i}$ near $x_i$, by $f(t\mathbf{x})/t$, with no other zero on the way. A linear isomorphism $A$ acts on $H_n(\mathbb{R}^n \mid \mathbf{0})$ by the sign of $\det A$: the group $GL_n(\mathbb{R})$ has two path components, and a reflection acts by $-1$ (@thm:cell-degree-properties). So $f_*$ sends $\mu_{x_i}$ to $\operatorname{sign}(\det df_{x_i}) \, \mu_y$. Hence $f_*[M]$ goes to $\deg f \cdot \mu_y$ in $H_n(N \mid y) \cong \mathbb{Z}$, and $[N]$ goes to $\mu_y$. By @thm:pdual-fundamental-class the group $H_n(N)$ is generated by $[N]$, so the claim follows.
:::

So $\deg(g \circ f) = \deg g \cdot \deg f$, and the identity has degree $1$. If $N$ is connected but not orientable, we can still orient $T_yN$ at one point and count. The number is then $0$. Take a loop from $y$ to $y$ that reverses the orientation. The diffeomorphisms $\phi_t$ in the proof of @lem:oint-move-points can carry $y$ and the orientation of $T_yN$ along this loop. The maps $f$ and $\phi_1 \circ f$ are homotopic, so they have the same count at $y$. But the signs of $\phi_1 \circ f$ are opposite to those of $f$, so the count is also its own negative. For the projection $S^2 \to \mathbb{R}P^2$ the two preimages of a point are antipodal, and they have opposite signs, since the antipodal map of $S^2$ has degree $-1$.

## The degree of a direction

For the rest of the chapter we need the degree of the direction of a map to $\mathbb{R}^{n+1}$. The case $n = 0$ is allowed. The sphere $S^0 = \{1, -1\}$ is not connected. We define the degree of a map from a finite set of signed points to $S^0$ as the sum of the signs of the points that go to $1$.

::: lemma lem:oint-direction (The degree on the boundary) {lean="none: Mathlib has no degree of maps between manifolds"}
Let $W$ be a compact oriented manifold of dimension $n + 1 \geq 1$ with boundary. Let $F \colon W \to \mathbb{R}^{n+1}$ be continuous, with no zero on $\partial W$ and with finitely many zeros $p_1, \dots, p_r$. Let $B_1, \dots, B_r$ be disjoint closed balls in charts, with $p_i$ inside $B_i$ and $B_i$ inside $W \setminus \partial W$. Let $u = F/|F|$.

1. $\deg \bigl( u|_{\partial W} \bigr) = \sum_i \deg \bigl( u|_{\partial B_i} \bigr)$, where $\partial W$ and $\partial B_i$ are oriented as boundaries.
2. If $F$ is smooth near $p_i$ and $dF_{p_i}$ is invertible, then $\deg(u|_{\partial B_i})$ is the sign of $\det dF_{p_i}$ in a positive basis of $T_{p_i}W$.
:::

::: proof
1. Take the interiors of the balls out of $W$. The rest $W'$ is a compact oriented manifold, and its oriented boundary is $\partial W - \partial B_1 - \dots - \partial B_r$. The map $u$ is defined on $W'$. By @thm:oint-boundary for $Z = \{y\}$ in $S^n$, the number of $u|_{\partial W'}$ and $y$ is $0$. For $n = 0$ take $y = 1$.

2. By part 1 for the manifold $B_i$, we may take a small round ball around $p_i = \mathbf{0}$ in a positive chart. Let $A = dF_{\mathbf{0}}$, and let $c > 0$ be the minimum of $|A\mathbf{v}|$ for $|\mathbf{v}| = 1$. For small $\mathbf{x} \neq \mathbf{0}$ we have $|F(\mathbf{x}) - A\mathbf{x}| < c|\mathbf{x}|$, so $(1 - t) F(\mathbf{x}) + tA\mathbf{x}$ is not $\mathbf{0}$ for $t \in [0, 1]$. So $u$ is homotopic to $A\mathbf{x}/|A\mathbf{x}|$ on a small sphere. The group of matrices with positive determinant is path-connected. So we may replace $A$ by $I$ if $\det A > 0$, and by the diagonal matrix $R$ with the entries $-1, 1, \dots, 1$ if $\det A < 0$. The identity of $S^n$ has degree $1$, and $R$ has degree $-1$: over the point $\mathbf{e}_{n+1}$, or $1$ for $n = 0$, there is one point, and it has the sign $-1$.
:::

::: check chk:oint-number
1. A map $f \colon S^2 \to S^2$ has a regular value with three preimages. Which degrees are possible?
2. Two oriented surfaces $S$ and $T$ in an oriented manifold of dimension $4$ are transverse. How are $S \cdot T$ and $T \cdot S$ related? And for two curves in an oriented surface?
3. Let $W$ be a disc with two holes, and let $u \colon \partial W \to S^1$ have the degree $2$ on the outer circle. The two inner circles run counterclockwise too, with the degrees $5$ and $d$. For which $d$ can $u$ extend to $W$?
:::
