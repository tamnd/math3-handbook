---
title: Solutions
---

## Check yourself

::: answer chk:thsm-opening

1. Near $N$ the field $-v$ is $y$ plus terms of order $2$, and near $S$ it is $-y$ plus such terms. The derivatives are $I$ and $-I$, and in dimension $2$ both have the determinant $1$. So both indices are $1$ again, and the sum is $2$.
2. No. By @prop:obst-index, which allows continuous sections, the indices of a field with finitely many zeros add up to $\langle e(TS^2), [S^2] \rangle = 2$. One zero of index $1$ gives the sum $1$.
3. The inner product of $\mathbb{H} = \mathbb{R}^4$ is $\langle a, b \rangle = \operatorname{Re}(a \bar{b})$. So $\langle x i, x j \rangle = \operatorname{Re}(x i \bar{j} \bar{x}) = \operatorname{Re}(x (-k) \bar{x})$, since $i \bar{j} = -i j = -k$. The quaternion $-k$ has the real part $0$, so $x(-k)\bar{x}$ has the real part $0$ too, as the text shows.
:::

::: answer chk:thsm-orientation

1. We have $\tau = N \circ \sigma$ with $N(v) = -v$. So $\langle a, [\tau] \rangle = \langle N^* a, [\sigma] \rangle = -\langle a, [\sigma] \rangle = -1$, by @lem:thsm-linear with $\det N = -1$.
2. The complex basis $w_1 = 1$ gives the positive real basis $(1, i)$, and the complex basis $w_1 = i$ gives $(i, i \cdot i) = (i, -1)$, which is positive too. The basis $(i, 1)$ is $(1, i)$ with its two vectors exchanged, so it is negative.
3. First, $w_1(E \oplus E) = 2 w_1(E) = 0$ by the Whitney formula, and @prop:swhc-orientable applies. Second, a local trivialization $h$ of $E$ gives the trivialization $h \oplus h$ of $E \oplus E$, whose transition functions are $g \oplus g$ with the determinant $(\det g)^2 > 0$. Item 3 of @prop:thsm-orientation-forms applies.
:::

::: answer chk:thsm-thom

1. It is $\mathrm{pr}_2^* a_k$, for the map $\mathrm{pr}_2 \colon (B \times \mathbb{R}^k, B \times (\mathbb{R}^k \setminus 0)) \to (\mathbb{R}^k, \mathbb{R}^k \setminus 0)$ and the standard orientation. On each fibre this class restricts to $a_k = u_b$, so the uniqueness in @thm:thsm-thom gives the claim.
2. By @thm:thsm-thom, $H^i(E, E_0) \cong H^{i-2}(S^2)$. This is $\mathbb{Z}$ for $i = 2$ and $i = 4$, and $0$ otherwise.
3. The space $M$ deformation retracts onto the zero section $S^1$. The space $M_0$ deformation retracts onto the vectors of length $1$, which form one circle that runs twice round the zero section. So $H^0(M) \to H^0(M_0)$ is an isomorphism, and $H^1(M) \to H^1(M_0)$ is the multiplication by $2$ on $\mathbb{Z}$, which is injective. The exact sequence of the pair gives $H^1(M, M_0) = 0$. The theorem gives a Thom class with coefficients in $\mathbb{Z}$ only for an oriented bundle, and $M$ is not orientable. Part 3 of the theorem uses $\mathbb{Z}/2$ only.
:::

::: answer chk:thsm-euler

1. $e(E \oplus E) = e(E) \cup e(E)$ by part 4. The bundle $\varepsilon^2$ has a section without zeros, so $e(\varepsilon^2) = 0$ by part 5, and $e(E \oplus \varepsilon^2) = e(E) \cup 0 = 0$.
2. Part 5 gives $e(E) = 0$, and part 6 gives $u_E \cup u_E = \varphi(e(E)) = \varphi(0) = 0$.
3. It uses that $s$ maps $B$ into $E_0$. So $j s$ factors through the pair $(E_0, E_0)$, whose cohomology is $0$.
:::

::: answer chk:thsm-gysin

1. The bundle has a section without zeros, so $e(E) = 0$, and each map $\cup e(E)$ is $0$. The sequence breaks into the short exact sequences $0 \to H^i(B) \to H^i(B \times S^{k-1}) \to H^{i-k+1}(B) \to 0$. This agrees with the product formula for $B \times S^{k-1}$.
2. Write $e(E) = m \sigma$, with $\langle \sigma, [S^2] \rangle = 1$. In @eq:obst-sphere-split, $C^1 = 0$ and $K^1$ is the kernel of the multiplication by $m$ from $H^0(S^2)$ to $H^2(S^2)$, which is $0$. So $H^1(S(E)) = 0$. Also $C^3 = H^3(S^2) = 0$ and $K^3 = \ker \bigl( H^2(S^2) \to H^4(S^2) \bigr) = \mathbb{Z}$, so $H^3(S(E)) \cong \mathbb{Z}$.
3. The part of the sequence is $H^{2n+1}(S^{2n+1}) \to H^{2n}(\mathbb{C}P^n) \to H^{2n+2}(\mathbb{C}P^n) \to H^{2n+2}(S^{2n+1}) = 0$. The first group is $\mathbb{Z}$, so the map $\cup e$ need not be injective, and the sequence shows only that $H^{2n+2}$ is a quotient of $H^{2n}$. The cells fill the gap: $\mathbb{C}P^n$ has no cells above the dimension $2n$, so @prop:cell-cpn and @thm:coh-uct give $H^j(\mathbb{C}P^n) = 0$ for $j > 2n$.
:::

