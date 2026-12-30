---
title: Solutions
---

## Check yourself

::: answer chk:clto-opening
1. The empty set gives $A_{\varnothing}([n]) = \varnothing^{n}$. This is a set with one element for $n = 0$ and the empty set for $n \ge 1$, so $A_{\varnothing} \cong \mathsf{FinSet}(-, [0])$. The point is the evaluation at $[0]$, and its inverse image sends $F$ to $F([0])$. It sends $U$ to $[0] = \varnothing$, and so each functor $F$ with $F([0]) = \varnothing$.
2. Let $s$ be the geometric morphism from $[\mathsf{FinSet}, \mathsf{Set}]$ to itself that classifies $U \times U$, and let $f$ classify $X$. Then $(s f)^\ast U \cong f^\ast (U \times U) \cong f^\ast U \times f^\ast U \cong X \times X$, since $f^\ast$ preserves products. By @thm:clto-object-classifier, $s f$ is isomorphic to the geometric morphism that classifies $X \times X$. The inverse image $s^\ast$ sends $U$ to $U \times U$, that is, $[n] \mapsto [n] \times [n]$.
:::

::: answer chk:clto-theories
1. $\top \vdash_{y : B} \exists x \colon A \, (f(x) = y)$.
2. Yes, it is geometric: it has no $\Rightarrow$, no $\forall$ and no $\neg$. It is also coherent, since its only join has two parts. It is not regular.
:::

::: answer chk:clto-deduction
1. Rule 6 twice gives $(P \wedge P') \vee (P \wedge Q') \vee (Q \wedge P') \vee (Q \wedge Q')$, with rule 3 for the order of the parts of a meet. It has $4$ regular formulas.
2. Rule 1 gives $\exists y \, \varphi \vdash_{\vec{x}} \exists y \, \varphi$. The variable $y$ is not free in $\exists y \, \varphi$, so rule 5 read upwards gives $\varphi \vdash_{\vec{x}, y} \exists y \, \varphi$: a formula implies its existential closure in the larger context.
:::

::: answer chk:clto-syntactic
1. The arrow is $\theta = \{x, y, z . m(x, y) = z\}$. The first property is $\theta \vdash \top \wedge \top$. It is total: $\top \vdash_{x, y} m(x, y) = m(x, y)$ by rule 2, and the existence rule with the witness $m(x, y)$ gives $\top \vdash_{x, y} \exists z \, (m(x, y) = z)$. It is single-valued: from $m(x, y) = z$ and $m(x, y) = z'$, the equality rules give $z = z'$.
2. If the arrow had an inverse, there would be an arrow $\theta \colon \{() . \top\} \to \{x . \top\}$, with $\top \vdash_{()} \exists x \, \theta$. In the model $\varnothing$ in $\mathsf{Set}$, $\exists x \, \theta$ means $\varnothing \subseteq 1$. So by @thm:clto-soundness the sequent is not provable, and the arrow is not an isomorphism.
:::

::: answer chk:clto-site
1. The inclusions of $\{x, y . x \le y\}$ and $\{x, y . y \le x\}$. Their images have the join $\{x, y . x \le y \vee y \le x\}$, which is $\{x, y . \top\}$ by the axiom.
2. The empty sieve covers $c$ when $\bot$ is the join $c$. On $\{() . \top\}$ this needs $\top \vdash_{()} \bot$, which fails in the model $[1]$, so the answer is no. On $\{x . \bot\}$ the join of the empty family is $\bot$ itself, so the empty sieve covers it.
:::

::: answer chk:clto-classifying-topos
1. Let $f \colon \mathcal{E} \to \mathsf{Set}[\mathbb{T}]$ classify $M$. Then $(f g)^\ast G_{\mathbb{T}} \cong g^\ast f^\ast G_{\mathbb{T}} \cong g^\ast M$, so $f g$ classifies $g^\ast M$.
2. By soundness, $\top \vdash_{()} \bot$ is valid in $G_{\mathbb{T}}$, so $1 \le 0$ in $\operatorname{Sub}(1)$ and $1 \cong 0$. Then each object $X$ has $X \cong X \times 1 \cong X \times 0 \cong 0$, since $X \times -$ is a left adjoint and keeps the initial object. So all objects are initial, and the topos is equivalent to the category with one object and one arrow.
:::

