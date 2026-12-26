---
title: What the topology must allow
---

Each manifold has a metric. Not each manifold has a symplectic form. The dimension must be even, and there must be an orientation. On a closed manifold there is one more condition, and it comes from the theorem of Stokes.

## The powers of the class

::: theorem thm:darb-cohomology (The powers of the class of the form) {lean="none: the statement uses de Rham cohomology of manifolds, which Mathlib does not have"}
Let $(M, \omega)$ be a closed symplectic manifold of dimension $2n$. Then $\omega^k$ is not exact for $k = 0, 1, \dots, n$. So $[\omega]^k \ne 0$ in $H^{2k}(M)$, and $b_{2k}(M) \ge 1$.
:::

::: proof
For $k = 0$ the form $\omega^0$ is the constant function $1$, which is not $0$ because $M$ is not empty. Let $1 \le k \le n$ and suppose that $\omega^k = d\beta$. Since $d\omega = 0$,
$$ d(\beta \wedge \omega^{n-k}) = d\beta \wedge \omega^{n-k} = \omega^n . $$
So $\int_M \omega^n = 0$ by @prop:stk-exact-zero. But $\omega^n$ is a positive volume form for the orientation that it defines, so its integral is positive (@thm:stk-integral-well-defined). This is a contradiction.
:::

::: corollary cor:darb-no-sphere (Manifolds without a symplectic form) {lean="none: the statement uses symplectic forms on manifolds, which Mathlib does not have"}
1. The symplectic form of a closed manifold of positive dimension is never exact.
2. The sphere $S^{2n}$ has a symplectic form only for $n = 1$, when $n \ge 1$.
3. The product $S^1 \times S^3$ has no symplectic form.
4. An exact symplectic manifold, such as $\mathbb{R}^{2n}$ or $T^*Q$, contains no closed symplectic submanifold of positive dimension.
:::

::: proof
Part 1 is the case $k = 1$ of @thm:darb-cohomology. For part 2, the area form of $S^2$ is symplectic, and $H^2(S^{2n}) = 0$ for $n \ge 2$ by @thm:drc-spheres. For part 3, write $S^1 = I \cup I'$ with two open arcs whose intersection consists of two arcs. Let $U = I \times S^3$ and $V = I' \times S^3$. The sets $U$ and $V$ are homotopy equivalent to $S^3$, and $U \cap V$ is homotopy equivalent to two copies of $S^3$. The sequence of @thm:drc-mayer-vietoris contains
$$ H^1(U \cap V) \to H^2(S^1 \times S^3) \to H^2(U) \oplus H^2(V) . $$
The outer groups are $0$ by @thm:drc-spheres and @thm:drc-homotopy-invariance, so the group in the middle is $0$. For part 4, the restriction of $d\beta$ to a submanifold is again exact, and part 1 applies.
:::

::: example ex:darb-s2xs2 (Two spheres)
Let $\sigma$ be the area form of the unit sphere, and let $A$ and $B$ be the classes of $\frac{1}{4\pi}\pi_1^*\sigma$ and $\frac{1}{4\pi}\pi_2^*\sigma$ on $M = S^2 \times S^2$. We claim that $A$ and $B$ are a basis of $H^2(M)$. They are independent: on $S^2 \times \{ y \}$ the integrals of $A$ and $B$ are $1$ and $0$, and on $\{ x \} \times S^2$ they are $0$ and $1$.

It remains to show $b_2(M) \le 2$. Cover the first factor by two open discs whose intersection is a ring. This gives $U$ and $V$, both homotopy equivalent to $S^2$, and $U \cap V$ is homotopy equivalent to $S^1 \times S^2$. By the Mayer-Vietoris sequence, $b_2(M)$ is at most $b_1(S^1 \times S^2)$ plus the dimension of the kernel of $H^2(U) \oplus H^2(V) \to H^2(U \cap V)$. The kernel has dimension $1$, because $\sigma$ has a nonzero integral on a sphere in $U \cap V$. The same sequence for two arcs of $S^1$ gives $b_1(S^1 \times S^2) = 1$, because $H^1(S^2) = 0$ and the spaces are connected except the intersection, which has two parts. So $b_2(M) = 2$.