::: answer chk:thsm-zeros

1. Then $Z$ is empty, and $e(E) = \tau_Z = 0$ by part 3 and @prop:thsm-dual-class. Part 5 of @prop:thsm-euler gives the same result for every continuous section without zeros, over every base.
2. The isomorphism $\nu \cong E|_Z$ is the same, so the orientation of $\nu$ changes. By @eq:thsm-normal-first the orientation of $Z$ changes too. Both sides of part 3 change their signs: $e(E)$ by part 2 of @prop:thsm-euler, and $i_*[Z]$ by the new orientation.
3. The derivative of $-s$ at $z$ is $-ds_z$, and $\det(-L) = (-1)^n \det L$ for a linear map $L$ of spaces of dimension $n$. The section $-s$ is transverse too. So part 4 for $s$ and for $-s$ gives $\langle e(E), [M] \rangle = (-1)^n \langle e(E), [M] \rangle$. For odd $n$ this gives $2 \langle e(E), [M] \rangle = 0$, so the number is $0$.
:::

## Exercises

::: solution exr:thsm-torus
(a) The translations of $\mathbb{R}^2$ by $\mathbb{Z}^2$ have the derivative $I$. So the constant field $\mathbf{e}_1$ on $\mathbb{R}^2$ gives a smooth field on $T^2$, and it has no zeros. The translations also preserve the standard orientation, so $T^2$ is oriented. By part 5 of @prop:thsm-euler, $e(TT^2) = 0$.

The second way. The torus is the surface $M_1$, and by @prop:cell-surfaces it has $H_*(T^2) = (\mathbb{Z}, \mathbb{Z}^2, \mathbb{Z})$, so $\chi(T^2) = 1 - 2 + 1 = 0$. By @thm:thsm-tangent, $\langle e(TT^2), [T^2] \rangle = 0$. The group $H_1(T^2)$ is free, so @thm:coh-uct shows that evaluation on $[T^2]$ is an isomorphism $H^2(T^2) \to \mathbb{Z}$. Hence $e(TT^2) = 0$.

(b) On $S^1 \subseteq \mathbb{C}$ the field $x \mapsto i x$ is tangent and has the length $1$. So it is a frame, and $TS^1 \cong S^1 \times \mathbb{R}$. The tangent bundle of a product is the sum of the pullbacks of the tangent bundles of the factors. So $TT^n \cong \mathrm{pr}_1^* TS^1 \oplus \cdots \oplus \mathrm{pr}_n^* TS^1$, and each summand is trivial. The frame is $V_l(x_1, \dots, x_n) = (0, \dots, i x_l, \dots, 0)$ for $l = 1, \dots, n$.

(c) The field $V(x, y) = (i x, 0)$ on $S^1 \times M$ is tangent and has no zeros. So $e(T(S^1 \times M)) = 0$ by part 5 of @prop:thsm-euler. The product $S^1 \times M$ is closed and oriented, and @thm:thsm-tangent gives $\chi(S^1 \times M) = \langle 0, [S^1 \times M] \rangle = 0$.
:::

::: solution exr:thsm-dual-line
(a) Multiplication by $i$ is an isometry of $g'$: $g'(i v, i w) = g(i v, i w) + g(-v, -w) = g'(v, w)$. So $g'(i v, w) = g'(i i v, i w) = -g'(v, i w)$. With this,
$$ h(i v, w) = g'(i v, w) + i \, g'(i v, i w) = -g'(v, i w) + i \, g'(v, w) = i \, h(v, w) , $$
$$ h(v, i w) = g'(v, i w) - i \, g'(v, w) = -i \, h(v, w) . $$
The function $h$ is real bilinear, so it is complex linear in $v$ and conjugate linear in $w$. With $v = w$ the identity $g'(i w, w) = -g'(w, i w)$ and the symmetry of $g'$ give $g'(w, i w) = 0$. So $h(w, w) = g'(w, w) > 0$ for $w \neq 0$. The formulas are continuous on $E \oplus E$.

(b) Let $f$ be a local complex frame of $E$, and let $f^*$ be the dual frame of $E^*$, with $f^*(f) = 1$. Then $h(\cdot, f) = |f|^2 f^*$ with $|f|^2 = h(f, f) > 0$, and by (a)
$$ \Phi(c f) = h(\cdot, c f) = \bar{c} \, |f|^2 f^* \qquad (c \in \mathbb{C}) . $$
In these frames $\Phi$ is $c \mapsto |f|^2 \bar{c}$. This map is a real linear isomorphism, and its inverse is continuous too. So $\Phi$ is an isomorphism of real bundles. It maps the positive basis $f, i f$ of $E_b$ to $|f|^2 f^*, -i |f|^2 f^*$. The basis $f^*, -i f^*$ of $E^*_b$ is negative, since the basis $f^*, i f^*$ is positive, and the factor $|f|^2 > 0$ does not change this. So $\Phi$ reverses the orientations. Let $\overline{E^*}$ be $E^*$ with the other orientation. Then $\Phi \colon E \to \overline{E^*}$ preserves the orientations, and parts 1 and 2 of @prop:thsm-euler give $e(E) = e(\overline{E^*}) = -e(E^*)$.

