---
title: Solutions
---

## Check yourself

::: answer chk:indt-recursor
1. Three minor premises, one for each constructor. The case for `succ` has one hypothesis `motive o`, and the case for `lim` has one hypothesis `(a : Nat) → motive (f a)`, a value of the motive for each branch.
2. `Nat.rec z s (Nat.succ n) ⟶ s n (Nat.rec z s n)`.
:::

::: answer chk:indt-w
1. The labels `Option α`, with no branch at `none` and one branch at `some a`: $B\,\mathrm{none} = \mathrm{Empty}$ and $B\,(\mathrm{some}\,a) = \mathrm{Unit}$.
2. The tree $\mathrm{sup}\,\mathrm{zero}\,e$, one leaf with the label `zero`.
:::

## Solutions

::: solution exr:indt-bool-rec
`Bool` has the constructors `false` and `true`, with no arguments, so each minor premise is the motive at the constructor:
```text
Bool.rec : {motive : Bool → Sort u} → motive Bool.false → motive Bool.true → (t : Bool) → motive t
  Bool.rec x y Bool.false ⟶ x
  Bool.rec x y Bool.true ⟶ y
```
With the motive `fun _ => A`, the type is `A → A → Bool → A`, and the ι-rules are the rules of the conditional: `Bool.rec x y b` is `if b then y else x`. Note the order: `false` comes first in the declaration of Lean.
:::

::: solution exr:indt-iota-tree
The ι-rule of `node` gives
$$ \mathrm{Tree.rec}\,z\,s\,t \to_\iota s\,\mathrm{leaf}\,7\,\mathrm{leaf}\,(\mathrm{Tree.rec}\,z\,s\,\mathrm{leaf})\,(\mathrm{Tree.rec}\,z\,s\,\mathrm{leaf}), $$
and two more steps by the rule of `leaf` give $s\,\mathrm{leaf}\,7\,\mathrm{leaf}\,z\,z$. There are three steps, and $t$ has three constructors of `Tree`, one `node` and two `leaf`, as @prop:indt-iota says. The number 7 is not a constructor of `Tree`.
:::

::: solution exr:indt-which-positive
1. Strictly positive: `T` is the result of the argument type, and the binder type `Nat` has no `T`.
2. Not strictly positive: `T` is to the left of the arrow in `T → Nat`.
3. Not strictly positive: `T` is in the binder type `Nat → T`. Its place is positive, to the left of two arrows, but @def:indt-positive asks for no `T` in any binder.
4. Strictly positive: `Nat` and `Fin n` have no `T`, and the third argument is `T`.
5. Not strictly positive by @def:indt-positive: `T` is inside an argument of `Prod`. Lean accepts the declaration as a nested type, since `Prod` uses its arguments in a strictly positive way (Chapter 9).

The program gives the same verdicts: for 2 and 3 it prints `T occurs to the left of an arrow`, and for 5 it prints `T occurs inside an argument of Prod, in Prod T T`.
:::

::: solution exr:indt-cases-on
Drop the hypothesis: `casesOn n z s = Nat.rec (motive := motive) z (fun k _ => s k) n`. Then `casesOn 0 z s` takes one ι-step to `z`, and `casesOn (k + 1) z s` takes one ι-step to `(fun k _ => s k) k (Nat.rec z (fun k _ => s k) k)` and two β-steps to `s k`. The predecessor is `casesOn (motive := fun _ => Nat) n 0 (fun k => k)`. The recursor call on `k` is still made by the ι-step but is never used, so a lazy strategy never computes it.
:::

::: solution exr:indt-add-mul
Take
$$ \begin{gathered} \mathit{add} = \lambda m{:}\mathbb{N}.\lambda n{:}\mathbb{N}.R_{\mathbb{N}}\,m\,(\lambda k{:}\mathbb{N}.\lambda r{:}\mathbb{N}.S\,r)\,n, \\ \mathit{mul} = \lambda m{:}\mathbb{N}.\lambda n{:}\mathbb{N}.R_{\mathbb{N}}\,0\,(\lambda k{:}\mathbb{N}.\lambda r{:}\mathbb{N}.\mathit{add}\,r\,m)\,n. \end{gathered} $$
For $\mathit{add}\,\underline{m}\,\underline{n}$ the evaluator takes two β-steps to $R\,\underline{m}\,g\,\underline{n}$. Each $S$ of $\underline{n}$ gives one ι-step and two β-steps for $g\,k\,r$, and the last $0$ gives one ι-step: $2n + 2$ β-steps and $n + 1$ ι-steps.