Since $\sigma \wedge \sigma = 0$, we have $A^2 = B^2 = 0$, and
$$ (xA + yB)^2 = 2xy\,AB , \quad \int_M AB = 1 . $$
So the classes with the square $0$ are the multiples of $A$ and the multiples of $B$. The form $\frac{1}{4\pi}(a\sigma \oplus b\sigma)$ has the class $aA + bB$. The two factors have the areas $a$ and $b$, and for $a, b > 0$ the form is symplectic. Its volume $\int \omega^2/2$ is $ab$. In @exr:darb-s2xs2-areas the two lines of classes with the square $0$ show that $a$ and $b$ are invariants, up to the order. So for equal volumes the forms can still be different.
:::

The condition of the theorem is not sufficient. Let $M$ be the connected sum of three copies of $\mathbb{C}P^2$. It is a closed $4$-manifold with a class $a$ with $a^2 > 0$. It has no symplectic form. This fact is stated here and not proved. Taubes showed it with the equations of Seiberg and Witten [@taubes1994], and [@cannasdasilva2001, Lecture 17] gives the context. The methods of this chapter are not enough for it.

Without compactness there is no such condition on the class: the form of $\mathbb{R}^{2n}$ is exact.

## The manifold of Kodaira and Thurston

A complex submanifold of $\mathbb{C}P^n$ has a symplectic form, and its topology is special. A closed symplectic manifold can be of another kind. The first example is a quotient of $\mathbb{R}^4$.

