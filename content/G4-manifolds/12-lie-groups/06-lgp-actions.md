---
title: Actions and homogeneous spaces
---

The group $SO(3)$ moves the points of $S^2$, and it can move each point to each other point. The rotations that fix the north pole $N = e_3$ are the rotations about the $z$-axis, a copy of $SO(2)$. Rotations $A$ and $B$ move $N$ to the same point exactly when $A^{-1}B$ fixes $N$, that is, when $B \in A \, SO(2)$. So the points of $S^2$ match the cosets of $SO(2)$ in $SO(3)$, as in @thm:erl-homogeneous. This section makes the match smooth.

::: definition def:lgp-smooth-action (Smooth action)
A **smooth action** of a Lie group $G$ on a manifold $M$ is a smooth map $G \times M \to M$, $(g, x) \mapsto g \cdot x$, with $e \cdot x = x$ and $g \cdot (h \cdot x) = (gh) \cdot x$ for all $g, h \in G$ and $x \in M$.
:::

::: lean def:lgp-smooth-action
:::

The orbit $G \cdot x$ and the stabilizer $G_x$ are those of the underlying group action (@def:act-stabilizer), and the action is transitive if there is one orbit. For each $g$ the map $\theta_g(x) = g \cdot x$ is a diffeomorphism with the inverse $\theta_{g^{-1}}$. Some examples:

1. $\mathrm{GL}_n(\mathbb{R})$ acts on $\mathbb{R}^n$ by $A \cdot x = Ax$, with the two orbits $\{0\}$ and $\mathbb{R}^n \setminus \{0\}$. Its subgroup $SO(n)$ acts on each sphere $\lVert x \rVert = r$.
2. The affine group acts on $\mathbb{R}$ by $(a, b) \cdot x = ax + b$. The stabilizer of $0$ is the subgroup $b = 0$, a copy of $\mathbb{R}_{>0}$.
3. The same group acts on the upper half-plane $\{ z \in \mathbb{C} : \operatorname{Im} z > 0 \}$ by $(a, b) \cdot z = az + b$. Each $z = x + iy$ is $(y, x) \cdot i$ for exactly one group element, so the action is transitive with trivial stabilizers, and the orbit map $(a, b) \mapsto (a, b) \cdot i$ identifies the group with the half-plane.
4. A Lie group acts on itself by left translations, and by conjugations $C_g$.
5. $S^1$ acts on $S^3 \subset \mathbb{C}^2$ by $\lambda \cdot (z_1, z_2) = (\lambda z_1, \lambda z_2)$. The orbits are the circles of the Hopf map of @prop:sie-hopf-map, and all stabilizers are trivial.

::: proposition prop:lgp-sphere-quotient (The sphere as a quotient) {lean="none: this library has not stated it yet"}
The map $\pi \colon SO(3) \to S^2$, $\pi(A) = A e_3$, is a surjective submersion, and its fibre through $A$ is the coset $A \, SO(2)$, where $SO(2)$ is the group of rotations about the $z$-axis.
:::

::: proof
The map $\pi$ is the restriction of a linear map, so it is smooth. Each unit vector $u$ is the third column of some $A \in SO(3)$: complete $u$ to an orthonormal basis $(v, w, u)$ and swap $v$ and $w$ if the determinant is $-1$. So $\pi$ is onto. By @prop:lgp-exp-local, $d\pi_I(\hat{\mathbf{w}}) = \hat{\mathbf{w}} e_3 = \mathbf{w} \times e_3$, and as $\mathbf{w}$ runs over $\mathbb{R}^3$ these vectors fill the plane $e_3^{\perp} = T_{e_3} S^2$. So $d\pi_I$ is onto. For $B \in SO(3)$, $\pi \circ L_B = B \circ \pi$, where $B$ acts on $S^2$ as a diffeomorphism. Differentiate at $I$: $d\pi_B \circ d(L_B)_I = B \circ d\pi_I$, which is onto, so $d\pi_B$ is onto. Finally $\pi(A) = \pi(B)$ means $A^{-1} B e_3 = e_3$, which means $A^{-1}B \in SO(2)$ (@lem:smf-axis).
:::