For $\mathit{mul}\,\underline{m}\,\underline{n}$, after the first two β-steps, each $S$ of $\underline{n}$ gives one ι-step, two β-steps for the case, and then $\mathit{add}\,r\,\underline{m}$ with $r$ a recursor term. That addition takes two β-steps, $m$ ι-steps with two β-steps each, and one ι-step at $0$ that returns $r$. The last $0$ of $\underline{n}$ gives one ι-step. So there are $2 + n(2m + 4)$ β-steps and $n(m + 2) + 1$ ι-steps. `ExampleNormalize_counts` prints

```text
add 2 3  : N = 5     8 β   4 ι
add 3 2  : N = 5     6 β   3 ι
mul 2 3  : N = 6    26 β  13 ι
mul 3 2  : N = 6    22 β  11 ι
```

as the formulas say. The steps of $\mathit{mul}$ grow with $m n$, since each step of the outer recursion runs $\mathit{add}$ on $\underline{m}$.
:::

::: solution exr:indt-tree-rec
The motive of `size` and `mirror` does not depend on the tree. The proof uses the motive `fun t => size (mirror t) = size t`, and its case for `node` gets the two induction hypotheses:

```lean
noncomputable def Tree.size {α : Type} (t : Tree α) : Nat :=
  Tree.rec (motive := fun _ => Nat) 0 (fun _ _ _ sl sr => sl + sr + 1) t
noncomputable def Tree.mirror {α : Type} (t : Tree α) : Tree α :=
  Tree.rec (motive := fun _ => Tree α) Tree.leaf (fun _ a _ ml mr => Tree.node mr a ml) t
theorem size_mirror {α : Type} (t : Tree α) : Tree.size (Tree.mirror t) = Tree.size t :=
  Tree.rec (motive := fun t => Tree.size (Tree.mirror t) = Tree.size t) rfl
    (fun l _ r hl hr => by
      show Tree.size (Tree.mirror r) + Tree.size (Tree.mirror l) + 1 = Tree.size l + Tree.size r + 1
      rw [hl, hr]; omega) t
```

At `leaf` both sides reduce to `0` by ι-steps, so `rfl` proves the case. At `node l a r`, ι-steps turn the goal into the one after `show`, and the hypotheses `hl` and `hr` and the commutativity of addition finish it.
:::

::: solution exr:indt-nat-w-bool
1. Let $e : \mathrm{Empty} \to N$ be the function out of the empty type, $\mathrm{zero} = \mathrm{sup}\,\mathrm{false}\,e$ and $\mathrm{succ}\,w = \mathrm{sup}\,\mathrm{true}\,(\lambda \_.\,w)$. The case $s : (a : \mathrm{Bool}) \to (B\,a \to N) \to (B\,a \to N) \to N$ of $\mathit{dbl} = \mathrm{W.rec}\,s$ is a case analysis on the label, $s\,\mathrm{false}\,f\,h = \mathrm{zero}$ and $s\,\mathrm{true}\,f\,h = \mathrm{succ}\,(\mathrm{succ}\,(h\,()))$, by `Bool.rec` with the motive $\lambda a.\,(B\,a \to N) \to (B\,a \to N) \to N$. Then $\mathit{dbl}\,(\mathrm{succ}\,w) \to_\iota s\,\mathrm{true}\,(\lambda \_.\,w)\,(\lambda b.\,\mathit{dbl}\,w)$, which reduces to $\mathrm{succ}\,(\mathrm{succ}\,(\mathit{dbl}\,w))$, and $\mathit{dbl}\,\mathrm{zero}$ reduces to $\mathrm{zero}$.
2. $\mathit{dbl}\,(\mathrm{succ}\,\mathrm{zero})$ reduces to $\mathrm{succ}\,(\mathrm{succ}\,(\mathit{dbl}\,\mathrm{zero}))$ by one ι-step of $\mathrm{W}$, one of `Bool` and β-steps, and then to $\mathrm{succ}\,(\mathrm{succ}\,\mathrm{zero})$ by one more of each.
3. $\mathit{dbl}\,(\mathrm{sup}\,\mathrm{false}\,f) \to_\iota s\,\mathrm{false}\,f\,(\dots) \to \mathrm{zero}$ for every $f$, since the case at `false` does not look at $f$. But $\mathrm{sup}\,\mathrm{false}\,f = \mathrm{sup}\,\mathrm{false}\,e$ asks for $f = e$, and two functions out of `Empty` are equal only by function extensionality, as in the proof of @prop:indt-nat-w. For a variable $f$, the terms $\mathrm{sup}\,\mathrm{false}\,f$ and $\mathrm{sup}\,\mathrm{false}\,e$ are distinct normal forms, so they are not equal by definition. So $\mathit{dbl}$ cannot tell the trees apart, but their equation needs a proof, and function extensionality gives one.
:::

