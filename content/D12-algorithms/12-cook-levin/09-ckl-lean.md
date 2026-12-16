---
title: Satisfiability and colourings in Lean
---

## Formulas in Lean {#sec:ckl-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. The listing defines literals, clauses and CNF formulas as lists, and evaluates a formula under an assignment. A literal has a variable, numbered from 0, and a flag for negation. `Satisfiable n f` says that some assignment of the variables $0, \dots, n - 1$ satisfies $f$. There are $2^n$ such assignments, so Lean decides the statement by trying them all, as `BruteSAT` does.

```lean
structure Lit where
  var : ℕ
  neg : Bool
deriving DecidableEq, Repr

abbrev Clause := List Lit
abbrev CNF := List Clause

def Lit.eval (x : ℕ → Bool) (l : Lit) : Bool := x l.var != l.neg

def CNF.eval (x : ℕ → Bool) (f : CNF) : Bool := f.all fun c => c.any (Lit.eval x)

def Satisfiable (n : ℕ) (f : CNF) : Prop :=
  ∃ x : Fin n → Bool, f.eval (fun i => if h : i < n then x ⟨i, h⟩ else false) = true

instance (n : ℕ) (f : CNF) : Decidable (Satisfiable n f) := by
  unfold Satisfiable; infer_instance

def phi : CNF :=
  [[⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, true⟩, ⟨1, false⟩, ⟨2, false⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩]]

#eval phi.eval fun i => i != 2
-- true
example : Satisfiable 3 phi := by decide
example : ¬ Satisfiable 1 [[⟨0, false⟩], [⟨0, true⟩]] := by decide
```

The formula `phi` is the running example (@ex:ckl-running), with $x_1, x_2, x_3$ numbered 0, 1, 2. The evaluation uses the assignment that makes only $x_3$ false. The last line shows that $(x_1) \wedge (\neg x_1)$ is not satisfiable.

## The graph of a formula

The next listing builds the graph $G_\varphi$ of @sec:ckl-independent-set. Vertex $v$ is literal $v \bmod 3$ of clause $\lfloor v / 3 \rfloor$. Two vertices conflict when they are in the same clause or carry opposite literals. `SimpleGraph.fromRel` makes the relation symmetric and removes the loops. Mathlib's `IsNIndepSet` says that a finite set of vertices is independent and has the given size, and `decide` checks it on the graph.

```lean
def litAt (f : CNF) (v : ℕ) : Lit := (f.getD (v / 3) []).getD (v % 3) ⟨0, false⟩

def conflict (f : CNF) (u v : ℕ) : Bool :=
  u != v && (u / 3 == v / 3 ||
    ((litAt f u).var == (litAt f v).var && (litAt f u).neg != (litAt f v).neg))

def isGraph (f : CNF) (n : ℕ) : SimpleGraph (Fin n) :=
  SimpleGraph.fromRel fun u v => conflict f u v = true

instance (f : CNF) (n : ℕ) : DecidableRel (isGraph f n).Adj := fun u v =>
  decidable_of_iff _ (SimpleGraph.fromRel_adj _ u v).symm

#eval (List.range 9).flatMap fun u =>
  (List.range 9).filterMap fun v => if u < v && conflict phi u v then some (u, v) else none

example : (isGraph phi 9).IsNIndepSet 3 {0, 4, 8} := by decide
example : ¬ (isGraph phi 9).IsNIndepSet 3 {0, 1, 8} := by decide
```

The edge list has the 9 edges of the three triangles and 6 edges between opposite literals. The set of vertices 0, 4 and 8 is the independent set of @fig:ckl-independent-set. The set of vertices 0, 1 and 8 is not independent, since 0 and 1 lie in the same clause.

## Colourings in Mathlib

Mathlib defines a colouring with colours in a type $\alpha$ as `G.Coloring α`, a map to $\alpha$ that gives adjacent vertices different values. `G.Colorable k` says that a colouring with `Fin k` exists. The listing colours the cycle on five vertices with three colours.

```lean
def C5 : SimpleGraph (Fin 5) := SimpleGraph.fromRel fun i j => j.val = (i.val + 1) % 5

instance : DecidableRel C5.Adj := fun u v =>
  decidable_of_iff _ (SimpleGraph.fromRel_adj _ u v).symm

def c5Coloring : C5.Coloring (Fin 3) :=
  SimpleGraph.Coloring.mk (fun v => if v.val = 4 then 2 else ⟨v.val % 2, by omega⟩) (by decide)

theorem C5_three : C5.Colorable 3 := ⟨c5Coloring⟩
```

A colouring with three colours is also one with four, by `Colorable.mono`. No colouring with two colours exists, since the cycle is odd. The proof takes a colouring `C`, collects the five facts `C.valid` for the five edges, and lets `decide` try all $2^5$ ways to pick five values in `Fin 2`.

```lean
example : C5.Colorable 4 := C5_three.mono (by norm_num)

example : ¬ C5.Colorable 2 := by
  rintro ⟨C⟩
  have h0 := C.valid (show C5.Adj 0 1 by decide)
  have h1 := C.valid (show C5.Adj 1 2 by decide)
  have h2 := C.valid (show C5.Adj 2 3 by decide)
  have h3 := C.valid (show C5.Adj 3 4 by decide)
  have h4 := C.valid (show C5.Adj 4 0 by decide)
  have key : ∀ a b c d e : Fin 2,
      ¬ (a ≠ b ∧ b ≠ c ∧ c ≠ d ∧ d ≠ e ∧ e ≠ a) := by decide
  exact key _ _ _ _ _ ⟨h0, h1, h2, h3, h4⟩
```

This is the easy half of colouring, a fixed graph and a proof by cases. The reduction of @sec:ckl-colouring would need a formal model of polynomial time. Mathlib has polynomial-time computability for its Turing machines, but no proof of the Cook-Levin theorem.
