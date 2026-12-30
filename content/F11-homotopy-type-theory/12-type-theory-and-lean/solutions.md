---
title: Solutions
---

## Check yourself

::: answer chk:hlea-opening

1. Nothing new: the only loop is `rfl`, so the statement holds. It says something new about types where we expect more than one loop.
2. The element $(S^1, \mathrm{base}, \mathrm{loop})$. By @prop:hits-loop-nontrivial its loop is not $\mathrm{refl}$.
3. The motive must be a family over all $z$ and all $q : a = z$. For a free end $z$ the path $\mathrm{refl}_a$ has not the type $a = z$, so $q = \mathrm{refl}_a$ is no type.
:::

::: answer chk:hlea-sets

1. `a = b` lives in `Prop`, and `Ident a b` lives in `Type u`.
2. No. The proof uses the two induction principles, their computation rules and proof irrelevance. These are rules, and no quotient occurs.
3. It is true and useful. For a predicate `P` it says that two elements of `{x // P x}` are equal if and only if their values are equal. The proof parts never matter.
:::

::: answer chk:hlea-collapse

1. It has two elements, by part 3 of @prop:hlea-suspension-collapse. In Chapter 6, $\Sigma \mathbf{0} \simeq \mathbf{2}$ has two elements as well, since there is no meridian.
2. In part 1 it gives the equality of the second components of $\Phi_C(\mathrm{id})$ and $\Phi_C(k)$. In part 2 it gives $q = p$.
3. Yes. Both have exactly one element, by part 2 of @prop:hlea-suspension-collapse.
:::

::: answer chk:hlea-transport

1. It is $e^{-1}(1_B)$, the formula of part 1 for arity $0$.
2. The new operation is $\neg(\neg x \ \mathrm{or}\ \neg y)$, and this is $x \ \mathrm{and}\ y$.
3. The statement $0 \ne 1$ is no equation, and part 2 covers equations only. It still moves: the new constants are $e^{-1}(0)$ and $e^{-1}(1)$, and they are different since $e^{-1}$ is injective.
:::

::: answer chk:hlea-groupoids

1. It is the face $x_0$, so one object $X$ at the place of the vertex $1$. The fillers are all arrows of $\mathcal{G}$ that end at $X$.
2. There are $3^4 = 81$ simplices, and $2^4 = 16$ of them are not degenerate.
3. The step in dimension 2 for $k = 0$ and $k = 2$. Let $f : 0 \to 1$ be the arrow. The horn $\Lambda^2_0$ with $f_{01} = f$ and $f_{02} = \mathrm{id}$ asks for an arrow $1 \to 0$, and there is none.
:::

::: answer chk:hlea-classical

1. In the analytic view it is a continuous map from $[0, 1]$. In the synthetic view it is an element of an identity type.
2. The loops there are continuous maps, and not proofs of an equality `Eq`. They are data in a set, and a set of data can have many elements.
3. The theorem of Eckmann and Hilton, @thm:pths-eckmann-hilton.
:::

::: answer chk:hlea-checker

1. The λ-terms and the pairs.
2. Concatenation is induction on the second path. Here this path is $\mathrm{refl}$, so $p \bullet \mathrm{refl}$ computes to $p$, and both sides are the same value.
3. Add a line that returns `true` when the two values are proofs of one equality. For this `Same` must know the type of the values, which it does not get now. The term `K` still fails, since its motive is not a type. But its claim $p = \mathrm{refl}_a$ then has the proof `refl p`.
:::

::: answer chk:hlea-known

1. The function `Ident.ofEq` still exists in Lean 4. A proof that uses it makes all elements of `Ident a b` equal, and this contradicts univalence.
2. The first column holds @thm:hits-circle-suspension. The third holds @prop:hits-loop-nontrivial.
3. Yes, since Lean has the rules that these proofs use, for `Eq` in the place of the identity type. The circle and the suspension become the types of @sec:hlea-collapse. For Hedberg's theorem the conclusion holds for every type, so the theorem is true and says nothing new.
:::

## Exercises

::: solution exr:hlea-two-proofs
In lines 1 and 2 the type is a proposition, so `rfl` is accepted. In line 3 the claim is false, so `rfl` is refused too: the elements with the values $1$ and $2$ are different. In line 4 the claim is true by @prop:hlea-own-identity, but Lean refuses `rfl`. The type `Ident a b` lives in `Type u`, and two variables of this type are different normal forms. The proof needs the induction principle.
:::

