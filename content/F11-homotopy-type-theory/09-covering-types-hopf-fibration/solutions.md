---
title: Solutions
---

## Check yourself

::: answer chk:hfib-opening

1. Once.
2. No. The rings are the fibers of one map, and two different fibers have no common point.
3. The group $\pi_1(S^1) \cong \mathbb{Z}$.
:::

::: answer chk:hfib-coverings

1. Transport along $p \bullet q$ is transport along $p$ first and along $q$ second, so transport gives an action from the right. Transport along $p^{-1}$ turns it into an action from the left, as in @def:act-action.
2. The class $u(x) \equiv [(x, \lvert \mathrm{refl} \rvert_0)]$ of Step 4.
3. In Step 5. The element of $\mathrm{biinv}(\tau_{a_0})$ gives an element of $\mathrm{biinv}(\tau_a)$ for each $a$, by induction along the $(-1)$-connected map $\hat a_0$.
:::

::: answer chk:hfib-universal

1. It is $\lVert \mathrm{base} = \mathrm{base} \rVert_0 \equiv \pi_1(S^1)$, which is isomorphic to $\mathbb{Z}$.
2. Transport in $U$ along a loop $r$ multiplies on the right by $\lvert r \rvert_0$. The action of @thm:hfib-coverings transports along the inverse loop, so $g$ acts by $k \mapsto k g^{-1}$, a left action (@pit:act-right-multiplication).
3. One. By @ex:hfib-transitive the action of $\mathbb{Z}$ on $\mathrm{Fin}(3)$ must be transitive, and only the $3$-cycles give a transitive action. They form one conjugacy class.
:::

::: answer chk:hfib-fibres

1. @prop:eqvt-fibre-projection, for the family $P(x) := (f(x) = b_0)$.
2. We have $\alpha(\mathrm{refl}) \equiv ((e_0, f_0 \bullet \mathrm{refl}), \mathrm{refl})$, and $f_0 \bullet \mathrm{refl} \equiv f_0$ by the definition of concatenation. The base point is $((e_0, f_0), \mathrm{refl})$.
3. The map $\Omega(E) \to \Omega(B)$. In part 2 of @prop:hfib-fibre-of-fibre it is $\mathrm{inv} \circ \Omega(f)$, that is, $\Omega(f)$ followed by the inverse of loops.
:::

::: answer chk:hfib-long-exact

1. The total space $R$ is contractible, so its groups on both sides of $\partial_1$ are trivial. And $\partial_1$ is a homomorphism, so a trivial kernel makes it injective.
2. The map $\partial_0$ goes to the pointed set $\pi_0(\mathbb{Z})$ and is not a homomorphism. For such a map, exactness and a trivial kernel do not show injectivity (@pit:hfib-degree-zero).
3. In degrees $0$ and $1$. In degree $2$ it gives a surjection.
:::

::: answer chk:hfib-h-spaces

1. The constant map with value $0_{\mathbf{2}}$.
2. Part 1 of @thm:trnc-connected-induction with $n = -1$ applies only to families of $(-1)$-types, that is, of propositions.
3. It is $\mathrm{base}$, by a judgement: $m(\mathrm{base}) \equiv \mathrm{id}_{S^1}$ by the first rule of computation of the circle.
:::

::: answer chk:hfib-hopf-construction

1. The left translations $\mu(a, -)$ give the paths $\mathrm{ua}(e_a)$, so they make $H$ a family. The right translations $\mu(-, u)$ make $\mathrm{tot}(\rho)$, and so $\alpha$, an equivalence.
2. The paths $\mathrm{glue}(u, \mathrm{xor}(1, u))$, that is, $\mathrm{glue}(0, 1)$ and $\mathrm{glue}(1, 0)$.
3. The maps are defined so that both sides are the same term: $\beta(\tilde f(a, u))$ and $\mathrm{pr}_1(\alpha(a, u))$ both compute to $u$, and in the other square both sides compute to $\mu(a, u)$.
:::

::: answer chk:hfib-hopf