::: answer chk:clto-examples
1. The ring $\operatorname{ev}_{\mathbb{Z}[x]}(U) = U(\mathbb{Z}[x]) = \mathbb{Z}[x]$, the ring of polynomials in one variable.
2. There is one sort $c$, and the symbol $1_c$ is the identity by group 1. Axiom (F1) says that $M$ is not empty. The only pair $u, u'$ is $1_c, 1_c$, so (F2) says $\top \vdash_{x, x'} \exists z \, (z = x \wedge z = x')$, and any two elements are equal. Axioms (F3) and continuity hold with $h = 1_c$. So the models are the sets with one element. All of them are isomorphic, and $\mathsf{Sh}(\mathcal{C}, J) = \mathsf{Set}$ has one point, as expected.
:::

::: answer chk:clto-points
1. By @thm:clto-object-classifier with $\mathcal{E} = \mathsf{Set}$, the points are the sets, and the transformations are the maps of sets. The point of $[n]$ has the inverse image $\operatorname{ev}_{[n]}$, as in @ex:clto-three.
2. The axioms 1 and 3 have infinite joins, so the theory is not coherent. Its syntactic site has covering sieves that contain no finite covering family, so it is not a coherent site, and @thm:gmor-deligne does not apply. Indeed the topos has no points at all.
:::

::: answer chk:clto-bridges
1. With no equality: $a_1, a_2, b_1, b_2$ all distinct. With one equality: $a_1 = b_1$, $a_1 = b_2$, $a_2 = b_1$ or $a_2 = b_2$, the other points distinct. With two: $a_1 = b_1$ and $a_2 = b_2$, or $a_1 = b_2$ and $a_2 = b_1$. This gives $1 + 4 + 2 = 7$.
2. The generic model is $\mathsf{y}(\{1\})$. The equivalence of @prop:clto-schanuel-site sends it to $\Phi(\{1\}) = \operatorname{Inj}(\{1\}, \mathbb{N}_{>0}) \cong \mathbb{N}_{>0}$, with $g \cdot n = g(n)$. The relation $\#$ is the image of $\Phi(\{1, 2\})$, the set of pairs $(m, n)$ with $m \ne n$, with the action on both entries.
:::

## Exercises

::: solution exr:clto-graph
The theory has no axioms besides $\top \vdash_{x : V} \exists e \colon E \, (s(e) = x \vee t(e) = x)$. In $\mathsf{Set}$ this says that each vertex is the source or the target of some edge. The formula has a finite join and no infinite one, so the theory is coherent. Let $G$ have the vertices $a, b$ and one edge $e$ from $a$ to $b$. Then $G \times G$ has the four vertices $(a, a)$, $(a, b)$, $(b, a)$, $(b, b)$ and the one edge $(e, e)$, from $(a, a)$ to $(b, b)$. So $(a, b)$ is an end of no edge, and $G \times G$ is not a model.
:::

::: solution exr:clto-injective
For the first sentence, take $f(x) = f(y) \vdash_{x, y} x = y$. For the second, take the two sequents $\top \vdash_{x} \exists y \, R(x, y)$ and $R(x, y) \wedge R(x, z) \vdash_{x, y, z} y = z$. In $\mathsf{Set}$, the second sentence says that each $x$ has some $y$ with $R(x, y)$, and that each $z$ with $R(x, z)$ is equal to this $y$. The first sequent gives the existence, and the second gives that two such elements are equal. Conversely, the sentence gives both sequents.
:::

::: solution exr:clto-empty-sort
A model in $\mathcal{E}$ is an object $X = MA$ with $X = [\![ x . \top ]\!] \le [\![ x . \bot ]\!] = 0$ in $\operatorname{Sub}(X)$. So $0 \to X$ is an isomorphism, and $X$ is initial. Between two initial objects there is exactly one arrow. So $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$ is equivalent to the category with one object and one arrow, and $f^\ast$ keeps the initial object. By @prop:gmor-to-sets, $\mathsf{Geom}(\mathcal{E}, \mathsf{Set})$ is equivalent to the same category. So $\mathsf{Set}$ classifies $\mathbb{T}$, and the generic model is $\varnothing$.

The axiom $\top \vdash_{()} \bot$ says $1 \le 0$ in $\operatorname{Sub}(1)$. Only the trivial topos has a model, as in the answer to @chk:clto-classifying-topos, and the classifying topos is trivial. The two axioms differ, since a variable cannot be dropped from a context.
:::

::: solution exr:clto-sierpinski
There are no sorts, so the only context is $()$, and the atomic formula is $p$. A formula in regular normal form is a meet of copies of $p$ and $\top$, so it is equivalent to $\top$ or to $p$. By @lem:clto-normal-form each formula is a join of these. So it is equivalent to $\bot$, to $p$ or to $\top$, and $\bot \vdash p \vdash \top$. The three classes differ, by @thm:clto-soundness for the two models in $\mathsf{Set}$, with $p$ false and with $p$ true.

An arrow $\{() . \varphi\} \to \{() . \psi\}$ is a formula $\theta$ in context $()$ with $\theta \vdash \varphi \wedge \psi$ and $\varphi \vdash \theta$. Single-valuedness is empty. So $\theta \dashv\vdash \varphi$, and an arrow exists exactly when $\varphi \vdash \psi$. Thus $\mathcal{C}_{\mathbb{T}}$ is the chain $\bot < p < \top$. The empty sieve covers $\bot$. Each sieve on $p$ or on $\top$ that does not contain the identity has a join at most $\bot$ or $p$, so only the maximal sieve covers.

A sheaf $F$ has $F(\bot) = 1$, from the empty sieve, and no other condition. So a sheaf is a map $F(\top) \to F(p)$, and the arrows of sheaves are the commutative squares. This is $\mathsf{Set}^{\to}$, with $X_1 = F(\top)$ and $X_0 = F(p)$. The generic model is $\mathsf{y}(p) \subseteq \mathsf{y}(\top) = 1$, the object $\varnothing \to 1$ inside $1 \to 1$. The points are the two models in $\mathsf{Set}$, with one arrow from the point where $p$ is false to the point where $p$ is true. The same category is the topos of sheaves on the Sierpiński space $\{0, 1\}$ with the open sets $\varnothing$, $\{1\}$ and $\{0, 1\}$.
:::

::: solution exr:clto-fields
1. We use @cor:intl-site-forcing on the site of open sets of $X$, where the covering sieves come from the open covers. A section $s \in R(V)$ forces $x = 0$ when $s = 0$. It forces $\exists y \, (x y = 1)$ when $V$ has a cover on each part of which $s$ has an inverse. Inverses are unique, so they glue, and this means that $s$ is a unit in $R(V)$. By part 2 of the corollary, $s$ forces the join when $V$ has a cover by parts on which $s$ is $0$ or a unit. The axiom with $\top$ on the left asks this for each $s$. The stage $V$ forces $0 = 1$ when $0 = 1$ in $R(V)$, and it forces $\bot$ when the empty family covers $V$, that is, when $V = \varnothing$. So $0 = 1 \vdash \bot$ says $R(V) \ne 0$ for $V \ne \varnothing$.
2. Let $s \in R(X)$. Let $V_0$ be the union of the open sets on which $s$ restricts to $0$, and $V_1$ the union of those on which it is a unit. The sheaf condition gives $s = 0$ on $V_0$, and $s$ is a unit on $V_1$, as inverses glue. By part 1, $V_0 \cup V_1 = X$. On $V_0 \cap V_1$, $0$ is a unit, so $R(V_0 \cap V_1) = 0$, and $V_0 \cap V_1 = \varnothing$. Since $X$ is connected, $V_0 = X$ or $V_1 = X$. So $s$ is $0$ or a unit, and $0 \ne 1$ in $R(X)$ as $X \ne \varnothing$. Thus $R(X)$ is a field.
3. Take the section $s(t) = t$ on $\mathbb{R}$. An open set $W$ that contains $0$ also contains other points, so $s$ is not $0$ on $W$. And $s(0) = 0$, so $s$ has no inverse on $W$. Thus no cover of $\mathbb{R}$ is as in part 1, and $\mathcal{C}_{\mathbb{R}}$ is not a model. In contrast, the sheaf of locally constant functions with values in a field is a model.
:::

::: solution exr:clto-groups
The generic group is $U$, with $U(B) = B$. In a topos of presheaves, the meaning of an equation is taken at each stage (@cor:intl-site-forcing). So $[\![ x . x x = e ]\!](B) = \{ b \in B : b b = e \}$. Let $Z = \langle x \mid x x = e \rangle$. A homomorphism $Z \to B$ is fixed by the image $b$ of $x$, and each $b$ with $b b = e$ occurs. So $\mathsf{Grp}_{\mathrm{fp}}(Z, B) \cong \{ b : b b = e \}$, naturally in $B$, and the subobject is representable. This agrees with $[\![ \vec{x} . \varphi ]\!]_{G_{\mathbb{T}}} = \mathsf{y}\{\vec{x} . \varphi\}$ of Section 10.6.

A sequent $\top \vdash \psi$ is valid when each tuple at each stage satisfies $\psi$ there. At the stage $B = \langle x, y \mid \; \rangle$, the free group on two letters, $x y \ne y x$. So the first sequent is not valid. In presheaves, a join of subobjects is the union at each stage. At the stage $\langle x \mid \; \rangle \cong \mathbb{Z}$, the letter $x$ has no power $x^n = e$ with $n \ge 1$. So the second sequent is not valid either.
:::

::: solution exr:clto-orders
1. A linear order $\le$ on a set gives $x < y$ for $x \le y$ and $x \ne y$. A strict order $<$ gives $x \le y$ for $x < y$ or $x = y$. These maps are inverse to each other, and each sends a model to a model.
2. A homomorphism of models of $\mathbb{T}_{<}$ in $\mathsf{Set}$ keeps $<$. If $x \ne y$, then $x < y$ or $y < x$, so $h(x) \ne h(y)$. So each arrow of $\mathsf{Mod}_{\mathbb{T}_{<}}(\mathsf{Set})$ is injective, and so mono. In $\mathsf{Mod}_{\mathbb{T}_{\le}}(\mathsf{Set})$ the map from $\{0 < 1\}$ to $\{0\}$ is monotone, and it is not mono: the two maps from $\{0\}$ to $\{0 < 1\}$ have the same composite with it. An equivalence is faithful, and a faithful functor reflects monos. So the two categories are not equivalent. They are the categories of points of the classifying toposes, so the toposes are not equivalent.
3. Call the new theory $\mathbb{T}'$. In $\mathbb{T}_{<}$, put $x \le' y$ for $x < y \vee x = y$ and $x \#' y$ for $x < y \vee y < x$. In $\mathbb{T}'$, put $x <' y$ for $x \le y \wedge x \# y$. The axioms hold for the new symbols, by these derivations.
   - From $x \# y$ and $y = x$ follows $x \# x$, so $\bot$. Thus $\mathbb{T}'$ proves $x \# y \vdash y \# x$, by the axiom $y = x \vee y \# x$ and rule 6.
   - In $\mathbb{T}'$: $x <' x$ gives $x \# x$, so $\bot$. For transitivity, let $x \le y$, $x \# y$, $y \le z$, $y \# z$. Then $x \le z$. By the axiom, $x = z$ or $x \# z$. If $x = z$, then $y \le x$ and $x \le y$, so $x = y$, and $x \# y$ gives $\bot$. So $x \# z$. For trichotomy, combine $x \le y \vee y \le x$ with $x = y \vee x \# y$ and the symmetry of $\#$.
   - In $\mathbb{T}_{<}$: $x \#' x$ gives $x < x$, so $\bot$. The axiom of trichotomy gives $x = y \vee x \#' y$ and $x \le' y \vee y \le' x$. For antisymmetry, distribute $(x < y \vee x = y) \wedge (y < x \vee y = x)$. The part $x < y \wedge y < x$ gives $x < x$ by transitivity, and the other parts give $x = y$.

   The translations are inverse up to provable equivalence. In $\mathbb{T}_{<}$, $(x < y \vee x = y) \wedge (x < y \vee y < x) \dashv\vdash x < y$, since the parts with $x = y$ and with $y < x$ give $x < x$. In $\mathbb{T}'$, $(x \le y \wedge x \# y) \vee x = y \dashv\vdash x \le y$ by the axiom $x = y \vee x \# y$, and $(x \le y \wedge x \# y) \vee (y \le x \wedge y \# x) \dashv\vdash x \# y$ by linearity and symmetry. By @thm:clto-soundness, the translations give inverse maps between the models in each topos. By @lem:clto-homomorphisms, a homomorphism keeps the defined relations. So the categories of models are isomorphic. By @prop:clto-inverse-image, $f^\ast$ keeps the meaning of the defining formulas, so the isomorphisms commute with $f^\ast$. Thus $\mathbb{T}'$ and $\mathbb{T}_{<}$ are Morita equivalent.
:::

::: solution exr:clto-torsion
On a discrete space, the open sets $\{n\}$ for $n \in V$ cover $V$, and a sheaf $F$ has $F(V) = \prod_{n \in V} F(\{n\})$. So $G$ is a sheaf, and the products of groups make it a group in $\mathsf{Sh}(X)$. By @prop:shfs-subsheaves, the join of the subsheaves $[\![ x . x^k = e ]\!]$ is the closure of their union. So a section $s \in G(V)$ lies in $[\![ x . \bigvee_{k \ge 1} x^k = e ]\!]$ when $V$ has an open cover on each part of which $s$ has finite order. Cover $V$ by the sets $\{n\}$. On $\{n\}$, the section lies in $\mathbb{Z}/(n + 1)$, and its power $n + 1$ is $e$. So $G$ is a model.

Let $s = (1, 1, 1, \dots) \in G(X)$. If $s^k = e$ for some $k \ge 1$, then $n + 1$ divides $k$ for each $n$, which fails for $n = k$. So $s$ has infinite order. The group $G(X)$ is $\gamma_\ast G$, a direct image, so this agrees with Section 10.2.
:::

::: solution exr:clto-not-provable
In $\mathsf{Set}$ each letter is true or false. If $q$ is true, the axioms are those of @ex:clto-onto-reals, and they give a map from $\mathbb{N}$ onto $\mathbb{R}$, which does not exist. So $q$ is false in each model, and $q \vdash \bot$ is valid in each one. The structure with all letters false is a model, since each left side is false.

Let $\mathcal{E}$ and $V_{n, r}$ be as in the proof of @prop:clto-onto-reals. Put $q = 1$ and $p_{n, r} = V_{n, r}$. Then $[\![ q \wedge \varphi ]\!] = [\![ \varphi ]\!]$, so each new axiom holds since the old one holds. And $[\![ q ]\!] = 1 \ne 0$. By @thm:clto-soundness, the theory does not prove $q \vdash \bot$.

Let $Q = [\![ q ]\!]$ in the generic model, a subobject of $1$ in the classifying topos. Each point $x$ corresponds to a model in $\mathsf{Set}$, so $x^\ast Q = 0$. The two inclusions $\iota_1, \iota_2 \colon Q \to Q + Q$ have $x^\ast \iota_1 = x^\ast \iota_2$, since both start at $0$. If the points separated maps, then $\iota_1 = \iota_2$. Sums are disjoint (@thm:gira-giraud), so the pullback of $\iota_1$ and $\iota_2$ is $0$. With $\iota_1 = \iota_2$ this pullback is $Q$, so $Q \cong 0$. Then $q \vdash \bot$ is valid in the generic model, and @thm:clto-completeness gives a proof, which does not exist. So the topos does not have enough points.
:::

::: solution exr:clto-germs
The point $x$ has the stalk functor as its inverse image, so $x^\ast \mathcal{C}_X$ is the ring of germs at $x$. By @ex:clto-continuous-functions, $\mathcal{C}_X$ is a local ring, and by @prop:clto-inverse-image its stalk is a local ring in $\mathsf{Set}$. A germ of $f$ with $f(x) \ne 0$ is a unit, since $f$ has no zero near $x$ and $1 / f$ is continuous there. A germ with $f(x) = 0$ is not a unit, since $(f g)(x) = 0 \ne 1$. So the non-units are the germs that vanish at $x$, and they form the maximal ideal.

On the line, the functions $t \mapsto t$ and $t \mapsto 1 - t$ have the zeros $0$ and $1$. So neither is a unit in $\mathcal{C}(\mathbb{R})$, and their sum is $1$. Thus $\mathcal{C}(\mathbb{R})$ is not local. It is $\gamma_\ast \mathcal{C}_{\mathbb{R}}$, a direct image.
:::

::: solution exr:clto-lean-frame
The formulas form an inductive type with letters, $\top$, binary meets and joins over any type of indices. The proof is the induction of @lem:clto-normal-form. A letter is a join of one meet, and $\top$ is a join of the empty meet. For a meet of two joins, the frame law `iSup_inf_iSup` gives a join over pairs of indices, and `Finset.inf_union` joins the two finite sets. For a join of joins, `iSup_sigma` gives a join over a sigma type. We compiled this file with Mathlib on our test machine.

```lean
import Mathlib.Order.CompleteBooleanAlgebra
import Mathlib.Data.Finset.Lattice.Fold

universe u v

/-- Geometric formulas of propositional logic over the letters `P`:
letters, truth, binary meets and joins over any type of indices. -/
inductive GForm (P : Type u) : Type (u + 1)
  | letter : P → GForm P
  | top : GForm P
  | conj : GForm P → GForm P → GForm P
  | join : (ι : Type u) → (ι → GForm P) → GForm P

namespace GForm

variable {P : Type u}

/-- The value of a formula in a frame, for a value of each letter. -/
def eval {α : Type v} [Order.Frame α] (w : P → α) : GForm P → α
  | letter p => w p
  | top => ⊤
  | conj φ ψ => eval w φ ⊓ eval w ψ
  | join _ φ => ⨆ i, eval w (φ i)

/-- Each formula is a join of finite meets of letters, with one family of
finite sets of letters that serves in every frame. -/
theorem normal_form [DecidableEq P] (φ : GForm P) :
    ∃ (I : Type u) (S : I → Finset P), ∀ (α : Type v) [Order.Frame α] (w : P → α),
      eval w φ = ⨆ i, (S i).inf w := by
  induction φ with
  | letter p => exact ⟨PUnit, fun _ => {p}, fun α _ w => by
    simp only [eval, Finset.inf_singleton]
    exact iSup_const.symm⟩
  | top => exact ⟨PUnit, fun _ => ∅, fun α _ w => by
    simp only [eval, Finset.inf_empty]
    exact iSup_const.symm⟩
  | conj φ ψ ihφ ihψ =>
    obtain ⟨I, S, hS⟩ := ihφ
    obtain ⟨K, T, hT⟩ := ihψ
    refine ⟨I × K, fun x => S x.1 ∪ T x.2, fun α _ w => ?_⟩
    rw [eval, hS α w, hT α w, iSup_inf_iSup]
    simp only [Finset.inf_union]
  | join ι φ ih =>
    choose I S hS using ih
    refine ⟨Σ k, I k, fun x => S x.1 x.2, fun α _ w => ?_⟩
    rw [eval, iSup_sigma]
    exact iSup_congr fun k => hS k α w

end GForm
```
:::

::: solution exr:clto-pairs
1. We follow the proof of @thm:clto-algebraic. The category $\mathsf{Pair}$ is small and has finite colimits. The initial object is $([0], \varnothing)$, and the sum of $([n], S)$ and $([m], T)$ is $([n + m], S + T)$. Let $f, g \colon ([n], S) \to ([m], T)$. Their coequalizer is the quotient $q \colon [m] \to [k]$ by the equivalence relation generated by $f(i) \sim g(i)$, with the subset $q(T)$. So $\mathcal{D} = \mathsf{Pair}^{\mathrm{op}}$ has finite limits. By @thm:gmor-diaconescu and @thm:gmor-lex-extension it is enough to show $\mathsf{Lex}(\mathcal{D}, \mathcal{E}) \simeq \mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$, naturally in $\mathcal{E}$.

   Put $\mathsf{x} = ([1], \varnothing)$ and $\mathsf{u} = ([1], \{1\})$. The identity of $[1]$ is an arrow $\mathsf{x} \to \mathsf{u}$ of $\mathsf{Pair}$, and it is epi, since a map of pairs is fixed by its map of sets. So it is a mono $\mathsf{u} \to \mathsf{x}$ in $\mathcal{D}$. Each $([n], S)$ is the sum in $\mathsf{Pair}$ of a copy of $\mathsf{u}$ for each $i \in S$ and a copy of $\mathsf{x}$ for each $i \notin S$. So it is a product of these in $\mathcal{D}$. A map $f \colon ([n], S) \to ([m], T)$ is fixed by its parts at the points $i$, and each part is a sum inclusion composed with an identity of $\mathsf{x}$ or $\mathsf{u}$, or with $\mathsf{x} \to \mathsf{u}$.

   A lex functor $A$ gives $X = A(\mathsf{x})$ and the mono $A(\mathsf{u}) \to X$, a model $M_A$. Conversely, a model $U \subseteq X$ gives $A_M([n], S) = \prod_{i \in [n]} Y_i$ with $Y_i = U$ for $i \in S$ and $Y_i = X$ for $i \notin S$. The map $f$ gives $A_M(f) \colon \prod_j Y'_j \to \prod_i Y_i$ with the component $\pi_{f(i)}$, followed by $U \subseteq X$ when $i \notin S$ and $f(i) \in T$. This is a functor. It sends the initial object and sums to $1$ and products. For the coequalizer $q$ above, $A_M([m], T) = [\![ \vec{y} . \bigwedge_{j \in T} U(y_j) ]\!]$, and the equalizer of $A_M(f)$ and $A_M(g)$ adds the equations $y_{f(i)} = y_{g(i)}$. By the equality rules these equations give $y_j = y_{j'}$ for $j \sim j'$, and $U(y_j)$ for $j \in T$ gives $U$ at each point of the class of $j$. So $A_M(q)$ is mono with this equalizer as its image, and $A_M$ preserves finite limits.

   A lex $A$ is fixed up to isomorphism by $M_A$. Indeed, each object is a finite product of $\mathsf{x}$ and $\mathsf{u}$ and each arrow is built from the projections and $\mathsf{u} \to \mathsf{x}$. So $A \cong A_{M_A}$, and $M_{A_M} = M$. A transformation $\alpha \colon A \Rightarrow B$ is fixed by $\alpha_{\mathsf{x}}$, as $\alpha_{\mathsf{u}}$ is its restriction. Naturality at $\mathsf{u} \to \mathsf{x}$ says that $\alpha_{\mathsf{x}}$ maps $U$ into $U$, that is, it is a homomorphism. The functor $g^\ast$ of a geometric morphism keeps products and monos, so the equivalence is natural. The generic model is the Yoneda functor: $\mathsf{Pair}(\mathsf{x}, -)$ sends $([n], S)$ to $[n]$, and $\mathsf{Pair}(\mathsf{u}, -)$ sends it to $S$.
