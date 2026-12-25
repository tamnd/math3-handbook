---
title: "Paths form a groupoid"
---

Equality is symmetric and transitive, and in Lean these are the theorems `Eq.symm` and `Eq.trans`. For the identity type they are operations on paths, and their laws hold up to paths of a higher level. Each one has a proof by path induction, and each proof is a term that the kernel checks.

::: proposition prop:idty-symm (Symmetry)
There is a term $\mathrm{sym} : \Pi x\,y{:}A.\,\mathrm{Id}_A(x, y) \to \mathrm{Id}_A(y, x)$ with $\mathrm{sym}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$.
:::

::: proof
By path induction with the motive $C\,x\,y\,p = \mathrm{Id}_A(y, x)$. The case $C\,x\,x\,\mathrm{refl}_x = \mathrm{Id}_A(x, x)$ has the term $\mathrm{refl}_x$. So $\mathrm{sym}(p) = \mathrm{J}_C(\lambda x.\,\mathrm{refl}_x, x, y, p)$, and the computation rule of J gives $\mathrm{sym}(\mathrm{refl}_x) \equiv \mathrm{refl}_x$. ∎
:::

::: lean prop:idty-symm
:::

Here and below we leave out the end points when they can be read from the path, and write $\mathrm{sym}(p)$ for $\mathrm{sym}\,x\,y\,p$.

::: proposition prop:idty-trans (Transitivity)
There is a term $\mathrm{trans} : \Pi x\,y\,z{:}A.\,\mathrm{Id}_A(x, y) \to \mathrm{Id}_A(y, z) \to \mathrm{Id}_A(x, z)$ with $\mathrm{trans}(p, \mathrm{refl}_y) \equiv p$ for each $p : \mathrm{Id}_A(x, y)$.
:::

::: proof
Fix $x$ and $p : \mathrm{Id}_A(x, y)$, and use based path induction on the second path $q$, with the base point $y$ and the motive $C\,w\,q = \mathrm{Id}_A(x, w)$. The case $C\,y\,\mathrm{refl}_y = \mathrm{Id}_A(x, y)$ has the term $p$. So $\mathrm{trans}(p, q)$ is $\mathrm{Id.rec}$ applied to $p$ and $q$, and the computation rule gives $\mathrm{trans}(p, \mathrm{refl}_y) \equiv p$. ∎
:::

::: lean prop:idty-trans
:::

The definition chooses an induction on $q$. An induction on $p$ gives a second term with $\mathrm{trans}(\mathrm{refl}_x, q) \equiv q$ instead, and an induction on both gives a third one that computes only when both paths are $\mathrm{refl}$. The three are equal up to a path, by path induction, but not up to $\equiv$. With our choice, $\mathrm{trans}(\mathrm{refl}_x, q)$ is stuck when $q$ is a variable, and the kernel refuses to accept $\mathrm{refl}$ as a proof of $\mathrm{Id}(\mathrm{trans}(\mathrm{refl}_x, q), q)$. That equation needs its own proof.

::: theorem thm:idty-groupoid (The groupoid laws)
For all $p : \mathrm{Id}_A(w, x)$, $q : \mathrm{Id}_A(x, y)$ and $r : \mathrm{Id}_A(y, z)$ there are paths, each one a term of the identity type of an identity type:

1. $\mathrm{trans}(p, \mathrm{refl}_x) = p$ and $\mathrm{trans}(\mathrm{refl}_w, p) = p$;
2. $\mathrm{trans}(p, \mathrm{sym}(p)) = \mathrm{refl}_w$ and $\mathrm{trans}(\mathrm{sym}(p), p) = \mathrm{refl}_x$;
3. $\mathrm{sym}(\mathrm{sym}(p)) = p$;
4. $\mathrm{trans}(p, \mathrm{trans}(q, r)) = \mathrm{trans}(\mathrm{trans}(p, q), r)$.

Here $u = v$ for two paths $u, v : \mathrm{Id}_A(a, b)$ stands for the type $\mathrm{Id}_{\mathrm{Id}_A(a, b)}(u, v)$.
:::