1. Exactness at $\pi_1(\mathrm{fib}_p(\mathrm{N}))$: the image of $\partial_1$ is the kernel of the map to the trivial group $\pi_1(E)$.
2. The proof needs $\pi_k$ and $\pi_{k-1}$ of the fiber $S^1$ to be trivial. For $k = 2$ the group $\pi_1(S^1) \cong \mathbb{Z}$ is not trivial.
3. A mere path gives only a mere isomorphism, an element of $\lVert I \rVert_{-1}$. The contractible type $\lVert s = \mathrm{N} \rVert_0$ shows that all paths give the same isomorphism, so we get an element of $I$.
:::

::: answer chk:hfib-classical

1. From $|z|^2 - |w|^2 = -1$ and $|z|^2 + |w|^2 = 1$ we get $z = 0$ and $|w| = 1$. So the fiber is the circle of points $(0, w)$ with $|w| = 1$. It contains the point $(0, i)$ of the projection.
2. It is a finite sum in floating point that approximates an integral. It shows that the integral is near $1$, but it gives no bound for the error, and it is not a proof in topology or in type theory.
3. The local conditions: locally path-connected and semilocally simply connected.
:::

## Solutions

::: solution exr:hfib-constant-map
By definition $\mathrm{fib}_c(b_0) \equiv \sum_{a : A} (c(a) = b_0) \equiv \sum_{a : A} (b_0 = b_0)$. A $\Sigma$-type over a constant family is the product, so this type is $A \times \Omega(B, b_0)$, and the identity map is the equivalence.
:::

::: solution exr:hfib-point-fibre
Here $\mathrm{fib}_{\hat a_0}(a_0) \equiv \sum_{t : \mathbf{1}} (a_0 = a_0)$. The maps $(t, p) \mapsto p$ and $p \mapsto (\star, p)$ are inverse: one composite is the identity by a judgement, and the other is homotopic to the identity by induction on $t$.

The groups of $\mathbf{1}$ are trivial. So for $k \ge 1$ exactness on both sides makes $\partial_k : \pi_{k+1}(A) \to \pi_k(\Omega A)$ injective, as a homomorphism with a trivial kernel, and surjective. This is the shift of part 2 of @prop:scir-groups again. In degree $0$, $\partial_0 : \pi_1(A) \to \pi_0(\Omega A)$ is surjective with a trivial kernel. It is a bijection, since both sides are $\lVert \Omega(A, a_0) \rVert_0$, but exactness does not show this.
:::

::: solution exr:hfib-circle-route
Let $m$ be an action of $\mathbb{Z}$ on a set $X$. Then $e := m(1, -)$ is an equivalence with the inverse $m(-1, -)$. Conversely, an equivalence $e$ gives the action $m(n, x) := e^n(x)$, and the laws hold by induction on the integers. By the product law, $m(n, -) = m(1, -)^n$ for each $n$, so the two maps are inverse. So $\mathrm{Act}(\mathbb{Z}) \simeq \sum_{X : \mathcal{U}_0^{\leq 0}} (X \simeq X)$.

The isomorphism $\pi_1(S^1) \cong \mathbb{Z}$ of @cor:scir-circle-groups gives $\mathrm{Act}(\pi_1(S^1)) \simeq \mathrm{Act}(\mathbb{Z})$, and @thm:hfib-coverings gives $\mathrm{Cov}(S^1) \simeq \mathrm{Act}(\pi_1(S^1))$. A three-sheeted covering is therefore merely a pair $(\mathrm{Fin}(3), \sigma)$, and as in @ex:hfib-circle-three two such pairs are merely equal exactly when the permutations are conjugate. So there are three classes.
:::

::: solution exr:hfib-loop-h-space
Put $e := \mathrm{refl}$ and $\mu(p, q) := p \bullet q$. The groupoid laws give $l(q) : \mathrm{refl} \bullet q = q$ and $r(p) : p \bullet \mathrm{refl} = p$. Each translation is an equivalence: $p \bullet -$ has the inverse $p^{-1} \bullet -$, and $- \bullet q$ has the inverse $- \bullet q^{-1}$, by the groupoid laws. This holds even when $\Omega(A, a_0)$ is not $0$-connected.
:::

