---
title: What a circle becomes
---

Lean has no higher inductive types. But the circle has a universal property (@thm:hits-circle-universal), and we can ask for a type of Lean with this property. Such a type exists, and it is a point.

## The circle

Let $C$ be a type in `Type u` with a point $\mathrm{base}$ and a proof $\mathrm{loop} : \mathrm{base} = \mathrm{base}$. For a type $B$ of `Type u` consider the map

$$ \Phi_B : (C \to B) \to \{(b, p) \mid b : B,\ p : b = b\}, \qquad \Phi_B(f) := (f(\mathrm{base}), \mathrm{ap}_f(\mathrm{loop})) . $$

We say that $C$ has the *universal property of the circle* if $\Phi_B$ is a bijection for every $B$ in `Type u`. This has two halves. That $\Phi_B$ is surjective says that a map with given values exists. That $\Phi_B$ is injective says that there is at most one.

::: proposition prop:hlea-circle-collapse (The circle of Lean is a point) {lean="none: part 1 is compiled in the text as circle_collapse; no tie in math3-lean yet"}
In Lean let $C$, $\mathrm{base}$ and $\mathrm{loop}$ be as above.

1. If $\Phi_C$ is injective, then $x = \mathrm{base}$ for every $x : C$. So this holds when $C$ has the universal property of the circle.
2. If $x = \mathrm{base}$ for every $x : C$, then $C$ has the universal property of the circle.
:::

::: proof
Part 1. Apply $\Phi_C$ to the identity of $C$ and to the constant map $k(x) := \mathrm{base}$. Both values have the first component $\mathrm{base}$. The second components are two proofs of $\mathrm{base} = \mathrm{base}$, so they are equal by @prop:hlea-sets. Hence $\Phi_C(\mathrm{id}) = \Phi_C(k)$. Since $\Phi_C$ is injective, $\mathrm{id} = k$, and at $x$ this says $x = \mathrm{base}$.

Part 2. Let $B$ be a type and $(b, p)$ a pair with $p : b = b$. The constant map with value $b$ goes to $(b, q)$ for some $q : b = b$, and $q = p$ by @prop:hlea-sets. So $\Phi_B$ is surjective. If $\Phi_B(f) = \Phi_B(g)$, then $f(\mathrm{base}) = g(\mathrm{base})$. Each $x : C$ equals $\mathrm{base}$, so $f(x) = g(x)$, and $f = g$ by function extensionality.
:::

@fig:hlea-collapse draws the two maps of part 1. Lean checks this part in a few lines. The hypothesis `univ` is the whole universal property, and the proof uses only its injective half `.1`, for the type `C` itself.

```lean
theorem circle_collapse {C : Type u} (base : C) (loop : base = base)
    (univ : ∀ B : Type u, Function.Bijective
      fun f : C → B => (⟨f base, congrArg f loop⟩ : Σ' b : B, b = b))
    (x : C) : x = base := by
  have h : (id : C → C) = fun _ => base := (univ C).1 rfl
  exact congrFun h x
```

::: figure fig:hlea-collapse {fig=f11-hlea-collapse width=0.85}
The two maps of the proof, from $C$ to $C$. The identity sends the loop to itself, and the constant map sends it to $\mathrm{refl}$. In type theory these two loops of $S^1$ are different, so the two maps are different. In Lean the loops are equal, so the maps are equal, and $C$ falls to its point.
:::

The same two maps exist for the circle $S^1$ of Chapter 6, and there the proof stops. We have $\mathrm{ap}_{\mathrm{id}}(\mathrm{loop}) = \mathrm{loop}$ by @prop:pths-ap-laws, and $\mathrm{ap}_k(\mathrm{loop}) = \mathrm{refl}$ since $\mathrm{ap}$ of a constant map is $\mathrm{refl}$ at each path, by path induction. The loops $\mathrm{loop}$ and $\mathrm{refl}$ differ by @prop:hits-loop-nontrivial. So the two values of $\Phi$ differ, and nothing forces $\mathrm{id}$ and $k$ to agree.

