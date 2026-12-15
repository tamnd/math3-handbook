---
title: Instance search
---

When an argument in square brackets is missing, Lean looks for it. This section says how it looks, and what can go wrong. The command `#synth` runs the search and prints the value that it finds.

```lean
#synth Add ℕ
#synth Add ℝ
#synth Field ℚ
#synth Module ℝ (Fin 3 → ℝ)
#synth Ring (Matrix (Fin 2) (Fin 2) ℝ)
```

```text
instAddNat
Real.instAdd
Rat.instField
Pi.Function.module (Fin 3) ℝ ℝ
Matrix.instRing
```

The first three are instances in the table, each declared for one type. The fourth is not: no instance is declared for `Fin 3 → ℝ`. Lean built it from an instance with arguments, `Pi.Function.module`, which makes a module of functions from a module of values. The term `inferInstance` runs the same search inside a term, as in `(inferInstance : Add ℕ)`.

## The search

An instance can have instance arguments of its own. `Pi.Function.module` gives `Module R (I → M)` for each `R`, `I` and `M`, when it gets `Semiring R`, `AddCommMonoid M` and `Module R M`. So an instance is a rule: its type says what it gives and what it needs, and **instance search** chains such rules.

::: definition def:cls-instance-search (Instance search) {lean="none: a procedure of the elaborator, not a declaration"}
To find an instance of a class goal $G$, Lean tries the instances whose result can be made equal to $G$, from the last declared to the first, with priorities first. For an instance with instance arguments, it searches for each argument in turn. If one of them has no instance, Lean goes back and tries the next instance for $G$. Lean keeps a table of the goals that it has solved and of the goals that it has started, so that each goal is solved once.
:::

The option `trace.Meta.synthInstance` shows the search. For `Add ℕ` it is short:

```lean
set_option trace.Meta.synthInstance true in
#synth Add ℕ
```

```text
instAddNat
[Meta.synthInstance] ✅️ Add ℕ
  [Meta.synthInstance] ✅️ new goal Add ℕ
    [Meta.synthInstance.instances] #[@AddZero.toAdd, @Lean.Grind.AddCommMonoid.toAdd, @Lean.Grind.Semiring.toAdd, @AddSemigroup.toAdd, @AddCommMagma.toAdd, @Distrib.toAdd, instAddNat]
  [Meta.synthInstance.apply] ✅️ apply instAddNat to Add ℕ
    [Meta.synthInstance.tryResolve] ✅️ Add ℕ ≟ Add ℕ
    [Meta.synthInstance.answer] ✅️ Add ℕ
  [Meta.synthInstance] result instAddNat
```

Seven instances can give `Add ℕ`. Six of them are projections from larger classes, such as `AddSemigroup.toAdd`, and each would start a search for an instance of the larger class. Lean tries the list from the end, so `instAddNat` comes first, and it needs nothing. For a harder goal the trace runs to hundreds of lines.

The table of goals is the change that Lean 4 made to this search [@selsam2020]. Without it, a goal that many paths reach is solved again on each path, and a cycle of instances, such as two classes that each give the other, makes the search loop.

The program of `examples/F4/instances` does this search on a small table of rules. A term is a head with arguments, and a head that starts with `?` is a variable of a rule.

::: algorithm alg:cls-instance-search (Instance search)
1. if the goal $G$ is in the table of solved goals, return it
2. for each rule $r$ in order:
3. | match the head of $r$ against $G$; if there is no match, go to the next rule
4. | for each goal that $r$ needs, with the variables of the match put in, search for it by this procedure
5. | if each search succeeds, put $G$ in the table, and return $r$ with the derivations of its goals
6. report that $G$ has no instance
:::

The rules of the test are a toy table, with names in the style of Mathlib:

```go file=examples/F4/instances/instances_test.go region=table
var table = []Rule{
    {"Real.instField", C("Field", real), nil},
    {"Rat.instField", C("Field", rat), nil},
    {"Int.instCommRing", C("CommRing", ints), nil},
    {"Field.toCommRing", C("CommRing", r), []*Term{C("Field", r)}},
    {"CommRing.toRing", C("Ring", r), []*Term{C("CommRing", r)}},
    {"Nat.instCommSemiring", C("CommSemiring", nat), nil},
    {"Ring.toSemiring", C("Semiring", r), []*Term{C("Ring", r)}},
    {"CommSemiring.toSemiring", C("Semiring", r), []*Term{C("CommSemiring", r)}},
    {"Ring.toAddCommGroup", C("AddCommGroup", r), []*Term{C("Ring", r)}},
    {"AddCommGroup.toAddCommMonoid", C("AddCommMonoid", m), []*Term{C("AddCommGroup", m)}},
    {"Semiring.toAddCommMonoid", C("AddCommMonoid", r), []*Term{C("Semiring", r)}},
    {"Semiring.toModule", C("Module", r, r), []*Term{C("Semiring", r)}},
    {"Pi.module", C("Module", r, Arrow(V("I"), m)),
        []*Term{C("Semiring", r), C("AddCommMonoid", m), C("Module", r, m)}},
}
```

The search itself is a loop over the rules, with a recursive call for each goal that a rule needs:

```go file=examples/F4/instances/instances.go region=search
// Search finds a derivation of goal, or returns false when none exists.
func (s *Searcher) Search(goal *Term) (*Node, bool) {
    if s.solved == nil {
        s.solved = map[string]bool{}
    }
    return s.search(goal, 0)
}

func (s *Searcher) search(goal *Term, depth int) (*Node, bool) {
    if s.solved[goal.String()] {
        return &Node{Goal: goal, Again: true}, true
    }
    if depth > MaxDepth {
        return nil, false
    }
    for _, r := range s.Rules {
        sub := map[string]*Term{}
        if !match(r.Head, goal, sub) {
            continue
        }
        s.Tried++
        node := &Node{Goal: goal, Rule: r.Name}
        ok := true
        for _, need := range r.Needs {
            kid, found := s.search(subst(need, sub), depth+1)
            if !found {
                ok = false
                break
            }
            node.Kids = append(node.Kids, kid)
        }
        if ok {
            s.solved[goal.String()] = true
            return node, true
        }
    }
    return nil, false
}
```

For the goal of the module of functions, it prints the tree of @fig:cls-instance-chain:

```go file=examples/F4/instances/instances_test.go region=run
s := &Searcher{Rules: table}
node, ok := s.Search(C("Module", real, Arrow(fin3, real)))
if ok {
    node.Print(os.Stdout)
}
```

```text
Module ℝ (Fin 3 → ℝ)  by Pi.module
  Semiring ℝ  by Ring.toSemiring
    Ring ℝ  by CommRing.toRing
      CommRing ℝ  by Field.toCommRing
        Field ℝ  by Real.instField
  AddCommMonoid ℝ  by AddCommGroup.toAddCommMonoid
    AddCommGroup ℝ  by Ring.toAddCommGroup
      Ring ℝ  (found before)
  Module ℝ ℝ  by Semiring.toModule
    Semiring ℝ  (found before)
```

::: figure fig:cls-instance-chain {fig=f4-cls-instance-chain width=1.0}
The derivation of `Module ℝ (Fin 3 → ℝ)` in the toy table. Each box is a goal, with the rule that solved it. The two goals in light boxes were solved before, and the table of solved goals gives them at once. Lean's own search finds `Pi.Function.module (Fin 3) ℝ ℝ` in the same way, with more classes between.
:::

For `AddCommMonoid ℕ`, the first rule asks for a group, and the natural numbers are not a group. The search follows that path down to `Field ℕ`, fails, and goes back:

```go file=examples/F4/instances/instances_test.go region=backtrack
s := &Searcher{Rules: table}
node, _ := s.Search(C("AddCommMonoid", nat))
node.Print(os.Stdout)
fmt.Println("rules tried:", s.Tried)
```

```text
AddCommMonoid ℕ  by Semiring.toAddCommMonoid
  Semiring ℕ  by CommSemiring.toSemiring
    CommSemiring ℕ  by Nat.instCommSemiring
rules tried: 10
```

Ten rules for a derivation of three steps. On the way, the search tried `Ring ℕ` twice, once below the group and once below the semiring. A table of failed goals would save the second try; @exr:cls-search-fails adds one.

## Diamonds

In @fig:cls-instance-chain the goal `AddCommMonoid ℝ` has two derivations: through the group, which the search took, and through the semiring. The two paths form a diamond. Mathlib is full of diamonds, and @fig:cls-diamond shows one on the integers.

::: figure fig:cls-diamond {fig=f4-cls-diamond width=0.85}
A diamond. From the ring structure of `ℤ`, two paths of projections lead to `AddCommMonoid ℤ`: through the additive group, and through the semiring. The two values are equal by `rfl`, so each lemma can use either.
:::

The two paths must give the same value, and more: the same value up to definitional equality. Suppose a lemma about commutative monoids is stated with the instance from the group, and the goal has the instance from the semiring. To apply the lemma, Lean must unify the two instances. If they are only provably equal, the unification fails, and the error says that the types do not match, with two terms that print the same. In Mathlib the two paths agree by `rfl`:

```lean
example : @AddCommGroup.toAddCommMonoid ℤ _ = @NonUnitalNonAssocSemiring.toAddCommMonoid ℤ _ := rfl
example : (AddCommGroup.toIntModule ℤ) = Semiring.toModule := by rfl
```

The second line is a diamond of modules. Each additive group is a module over `ℤ`, with $n \cdot x = x + \dots + x$, and each ring is a module over itself. For the ring `ℤ` both apply, and the two scalar multiplications agree by `rfl`. This is not an accident. The class `AddMonoid` has a field `nsmul` for the multiple $n \cdot x$, so that the instance for `ℤ` can put the multiplication of `ℤ` in it. Then the module from the group and the module from the ring use the same function. This design is called forgetful inheritance [@affeldt2020], and @exr:cls-forgetful asks why it is needed.

::: check chk:cls-search
1. Which instances does `#synth Module ℝ (Fin 3 → ℝ)` use, in the toy table? Give the rules in the order the search used them.
2. Why does the search for `AddCommMonoid ℕ` try `Ring ℕ` twice?
3. Two instances of `Add T` are equal by a proof, but not by `rfl`. What goes wrong?
:::