2. In $\mathsf{Set}$ the complement of $U$ in $X$ is $X \setminus U$. In the presheaf topos, meets and joins of subfunctors are taken at each stage. Let $W$ be a complement of the generic subobject $V \subseteq Y$, with $V \cap W = \varnothing$ and $V \cup W = Y$. At the stage $\mathsf{x}$, the point $1$ is in $Y(\mathsf{x})$ and not in $V(\mathsf{x}) = \varnothing$, so $1 \in W(\mathsf{x})$. The arrow $\mathsf{x} \to \mathsf{u}$ of $\mathsf{Pair}$ sends it to $1 \in W(\mathsf{u})$, since $W$ is a subfunctor. But $V(\mathsf{u}) = \{1\}$, so $1 \in V(\mathsf{u}) \cap W(\mathsf{u})$, a contradiction.
:::

::: solution exr:clto-compactness
1. Let $\mathbb{T}$ have no model in $\mathsf{Set}$. By @thm:clto-coherent-completeness, $\mathbb{T}$ proves $\top \vdash_{()} \bot$, and by Section 10.8 a coherent derivation proves it. Each rule of a coherent derivation has finitely many premises. A well-founded tree with finite branching is finite, since an infinite one has an infinite branch by König's lemma. So the derivation uses a finite set $\mathbb{T}_0$ of axioms, and $\mathbb{T}_0$ proves $\top \vdash_{()} \bot$. By @thm:clto-soundness, a model of $\mathbb{T}_0$ in $\mathsf{Set}$ would have $1 \le \varnothing$, which is false. So some finite subset has no model.
2. Add a relation $\#$ with the axioms $x \# x \vdash_{x} \bot$ and $\top \vdash_{x, y} x = y \vee x \# y$, and for each $n \ge 0$ the axiom $\top \vdash_{x_1, \dots, x_n} \exists y \, \bigwedge_{i} y \# x_i$. The new theory $\mathbb{T}'$ is coherent. A finite subset uses these axioms only for $n \le N$. A model of $\mathbb{T}$ with at least $N + 1$ elements, with $x \# y$ for $x \ne y$, satisfies them. By part 1, $\mathbb{T}'$ has a model $M$ in $\mathsf{Set}$. In $M$, the first two axioms make $\#$ the relation $\ne$. Then the last axioms say that no finite subset is all of $M$, so $M$ is infinite, and it is a model of $\mathbb{T}$.
:::