::: solution exr:indt-ev
1. The motive takes the index:
```text
Ev.rec : {motive : (a : Nat) → Ev a → Prop} → motive 0 Ev.zero → ((n : Nat) → (h : Ev n) → motive n h → motive (n + 2) (Ev.add_two n h)) → {a : Nat} → (t : Ev a) → motive a t
```
2 and 3. For the first, the case for `add_two` turns $n = k + k$ into $n + 2 = (k + 1) + (k + 1)$. For the second, the motive `fun n _ => n ≠ 1 ∧ n ≠ 3` holds at 0, and from $n \ne 1$ follows $n + 2 \ne 3$:

```lean
theorem Ev.half {n : Nat} (h : Ev n) : ∃ k, n = k + k :=
  Ev.rec (motive := fun n _ => ∃ k, n = k + k) ⟨0, rfl⟩
    (fun n _ ⟨k, hk⟩ => ⟨k + 1, by omega⟩) h
theorem not_ev_three : ¬ Ev 3 := fun h =>
  (Ev.rec (motive := fun n _ => n ≠ 1 ∧ n ≠ 3) ⟨by decide, by decide⟩
    (fun n _ ⟨h1, _⟩ => ⟨by omega, by omega⟩) h).2 rfl
```

The motive `fun n _ => n ≠ 3` on its own fails: the case for `add_two 1 h` would need $1 \ne 3 \to 3 \ne 3$.
:::

::: solution exr:indt-sigma
With the motive $\lambda \_.\,\alpha$, let $\mathrm{fst} = \lambda s.\,\mathrm{Sigma.rec}\,(\lambda a\,b.\,a)\,s$. With the motive $\lambda s.\,\beta\,(\mathrm{fst}\,s)$, let $\mathrm{snd} = \lambda s.\,\mathrm{Sigma.rec}\,(\lambda a\,b.\,b)\,s$. The recursor asks for a case of the type $(a : \alpha) \to (b : \beta\,a) \to \beta\,(\mathrm{fst}\,(\mathrm{mk}\,a\,b))$. The case $\lambda a\,b.\,b$ has the type $(a : \alpha) \to \beta\,a \to \beta\,a$, and the two agree only because $\mathrm{fst}\,(\mathrm{mk}\,a\,b) \to_\iota a$, as in the proof of @prop:indt-projection with $m = 2$. In Lean:

```lean
noncomputable def fst' {α : Type} {β : α → Type} (s : Sigma β) : α :=
  Sigma.rec (motive := fun _ => α) (fun a _ => a) s
noncomputable def snd' {α : Type} {β : α → Type} (s : Sigma β) : β (fst' s) :=
  Sigma.rec (motive := fun s => β (fst' s)) (fun _ b => b) s
```
:::

::: solution exr:indt-acc-nat
At 0 there is no $m < 0$. At $n + 1$, let $m < n + 1$. To show `Acc (· < ·) m`, apply `Acc.intro` and take $k < m$; then $k < n$, and the hypothesis at $n$ gives `Acc (· < ·) k`. The motive at $n + 1$ gives the claim at $n$:

```lean
theorem acc_lt (n : Nat) : Acc (· < ·) n :=
  Nat.rec (motive := fun n => ∀ m, m < n → Acc (· < ·) m)
    (fun m h => absurd h (Nat.not_lt_zero m))
    (fun n ih m h => Acc.intro m fun k hk => ih k (by omega)) (n + 1) n (Nat.lt_succ_self n)
```

The motive `fun n => Acc (· < ·) n` on its own does not work: the case at $n + 1$ needs `Acc` at every $k < n + 1$, and the hypothesis gives it only at $n$.
:::