::: solution exr:hfib-and
Define $0_{\mathbf{2}} \wedge y := 0_{\mathbf{2}}$ and $1_{\mathbf{2}} \wedge y := y$. Then $l(y) := \mathrm{refl} : 1_{\mathbf{2}} \wedge y = y$. For $r$, use induction on $x$: $0_{\mathbf{2}} \wedge 1_{\mathbf{2}} \equiv 0_{\mathbf{2}}$ and $1_{\mathbf{2}} \wedge 1_{\mathbf{2}} \equiv 1_{\mathbf{2}}$. The translation $0_{\mathbf{2}} \wedge -$ is constant with value $0_{\mathbf{2}}$. If it had an inverse $g$, then $1_{\mathbf{2}} = g(0_{\mathbf{2}} \wedge 1_{\mathbf{2}}) \equiv g(0_{\mathbf{2}} \wedge 0_{\mathbf{2}}) = 0_{\mathbf{2}}$, but $0_{\mathbf{2}} \ne 1_{\mathbf{2}}$. The hypothesis that fails is that $\mathbf{2}$ is $0$-connected: $\lVert \mathbf{2} \rVert_0 \simeq \mathbf{2}$ is not contractible.
:::

::: solution exr:hfib-xor-double
By part 2 of @thm:hits-circle-universal, two maps $S^1 \to \mathcal{U}_0$ are equal when they have the same value at $\mathrm{base}$ and equal loops. First $H(\varphi(\mathrm{base})) \equiv H(\mathrm{N}) \equiv \mathbf{2}$. For the loop, @prop:pths-ap-laws and the paths $\mathrm{ap}_H(\mathrm{merid}(a)) = \mathrm{ua}(e_a)$ of the recursion give
$$ \mathrm{ap}_{H \circ \varphi}(\mathrm{loop}) = \mathrm{ap}_H(\mathrm{merid}(0_{\mathbf{2}})) \bullet \mathrm{ap}_H(\mathrm{merid}(1_{\mathbf{2}}))^{-1} = \mathrm{ua}(e_0) \bullet \mathrm{ua}(e_1)^{-1} . $$
Here $e_0 = \mathrm{id}$ and $e_1 = \mathrm{exch}$, by function extensionality and cases. With $\mathrm{ua}(\mathrm{id}) = \mathrm{refl}$, $\mathrm{ua}(e)^{-1} = \mathrm{ua}(e^{-1})$ and $\mathrm{exch}^{-1} = \mathrm{exch}$, the loop is $\mathrm{ua}(\mathrm{exch})$. So $H \circ \varphi = \mathrm{rec}_{S^1}(\mathbf{2}, \mathrm{ua}(\mathrm{exch}))$.

First way. Part 1 of @prop:eqvt-type-formers gives $\sum_{z : S^1} H(\varphi(z)) \simeq \sum_{x : \Sigma \mathbf{2}} H(x)$. The left side is the total space of @ex:scir-double, which is $S^1$ by @exr:scir-double-circle, and the right side is $\mathbf{2} * \mathbf{2}$ by @thm:hfib-hopf-construction. Second way. @prop:hits-join-two gives $\mathbf{2} * \mathbf{2} \simeq \Sigma \mathbf{2}$, and @thm:hits-circle-suspension gives $\Sigma \mathbf{2} \simeq S^1$.
:::