Use the coordinates $(x, y, z, t)$ on $\mathbb{R}^4$. For integers $a, b, c, d$ let
$$ \gamma_{a,b,c,d}(x, y, z, t) = (x + a,\; y + b,\; z + ay + c,\; t + d) . $$ {#eq:darb-kt-group}
Two such maps compose by the rule
$$ \gamma_{a',b',c',d'} \circ \gamma_{a,b,c,d} = \gamma_{a+a',\, b+b',\, c+c'+a'b,\, d+d'} . $$ {#eq:darb-kt-product}
So these maps form a group $\Gamma$. It is not commutative: $\gamma_{1,0,0,0} \circ \gamma_{0,1,0,0} = \gamma_{1,1,1,0}$, and the other order gives $\gamma_{1,1,0,0}$. The quotient $M_{\mathrm{KT}} = \mathbb{R}^4/\Gamma$ is the **Kodaira-Thurston manifold**.

::: proposition prop:darb-kodaira-thurston (The Kodaira-Thurston manifold) {lean="none: Mathlib has no symplectic manifolds and no de Rham cohomology"}
$M_{\mathrm{KT}}$ is a closed connected manifold of dimension $4$. The forms
$$ e_1 = dt , \quad e_2 = dx , \quad e_3 = dy , \quad e_4 = dz - x\,dy $$ {#eq:darb-kt-forms}
of $\mathbb{R}^4$ come from forms on $M_{\mathrm{KT}}$, and $de_4 = -e_2 \wedge e_3$. The form $\omega = e_1 \wedge e_2 + e_3 \wedge e_4$ is symplectic. The first Betti number of $M_{\mathrm{KT}}$ is $3$.
:::

::: proof
*The quotient.* Let $p \in \mathbb{R}^4$, and let $W$ be the open cube with the center $p$ and the sides $\frac12$. If $\gamma_{a,b,c,d}(W)$ meets $W$, then the integers $a$, $b$ and $d$ are $0$. Then $\gamma_{0,0,c,0}$ is the shift by $c$ in $z$, so $c = 0$. Hence the projection $\pi \colon \mathbb{R}^4 \to M_{\mathrm{KT}}$ is one to one on $W$. The inverse maps of these projections are charts of $M_{\mathrm{KT}}$, and the changes of charts are elements of $\Gamma$ locally. We check the last condition of @thm:smf-chart-lemma. Let $p$ and $p'$ lie in different orbits, and let $K$ be a closed ball that contains both in its interior. If $\gamma(K)$ meets $K$, then $a$, $b$ and $d$ are bounded, and then $c$ is bounded too. So this happens for finitely many $\gamma$ only. For each of them $\gamma(p) \ne p'$, so small cubes around $p$ and $p'$ have disjoint orbits. Hence $M_{\mathrm{KT}}$ is a smooth manifold and $\pi$ is a local diffeomorphism. Each orbit meets the cube $[0, 1]^4$: choose $a$, $b$ and $d$ first, then $c$. So $M_{\mathrm{KT}} = \pi([0, 1]^4)$ is compact and connected.

*The forms.* The maps of $\Gamma$ keep $dt$, $dx$ and $dy$. They send $dz - x\,dy$ to $d(z + ay) - (x + a)\,dy = dz - x\,dy$. So the four forms descend. The derivative of the last one is $-dx \wedge dy$. The form $\omega$ is closed, because
$$ d(e_3 \wedge e_4) = -e_3 \wedge de_4 = e_3 \wedge e_2 \wedge e_3 = 0 . $$
In fact $\omega = dt \wedge dx + dy \wedge dz$ on $\mathbb{R}^4$, so it is nondegenerate.

*The Betti number.* Let $\alpha$ be a closed $1$-form on $M_{\mathrm{KT}}$. Then $\pi^*\alpha = df$ for a function $f$ on $\mathbb{R}^4$ by @thm:drc-poincare-lemma. For $\gamma \in \Gamma$ we have $d(f \circ \gamma) = \gamma^*\pi^*\alpha = df$, so $f \circ \gamma - f$ is a constant $h(\gamma)$. From $f \circ \gamma' \circ \gamma - f = (f \circ \gamma' - f) \circ \gamma + (f \circ \gamma - f)$ we see that $h \colon \Gamma \to \mathbb{R}$ is a homomorphism. The form $\alpha$ is exact exactly when $h = 0$, since then $f$ comes from a function on $M_{\mathrm{KT}}$. So $[\alpha] \mapsto h$ is a linear map from $H^1(M_{\mathrm{KT}})$ to the homomorphisms $\Gamma \to \mathbb{R}$, and it is one to one. By @eq:darb-kt-product, $\gamma_{0,0,1,0}$ is the commutator of $\gamma_{1,0,0,0}$ and $\gamma_{0,1,0,0}$, so $h(\gamma_{0,0,1,0}) = 0$. The group is generated by this element and three others, with $a = 1$, $b = 1$ or $d = 1$ and zeros elsewhere. So $h$ is given by three numbers. The forms $dx$, $dy$ and $dt$ give the triples $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$. So the dimension is $3$.
:::

The variable $t$ is a factor $S^1$ of $M_{\mathrm{KT}}$. @fig:darb-heisenberg shows the other factor of dimension $3$.

::: figure fig:darb-heisenberg {fig=g16-darb-heisenberg width=0.95}
The Kodaira-Thurston manifold without its factor $t$. Opposite faces of the cube are glued. The faces $y = 0, 1$ and the faces $z = 0, 1$ are glued by a shift. The face $x = 0$ is glued to the face $x = 1$ by $(y, z) \mapsto (y, z + y)$. So a horizontal line on the left face goes to a line of slope $1$ on the right face, taken modulo $1$.
:::

::: example ex:darb-kt-group (The Betti number from the group)
By @thm:covr-orbit the fundamental group of $M_{\mathrm{KT}}$ is $\Gamma$. From @eq:darb-kt-product, the commutator of $\gamma_{a,b,c,d}$ and $\gamma_{a',b',c',d'}$ is $\gamma_{0,0,ab'-a'b,0}$. So the commutator subgroup consists of the maps $\gamma_{0,0,c,0}$, and the quotient $\Gamma/[\Gamma, \Gamma]$ is $\mathbb{Z}^3$ with the coordinates $a$, $b$ and $d$. Its rank is again $3$. For comparison, the torus $T^4$ has the group $\mathbb{Z}^4$ and $b_1 = 4$. Another way to count is by the invariant forms. Among the combinations of $e_1, \dots, e_4$ the closed ones are those without $e_4$, and no combination other than $0$ is exact.
:::

Chapter 9 defines Kähler manifolds. They are complex manifolds with a symplectic form that fits the complex structure, and the complex submanifolds of $\mathbb{C}P^n$ are examples. It states there that $b_1$ is even for a closed Kähler manifold. So $M_{\mathrm{KT}}$ has no Kähler form. Thurston found this in 1976 [@thurston1976], and it was the first closed symplectic manifold that was known to have no Kähler form [@cannasdasilva2001, Lecture 17].

There are many more. Each finitely presented group is the fundamental group of a closed symplectic manifold of dimension $4$. This theorem of Gompf [@gompf1995] is stated here and not proved. It says that no list of the closed symplectic $4$-manifolds by their groups can be short.

::: check chk:darb-topology
1. Does $S^2 \times S^4$ satisfy the condition $[\omega]^k \ne 0$ for some closed $2$-form $\omega$? Use $b_2 = 1$.
2. Compute $\omega \wedge \omega$ for the form of @prop:darb-kodaira-thurston.
3. Where does the proof of @thm:darb-cohomology use that $M$ has no boundary?
:::