::: solution exr:indt-compute
`indt -all` accepts twelve declarations and refuses `D`, `Bad`, `P` and `Rose`, with the messages of @sec:indt-positivity. Declare `Tree`, `Ord`, `Vec`, `Fin` and `Point` in a namespace of their own, since Lean and Mathlib already use the names `Tree`, `Ord` and `Fin` for other things. Then for these and for `Nat`, `Bool` and `List`, with `set_option pp.fieldNotation false`, Lean prints the same types up to these points of notation:

1. With Mathlib open, Lean writes `ℕ` for `Nat`. It names the universe levels `u_1` and `u_2`. Its `List` takes `α : Type u_2`, since the core `List` is defined at every universe.
2. Lean prints constructors in their own notation: `false`, `true`, `[]`, `head :: tail` and `{ x := x, y := y }` for `Point.mk x y`. It groups binders of the same type, as `(x y : ℕ)`.
3. The motive of `Empty.rec` is explicit, since no case fixes it.
4. For `Ev` and `Acc`, whose types land in `Prop`, Lean writes the Π-types with `∀` and hides the proofs in the result as `⋯`.
5. The motive of Lean's `Acc.rec` lands in `Sort u_1`, not in `Prop`: `Acc` may eliminate into every sort, a rule that Chapter 10 explains. Lean's `Acc` also takes `α : Sort u_2`, and writes `Acc r y` where the program writes `Acc α r y`.
6. Lean's `WType.rec` has the same shape as `W.rec`, with `WType.mk` for `W.mk`.

None of the differences is a difference of the rules.
:::

::: solution exr:indt-lean-wtype
The case of `WType.elim` receives a label and the values of the branches, as a dependent pair:

```lean
def TreeB (α : Type) : Option α → Type
  | none => Empty
  | some _ => Bool
abbrev WTree (α : Type) := WType (TreeB α)
def WTree.leaf {α : Type} : WTree α := ⟨none, Empty.elim⟩
def WTree.node {α : Type} (l : WTree α) (a : α) (r : WTree α) : WTree α :=
  ⟨some a, fun b : Bool => cond b r l⟩

def WTree.size {α : Type} : WTree α → Nat :=
  WType.elim Nat fun
    | ⟨none, _⟩ => 0
    | ⟨some _, f⟩ => f false + f true + 1
theorem WTree.size_node {α : Type} (l : WTree α) (a : α) (r : WTree α) :
    WTree.size (WTree.node l a r) = WTree.size l + WTree.size r + 1 := rfl
example : WTree.size (WTree.node WTree.leaf 5 (WTree.node WTree.leaf 6 WTree.leaf)) = 2 := rfl

#check @WType.equivSigma  -- {α : Type u_1} → (β : α → Type u_2) → WType β ≃ (a : α) × (β a → WType β)
example {α : Type} {β : α → Type} (a : α) (f : β a → WType β) :
    (WType.equivSigma β).symm ⟨a, f⟩ = WType.mk a f := rfl
```

The equation for `node` holds by `rfl`, since `WType.elim` is defined by structural recursion and the ι-steps reduce both sides. The equivalence goes from a tree to its label and its branches, and back by `WType.mk`; both directions are ι-steps, so the inverse is `WType.mk` by `rfl`.
:::

::: solution exr:indt-family-rec-type
For a family, a constructor has the type $c : (\vec{a} : \vec{A}) \to T\,\vec{p}\,\vec{e}$, and a recursive argument has the type $A_l = (\vec{y} : \vec{B}) \to T\,\vec{p}\,\vec{\imath}_l$. Its minor premise is
$$ M_c = (\vec{a} : \vec{A}) \to H_{l_1} \to \cdots \to H_{l_q} \to \mathrm{motive}\,\vec{e}\,(c\,\vec{a}), \qquad H_l = (\vec{y} : \vec{B}) \to \mathrm{motive}\,\vec{\imath}_l\,(a_l\,\vec{y}), $$
and the recursor ends in $\{\vec{\imath}\} \to (t : T\,\vec{p}\,\vec{\imath}) \to \mathrm{motive}\,\vec{\imath}\,t$. The ι-rule is $T.\mathrm{rec}\,\vec{f}\,\{\vec{e}\}\,(c_j\,\vec{a}) \to f_j\,\vec{a}\,\vec{h}$, with $h_l = \lambda \vec{y}.\,T.\mathrm{rec}\,\vec{f}\,\{\vec{\imath}_l\}\,(a_l\,\vec{y})$.