::: solution exr:hfib-commutative
For paths $p : a = a'$ and $q : b = b'$, induction on $p$ and $q$ gives
$$ \mathrm{ap}_\mu(\mathrm{pair}^=(p, q)) = \mathrm{ap}_{\mu(-, b)}(p) \bullet \mathrm{ap}_{\mu(a', -)}(q) = \mathrm{ap}_{\mu(a, -)}(q) \bullet \mathrm{ap}_{\mu(-, b')}(p) . $$
Let $p, q$ be loops at $e$, and put $\rho := r(e)$ and $\lambda := l(e)$, two paths $\mu(e, e) = e$. Induction on a path $t : x = y$ gives $\mathrm{ap}_{\mu(-, e)}(t) = r(x) \bullet t \bullet r(y)^{-1}$ and $\mathrm{ap}_{\mu(e, -)}(t) = l(x) \bullet t \bullet l(y)^{-1}$. At $x \equiv y \equiv e$ this gives $\mathrm{ap}_{\mu(-, e)}(p) = \rho \bullet p \bullet \rho^{-1}$ and $\mathrm{ap}_{\mu(e, -)}(q) = \lambda \bullet q \bullet \lambda^{-1}$. So
$$ (\rho \bullet p \bullet \rho^{-1}) \bullet (\lambda \bullet q \bullet \lambda^{-1}) = (\lambda \bullet q \bullet \lambda^{-1}) \bullet (\rho \bullet p \bullet \rho^{-1}) . $$
Concatenate with $\rho^{-1}$ on the left and $\rho$ on the right, and put $u := \rho^{-1} \bullet \lambda$, a loop at $e$. Then $p \bullet (u \bullet q \bullet u^{-1}) = (u \bullet q \bullet u^{-1}) \bullet p$ for all loops $p$ and $q$. For a loop $s$, take $q := u^{-1} \bullet s \bullet u$. This gives $p \bullet s = s \bullet p$, and so $\lvert p \rvert_0 \lvert s \rvert_0 = \lvert s \rvert_0 \lvert p \rvert_0$. Truncation induction gives the claim for all elements of $\pi_1(A, e)$.
:::

::: solution exr:hfib-surjective
Look at $\pi_1(E) \to \pi_1(B) \to \pi_0(F)$. The fiber $F$ is $0$-connected, so $\pi_0(F) \equiv \lVert F \rVert_0$ is contractible. Each element of $\pi_1(B)$ goes to its base point. By exactness each element is in the image of $\pi_1(f)$.
:::

::: solution exr:hfib-connecting
The fiber $\mathrm{fib}_p(\mathrm{N})$ is equivalent to $S^1$ by part 1 of @thm:hfib-hopf, so $\pi_0$ of it is contractible. The groups $\pi_1(E)$ and $\pi_2(E)$ are trivial, by part 2 of @prop:scir-vanishing. Exactness at $\pi_1(S^2)$: the image of $\pi_1(p)$ is the kernel of $\partial_0$, which is all of $\pi_1(S^2)$, since the target of $\partial_0$ is contractible. The image of the trivial group $\pi_1(E)$ is trivial, so $\pi_1(S^2)$ is trivial. For $\partial_1$, see the proof of part 3 of @thm:hfib-hopf: its kernel is the image of $\pi_2(E)$, and its image is the kernel of the map to $\pi_1(E)$. Both groups are trivial and $\partial_1$ is a homomorphism, so it is injective and surjective.

The map $\partial_0$ goes into a set with one point. Each such map is constant, and its kernel is the whole source. So $\partial_0$ carries no information. It only lets exactness at $\pi_1(S^2)$ make $\pi_1(p)$ surjective.
:::

::: solution exr:hfib-truncated-product
By @exr:scir-product-groups, $\pi_n(S^3 \times \lVert S^2 \rVert_2) \cong \pi_n(S^3, \mathrm{N}) \times \pi_n(\lVert S^2 \rVert_2, \lvert \mathrm{N} \rvert_2)$. Let $n \le 2$. The sphere $S^3$ is $2$-connected (@cor:trnc-spheres), so $\pi_n(S^3)$ is trivial by part 2 of @prop:scir-vanishing. And $\pi_n(\lVert S^2 \rVert_2) \cong \pi_n(S^2)$ by @cor:trnc-homotopy-groups. Let $n \ge 3$. The type $\lVert S^2 \rVert_2$ is a $2$-type, so its $\pi_n$ is trivial by part 1 of @prop:scir-vanishing. And $\pi_n(S^3, \mathrm{N}) \cong \pi_n(S^2, \mathrm{N})$ by part 2 of @cor:hfib-sphere-groups. In both cases one factor is trivial and the other is $\pi_n(S^2)$.
:::