::: solution exr:hlea-true-in-lean
1. True and useful. It says that exactly one $x$ satisfies $a = x$.
2. False. `Type` is a type of `Type 1`, so it is a set by @prop:hlea-sets.
3. True for a trivial reason. The $1$-truncation is read as the type itself, so the statement says that $S^2$ has exactly one element. Here $S^2$ is `Susp (Susp Bool)`. By part 2 of @prop:hlea-suspension-collapse, `Susp Bool` has one element, and so does `Susp (Susp Bool)`.
4. True and useful. A map $f : A \to B$ is the surjection of $A$ onto the subtype of the values, followed by the inclusion.
:::

::: solution exr:hlea-count-simplices
By part 2 of @lem:hlea-nerve-edges a simplex is a chain of $n$ arrows. In both categories there is at most one arrow between two objects, so a chain is fixed by its objects $X_0, \ldots, X_n$.

In $\mathcal{C}$ the chain can go from $0$ to $1$ and never back. So it is given by the number of the objects $0$ in it, which is one of $0, 1, \ldots, n + 1$, and there are $n + 2$ simplices. Not degenerate are the two objects in dimension 0 and the arrow $0 \to 1$ in dimension 1. A chain of two or more arrows contains an identity.

In $\mathcal{E}$ all lists of objects occur, so there are $2^{n+1}$ simplices. A chain with no identity must change the object at each step. So there are two simplices that are not degenerate in each dimension, one for each start.
:::

::: solution exr:hlea-nondegenerate
Let $g$ be the simplex of dimension 1 with the arrow $g$. Then $s_0(g)$ repeats the first vertex, so $s_0(g) = (0, g)$. And $s_1(g)$ repeats the second one, so $s_1(g) = (g, 0)$. Hence $(0, 1) = s_0(1)$, $(1, 0) = s_1(1)$ and $(0, 0) = s_0(0) = s_1(0)$. The simplex $(1, 1)$ is not of this form.
:::

::: solution exr:hlea-existence-part
Let $(b, p)$ be a pair with $p : b = b$. The constant map with value $b$ goes to $(b, q)$ with some $q : b = b$, and $q = p$ by @prop:hlea-sets. So $\Phi_B$ is surjective.

Let $b_0 \ne b_1$ in $B$, and let $\Phi_B$ be injective. Define $f : C \to B$ by $f(y) := b_1$ if $y = \mathrm{base}$ and $f(y) := b_0$ otherwise. This uses excluded middle for $y = \mathrm{base}$. Let $g$ be the constant map with value $b_1$. Then $f(\mathrm{base}) = b_1 = g(\mathrm{base})$. The second components of $\Phi_B(f)$ and $\Phi_B(g)$ agree by @prop:hlea-sets. So $f = g$. For each $x : C$ we get $f(x) = b_1 \ne b_0$, and hence $x = \mathrm{base}$.
:::

::: solution exr:hlea-set-pushout
Let $t : P \to D$. By `Quot.sound` we have $[\mathrm{inl}](f(a)) = [\mathrm{inr}](g(a))$ for each $a$. Apply $t$: the pair of $t$ satisfies $h \circ f = k \circ g$.

Let $(h, k)$ be a pair with $h \circ f = k \circ g$. The map on $B + C$ with $h$ on $B$ and $k$ on $C$ respects the relation, since the relation only relates $\mathrm{inl}(f(a))$ to $\mathrm{inr}(g(a))$. So `Quot.lift` gives $t : P \to D$ with $t \circ [\mathrm{inl}] = h$ and $t \circ [\mathrm{inr}] = k$. This proves that the map is surjective.

Let $t$ and $t'$ have the same pair. By `Quot.ind` each element of $P$ is the class of some $\mathrm{inl}(b)$ or $\mathrm{inr}(c)$. On both kinds $t$ and $t'$ agree, so $t = t'$ by function extensionality. This proves that the map is injective.
:::

::: solution exr:hlea-set-join
Let $x_0 : X$ and $y_0 : Y$. In $P$ the class of $\mathrm{inl}(x)$ equals the class of $\mathrm{inr}(y)$ for all $x$ and $y$, by the element $(x, y)$ of the product. So each class equals the class of $\mathrm{inr}(y_0)$ or of $\mathrm{inl}(x_0)$, and these two are equal. Hence $P$ has one element.

If $X$ is empty, then $X \times Y$ is empty and nothing is glued. So $P$ is the sum $X + Y$, that is, a copy of $Y$.

The join $S^1 * S^1 \simeq S^3$ is connected too, but it is not contractible, since $\pi_3(S^3) \cong \mathbb{Z}$ (@thm:freu-spheres). The quotient keeps only that all points are connected.
:::

