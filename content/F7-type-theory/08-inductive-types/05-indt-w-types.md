---
title: "W-types"
---

Martin-Löf found one inductive type that holds the others [@martinlof1984]. Its values are well-founded trees: a node carries a label, and the label says how many branches leave the node and how they are indexed.

::: definition def:indt-w-type (W-type)
Let $A$ be a type and $B : A \to \mathrm{Type}$. The **W-type** $\mathrm{W}_{a : A}\,B\,a$ is the inductive type with one constructor
$$ \mathrm{sup} : (a : A) \to (B\,a \to \mathrm{W}_{a : A}\,B\,a) \to \mathrm{W}_{a : A}\,B\,a. $$
A value $\mathrm{sup}\,a\,f$ is a node with the label $a$ and a subtree $f\,b$ for each $b : B\,a$. A label $a$ with an empty $B\,a$ makes a leaf.
:::

::: lean def:indt-w-type
:::

Here $(a : A) \to \dots$ is the Π-type $\Pi a{:}A.\dots$ of @def:dept-pi in the notation of Lean. The argument of $\mathrm{sup}$ of type $B\,a \to \mathrm{W}$ is strictly positive, with $\mathrm{W}$ as its result, so the recipe of @def:indt-recursor applies. With $\mathrm{W}$ for $\mathrm{W}_{a : A}\,B\,a$, the recursor and its ι-rule are
$$ \begin{aligned} \mathrm{W.rec} : {} & \{\mathrm{motive} : \mathrm{W} \to \mathrm{Sort}\,u\} \\ &\to \big((a : A) \to (f : B\,a \to \mathrm{W}) \to ((b : B\,a) \to \mathrm{motive}\,(f\,b)) \to \mathrm{motive}\,(\mathrm{sup}\,a\,f)\big) \\ &\to (t : \mathrm{W}) \to \mathrm{motive}\,t, \end{aligned} $$
$$ \mathrm{W.rec}\,s\,(\mathrm{sup}\,a\,f) \to s\,a\,f\,(\lambda b.\,\mathrm{W.rec}\,s\,(f\,b)). $$
This is the elimination rule of Martin-Löf. In Lean the type is `WType β` for `β : α → Type`, with the constructor `WType.mk` for $\mathrm{sup}$.

## Numbers and trees

For the natural numbers, take two labels, `zero` with no branch and `succ` with one. Mathlib has them as `WType.Natα`, with `WType.Natβ zero = Empty` and `WType.Natβ succ = Unit`. @fig:indt-w-tree draws the tree of 2.

::: figure fig:indt-w-tree {fig=f7-indt-w-tree width=1.0}
Two W-trees. On the left, the number 2 as $\mathrm{sup}\,\mathrm{succ}\,(\lambda \_.\,\mathrm{sup}\,\mathrm{succ}\,(\lambda \_.\,\mathrm{sup}\,\mathrm{zero}\,e))$, with $e$ the function out of the empty type. On the right, the binary tree with the root $5$, a leaf on the left and the node $6$ on the right, with the labels in `Option Nat` and the branches indexed by `Bool`.
:::

::: proposition prop:indt-nat-w (ℕ as a W-type)
Let $N = \mathrm{W}_{a : \mathrm{Nat}\alpha}\,\mathrm{Nat}\beta\,a$, and define $\mathit{to} : \mathbb{N} \to N$ and $\mathit{from} : N \to \mathbb{N}$ by
$$ \begin{gathered} \mathit{to}\,0 = \mathrm{sup}\,\mathrm{zero}\,e, \quad \mathit{to}\,(n + 1) = \mathrm{sup}\,\mathrm{succ}\,(\lambda \_.\,\mathit{to}\,n), \\ \mathit{from}\,(\mathrm{sup}\,\mathrm{zero}\,f) = 0, \quad \mathit{from}\,(\mathrm{sup}\,\mathrm{succ}\,f) = \mathit{from}\,(f\,()) + 1, \end{gathered} $$
with $e : \mathrm{Empty} \to N$ the function out of the empty type. Then $\mathit{from}\,(\mathit{to}\,n) = n$ for every $n$, and with function extensionality $\mathit{to}\,(\mathit{from}\,w) = w$ for every $w$.
:::

::: proof
The map $\mathit{to}$ is `Nat.rec`, and $\mathit{from}$ is `W.rec` with a case analysis on the label, so the equations are ι-steps. By induction on $n$, $\mathit{from}\,(\mathit{to}\,(n+1)) = \mathit{from}\,(\mathit{to}\,n) + 1 = n + 1$.