::: solution exr:hfib-torus
By @thm:pths-sigma-paths, $(t_0 = t_0) \simeq \Omega(S^1) \times \Omega(S^1)$, and @thm:scir-loops gives $\Omega(S^1) \simeq \mathbb{Z}$. The type $\mathbb{Z} \times \mathbb{Z}$ is a set, so $U(t_0) \equiv \lVert t_0 = t_0 \rVert_0 \simeq \mathbb{Z} \times \mathbb{Z}$.

Let $W := \sum_t U(t)$. It is $1$-connected by part 1 of @prop:hfib-universal. The circle is a $1$-type by part 1 of @cor:scir-circle-groups, so $T$ is a $1$-type, and $W$ is a $1$-type by @thm:ntyp-closure, since its fibers are sets. For a $1$-type the map $\lvert \cdot \rvert_1 : W \to \lVert W \rVert_1$ is an equivalence, by @cor:trnc-of-ntype. So $W \simeq \lVert W \rVert_1$, which is contractible.
:::

::: solution exr:hfib-count
@thm:act-burnside counts orbits as the mean number of fixed points. Under conjugation, $f$ fixes $\sigma$ exactly when $\sigma$ is in the centralizer $C(f)$. The centralizers have $6$ elements for the identity, $2$ for each of the three transpositions, and $3$ for each of the two $3$-cycles. So there are $(6 + 3 \cdot 2 + 2 \cdot 3)/6 = 3$ conjugacy classes. On pairs, $f$ fixes $(\sigma, \tau)$ exactly when both are in $C(f)$. So there are $(6^2 + 3 \cdot 2^2 + 2 \cdot 3^2)/6 = 66/6 = 11$ orbits.

A pair generates a subgroup that is not transitive exactly when the subgroup fixes a point, that is, when both permutations lie in $\{\mathrm{id}, \pi\}$ for a transposition $\pi$. Each of the three transpositions gives $4$ pairs, and the pair $(\mathrm{id}, \mathrm{id})$ is counted three times. So $12 - 2 = 10$ pairs are not transitive, and $36 - 10 = 26$ are. The test `TestFigureEightThree` prints $36$, $11$ and $26$.
:::

::: solution exr:hfib-hopf-identity
The left side is $4|z|^2|w|^2 + |z|^4 - 2|z|^2|w|^2 + |w|^4 = |z|^4 + 2|z|^2|w|^2 + |w|^4$, which is the right side. Over $(0, 1)$ we need $|z|^2 - |w|^2 = 1$ and $|z|^2 + |w|^2 = 1$. So $w = 0$ and $|z| = 1$, and the fiber is the circle of points $(z, 0)$. Over $(1, 0)$ we need $|z|^2 = |w|^2 = 1/2$ and $2 z \bar w = 1$. Then $\bar w = 1/(2z) = \bar z$, so the fiber is the circle of points $(z, z)$ with $|z|^2 = 1/2$. The test `TestHopfIdentity` checks the identity at $1000$ random points with a relative error below $10^{-9}$, and it passes on our test machine.
:::

::: solution exr:hfib-lean-identity
```lean
import Mathlib.Analysis.Complex.Basic

open Complex ComplexConjugate

theorem hopf_identity (z w : ℂ) :
    normSq (2 * z * conj w) + (normSq z - normSq w) ^ 2 =
      (normSq z + normSq w) ^ 2 := by
  simp only [map_mul, normSq_conj]
  have h2 : normSq (2 : ℂ) = 4 := by norm_num [normSq_apply]
  rw [h2]
  ring
```

Checked with Lean 4.36.0 and Mathlib on our test machine.

The function `normSq` is $|\cdot|^2$. The `simp` step uses that `normSq` is multiplicative and that $|\bar w| = |w|$. Then the identity is a polynomial identity in $|z|^2$ and $|w|^2$, which `ring` proves. If $|z|^2 + |w|^2 = 1$, the right side is $1$. So the point $h(z, w) = (c, t)$ has $|c|^2 + t^2 = 1$, and it lies on $S^2$.
:::