(c) Section 3.6 gives $e(\gamma) = -h$ over $\mathbb{C}P^1$, and $\langle e(\gamma^*), [\mathbb{C}P^1] \rangle = 1$, so $e(\gamma^*) = h = -e(\gamma)$. The remark after @eq:thsm-gamma uses the same map $\Phi$ for the standard Hermitian product.
:::

::: solution exr:thsm-rank-three
By part 3 of @prop:thsm-euler, $2 e(E) = 0$. So $e(E)$ is $0$ or an element of order $2$ of $H^k(B; \mathbb{Z})$, and the second case does not occur. For the examples, $k = 3$. The group $H^3(S^3) = \mathbb{Z}$ has no torsion. By @prop:cell-rpn, $H_3(\mathbb{R}P^3) = \mathbb{Z}$ and $H_2(\mathbb{R}P^3) = 0$, so @thm:coh-uct gives $H^3(\mathbb{R}P^3; \mathbb{Z}) \cong \mathbb{Z}$. By @thm:cup-projective, $H^3(\mathbb{C}P^n) = 0$. In all three cases $e(E) = 0$.
:::

::: solution exr:thsm-product
(a) The space $S(\varepsilon^3)$ over $S^3$ is $S^3 \times S^2$, and $p$ is the first projection. The bundle has a section without zeros, so $e = 0$, and as in the first question of @chk:thsm-gysin the sequence breaks into short exact sequences
$$ 0 \to H^i(S^3) \xrightarrow{\ p^*\ } H^i(S^3 \times S^2) \xrightarrow{\ p_!\ } H^{i-2}(S^3) \to 0 . $$
The groups on the right are free, so the sequences split. This gives $\mathbb{Z}$ in the degrees $0, 2, 3, 5$ and $0$ in the other degrees. Here $p^*$ gives the generators in the degrees $0$ and $3$. The generators in the degrees $2$ and $5$ map to the generators of $H^0(S^3)$ and $H^3(S^3)$ under $p_!$.

(b) Now $k = 4$, $S(\varepsilon^4) = S^2 \times S^3$, and the sequences are $0 \to H^i(S^2) \to H^i(S^2 \times S^3) \to H^{i-3}(S^2) \to 0$. They give $\mathbb{Z}$ in the degrees $0, 2, 3, 5$ again. Here $p^*$ gives the generators in the degrees $0$ and $2$, and $p_!$ detects those in the degrees $3$ and $5$. So the groups agree, but the roles of the generators in degree $2$ and degree $3$ are exchanged.
:::

::: solution exr:thsm-stable
(a) Let $\Psi \colon F \oplus \varepsilon^1 \to E$ be an isomorphism. The section $b \mapsto (0, 1)$ of $F \oplus \varepsilon^1$ has no zeros, so $\Psi$ of it is a section of $E$ without zeros. By part 5 of @prop:thsm-euler, $e(E) = 0$.

(b) Take $E = TS^2$ and $F = \varepsilon^2$. By part 4 of @prop:clsp-over-s2, $TS^2 \oplus \varepsilon^1 \cong \varepsilon^3 = \varepsilon^2 \oplus \varepsilon^1$. But $\langle e(TS^2), [S^2] \rangle = 2$ by @thm:thsm-tangent, and $e(\varepsilon^2) = 0$. In contrast, $w(E \oplus \varepsilon^1) = w(E)$ by the Whitney formula.

(c) By @thm:thsm-tangent, $\langle e(TS^n), [S^n] \rangle = \chi(S^n) = 1 + (-1)^n$. This is $2$ for even $n$, and then (a) shows that $TS^n$ does not split off a trivial line. For odd $n$ the class is $0$, and (a) gives nothing. In fact the field $x \mapsto i x$ on $S^n \subseteq \mathbb{C}^{(n+1)/2}$ splits off a trivial line.
:::

::: solution exr:thsm-unit-sphere
Let $\sigma$ generate $H^n(S^n)$ with $\langle \sigma, [S^n] \rangle = 1$. By @thm:thsm-tangent, $e(TS^n) = \chi(S^n) \sigma = (1 + (-1)^n) \sigma$. The groups of $S^n$ are free, so @eq:obst-sphere-split with $k = n$ gives $H^i(S) \cong C^i \oplus K^i$. The only map $\cup e$ that can be nonzero is the multiplication by $\chi = 1 + (-1)^n$ from $H^0(S^n)$ to $H^n(S^n)$.

The groups $C^i$ are the cokernels of the maps into $H^i(S^n)$. So $C^0 = \mathbb{Z}$, $C^n = \mathbb{Z}/\chi$, and $C^i = 0$ otherwise. Here $\mathbb{Z}/0 = \mathbb{Z}$. The groups $K^i$ are the kernels of the maps out of $H^{i-n+1}(S^n)$. So $K^{n-1} = \ker(\chi)$ on $\mathbb{Z}$, $K^{2n-1} = H^n(S^n) = \mathbb{Z}$, and $K^i = 0$ otherwise. Since $n \geq 2$, the degrees $0$, $n - 1$, $n$ and $2n - 1$ are different.