::: proof
The first equation of law 1 holds by $\equiv$ (@prop:idty-trans), so $\mathrm{refl}_p$ proves it. Each other equation is proved by path induction on one path, with the others fixed, and in each case the computation rules reduce the base case to $\mathrm{refl}$ of a path.

For $\mathrm{trans}(\mathrm{refl}_w, p) = p$, use based induction on $p$ with the base point $w$ and the motive $C\,v\,s = \mathrm{Id}(\mathrm{trans}(\mathrm{refl}_w, s), s)$. In the base case $\mathrm{trans}(\mathrm{refl}_w, \mathrm{refl}_w) \equiv \mathrm{refl}_w$, so $C\,w\,\mathrm{refl}_w \equiv \mathrm{Id}(\mathrm{refl}_w, \mathrm{refl}_w)$, which has the term $\mathrm{refl}_{\mathrm{refl}_w}$.

For the laws of 2, use induction on $p$ with the motive that states the law for $p$. In the base case $\mathrm{sym}(\mathrm{refl}_w) \equiv \mathrm{refl}_w$ and $\mathrm{trans}(\mathrm{refl}_w, \mathrm{refl}_w) \equiv \mathrm{refl}_w$, so both sides are $\mathrm{refl}_w$. Law 3 is the same: $\mathrm{sym}(\mathrm{sym}(\mathrm{refl}_w)) \equiv \mathrm{refl}_w$.

For law 4, fix $p$ and $q$ and use based induction on $r$ with the base point $y$. In the base case, the left side is $\mathrm{trans}(p, \mathrm{trans}(q, \mathrm{refl}_y)) \equiv \mathrm{trans}(p, q)$, and the right side is $\mathrm{trans}(\mathrm{trans}(p, q), \mathrm{refl}_y) \equiv \mathrm{trans}(p, q)$. So $\mathrm{refl}_{\mathrm{trans}(p, q)}$ proves it. ∎
:::

::: lean thm:idty-groupoid
:::

The laws are those of a groupoid, a category in which each arrow has an inverse. The points of $A$ are the objects, the paths are the arrows, $\mathrm{trans}$ is the composition, $\mathrm{refl}$ is the identity and $\mathrm{sym}$ is the inverse. @fig:idty-groupoid draws them. But the laws hold up to paths, not as equations of terms, and these paths in turn satisfy laws up to paths of the next level. Paths between paths and the paths between those form a tower with no top. The structure is a higher groupoid, an ∞-groupoid. Lumsdaine, and independently van den Berg and Garner, proved that each type of Martin-Löf type theory carries such a structure [@lumsdaine2010; @vandenberg2011].

::: figure fig:idty-groupoid {fig=f7-idty-groupoid width=1.0}
The groupoid laws as pictures of paths. Left: $p$ from $w$ to $x$ and $q$ from $x$ to $y$ give $\mathrm{trans}(p, q)$ from $w$ to $y$. Middle: $p$ and $\mathrm{sym}(p)$ go back and forth, and their composite is a loop at $w$ joined to $\mathrm{refl}_w$ by a path between paths. Right: three paths $p$, $q$, $r$ in a row, and the path of associativity between the two ways to compose them.
:::

A function acts on paths. For $f : A \to B$, apply J to the motive $\mathrm{Id}_B(f\,x, f\,y)$.

::: proposition prop:idty-ap (Functions act on paths)
For $f : A \to B$ there is a term $\mathrm{ap}_f : \Pi x\,y{:}A.\,\mathrm{Id}_A(x, y) \to \mathrm{Id}_B(f\,x, f\,y)$ with $\mathrm{ap}_f(\mathrm{refl}_x) \equiv \mathrm{refl}_{f\,x}$. For $p : \mathrm{Id}_A(x, y)$ and $q : \mathrm{Id}_A(y, z)$ there are paths $\mathrm{ap}_f(\mathrm{trans}(p, q)) = \mathrm{trans}(\mathrm{ap}_f(p), \mathrm{ap}_f(q))$ and $\mathrm{ap}_f(\mathrm{sym}(p)) = \mathrm{sym}(\mathrm{ap}_f(p))$.
:::