::: solution exr:hfib-not-equivalent
A homotopy equivalence gives isomorphisms of all homology groups, and $H_4(S^2) = 0$. Let $X := S^3 \times \mathbb{C}P^\infty$, with a point $s_0 \in S^3$. The maps $i(y) := (s_0, y)$ and $\mathrm{pr}_2 : X \to \mathbb{C}P^\infty$ satisfy $\mathrm{pr}_2 \circ i = \mathrm{id}$. So $H_4(\mathrm{pr}_2) \circ H_4(i)$ is the identity of $H_4(\mathbb{C}P^\infty)$, and $H_4(\mathbb{C}P^\infty)$ is a direct summand of $H_4(X)$. As in part 2 of @prop:cw-projective, $\mathbb{C}P^\infty$ has one cell in each even dimension and none in odd dimensions. So all cellular boundary maps are zero, and $H_4(\mathbb{C}P^\infty) \cong \mathbb{Z}$. Thus $H_4(X) \ne 0$, and $X$ is not homotopy equivalent to $S^2$.
:::

::: solution exr:hfib-two-torsors
The type $B$ is $0$-connected. Its truncation is a set, so for $z : \lVert B \rVert_0$ the claim $z = \lvert b_0 \rvert_0$ is a proposition, and we may take $z \equiv \lvert (X, s) \rvert_0$. By @thm:trnc-paths we need merely a path $(X, s) = b_0$. By @prop:ntyp-subtype-paths and univalence it is enough to have merely $X \simeq \mathbf{2}$, which $s$ gives.

Loops. The same two steps give $\Omega(B) \simeq (\mathbf{2} \simeq \mathbf{2})$. An equivalence $e$ of $\mathbf{2}$ is fixed by $e(0_{\mathbf{2}})$, since $e(1_{\mathbf{2}})$ must be the other element. So $e \mapsto e(0_{\mathbf{2}})$ is an equivalence $(\mathbf{2} \simeq \mathbf{2}) \simeq \mathbf{2}$, with the inverse that sends $0_{\mathbf{2}}$ to $\mathrm{id}$ and $1_{\mathbf{2}}$ to $\mathrm{exch}$. The homotopies hold by cases, function extensionality, and part 2 of @thm:uafe-equivalence-property.

Total space. Paths in $B$ are sets, so $B$ is a $1$-type, and the universal covering is $U(b) = \lVert b_0 = b \rVert_0 \simeq (b_0 = b) \simeq (\mathbf{2} \simeq X)$ for $b \equiv (X, s)$. The map $e \mapsto e(0_{\mathbf{2}})$ goes from $\mathbf{2} \simeq X$ to $X$. Being an equivalence is a proposition, $B$ is $0$-connected, and at $b_0$ the map is the equivalence above. So it is an equivalence at each $b$, by the argument of @prop:hfib-translations. So the family $X$ is the universal covering of $B$, and its total space is equivalent to $\sum_b (b_0 = b)$, which is contractible.
:::

::: solution exr:hfib-subgroups
The figure eight $W_{\mathbf{2}}$ has the free group $F_2$ as $\pi_1$, by @thm:scir-bouquet. A subgroup $K$ of index $3$ is the stabilizer of a point in a transitive action on the $3$ cosets of $K$. This pointed action is unique up to isomorphism. By @thm:hfib-coverings and @ex:hfib-transitive, these are the connected three-sheeted coverings with a chosen point over $\mathrm{pt}$. So we count pairs $(\sigma, \tau)$ that act transitively on $\mathrm{Fin}(3)$, up to conjugation by permutations $f$ with $f(0) = 0$. Such an $f$ that commutes with a transitive pair fixes each point, so $f = \mathrm{id}$. So the two permutations that fix $0$ act freely on the $26$ transitive pairs, and there are $26/2 = 13$ classes. @prop:covr-hall-count gives $s_3 = 3 \cdot 3! - (2! \, s_1 + 1! \, s_2) = 18 - 2 - 3 = 13$, and the program prints $13$ for $n = 3$.
:::