For even $n$, $\chi = 2$. Then $H^{n-1}(S) = 0$ and $H^n(S) = \mathbb{Z}/2$, with $\mathbb{Z}$ in the degrees $0$ and $2n - 1$. For odd $n$, $\chi = 0$. Then $H^{n-1}(S) = \mathbb{Z}$ and $H^n(S) = \mathbb{Z}$, with $\mathbb{Z}$ in the degrees $0$ and $2n - 1$ again. For $n = 2$ we get $(\mathbb{Z}, 0, \mathbb{Z}/2, \mathbb{Z})$. These are the groups of $S(TS^2) \cong \mathbb{R}P^3$ in Section 3.5.
:::

::: solution exr:thsm-thom-space
(a) Let $D_> = \{ v \in D(E) : |v| > \tfrac12 \}$ and $N = q(D_>)$. The set $D_>$ is open and contains $S(E)$, so $N$ is an open neighbourhood of $\infty$. The maps $r_t(v) = ((1 - t) + t / |v|) \, v$ for $t \in I$ deform $D_>$ onto $S(E)$ and keep $S(E)$ fixed. They pass to $N$, since $q \times \mathrm{id}_I$ is a quotient map on $D_> \times I$, by the compactness of $I$. So $N$ deformation retracts onto $\infty$. The exact sequences of the triples $(D(E), D_>, S(E))$ and $(\operatorname{Th}(E), N, \infty)$ then show that the maps
$$ H^*(D(E), D_>) \to H^*(D(E), S(E)) , \qquad H^*(\operatorname{Th}(E), N) \to H^*(\operatorname{Th}(E), \infty) $$
are isomorphisms. Let $A = \{ |v| \geq \tfrac34 \}$. It is closed in $D(E)$ and lies in the open set $D_>$, and $q(A)$ is closed in $\operatorname{Th}(E)$ and lies in $N$. Excision, part 3 of @thm:coh-cohomology-axioms, removes $A$ and $q(A)$. The map $q$ is a homeomorphism from $D(E) \setminus A$ onto $\operatorname{Th}(E) \setminus q(A)$, since this set is open and saturated and $q$ is injective on it. In the commutative square of the four maps, three are isomorphisms, so $q^*$ is an isomorphism too.

(b) Let $v = t u$. Another choice of $u$ is $\lambda u$ with $|\lambda| = 1$, and then $t$ becomes $t \bar{\lambda}$. The point $[(1 - |t|) \lambda u : \lambda \bar{t}]$ is the same as $[(1 - |t|) u : \bar{t}]$. If $t = 0$, then $G(L, 0) = [u : 0]$ is the line $L$ in $\mathbb{C}P^n \subseteq \mathbb{C}P^{n+1}$. The vector $((1 - |t|) u, \bar{t})$ is never $0$, so $G$ is well defined.

The map $(u, t) \mapsto (\mathbb{C} u, t u)$ from $S^{2n+1} \times D^2$ onto $D(\gamma)$ is continuous, and it goes from a compact space to a Hausdorff space, so it is a quotient map. The map $(u, t) \mapsto [(1 - |t|) u : \bar{t}]$ is continuous and constant on its fibres, so $G$ is continuous. It maps $S(\gamma)$, where $|t| = 1$, to the point $[0 : \cdots : 0 : 1]$. So $G$ induces a continuous map $\bar{G} \colon \operatorname{Th}(\gamma) \to \mathbb{C}P^{n+1}$ with $\bar{G}(\infty) = [0 : \cdots : 0 : 1]$.

$\bar{G}$ is bijective. A point $[x : y]$ with $x = 0$ is the image of $\infty$ only. Let $x \neq 0$. A preimage $(L, t u)$ with $|t| < 1$ must have $L = \mathbb{C} x$, since $1 - |t| > 0$. Take $u = x / |x|$ and $t = \bar{y} / (|x| + |y|)$. Then $|t| < 1$, and $((1 - |t|) u, \bar{t}) = (x, y) / (|x| + |y|)$. This is one preimage. For a fixed unit vector $u$ of $L$, let $[(1 - |t|) u : \bar{t}] = [(1 - |s|) u : \bar{s}]$. The factor $\mu$ between the two vectors is real and positive, by the first part, and $1 - |t| = \mu (1 - |s|)$, $\bar{t} = \mu \bar{s}$. So $|t| = \mu |s|$, then $\mu = 1$ and $t = s$. The space $\operatorname{Th}(\gamma)$ is compact, as a quotient of $D(\gamma)$, and $\mathbb{C}P^{n+1}$ is Hausdorff. So $\bar{G}$ is a homeomorphism.