::: solution exr:clto-dlo
*Extension.* Let $M$ be a model in $\mathsf{Set}$, let $u \colon c \to d$ be in $\mathsf{O}$, and let $a \colon c \to M$ be strictly increasing. Then $a = b u$ for some strictly increasing $b \colon d \to M$. Add the points of $d$ outside $u(c)$ one at a time. A new point lies between two old points, or below all of them, or above all of them, or there is no old point. By density, by the two axioms on ends or by $\top \vdash_{()} \exists x \, \top$, $M$ has a point in the same place.

1. The rational numbers form a model. Let $i \colon c \to d$ and $j \colon c \to e$ be in $\mathsf{O}$. By extension from $[0]$, there is $\alpha \colon d \to \mathbb{Q}$. By extension along $j$, there is $\beta \colon e \to \mathbb{Q}$ with $\beta j = \alpha i$. The finite set $\alpha(d) \cup \beta(e) \subseteq \mathbb{Q}$ is isomorphic to some $[k]$, and $\alpha$ and $\beta$ give $i_2 \colon d \to [k]$ and $j_2 \colon e \to [k]$ with $i_2 i = j_2 j$. This is the condition on squares of @def:gtop-atomic for $\mathsf{O}^{\mathrm{op}}$.
2. By @thm:gmor-continuous and @thm:gmor-filtering, the points are the continuous filtering functors $A \colon \mathsf{O}^{\mathrm{op}} \to \mathsf{Set}$. We follow the proof of @thm:clto-schanuel with $\mathcal{E} = \mathsf{Set}$, where "locally" means "for some element". For $u \colon c' \to c$ in $\mathsf{O}$ we write $A(u) \colon A(c) \to A(c')$. Let $\iota_i \colon [1] \to c$ pick $i$.

   *From models to functors.* Let $A_M(c)$ be the set of strictly increasing maps $c \to M$, with $A_M(u) a = a u$. (F1) holds since $A_M([0])$ has one element. For (F2), the union of the images of $a$ and $a'$ is a finite order $e \subseteq M$, and both maps factor through it. For (F3), $a f = a g$ with $a$ injective gives $f = g$. A nonempty sieve contains some $u \colon c \to d$, and $A_M(u)$ is onto by extension, so $A_M$ is continuous. A homomorphism keeps $<$, so it gives a transformation.

   *From functors to models.* Let $M = A([1])$, and $x < y$ if $(x, y) = (A(\iota_1) a, A(\iota_2) a)$ for some $a \in A([2])$. By (F3), if $A(f) a = A(g) a$, then $h f = h g$ for an injective $h$, so $f = g$. Call this fact (E).

   1. If $z \in A(e)$ and $u, u' \colon [1] \to e$ have $u(1) < u'(1)$, then $A(u) z < A(u') z$: take $a = A(v) z$, where $v \colon [2] \to e$ picks $u(1)$ and $u'(1)$.
   2. $x < x$ fails by (E), since $\iota_1 \ne \iota_2$. By (F2), $x$ and $y$ are $A(u) z$ and $A(u') z$ for some $z$, and by step 1, $x < y$, $x = y$ or $y < x$.
   3. Let $x < y$ come from $p \in A([2])$ and $y < w$ from $q \in A([2])$. By (F2), $p = A(v) z$ and $q = A(v') z$. By (E), $v(2) = v'(1)$. So $v(1) < v'(2)$, and step 1 gives $x < w$.
   4. The map $A(c) \to M^c$, $a \mapsto (A(\iota_i) a)_i$, is injective. If $a$ and $b$ have the same image, (F2) gives $a = A(v) z$ and $b = A(v') z$, and (E) gives $v \iota_i = v' \iota_i$ for each $i$, so $v = v'$.
   5. Its image is the set of strictly increasing tuples. By step 1, the image lies there. Conversely, $A([0])$ is not empty by (F1), and it has one element by step 4. Let $x_1 < \dots < x_n$ with $(x_1, \dots, x_{n - 1})$ the image of $a$. By (F2), $a = A(v) z$ and $x_n = A(v') z$. By steps 1 to 3, $v'(1)$ lies above each $v(i)$. So $v$ and $v'$ give one $w \colon [n] \to e$, and $A(w) z$ has the image $(x_1, \dots, x_n)$.
   6. Continuity makes $A(u)$ onto for each $u$. For $[0] \to [1]$, $M$ is not empty. For $\iota_1$ and $\iota_2 \colon [1] \to [2]$, no point is the largest or the smallest. For the map $[2] \to [3]$ with the image $\{1, 3\}$, each $x < y$ has some $z$ with $x < z < y$, by step 1.

   By steps 4 and 5, $A \cong A_M$. A transformation is fixed by its component at $[1]$, and naturality at $[2]$ shows that this component keeps $<$. So the points are the models in $\mathsf{Set}$, with the maps that keep $<$. With elements at stages, as in the proof of @thm:clto-schanuel, the same steps work in each Grothendieck topos, so the topos classifies the theory.
3. By part 2, an isomorphism of points is an isomorphism of the models. Two countable dense orders without ends are isomorphic by Cantor's theorem (@thm:dfn-cantor). So each point with a countable model is isomorphic to the point of $\mathbb{Q}$.
:::

::: solution exr:clto-add-letter
1. A $\Sigma[p]$-structure is a $\Sigma$-structure $M$ and a subobject $P = [\![ p ]\!]$ of $M() = 1$. The axioms of $\mathbb{T}$ do not use $p$, so the structure is a model when $M$ is a model of $\mathbb{T}$. A homomorphism is a homomorphism $h$ of $\Sigma$-structures with $P \le h_{()}^{-1}(P') = P'$. So $\mathsf{Mod}_{\mathbb{T}[p]}(\mathcal{F}) \cong \mathsf{Mod}_{\mathbb{T}}(\mathcal{F}) \times \operatorname{Sub}_{\mathcal{F}}(1)$, where the poset $\operatorname{Sub}_{\mathcal{F}}(1)$ is a category. By @prop:clto-inverse-image, $f^\ast$ acts on both factors.
2. Write $S_k = \{ g : (g, 1_k) \in S \}$, a sieve on $c$. The maximal sieve covers. For stability, let $(f, h) \colon (c', k') \to (c, k)$. If $f g \in S_k$, then $(f g, h) = (f g, 1_k)(1, h) \in S$. So $((f, h)^\ast S)_{k'}$ contains $f^\ast S_k$, which lies in $J_{\mathbb{T}}(c')$. For transitivity, let $(f, h)^\ast R$ cover for each $(f, h) \in S$. For $g \in S_k$, $((g, 1_k)^\ast R)_k = g^\ast R_k$ covers, so $R_k$ covers by transitivity of $J_{\mathbb{T}}$.

   A presheaf $F$ on $\mathcal{D}$ is a pair of presheaves $F_k = F(-, k)$ with a map $F_1 \to F_0$, the restriction along $(1, 0 < 1)$. We show that $F$ is a sheaf if and only if $F_0$ and $F_1$ are sheaves. Let $F_0$ and $F_1$ be sheaves, and let $S \in K(c, k)$ with a matching family $x$. For $k = 0$, $S$ is $S_0$ with the identity of $0$, and $F_0$ gives a unique amalgamation. For $k = 1$, the arrows $(g, 1_1)$ with $g \in S_1$ give a matching family for $F_1$, with a unique amalgamation $y$. Let $(g, h) \in S$ with $h \colon 0 \to 1$ and $g \colon d \to c$. For each $g'$ in the covering sieve $g^\ast S_1$, matching gives $x_{(g, h)} \cdot (g', 1_0) = x_{(g g', 1_1)} \cdot (1, h) = y \cdot (g, h) \cdot (g', 1_0)$. Since $F_0$ is separated, $x_{(g, h)} = y \cdot (g, h)$. Conversely, let $F$ be a sheaf and $R \in J_{\mathbb{T}}(c)$. The sieve $R \times \{1_0\}$ covers $(c, 0)$, so $F_0$ is a sheaf. The sieve generated by the $(g, 1_1)$ with $g \in R$ covers $(c, 1)$. Each of its arrows is $(g, 1_1)(1, h)$ with $g \in R$, so a matching family of $F_1$ on $R$ extends to it by $x_{(g, h)} = x_g \cdot (1, h)$. So $F_1$ is a sheaf. Thus $\mathsf{Sh}(\mathcal{D}, K) \simeq \mathcal{E}^{\to}$, with $X_1 = F_1$ and $X_0 = F_0$.
3. By @prop:clto-syntactic-structure, $\mathcal{C}_{\mathbb{T}}$ has finite limits, and the chain $\mathsf{2}$ has meets and the top $1$. Limits in $\mathcal{D}$ are taken in each factor, so $(c, k) \cong (c, 1) \times (t, k)$. Let $A$ preserve finite limits. Then $A(t, 1) \cong 1$, and $(t, 0) \to (t, 1)$ is mono, so $P = A(t, 0)$ is a subobject of $1$. Thus $A(c, 1) = B(c)$ with $B$ lex, $A(c, 0) \cong B(c) \times P$, and $A$ sends $(1, 0 < 1)$ to the projection $B(c) \times P \to B(c)$. Conversely, $B$ and $P$ give $A(c, k) = B(c) \times Q(k)$, with $Q(1) = 1$ and $Q(0) = P$. The functor $Q \colon \mathsf{2} \to \mathcal{F}$ preserves finite limits, since $P \times P \cong P$. A product of two functors that preserve finite limits preserves them, since limits commute with products. A transformation $A \Rightarrow A'$ is a transformation $B \Rightarrow B'$ together with $P \le P'$. So $\mathsf{Lex}(\mathcal{D}, \mathcal{F}) \simeq \mathsf{Lex}(\mathcal{C}_{\mathbb{T}}, \mathcal{F}) \times \operatorname{Sub}_{\mathcal{F}}(1)$.
4. $A$ is continuous if and only if $B$ is. Indeed, $S \in K(c, k)$ contains the arrows $(g, 1_k)$ with $g \in S_k$, and $A(g, 1_k) = B(g) \times Q(k)$. The functor $- \times Q(k)$ is a left adjoint, so it keeps jointly epic families. Conversely, the sieve generated by $R \times \{1_1\}$ covers $(c, 1)$, and each of its arrows factors through some $(g, 1_1)$. By @thm:gmor-continuous and @thm:gmor-lex-extension, and by @thm:clto-models-functors,
   $$ \mathsf{Geom}(\mathcal{F}, \mathcal{E}^{\to}) \simeq \mathsf{Lex}_{J_{\mathbb{T}}}(\mathcal{C}_{\mathbb{T}}, \mathcal{F}) \times \operatorname{Sub}_{\mathcal{F}}(1) \simeq \mathsf{Mod}_{\mathbb{T}}(\mathcal{F}) \times \operatorname{Sub}_{\mathcal{F}}(1) , $$
   where $\mathsf{Lex}_{J_{\mathbb{T}}}$ holds the continuous lex functors. With part 1 this is $\mathsf{Mod}_{\mathbb{T}[p]}(\mathcal{F})$. Each step commutes with $g^\ast$, so $\mathcal{E}^{\to}$ classifies $\mathbb{T}[p]$.

   For the empty theory with no sorts, $\mathcal{E} = \mathsf{Set}$, and $\mathsf{Set}^{\to}$ is the Sierpiński topos of @exr:clto-sierpinski, which classifies the subobjects of $1$. So the display says $\mathsf{Geom}(\mathcal{F}, \mathcal{E}^{\to}) \simeq \mathsf{Geom}(\mathcal{F}, \mathcal{E}) \times \mathsf{Geom}(\mathcal{F}, \mathsf{Set}^{\to})$, naturally in $\mathcal{F}$. This is the property of a product of $\mathcal{E}$ and the Sierpiński topos. [@breiner2014, Lemma 4.1.2] states this product formula.
:::