If the left side has a type, then $c_j\,\vec{a} : T\,\vec{p}\,\vec{e}$, so the implicit indices are $\vec{e}$, and the left side has the type $\mathrm{motive}\,\vec{e}\,(c_j\,\vec{a})$. On the right, $f_j\,\vec{a}$ has the type $H_{l_1} \to \cdots \to \mathrm{motive}\,\vec{e}\,(c_j\,\vec{a})$. Under $\vec{y} : \vec{B}$, the term $a_l\,\vec{y}$ has the type $T\,\vec{p}\,\vec{\imath}_l$, so the recursor at the indices $\vec{\imath}_l$ applies, and $h_l : H_l$. The proof is that of @thm:indt-recursor-type with the indices carried along.

For `Vec`, the step is `Vec.rec nil cons {n + 1} (Vec.cons a v) ⟶ cons a v (Vec.rec nil cons {n} v)`, with `v : Vec α n`. The left side has the type `motive (n + 1) (Vec.cons a v)`. On the right, `cons : (a : α) → {n : Nat} → (v : Vec α n) → motive n v → motive (n + 1) (Vec.cons a v)` gets `a`, `v` and the hypothesis `Vec.rec nil cons v : motive n v`, so the right side has the same type.
:::

::: solution exr:indt-negative-bool
Let $d = \lambda e.\,\mathrm{not}\,(\mathrm{unmk}\,e\,e) : E \to \mathrm{Bool}$ and $b = d\,(\mathrm{mk}\,d)$. Then
$$ b \to_\beta \mathrm{not}\,(\mathrm{unmk}\,(\mathrm{mk}\,d)\,(\mathrm{mk}\,d)) \to \mathrm{not}\,(d\,(\mathrm{mk}\,d)) = \mathrm{not}\,b, $$
so $b = \mathrm{not}\,b$ holds by reflexivity. By case analysis on a boolean $x$, $x \ne \mathrm{not}\,x$: the cases are $\mathrm{true} \ne \mathrm{false}$ and $\mathrm{false} \ne \mathrm{true}$, which hold since constructors differ. With $x = b$ this gives `False`. The argument is Cantor's: $\mathrm{mk}$ would be a map from $E \to \mathrm{Bool}$ to $E$ with a left inverse. It needs only a type with two values that differ, not an impredicative sort, and the term $b$ has no normal form, as in part 1 of @thm:indt-negative. The program refuses the declaration with `E occurs to the left of an arrow, in E`.
:::

::: solution exr:indt-w-initial-list
An algebra for $X \mapsto 1 + \alpha \times X$ on $C$ is a value $c_0 : C$ and a function $c_1 : \alpha \to C \to C$. Let $h = \mathrm{List.rec}\,c_0\,(\lambda x\,t\,r.\,c_1\,x\,r)$, the right fold. The ι-rules give $h\,[\,] \equiv c_0$ and $h\,(x :: t) \equiv c_1\,x\,(h\,t)$ by definition. Let $k$ satisfy the same two equations, and prove $k\,l = h\,l$ by `List.rec` into `Prop`. At $[\,]$ both sides equal $c_0$. At $x :: t$ the hypothesis is $k\,t = h\,t$, and
$$ k\,(x :: t) = c_1\,x\,(k\,t) = c_1\,x\,(h\,t) = h\,(x :: t). $$
The middle step rewrites a value, not a function. In the W-type of lists the branches at `some x` form a function $\mathrm{Unit} \to \mathrm{W}$, and there the step is $k \circ f = h \circ f$, which needs function extensionality. `List` has the tail as an argument of the type `List α` itself, with $r = 0$.
:::

::: solution exr:indt-compile-alt
Take the motive `fun _ => Int`, so that $b_{x :: t} = \langle g\,t, b_t \rangle$ in `List.below`. Let $F$ be the case analysis
$$ F\,[\,]\,b = 0, \qquad F\,[a]\,b = a, \qquad F\,(a :: c :: l)\,b = a - c + b.2.1. $$
The type of $b$ depends on the list. In the last case $b : \mathrm{List.below}\,(a :: c :: l)$ unfolds by ι-steps to the type of the pairs $\langle v, \langle w, b' \rangle \rangle$ with $v$ the value at $c :: l$ and $w$ the value at $l$. By @prop:indt-compile, $g\,l \equiv F\,l\,b_l$, so $g\,[\,] \equiv 0$, $g\,[a] \equiv a$, and $g\,(a :: c :: l) \equiv a - c + (b_{a :: c :: l}).2.1 = a - c + g\,l$, the equations of `alt`. For $l = [5, 3, 2]$, $b_l = \langle g\,[3, 2], \langle g\,[2], \langle g\,[\,], () \rangle \rangle \rangle$, and $g\,[5, 3, 2] \equiv 5 - 3 + g\,[2] \equiv 2 + 2 = 4$.
:::