(c) By (a), (b), @lem:thsm-disc and @thm:thsm-thom, for $j \geq 1$
$$ H^j(\mathbb{C}P^{n+1}) \cong H^j(\mathbb{C}P^{n+1}, \mathrm{pt}) \cong H^j(D(\gamma), S(\gamma)) \cong H^j(\gamma, \gamma_0) \cong H^{j-2}(\mathbb{C}P^n) . $$
So the groups of $\mathbb{C}P^{n+1}$ are $\mathbb{Z}$ in the degrees $0, 2, \dots, 2n + 2$ and $0$ otherwise, if those of $\mathbb{C}P^n$ are $\mathbb{Z}$ in the degrees $0, 2, \dots, 2n$. Induction from $\mathbb{C}P^0 = \mathrm{pt}$ gives the groups of @thm:cup-projective. The class $u_\gamma$ becomes a generator of $H^2(\mathbb{C}P^{n+1})$. The ring structure needs more, for example part 6 of @prop:thsm-euler, which gives $u_\gamma \cup u_\gamma = \varphi(e(\gamma))$.
:::

::: solution exr:thsm-lean
(a) A proof that Lean accepts:

```lean
import Mathlib

open Module

theorem alternating_sum_four {K U V W X : Type*} [Field K]
    [AddCommGroup U] [Module K U] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [AddCommGroup X] [Module K X]
    [FiniteDimensional K U] [FiniteDimensional K V]
    [FiniteDimensional K W] [FiniteDimensional K X]
    (f : U →ₗ[K] V) (g : V →ₗ[K] W) (h : W →ₗ[K] X)
    (hf : Function.Injective f) (hfg : LinearMap.range f = LinearMap.ker g)
    (hgh : LinearMap.range g = LinearMap.ker h) (hh : Function.Surjective h) :
    (finrank K U : ℤ) - finrank K V + finrank K W - finrank K X = 0 := by
  have h1 := LinearMap.finrank_range_add_finrank_ker g
  have h2 := LinearMap.finrank_range_add_finrank_ker h
  have h3 := LinearMap.finrank_range_of_inj hf
  rw [← hfg, h3] at h1
  rw [← hgh, LinearMap.range_eq_top.mpr hh, finrank_top] at h2
  omega
```

The lemma `LinearMap.finrank_range_add_finrank_ker` is the rank theorem: the dimension of the range plus the dimension of the kernel is the dimension of the domain. We use it for $g$ and for $h$. The lemma `LinearMap.finrank_range_of_inj` says that an injective map has a range of the dimension of its domain. The first `rw` replaces $\ker g$ by the range of $f$ and then by $\dim U$. So `h1` says $\dim \operatorname{im} g + \dim U = \dim V$. The second `rw` replaces $\ker h$ by the range of $g$, and the range of $h$ by the whole space, whose dimension is $\dim X$. So `h2` says $\dim X + \dim \operatorname{im} g = \dim W$. The tactic `omega` solves the linear arithmetic over the natural numbers and the integers. Lean 4 with Mathlib accepts the proof.

(b) Write $\dim$ for the dimension over $\mathbb{Q}$, and $e_j \colon H^j(B) \to H^{j+k}(B)$ for the map $\cup e(E)$. The space $B$ is a finite CW complex, so each group $H^j(B; \mathbb{Q})$ has finite dimension and is $0$ for large $j$, by cellular homology and @thm:coh-uct. The exact sequence $0 \to \ker e_j \to H^j(B) \to H^{j+k}(B) \to \operatorname{coker} e_j \to 0$ and (a) give
$$ \dim \operatorname{coker} e_j - \dim \ker e_j = \dim H^{j+k}(B) - \dim H^j(B) . $$
By @eq:obst-sphere-split with $\mathbb{Q}$, $\dim H^i(S(E)) = \dim \operatorname{coker} e_{i-k} + \dim \ker e_{i-k+1}$. So
$$ \chi(S(E)) = \sum_j \bigl( (-1)^{j+k} \dim \operatorname{coker} e_j + (-1)^{j+k-1} \dim \ker e_j \bigr) . $$
By the first display, this is
$$ \chi(S(E)) = (-1)^k \sum_j (-1)^j \bigl( \dim H^{j+k}(B) - \dim H^j(B) \bigr) . $$
The sum of the terms $(-1)^j \dim H^{j+k}(B)$ is $(-1)^k \chi(B)$. So $\chi(S(E)) = (-1)^k \bigl( (-1)^k \chi(B) - \chi(B) \bigr) = (1 - (-1)^k) \chi(B)$.

Checks. For $S(TS^2) \cong \mathbb{R}P^3$, $k = 2$, and the rational groups are $\mathbb{Q}, 0, 0, \mathbb{Q}$, so $\chi = 0$. For $S^{2n+1}$ over $\mathbb{C}P^n$, $k = 2$ and $\chi(S^{2n+1}) = 0$. For the trivial line bundle, $k = 1$ and $S(E) = B \times S^0$ is two copies of $B$, so $\chi(S(E)) = 2 \chi(B)$.
:::

::: solution exr:thsm-degree-two
(a) The fibre of $E$ over $[x]$ is the dual of the line $M = \mathbb{C}(x_0^2, x_1^2)$. Let $s_F([x])$ be the linear form on $M$ that maps $(x_0^2, x_1^2)$ to $F(x)$. If we replace $x$ by $\lambda x$, both the vector and the value are multiplied by $\lambda^2$. So $s_F$ is well defined. In the chart $z$ take $x = (z, 1)$. The dual frame of $(z^2, 1)$ is a smooth complex frame of $E$ there, and in it $s_F$ has the coordinate $\sigma(z) = F(z, 1)$. In the same way, in the chart $w$ with $x = (1, w)$, $\sigma'(w) = F(1, w)$. Both expressions are smooth, so $s_F$ is smooth. The charts are holomorphic and the frames are complex, so both preserve the orientations.