::: proof
The term is $\mathrm{J}$ with the motive $\mathrm{Id}_B(f\,x, f\,y)$ and the base case $\mathrm{refl}_{f\,x}$. For the first path, fix $p$ and use based induction on $q$: in the base case both sides reduce to $\mathrm{ap}_f(p)$, since $\mathrm{trans}(p, \mathrm{refl}_y) \equiv p$ and $\mathrm{ap}_f(\mathrm{refl}_y) \equiv \mathrm{refl}_{f\,y}$. For the second, use induction on $p$: both sides reduce to $\mathrm{refl}_{f\,x}$. ∎
:::

::: lean prop:idty-ap
:::

So $f$ is a functor of the groupoids, and Lean's name for $\mathrm{ap}_f$ is `congrArg f`. The last operation moves a term along a path, from the fiber over one point of a family to the fiber over the other.

::: definition def:idty-transport (Transport)
Let $P : A \to \mathrm{Type}$ be a family. **Transport along a path** is the term
$$ \mathrm{transport}^P : \Pi x\,y{:}A.\,\mathrm{Id}_A(x, y) \to P\,x \to P\,y, $$
defined for a fixed $u : P\,x$ by based path induction with the motive $\lambda y\,p.\,P\,y$ and the base case $u$. We write $\mathrm{transport}^P(p, u)$.
:::

::: lean def:idty-transport
:::

::: proposition prop:idty-transport (Laws of transport)
For $u : P\,x$, $p : \mathrm{Id}_A(x, y)$ and $q : \mathrm{Id}_A(y, z)$:

1. $\mathrm{transport}^P(\mathrm{refl}_x, u) \equiv u$;
2. there is a path $\mathrm{transport}^P(\mathrm{trans}(p, q), u) = \mathrm{transport}^P(q, \mathrm{transport}^P(p, u))$;
3. there are paths
   $$ \begin{aligned} \mathrm{transport}^P(\mathrm{sym}(p), \mathrm{transport}^P(p, u)) &= u, \\ \mathrm{transport}^P(p, \mathrm{transport}^P(\mathrm{sym}(p), v)) &= v \end{aligned} $$
   for $v : P\,y$, so $\mathrm{transport}^P(p, {-})$ has an inverse up to paths.
:::

::: proof
Part 1 is the computation rule. For part 2, fix $p$ and use based induction on $q$; in the base case both sides reduce to $\mathrm{transport}^P(p, u)$. For each path of part 3, use induction on $p$ with $u$ or $v$ in the motive; in the base case both sides reduce to $u$ or to $v$. ∎
:::

::: lean prop:idty-transport
:::

@fig:idty-transport draws a family over $A$ as a column of fibers. The point $u$ in the fiber over $x$ moves along $p$ to the fiber over $y$. Transport is the rule of Leibniz, that equals may be put for equals, as a function: a proof that $x$ has the property $P$ becomes a proof that $y$ has it.

::: figure fig:idty-transport {fig=f7-idty-transport width=1.0}
Transport in a family. Below, the base type $A$ with a path $p$ from $x$ to $y$. Above, the family $P$, with the fiber $P\,x$ over $x$ and the fiber $P\,y$ over $y$. The point $u$ of $P\,x$ moves along the lift of $p$ to the point $\mathrm{transport}^P(p, u)$ of $P\,y$.
:::

## The laws in the kernel

The operations and the laws are terms, so the kernel of Chapter 9 checks them. The package `examples/F7/idty` holds them in the notation of the kernel.

::: algorithm alg:idty-paths (The groupoid operations as checked terms) {lean="none: the kernel of Chapter 9 has no inductive declarations, so the terms cannot be checked by it"}
Input: the environment of @alg:idty-j. Output: the definitions `sym`, `trans`, `ap` and `transport`, and a checked proof of each law of @thm:idty-groupoid and of the first path of @prop:idty-ap.