::: solution exr:indt-dybjer1994
The formation rule is $T : I \to \mathrm{Type}$. A constructor has the type
$$ c : (\vec{a} : \vec{A}) \to \big((\vec{y} : \vec{B}_1) \to T\,(e_1(\vec{a}, \vec{y}))\big) \to \cdots \to \big((\vec{y} : \vec{B}_q) \to T\,(e_q(\vec{a}, \vec{y}))\big) \to T\,(e_0(\vec{a})), $$
in which $T$ occurs in no $\vec{A}$, $\vec{B}_l$ or $e_l$. Write $u_1, \dots, u_q$ for the recursive arguments. The elimination rule takes a motive $C : (i : I) \to T\,i \to \mathrm{Type}$ and for each constructor a case
$$ (\vec{a} : \vec{A}) \to (\vec{u}) \to \big((\vec{y} : \vec{B}_1) \to C\,(e_1(\vec{a}, \vec{y}))\,(u_1\,\vec{y})\big) \to \cdots \to C\,(e_0(\vec{a}))\,(c\,\vec{a}\,\vec{u}), $$
and gives $\mathrm{rec} : (i : I) \to (t : T\,i) \to C\,i\,t$. The equality rule is $\mathrm{rec}\,(e_0(\vec{a}))\,(c\,\vec{a}\,\vec{u}) = f_c\,\vec{a}\,\vec{u}\,(\lambda \vec{y}.\,\mathrm{rec}\,(e_l(\vec{a}, \vec{y}))\,(u_l\,\vec{y}))_l$, and it keeps the type by the argument of @exr:indt-family-rec-type. Here the non-recursive arguments come first, as in Dybjer's scheme.

For `Vec α`, $I = \mathbb{N}$: `nil` has no arguments and $e_0 = 0$, and `cons` has $\vec{a} = (a, n)$, one $u : T\,n$ and $e_0 = n + 1$. For `Fin`, `zero` has $\vec{a} = (n)$ and $e_0 = n + 1$, and `succ` has $\vec{a} = (n)$, $u : T\,n$ and $e_0 = n + 1$. For `Ev`, `zero` has $e_0 = 0$, and `add_two` has $\vec{a} = (n)$, $u : T\,n$ and $e_0 = n + 2$.

The index $e_l$ may use only $\vec{a}$ and $\vec{y}$. A constructor such as $c : (u : T\,0) \to T\,(\mathit{size}\,u) \to T\,1$, whose second index uses the recursive argument $u$, needs a function $\mathit{size}$ on $T$ that is defined together with $T$, and that lies outside the scheme.
:::

::: solution exr:indt-paulinmohring1993
Let $a : A$. Define $f = \mathrm{Or.rec}\,(\lambda \_.\,\mathrm{true})\,(\lambda \_.\,\mathrm{false}) : A \vee A \to \mathrm{Bool}$, with the motive $\lambda \_.\,\mathrm{Bool}$ in `Type`. The ι-rules give $f\,(\mathrm{Or.inl}\,a) \equiv \mathrm{true}$ and $f\,(\mathrm{Or.inr}\,a) \equiv \mathrm{false}$. The terms $\mathrm{Or.inl}\,a$ and $\mathrm{Or.inr}\,a$ are proofs of the same proposition $A \vee A$, so they are equal by proof irrelevance, and congruence gives $\mathrm{true} = f\,(\mathrm{Or.inl}\,a) = f\,(\mathrm{Or.inr}\,a) = \mathrm{false}$, which proves `False`. Lean, where proof irrelevance is a rule of the definitional equality, and Coq, where it may be added as an axiom, both refuse `Or.rec` with a motive in `Type`.

The fault is that the value of $f$ tells two proofs apart. An inductive proposition may eliminate into `Type` when no function can do that: when it has no constructor, or one constructor whose arguments are all proofs or appear among the indices of its result type. `False`, `True`, `And`, `Eq` and `Acc` are of this kind. Chapter 10 states the rule.
:::