For $F = x_0^2 - x_1^2$ we get $\sigma(z) = z^2 - 1$ and $\sigma'(w) = 1 - w^2$. The points $z = \pm 1$ and $w = \pm 1$ are the same two points of $\mathbb{C}P^1$. The derivative of $\sigma$ at $z = \pm 1$ is the multiplication by $2z = \pm 2$. A complex linear map $v \mapsto a v$ has the real determinant $|a|^2$, so both signs are $+1$. By part 4 of @thm:thsm-zeros, $\langle e(E), [\mathbb{C}P^1] \rangle = 2$. This agrees with @eq:obst-pullback-number: the map $g$ has the degree $2$, and $\langle e(\gamma^*), [\mathbb{C}P^1] \rangle = 1$.

(b) In the two charts,
$$ \sigma_t(z) = z^2 - 1 + \frac{t \, z^3}{1 + |z|^2} , \qquad \sigma'_t(w) = 1 - w^2 + \frac{t \, \bar{w}}{1 + |w|^2} . $$
By (a) the charts are positive and the frames preserve the orientations. So the sign of a nondegenerate zero is the sign of the determinant of the derivative of $\sigma$ there. This derivative is the real linear map $v \mapsto a v + b \bar{v}$ with $a = \partial \sigma$ and $b = \bar\partial \sigma$. Write $a = a_1 + i a_2$ and $b = b_1 + i b_2$. In the basis $1, i$ the matrix of the map is
$$ \begin{pmatrix} a_1 + b_1 & b_2 - a_2 \\ a_2 + b_2 & a_1 - b_1 \end{pmatrix} , \qquad \det = a_1^2 - b_1^2 + a_2^2 - b_2^2 = |a|^2 - |b|^2 . $$
So the zero is nondegenerate if $|a| \neq |b|$, and then its sign is the sign of $|a|^2 - |b|^2$.

(c) On the real points $w = -r$ with $r \geq 0$ the value $\sigma'_t(-r) = 1 - r^2 - t r / (1 + r^2)$ is real. It is $1$ at $r = 0$. At $r = 2/t \leq 0.2$ it is at most $1 - 2/(1 + r^2) \leq 1 - 2/1.04 < 0$. So there is a zero $w_0 = -r_0$ with $0 < r_0 < 2/t$. The complex derivatives are
$$ \partial \sigma'_t = -2 w - \frac{t \, \bar{w}^2}{(1 + |w|^2)^2} , \qquad \bar\partial \sigma'_t = \frac{t}{(1 + |w|^2)^2} . $$
At $w_0$, $|\partial \sigma'_t| \leq 2 r_0 + t r_0^2 < 4/t + 4/t \leq 0.8$, and $|\bar\partial \sigma'_t| \geq t / 1.04^2 > 9$. By (b), $w_0$ is nondegenerate with the sign $-1$. If $s_{F_t}$ is transverse, then by part 4 of @thm:thsm-zeros its signs add up to $2$. With one sign $-1$, at least three zeros have the sign $+1$, so there are at least four zeros.

The conjugate linear term wins at $w_0$, as for the section $\bar{z}$ of $\gamma$ in Section 3.6. A numerical search by Newton's method, from a grid of starting points in both charts, finds two zeros with the sign $+1$ for $t = 0$ and $t = 1$. For $t = 3$ and $t = 10$ it finds four zeros, three with the sign $+1$ and one with the sign $-1$. For $t = 10$ the last one is at $w \approx -0.09999$.
:::

::: solution exr:thsm-odd-dim
(a) Orient $M$ and $TM$. By part 3 of @prop:thsm-euler, $2 e(TM) = 0$, so $2 \langle e(TM), [M] \rangle = 0$ in $\mathbb{Z}$. By @thm:thsm-tangent, $\chi(M) = \langle e(TM), [M] \rangle = 0$.

(b) The proof of part 1 of @thm:thsm-zeros uses no orientation, as the proof of @lem:obst-mod-two-zeros says. So there is a field $V$ with nondegenerate zeros. The field $-V$ has the same zeros. In a chart at a zero $p$, $V$ is a map $v$ with an invertible derivative $dv_p$, and $-V$ is $-v$. By part 1 of @lem:oint-index-diffeo, $\operatorname{ind}_p(V) = \operatorname{sign} \det dv_p$ and $\operatorname{ind}_p(-V) = \operatorname{sign} \det(-dv_p) = (-1)^n \operatorname{ind}_p(V) = -\operatorname{ind}_p(V)$. By @thm:oint-poincare-hopf, which holds for each closed manifold, $\chi(M) = \sum_p \operatorname{ind}_p(V)$ and $\chi(M) = \sum_p \operatorname{ind}_p(-V) = -\chi(M)$. So $\chi(M) = 0$.
:::