## The suspension

The suspension $\Sigma A$ is a pushout with two poles and a path between them for each $a : A$ (@def:hits-suspension). For sets, Lean can glue the poles with a quotient. We start from `Bool`, relate `false` to `true` once for each `a : A`, and take the quotient of @def:lkern-quot.

```lean
inductive Merid (A : Type u) : Bool → Bool → Prop
  | merid (a : A) : Merid A false true

def Susp (A : Type u) := Quot (Merid A)
def Susp.N {A : Type u} : Susp A := Quot.mk _ false
def Susp.S {A : Type u} : Susp A := Quot.mk _ true
```

The next result shows first that this quotient deserves its name, and then computes it.

::: proposition prop:hlea-suspension-collapse (The set-level suspension) {lean="none: the case with an element is an exercise in Lean of this chapter; no tie in math3-lean yet"}
In Lean let `A : Type u`, let $T$ be `Susp A`, and let $\mathrm{N}, \mathrm{S} : T$ be its two poles.

1. For every type $B$, the map $t \mapsto (t(\mathrm{N}), t(\mathrm{S}))$ is a bijection from $T \to B$ to the set of the pairs $(n, s)$ in $B \times B$ such that $n = s$ holds for each $a : A$.
2. If $A$ has an element, then every $x : T$ equals $\mathrm{N}$.
3. If $A$ has no element, then $\mathrm{N} \ne \mathrm{S}$, and each $x : T$ is $\mathrm{N}$ or $\mathrm{S}$. So $T$ has exactly two elements.
:::

::: proof
Part 1. For $a : A$ the constructor `merid a` relates `false` to `true`, so `Quot.sound` gives $\mathrm{N} = \mathrm{S}$ and hence $t(\mathrm{N}) = t(\mathrm{S})$. So the map takes values in the set of the statement. Conversely let $(n, s)$ be such a pair. Let $h$ send `false` to $n$ and `true` to $s$. The relation has only the instances `merid a`, and for each of them $n = s$ holds. So $h$ respects the relation, and `Quot.lift` gives $t : T \to B$ with $t(\mathrm{N}) \equiv n$ and $t(\mathrm{S}) \equiv s$. By `Quot.ind`, each element of $T$ is the class of `false` or of `true`, that is, $\mathrm{N}$ or $\mathrm{S}$. So $t$ is fixed by its two values, by function extensionality.

Part 2. Let $a : A$ and $x : T$. By `Quot.ind`, $x$ is $\mathrm{N}$ or $\mathrm{S}$. In the second case $x = \mathrm{S} = \mathrm{N}$, by `Quot.sound` at `merid a`.

Part 3. Take $B := \mathbf{2}$ and the pair $(0_{\mathbf{2}}, 1_{\mathbf{2}})$. The condition of part 1 holds, since there is no $a : A$. So there is $t : T \to \mathbf{2}$ with $t(\mathrm{N}) = 0_{\mathbf{2}}$ and $t(\mathrm{S}) = 1_{\mathbf{2}}$, and $\mathrm{N} \ne \mathrm{S}$. The rest is `Quot.ind`.
:::

So `Susp Bool` has one element, although $\Sigma \mathbf{2}$ is the circle (@thm:hits-circle-suspension). If we apply `Susp` again and again, we get one element each time, and all spheres of positive dimension are lost. The quotient keeps the fact that $\mathrm{N}$ and $\mathrm{S}$ are glued. It forgets by which $a$ they are glued, and the homotopy pushout keeps this as the different paths $\mathrm{merid}(a)$.

The quotient is still the right tool where sets are meant. It has the universal property of the pushout for maps into sets, and @exr:hlea-set-pushout proves this for each span.

::: check chk:hlea-collapse

1. How many elements does `Susp Empty` have? What is $\Sigma \mathbf{0}$ in Chapter 6?
2. In which line of the proof of @prop:hlea-circle-collapse is the rule of @sec:hlea-sets used?
3. Is `Susp ℕ` equal to `Susp Bool`, up to a bijection?
:::