For the other side use the recursor of $N$ into propositions. At $\mathrm{sup}\,\mathrm{zero}\,f$, we get $\mathit{to}\,0 = \mathrm{sup}\,\mathrm{zero}\,e$, and $e = f$ by function extensionality, since two functions out of `Empty` agree at every point. At $\mathrm{sup}\,\mathrm{succ}\,f$, the hypothesis is $\mathit{to}\,(\mathit{from}\,(f\,b)) = f\,b$ for each $b : \mathrm{Unit}$. Then $\mathit{to}\,(\mathit{from}\,(\mathrm{sup}\,\mathrm{succ}\,f)) = \mathrm{sup}\,\mathrm{succ}\,(\lambda \_.\,\mathit{to}\,(\mathit{from}\,(f\,())))$, whose function agrees with $f$ at the one point $()$, so it equals $f$ by function extensionality.
:::

::: lean prop:indt-nat-w
:::

Mathlib has the maps as `WType.ofNat` and `WType.toNat`, and the equivalence as `WType.equivNat`. A list is a tree with the labels `Option α`, where `none` has no branch and `some a` has one for the tail. A binary tree has the same labels, with two branches at `some a`, indexed by `Bool`:

```lean
example : WType.toNat (WType.ofNat 3) = 3 := rfl
#check WType.equivNat   -- WType.equivNat : WType WType.Natβ ≃ ℕ

def TreeB (α : Type) : Option α → Type
  | none => Empty
  | some _ => Bool
abbrev WTree (α : Type) := WType (TreeB α)
def WTree.leaf {α : Type} : WTree α := ⟨none, Empty.elim⟩
def WTree.node {α : Type} (l : WTree α) (a : α) (r : WTree α) : WTree α :=
  ⟨some a, fun b : Bool => cond b r l⟩
theorem leaf_eq {α : Type} (f : TreeB α none → WTree α) : (⟨none, f⟩ : WTree α) = WTree.leaf := by
  congr
  funext e
  exact e.elim
#print axioms leaf_eq   -- 'leaf_eq' depends on axioms: [Quot.sound]
```

The theorem `leaf_eq` says that there is one leaf, and its proof uses `Quot.sound`, the axiom from which Lean proves `funext`.

## The initial algebra

With a motive that does not depend on the tree, the recursor of a W-type is a fold. It turns a way to build a value from a label and the values of the branches into a function on all trees, the only one that obeys the fold equation. Below, $\Sigma_{a : A}\,X$ is the Σ-type $\Sigma a{:}A.X$ of @def:dept-sigma, and we write its pairs as $\langle a, r \rangle$.

::: theorem thm:indt-w-initial (W-types are initial)
Let $C$ be a type and $c : (\Sigma_{a : A}\,(B\,a \to C)) \to C$. Then $h = \mathrm{W.rec}\,(\lambda a\,f\,r.\,c\,\langle a, r \rangle) : \mathrm{W} \to C$ satisfies
$$ h\,(\mathrm{sup}\,a\,f) = c\,\langle a, h \circ f \rangle $$
for all $a$ and $f$, as a definitional equality. With function extensionality, each $k : \mathrm{W} \to C$ that satisfies the same equation is equal to $h$ at every tree.
:::

::: proof
By the ι-rule, $h\,(\mathrm{sup}\,a\,f) \to c\,\langle a, \lambda b.\,h\,(f\,b) \rangle$, and $\lambda b.\,h\,(f\,b)$ is $h \circ f$. For the uniqueness, prove $k\,t = h\,t$ by induction on $t$. At $\mathrm{sup}\,a\,f$ the hypothesis gives $k\,(f\,b) = h\,(f\,b)$ for each $b : B\,a$, so $k \circ f = h \circ f$ by function extensionality, and
$$ k\,(\mathrm{sup}\,a\,f) = c\,\langle a, k \circ f \rangle = c\,\langle a, h \circ f \rangle = h\,(\mathrm{sup}\,a\,f). $$
:::

::: lean thm:indt-w-initial
:::

So $\mathrm{sup}$ makes $\mathrm{W}$ the initial algebra for the functor $X \mapsto \Sigma_{a : A}\,(B\,a \to X)$. Lean has $h$ as `WType.elim C c`, and `WType.equivSigma` gives $\mathrm{W} \simeq \Sigma_{a : A}\,(B\,a \to \mathrm{W})$, with $\mathrm{sup}$ as its inverse.

## Which types are W-types

Take a declaration with no indices, in which each recursive argument has a type $(\vec{y} : \vec{B}) \to T\,\vec{p}$ and no argument type uses a recursive argument. A label is a constructor $c_j$ with values for its non-recursive arguments, and the branches at it are a recursive argument $l$ with values for its $\vec{y}$, with $\mathrm{Unit}$ when $r = 0$.

The recursor of the W-type gives a fold on $T$ whose ι-rules hold by definition, but the induction principle needs function extensionality, which makes all the trees $\mathrm{sup}\,\mathrm{zero}\,f$ equal to the encoded zero. With it the encoding is an equivalence, as in @prop:indt-nat-w. Families need indexed W-types, with labels at each index. For these reasons Lean, Coq and Agda take inductive declarations as basic and keep `WType` as one inductive type among others.

::: check chk:indt-w
1. Which labels and which types of branches make the lists over `α` a W-type?
2. Which tree is `WType.ofNat 0`?
:::