::: solution exr:thsm-hyperplane
(a) The value $s(L)$ is $0$ exactly if $v_n = 0$ for all $v \in L$, that is, if $L \in H$. Let $L_0 \in H$. Some coordinate $j < n$ is not $0$ on $L_0$. Let $f(z)$ have the coordinate $1$ at the place $j$ and the coordinates $z_l$ at the other places. In the holomorphic chart of the lines $L = \mathbb{C} f(z)$, the map $f$ is a complex frame of $\gamma$. In the dual frame, $s$ has the coordinate $\sigma(z) = s(L)(f(z)) = z_n$. Its derivative is the projection onto the coordinate $z_n$, which is onto. So $s$ is transverse to the zero section, and in the chart $H$ is the set $z_n = 0$.

(b) Let $z \in H$. In the chart, $T_z \mathbb{C}P^n = \mathbb{C}^{n-1} \oplus \mathbb{C}$, with $T_z H = \mathbb{C}^{n-1} \oplus 0$, and $ds_z$ is the projection $P$ onto the last factor, followed by the frame. The orientation of $\nu_z$ in part 2 of @thm:thsm-zeros makes $ds_z|_{\nu_z}$ preserve the orientations. So vectors $n_1, n_2 \in \nu_z$ with $P n_1 = 1$ and $P n_2 = i$ form a positive basis of $\nu_z$. Let $b$ be a positive basis of $T_z H$ for its complex orientation, made from a complex basis. The vectors $n_1$ and $n_2$ differ from $(0, 1)$ and $(0, i)$ by vectors of $T_z H$. So the basis $n_1, n_2, b$ differs from $(0, 1), (0, i), b$ by a triangular matrix with $1$ on the diagonal. The basis $b, (0, 1), (0, i)$ is positive for the complex orientation of $\mathbb{C}P^n$. To move the pair $(0, 1), (0, i)$ to the front, each of its two vectors moves past the $2n - 2$ vectors of $b$. This is a permutation with the sign $(-1)^{2(2n-2)} = 1$. So $n_1, n_2, b$ is positive, and @eq:thsm-normal-first gives $H$ its complex orientation.

(c) By Sections 3.6 and 3.9, $e(\gamma^*) = h$. Part 3 of @thm:thsm-zeros gives $h \frown [\mathbb{C}P^n] = i_*[\mathbb{C}P^{n-1}]$. The bundle $\gamma^*$ over $\mathbb{C}P^n$ restricts to $\gamma^*$ over $\mathbb{C}P^{n-1}$, so $i^* h$ is the class $h$ of $\mathbb{C}P^{n-1}$, by part 1 of @prop:thsm-euler. With part 2 of @prop:pdual-cap-cup and part 1 of the same proposition,
$$ \langle h^n, [\mathbb{C}P^n] \rangle = \langle h^{n-1}, h \frown [\mathbb{C}P^n] \rangle = \langle h^{n-1}, i_* [\mathbb{C}P^{n-1}] \rangle = \langle (i^* h)^{n-1}, [\mathbb{C}P^{n-1}] \rangle . $$
For $n = 1$ the right side is $\langle 1, [\mathrm{pt}] \rangle = 1$. Induction on $n$ gives $\langle h^n, [\mathbb{C}P^n] \rangle = 1$.
:::

::: solution exr:thsm-diagonal
(a) Let $e \colon \nu \to U$ be the tube and $s_0$ the zero section of $\nu$. Then $i = e \circ s_0$, as maps into $U \subseteq M$. Write $j$ for the maps of pairs that forget the relative parts. Then
$$ i^* \tau_Z = s_0^* e^* j^* (\tau'_Z|_U) = s_0^* j^* e^* (\tau'_Z|_U) = s_0^* j^* u_\nu = e(\nu) . $$

(b) At $(x, x)$ the tangent space of $M \times M$ is $T_xM \times T_xM$, and that of $\Delta$ is $\{ (w, w) \}$. A vector $(a, b)$ is orthogonal to all vectors $(w, w)$ exactly if $a + b$ is orthogonal to $T_xM$. Since $a + b \in T_xM$, this means $b = -a$. So $\nu_{(x, x)} = \{ (-w, w) \}$, and $w \mapsto (-w, w)$ is an isomorphism $TM \cong \nu$ over $x \mapsto (x, x)$. Let $w_1, \dots, w_n$ be a positive basis of $T_xM$. The basis $(w_1, 0), \dots, (w_n, 0), (0, w_1), \dots, (0, w_n)$ of $T_{(x,x)}(M \times M)$ is positive. In it, the basis $(-w_l, w_l)_l$ of $\nu$ followed by the basis $(w_l, w_l)_l$ of $T \Delta$ has the matrix
$$ \begin{pmatrix} -I & I \\ I & I \end{pmatrix} , \qquad \det = \det(-I \cdot I - I \cdot I) = (-2)^n , $$
since the blocks commute. So the rule @eq:thsm-normal-first makes $(w_l, w_l)_l$ positive exactly if $n$ is even. This means that $\Delta$ has $(-1)^n$ times the orientation of $M$.

(c) Let $d \colon M \to \Delta$ be the diagonal map. By (b), $[\Delta] = (-1)^n d_*[M]$, and $d^* \nu \cong TM$ preserves the orientations. By @prop:thsm-dual-class, parts 1 and 2 of @prop:pdual-cap-cup, and (a),
$$ \langle \tau_\Delta \cup \tau_\Delta, [M \times M] \rangle = \langle \tau_\Delta, \tau_\Delta \frown [M \times M] \rangle = \langle i^* \tau_\Delta, [\Delta] \rangle = \langle e(\nu), [\Delta] \rangle = (-1)^n \langle e(TM), [M] \rangle . $$
By @thm:thsm-tangent this is $(-1)^n \chi(M)$. For odd $n$, $\chi(M) = 0$ by @exr:thsm-odd-dim. So the value is $\chi(M)$ for each $n$.
:::