The fibres of $\pi$ are circles, one for each point of $S^2$. A rotation $A$ is a positive orthonormal frame $(Ae_1, Ae_2, Ae_3)$, and $\pi$ sends the frame to its third vector. The fibre over $u$ is the circle of frames at $u$ that differ by a turn about $u$ (@fig:lgp-sphere-quotient). The same map identifies $SO(3)$ with the unit tangent bundle of $S^2$. Indeed $Ae_1$ is a unit vector tangent to $S^2$ at $Ae_3$, and $Ae_2 = Ae_3 \times Ae_1$ is then fixed.

::: figure fig:lgp-sphere-quotient {fig=g4-lgp-sphere-quotient width=1.0}
The submersion $\pi(A) = Ae_3$ from $SO(3)$ onto $S^2$, with a rotation drawn as the frame $(Ae_1, Ae_2, Ae_3)$. (a) Frames over four points: each frame is placed at the point $Ae_3$, which is its image. (b) The fibre over one point $u$, six frames of the coset $A \, SO(2)$ that differ by turns about $u$.
:::

The pattern holds for every transitive action.

::: definition def:lgp-homogeneous-space (Smooth homogeneous space)
A **smooth homogeneous space** of a Lie group $G$ is a manifold $M$ with a transitive smooth action of $G$. It is a homogeneous space in the sense of @def:erl-homogeneous-space with smoothness added.
:::

::: lean def:lgp-homogeneous-space
:::

::: theorem thm:lgp-homogeneous (Homogeneous spaces are quotients) {lean="none: the proof needs the closed subgroup theorem, which Mathlib does not have"}
Let $G$ act smoothly and transitively on $M$, let $x \in M$, and let $H = G_x$.

1. $H$ is a closed subgroup of $G$, so a Lie group.
2. The orbit map $\pi_x \colon G \to M$, $\pi_x(g) = g \cdot x$, is a surjective submersion, and its fibres are the cosets $gH$. So $\dim M = \dim G - \dim H$.
3. A function $f$ on $M$ is smooth exactly when $f \circ \pi_x$ is smooth on $G$.
:::

We give a sketch. Part 1 holds because $H = \pi_x^{-1}(x)$ is closed, and the closed subgroup theorem applies, in its version for any Lie group. For part 2, the fibres are the cosets by @thm:erl-homogeneous. The relation $\pi_x \circ L_g = \theta_g \circ \pi_x$ shows, as in the proof of @prop:lgp-sphere-quotient, that $d\pi_x$ has the same rank $r$ at each point. If $r < \dim M$, the rank theorem (@thm:sie-rank-theorem) shows that $\pi_x$ maps each small open set onto a set of measure zero. Since $G$ is a countable union of such sets, the image would have measure zero, and $\pi_x$ would not be onto. The details are in @lee2013. Part 3 follows from part 2 by @cor:sie-characteristic. So $M$ is the set $G/H$ of @thm:erl-homogeneous, with the smooth structure that makes $G \to G/H$ a submersion.

The theorem rebuilds many manifolds of this volume from groups.

1. $S^n = SO(n+1)/SO(n)$, by the argument of @prop:lgp-sphere-quotient with $e_{n+1}$ for $e_3$. The dimensions agree: $\frac{(n+1)n}{2} - \frac{n(n-1)}{2} = n$.
2. $\mathbb{R}P^n = SO(n+1)/H$, where $SO(n+1)$ acts on the lines through $0$ and $H$ is the stabilizer of the line of $e_{n+1}$. A matrix of $H$ is $\operatorname{diag}(B, \pm 1)$ with $\det B = \pm 1$, so $B \mapsto \operatorname{diag}(B, \det B)$ is an isomorphism $O(n) \cong H$.
3. The Grassmannian $G(k, n)$ of @def:smf-grassmannian is $O(n) / \big( O(k) \times O(n - k) \big)$, where $O(n)$ acts on the $k$-planes in $\mathbb{R}^n$ and the stabilizer of the plane spanned by $e_1, \dots, e_k$ is the block diagonal group. The dimension is $\frac{n(n-1)}{2} - \frac{k(k-1)}{2} - \frac{(n-k)(n-k-1)}{2} = k(n - k)$, as in @prop:smf-grassmannian-dimension.
4. The hyperbolic plane $\mathbf{H}^2$ of @def:hyb-hyperboloid is $O^+(2, 1) / O(2)$. By @lem:hyb-transitive the group $O^+(2, 1)$ acts transitively on the upper sheet, and the stabilizer of $e_3$ is the group of matrices $\operatorname{diag}(Q, 1)$ with $Q \in O(2)$ (@fig:lgp-hyperboloid).