1. Define each operation by one use of `Id.rec.{1}`, with the motive and the base case of its proof above, and check the body against its type.
2. For each law, write the statement as a type and the proof as a term: `Id.refl` of the path for the first law, and `Id.rec.{1}` with the motive of the proof for the others.
3. Check each proof against its statement, and print the conversions of the check.
:::

The command `idty -laws` runs the algorithm and prints each conversion of each check in full. A proof by `Id.rec` needs two conversions. In the first, the base case of the proof, whose type is `Id (Id α x x) (Id.refl α x) (Id.refl α x)` or similar, must match the motive at the base point. The second, by two β-steps, matches the motive at the end point with the statement. The test `Example_laws` of the package prints the steps of the first conversion of each law:

```text
trans_refl true: δ trans, β, β, β, β, β, β, ι Id.rec
refl_trans true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec
trans_sym  true: β, β, δ trans, β, β, β, β, β, β, δ sym, β, β, β, β, ι Id.rec, ι Id.rec
sym_trans  true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ sym, β, β, β, β, ι Id.rec
sym_sym    true: β, β, δ sym, β, β, β, β, δ sym, β, β, β, β, ι Id.rec, ι Id.rec
assoc      true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ trans, β, β, β, β, β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ trans, β, β, β, β, β, β
ap_trans   true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ ap, β, β, β, β, β, β, δ trans, β, β, β, β, β, β, δ ap, β, β, β, β, β, β, ι Id.rec, ι Id.rec, δ ap, β, β, β, β, β, β
```

Read the line of `trans_sym`. Two β-steps apply the motive to the base point and to `Id.refl α x`. The kernel then unfolds `trans` and gives it its six arguments. The ι-step of `trans` waits for its major premise, `sym α x x (Id.refl α x)`, so the kernel unfolds `sym`, and an ι-step reduces it to `Id.refl α x`. Then the ι-step of `trans` fires. The two sides are now the same term. For `refl_trans` the kernel also refuses the shorter proof `Id.refl`, with the reply `Id (Id α x y) p p ≢ Id (Id α x y) (trans α x x y (Id.refl α x) p) p` under the binders, as the remark after @prop:idty-trans says.

## Transport in Lean

Lean has transport under three names. `cast : α = β → α → β` is transport in the family of the types themselves, $P\,X = X$, and `Eq.mpr : α = β → β → α` is the same along the path read backwards. Both are applications of `Eq.rec`. For a family `P` and `h : a = b`, the term `h ▸ u` is transport of `u : P a` along `h`. Lean prints

```text
@cast : {α β : Sort u_1} → α = β → α → β
@Eq.mpr : {α β : Sort u_1} → α = β → β → α
```

and the first law of @prop:idty-transport holds by `rfl` for each of them.

Transport also explains `HEq`, the heterogeneous equality of Lean. For `a : α` and `b : β` the type `a = b` is not well formed unless $\alpha \equiv \beta$, but `HEq a b` is, with the type `@HEq : {α : Sort u_1} → α → {β : Sort u_1} → β → Prop`. Its one constructor is `HEq.refl a : HEq a a`. For `e : α = β`, the theorem `cast_eq_iff_heq` makes `cast e a = b` and `HEq a b` equivalent, and `heq_iff_eq` makes `HEq a b` and `a = b` equivalent when the types are the same. Lean 4.36.0 prints `HEq a b` as `a ≍ b`. In a type theory with paths one writes the same thing as a path over a path: a path from `transport h a` to `b` in the fiber over the end point.

::: check chk:idty-groupoid
1. With $\mathrm{trans}$ defined by induction on its second path, which of $\mathrm{trans}(p, \mathrm{refl})$ and $\mathrm{trans}(\mathrm{refl}, p)$ reduces to $p$ for a variable $p$?
2. What is $\mathrm{transport}^P(p, u)$ when $P$ is the constant family $\lambda x.\,B$, up to a path?
:::