::: solution exr:thsm-hopf
(a) Let $C_f$ be the quotient of $S^k \sqcup D^{2k}$ by $y \sim f(y)$ for $y \in S^{2k-1}$. Define $\Psi \colon C_f \to \operatorname{Th}(E)$ by $q(0_b)$ on $b \in S^k$, and on the disc by
$$ \Psi(y) = q \bigl( (1 - |y|) \, \psi(y / |y|) \bigr) \ \ (y \neq 0) , \qquad \Psi(0) = \infty . $$
For $|y| = 1$ the vector is the zero vector over $p(\psi(y)) = f(y)$, so $\Psi$ respects the relation. Near $y = 0$ the vectors have a length more than $\tfrac12$, so their images lie in the neighbourhood $q(D_>)$ of $\infty$. The neighbourhoods $q(\{ |v| > 1 - r \})$ show that $\Psi$ is continuous at $0$. So $\Psi$ is continuous. It is bijective: $\infty$ comes from $y = 0$, the zero vectors come from $S^k$, and a vector $r u$ with $u \in S(E)$ and $0 < r < 1$ comes from exactly one point $y = (1 - r) \psi^{-1}(u)$. The space $C_f$ is compact. The space $\operatorname{Th}(E)$ is the one-point compactification of $E$, by the remark after @def:cobd-thom-space, since the base $S^k$ is compact. The space $E$ is locally compact and Hausdorff, so $\operatorname{Th}(E)$ is Hausdorff. Hence $\Psi$ is a homeomorphism.

(b) By (a), (a) of @exr:thsm-thom-space, @lem:thsm-disc and @thm:thsm-thom, we have isomorphisms
$$ H^j(C_f) \cong H^j(\operatorname{Th}(E), \infty) \cong H^j(E, E_0) \cong H^{j-k}(S^k) \qquad (j \geq 1) , $$
and they respect cup products, since the maps are induced by maps of pairs. So $a$ corresponds to $\pm u_E$, and $b$ to $\pm \varphi(\sigma)$, where $\sigma$ generates $H^k(S^k)$ with $\langle \sigma, [S^k] \rangle = 1$. Let $m = \langle e(E), [S^k] \rangle$, so that $e(E) = m \sigma$. By part 6 of @prop:thsm-euler, $u_E \cup u_E = \varphi(e(E)) = m \, \varphi(\sigma)$. So $a \cup a = \pm m \, b$, and $H(f) = \pm m$.

(c) In @thm:thsm-gysin take the part $H^{k-1}(S(E)) \to H^0(S^k) \to H^k(S^k) \to H^k(S(E))$, where the middle map is $\cup e(E)$. Here $S(E) \cong S^{2k-1}$, and $0 < k - 1 < k < 2k - 1$ because $k \geq 2$. So the outer groups are $0$, and $\cup e(E)$ is an isomorphism $\mathbb{Z} \to \mathbb{Z}$. It maps $1$ to $e(E)$, so $e(E)$ generates $H^k(S^k)$, and $m = \pm 1$. By (b), $H(f) = \pm 1$.

(d) For $\gamma$ over $\mathbb{C}P^1 \cong S^2$, $k = 2$, and Section 3.5 gives $S(\gamma) \cong S^3$, with $p$ as the quotient map. So $f$ is the map $S^3 \to \mathbb{C}P^1$ of Hopf, and $H(f) = \pm 1$, as in @thm:cup-hopf-map. For $\gamma_{\mathbb{H}}$ over $\mathbb{H}P^1 \cong S^4$, $k = 4$ and $S(\gamma_{\mathbb{H}}) \cong S^7$, by Section 3.5. So the quotient map $S^7 \to \mathbb{H}P^1 \cong S^4$ has the Hopf invariant $\pm 1$. Both cases have $k \geq 2$, as @def:cup-hopf-invariant needs.
:::

::: solution exr:thsm-complexified
(a) On each fibre, $V \otimes_{\mathbb{R}} \mathbb{C} \to V \oplus V$, $v \otimes (a + i b) \mapsto (a v, b v)$, is a real linear isomorphism. It is defined without choices, so in local trivializations it is a constant matrix. So it gives an isomorphism of real bundles $E \cong TS^2 \oplus TS^2$.

(b) By @exr:swhc-sphere, $w(TS^2) = 1$. The Whitney formula gives $w(E) = w(TS^2)^2 = 1$, so $w_1(E) = 0$ and $w_2(E) = 0$. By @prop:swhc-orientable, $E$ is orientable. Orient it. The sphere $S^2$ is a CW complex that equals its $2$-skeleton, and $E$ has the rank $4 \geq 3$. So @thm:swhc-w2 shows that $E$ is trivial.

(c) The class $e(E)$ lies in $H^4(S^2) = 0$. So it is $0$ for every bundle of rank $4$ over $S^2$, trivial or not.
:::