::: figure fig:lgp-hyperboloid {fig=g4-lgp-hyperboloid width=1.0}
The hyperbolic plane as a homogeneous space. (a) The upper sheet of $x^2 + y^2 - z^2 = -1$. The stabilizer $O(2)$ of $e_3$ moves points along the horizontal circles, and the boosts $B_r$ in the $xz$-plane move $e_3$ along a hyperbola. A rotation after a boost reaches each point. (b) The affine group acting on the upper half-plane: the subgroup $b = 0$ moves $i$ up the imaginary axis, and the subgroup $a = 1$ moves points along horizontal lines. The grid shows the images of $i$ under $(a, b)$.
:::

The upper half-plane is also a model of $\mathbf{H}^2$ (@thm:pdh-half-plane-isometries). Example 3 shows that the affine group acts on it transitively with trivial stabilizers. The maps $z \mapsto az + b$ with $a > 0$ are isometries of the half-plane, so the affine group is a $2$-dimensional group of isometries that acts on $\mathbf{H}^2$ like the group acts on itself.

## Fields of an action

A smooth action turns each $v \in \mathfrak{g}$ into a vector field on $M$, the **infinitesimal generator** of $v$:
$$ V_v(x) = \frac{d}{dt} \Big|_{t = 0} \exp(tv) \cdot x . $$ {#eq:lgp-generator}
Its flow is $\theta_t(x) = \exp(tv) \cdot x$, by @thm:lgp-exponential. For $SO(3)$ acting on $\mathbb{R}^3$ and $v = \hat{\mathbf{a}}$, @prop:lgp-rodrigues gives $V_v(\mathbf{x}) = \hat{\mathbf{a}} \mathbf{x} = \mathbf{a} \times \mathbf{x}$, the rotation field $V_{\mathbf{a}}$ of Chapter 5.

Now the sign of @sec:lgp-lie-algebra can be explained. Let a matrix group act on $\mathbb{R}^n$ by $A \cdot x = Ax$, so $V_A(x) = Ax$. With $[X, Y] = DY \, X - DX \, Y$ from @prop:vff-bracket-coordinates,
$$ [V_A, V_B](x) = BAx - ABx = -[A, B] x = -V_{[A, B]}(x) . $$
So $A \mapsto V_A$ reverses the bracket, and $[V_{\mathbf{a}}, V_{\mathbf{b}}] = -V_{\mathbf{a} \times \mathbf{b}}$ is this rule for $SO(3)$. The reason is that the flow $\exp(tA) \cdot x$ multiplies on the left, while a left-invariant field has the flow $g \exp(tA)$, which multiplies on the right (@thm:lgp-exponential). The infinitesimal generators of a left action are the right-invariant fields carried over to $M$, and the right-invariant fields have the opposite bracket. Indeed the inversion $\iota$ has $d\iota_e = -\mathrm{id}$ and carries each left-invariant field $v^L$ to the right-invariant field $-v^R$, so $[v^R, w^R] = -[v, w]^R$ (@exr:lgp-right-invariant). Some books avoid the sign by defining the bracket of $\mathfrak{g}$ from right-invariant fields.

::: check chk:lgp-actions
1. Find the orbits and stabilizers of the action of $SO(2)$ on $\mathbb{R}^2$ by rotations. Which orbits are homogeneous spaces of the form $SO(2)/H$?
2. Show that $SL(2, \mathbb{R})$ acts on the upper half-plane by $z \mapsto \frac{az + b}{cz + d}$ and that the stabilizer of $i$ is $SO(2)$. What is $\dim SL(2, \mathbb{R}) - \dim SO(2)$?
3. Compute the infinitesimal generators of the affine group acting on $\mathbb{R}$ by $x \mapsto ax + b$, for $v_1 = \partial/\partial a$ and $v_2 = \partial/\partial b$ at $(1, 0)$, and their bracket.
:::