::: solution exr:hlea-three-horns
The proof of @thm:hlea-nerve-kan gives the missing arrows. We have $a^{-1} = a$ and $b^{-1} = (1\,3\,2)$.

1. $f_{02} = b a = (1\,3)$: first $a$ and then $b$ sends $1$ to $2$ and to $3$, sends $2$ to $1$ and to $2$, and sends $3$ to $3$ and to $1$.
2. $f_{12} = b a^{-1} = (1\,3)$.
3. $f_{01} = b^{-1} a = (2\,3)$: it sends $1$ to $2$ and to $1$, and $2$ to $1$ and to $3$.

The first two agree since $a$ is its own inverse.
:::

::: solution exr:hlea-outer-horn
Let $f : X \to Y$ be an arrow. The arrows $f_{01} := f$ and $f_{02} := \mathrm{id}_X$ start at the same object, so they form a horn $\Lambda^2_0$. A filler has an arrow $h := f_{12} : Y \to X$ with $h \circ f = \mathrm{id}_X$. So each arrow has a left inverse.

Apply this to $h$ too. There is $h' : X \to Y$ with $h' \circ h = \mathrm{id}_Y$, a left inverse of the left inverse. Then
$$ h' = h' \circ (h \circ f) = (h' \circ h) \circ f = f . $$
So $f \circ h = h' \circ h = \mathrm{id}_Y$, and $h$ is a two-sided inverse of $f$.
:::

::: solution exr:hlea-eq-rec
1. The rule is subsingleton elimination. `Eq` has one constructor, `Eq.refl`, and it takes no argument beyond the parameters. So the condition of @def:univ-subsingleton-elim holds: each argument is a proof or an index. So a proof of `a = b` hides nothing, and the induction principle may have a motive in any universe.
2. Let $h_1$ prove $0 < 1$ and let $h_2$ prove $0 < 2$. Both $\langle 1, h_1 \rangle$ and $\langle 2, h_2 \rangle$ are proofs of `∃ n : ℕ, 0 < n`, so they are equal by proof irrelevance. Apply $w$: $1 = w(\langle 1, h_1 \rangle) = w(\langle 2, h_2 \rangle) = 2$, a contradiction. The witness $n$ is an argument of the constructor that is neither a proof nor an index, so the rule does not apply to `∃`.
3. Two proofs of `a = b` are equal, so `Ident.ofEq` must send them to equal elements of `Ident a b`. It does: the two proofs $p$ and $q$ are equal by definition, so `Ident.ofEq p` and `Ident.ofEq q` are equal by definition too. No information about the proof comes out.
:::

::: solution exr:hlea-ring
The first values are $e(0) = 0$, $e(1) = -1$, $e(2) = 1$, $e(3) = -2$ and $e(4) = 2$. So the zero is $0$ and the unit is $e^{-1}(1) = 2$. We get $3 + 4 = e^{-1}(-2 + 2) = 0$ and $3 \cdot 4 = e^{-1}(-4) = 7$, since $e(7) = -(3 + 1)$.

For the law, we have $e(x + y) = e(x) + e(y)$ and $e(x y) = e(x) e(y)$ by the formulas. Hence
$$ e(x (y + z)) = e(x) \bigl(e(y) + e(z)\bigr) = e(x) e(y) + e(x) e(z) = e(x y + x z) . $$
The second step is the law in $\mathbb{Z}$. Apply $e^{-1}$.
:::

::: solution exr:hlea-checker-k
1. This term is accepted:

```text
λA a p. J(z q. Id (Σ(x : A). Id A a x) (z, q) (a, refl a),
          refl (a, refl a), p)
```

The motive is a type for a free $z$, since $(z, q)$ is an element of the Σ-type. The claim says that the pairs are equal. Such a path of pairs has a first part $r : a = a$, and its second part is a path over $r$ (@thm:pths-sigma-paths). For $r$ we may have to take the loop itself. So we get no path from $p$ to $\mathrm{refl}_a$ over $\mathrm{refl}_a$.

2. This term is accepted at the type `KType → Π(A : U). Π(x y : A). Π(p q : Id A x y). Id (Id A x y) p q`, with the type of `K` written out for `KType`:

```text
λk A x y p q. J(z r. Π(s : Id A x z). Id (Id A x z) s r,
                λs. k A x s, q) p
```

It uses path induction on $q$. The motive says that each $s : x = z$ equals $r$. In the case $r = \mathrm{refl}_x$ the path $s$ is a loop at $x$, and `k` gives $s = \mathrm{refl}_x$.
:::

::: solution exr:hlea-lean-susp
```lean
theorem Susp.one {A : Type u} (a : A) (x : Susp A) : x = Susp.N := by
  induction x using Quot.ind with
  | _ b =>
    cases b with
    | false => rfl
    | true => exact (Quot.sound (.merid a)).symm
```

The command shows the axiom `Quot.sound`. The proof needs it, since it glues the two poles. Checked with Lean 4.36.0 and Mathlib on our test machine.
:::

::: solution exr:hlea-checker-circle
Four forms are new, and each needs one or two lines. `Circle` has the type `U`, `base` has the type `Circle`, and `loop` has the type `Id Circle base base`. For `rec(B, b, l, x)` the checker asks that `B` is a type, that `b` has the type `B`, that `l` has the type `Id B b b`, and that `x` has the type `Circle`. The result has the type `B`. The main argument is `x`, and `reduce` gets one new case: at `base` the value is `b`.

We made this change in a copy of the package. There `rec(Bool, true, refl true, base)` has the normal form `true`. The path rule is this type, after `Π(B : U). Π(b : B). Π(l : Id B b b).`:

```text
Id (Id B b b) (ap Circle B (λx. rec(B, b, l, x)) base base loop) l
```

The term `refl l` is refused. The message shows the left side as

```text
J(z q. Id B b rec(B, b, l, z), refl b, loop)
```

The function `ap` is path induction on its path. This path is `loop`, which is not $\mathrm{refl}$, so $\mathrm{J}$ is stuck. The checker has no rule for $\mathrm{J}$ at `loop`. The type theory of this book has the path rule as one more constant, a path and not a judgement. To follow Chapter 6 we must add such a constant, and also an eliminator for families over the circle. The term `refl loop` is refused as a proof of $\mathrm{loop} = \mathrm{refl}$, as it should be. This does not prove that the two differ. For that one needs univalence, which this checker does not have.
:::

::: solution exr:hlea-segal
A $2$-simplex $x$ has the edges $f_{01} = d_2(x)$, $f_{12} = d_0(x)$ and $f_{02} = d_1(x)$. We write $x$ as the triangle of these three edges. An edge $f$ goes from $d_1(f)$ to $d_0(f)$.

*Composition.* Let $f : A \to B$ and $g : B \to C$. The condition for the pair $x_2 := f$, $x_0 := g$ to be a horn $\Lambda^2_1$ is $d_0(f) = d_1(g)$, and both sides are $B$. Let $x$ be its only filler, and let $g \circ f := d_1(x) : A \to C$. So a triangle with the edges $f_{01} = f$, $f_{12} = g$, $f_{02} = u$ exists if and only if $u = g \circ f$.

*Units.* Let $\mathrm{id}_A := s_0(A)$. For $f : A \to B$ the simplex $s_0(f)$ repeats the first vertex. So it is a triangle with $f_{01} = \mathrm{id}_A$, $f_{12} = f$ and $f_{02} = f$, and hence $f \circ \mathrm{id}_A = f$. The simplex $s_1(f)$ repeats the second vertex. It has $f_{01} = f$, $f_{12} = \mathrm{id}_B$ and $f_{02} = f$, and hence $\mathrm{id}_B \circ f = f$.

*Associativity.* Let $f : A \to B$, $g : B \to C$ and $h : C \to D$. Take three triangles:

- $x_3$ on the vertices $0, 1, 2$, with the edges $f$, $g$ and $g \circ f$;
- $x_0$ on the vertices $1, 2, 3$, with the edges $g$, $h$ and $h \circ g$;
- $x_2$ on the vertices $0, 1, 3$, with the edges $f$, $h \circ g$ and $(h \circ g) \circ f$.

They agree on the common edges: $x_3$ and $x_0$ on $g$, $x_3$ and $x_2$ on $f$, and $x_0$ and $x_2$ on $h \circ g$. So they form a horn $\Lambda^3_1$. The face $d_1(x)$ of a filler $x$ is a triangle on the vertices $0, 2, 3$. Its edges are $g \circ f$ from $x_3$, $h$ from $x_0$ and $(h \circ g) \circ f$ from $x_2$. So $(h \circ g) \circ f = h \circ (g \circ f)$.

*Inverses.* We have a category, and a triangle in $X$ is the same as an equation $f_{02} = f_{12} \circ f_{01}$. Let $f : A \to B$. The arrows $f_{01} := f$ and $f_{02} := \mathrm{id}_A$ form a horn $\Lambda^2_0$. Its filler gives $h : B \to A$ with $h \circ f = \mathrm{id}_A$. So each arrow has a left inverse, and the end of the solution of @exr:hlea-outer-horn shows that $h$ is a two-sided inverse. Of the horns in dimension 3 we used only that $\Lambda^3_1$ has a filler.
:::
