---
title: Solutions
---

## Answers to the checks

::: answer chk:cls-structures
1. `F4.Point.mk 2 3`, `⟨2, 3⟩` and `{ x := 2, y := 3 }`, each with the type `F4.Point` known from the context.
2. The term `⟨1, 2⟩` is `F4.Point.mk 1 2`, and the projection `y` of a constructor computes to the field: `F4.Point.y (F4.Point.mk 1 2)` reduces to `2`. The two sides are equal by computation, so `rfl` is a proof.
3. No. The constructor needs a third argument of type `0 < 0`, and this proposition is false, so no tactic proves it and no term has its type.
:::

::: answer chk:cls-subtypes
1. `F4.seven : {n : ℕ // n.Prime}`, which Lean prints as `{ n // Nat.Prime n }`, and `F4.seven.val : ℕ`.
2. No. The subtype is a type, a term of `Type`. The set `{n : ℕ | n.Prime}` is a term of `Set ℕ`, which is a predicate on `ℕ`. An element of the set is a natural number, and membership is a proposition about it. An element of the subtype is a pair of a natural number and a proof.
3. The result has the type `{k : ℕ // Even k}`, and `m.val + n.val` has the type `ℕ`. Lean has no coercion from `ℕ` to the subtype, since a coercion cannot make the proof that the number is even. The function must give the proof itself.
:::

::: answer chk:cls-classes
1. The caller gives `a`. Lean gets `α` from the type of `a`, by unification, and it finds the argument `[Double α]` by instance search.
2. The error `failed to synthesize instance of type class Double Float`. Lean sets `α` to `Float` from `1.5 : Float`, and then searches the table for `Double Float`. Only `ℕ` and `String` have instances, so the search fails.
3. `ℕ`. Nothing fixes the type of `x`, so the numerals `3` and `1` get the default instance, which is `ℕ`, and the multiplication makes `x` a natural number. Lean prints `fun x => x * 3 + 1 : ℕ → ℕ`.
:::

::: answer chk:cls-search
1. `Pi.module` for the goal, then for its three needs: `Ring.toSemiring`, `CommRing.toRing`, `Field.toCommRing` and `Real.instField` for `Semiring ℝ`; `AddCommGroup.toAddCommMonoid` and `Ring.toAddCommGroup` for `AddCommMonoid ℝ`, with `Ring ℝ` from the table; and `Semiring.toModule` for `Module ℝ ℝ`, with `Semiring ℝ` from the table.
2. The first rule for `AddCommMonoid ℕ` asks for `AddCommGroup ℕ`, which asks for `Ring ℕ`, and that search fails at `Field ℕ`. The next rule asks for `Semiring ℕ`, and its first rule asks for `Ring ℕ` again. The table holds only the goals that were solved, so the failure of `Ring ℕ` is not remembered.
3. A lemma stated with one instance does not apply to a goal stated with the other. To apply the lemma, Lean must unify the two instances, and unification uses definitional equality, not a proof. The error shows two terms that print the same and do not unify.
:::

::: answer chk:cls-hierarchy
1. An instance of `DivInvMonoid G`, which holds the multiplication, the one, the inverse, the division, the powers and their axioms, and the proof `inv_mul_cancel` that $a^{-1} a = 1$ for each $a$.
2. `Module R M` needs only a semiring `R`, so one class covers modules over rings, the additive groups as modules over `ℤ`, and vector spaces, where `R` is a field. Each lemma about modules is proved once and holds in each case. A vector space is `Module K V` with `Field K`.
3. By instance search through the projections of the parents. From `AddCommGroup V` it goes to `AddCommMonoid V`, then to `AddCommSemigroup V`, and then to `AddCommMagma V`. Each step is an instance such as `AddCommGroup.toAddCommMonoid`.
:::

::: answer chk:cls-coercions
1. Two casts: `Nat.cast` from `ℕ` to `ℤ`, and then `Int.cast` from `ℤ` to `ℚ`. Lean prints `↑↑n`.
2. Mathlib has an instance of `CoeFun` for linear maps, through the class `FunLike`. Where a function is needed, Lean inserts `DFunLike.coe f`, which is the field `toFun` of the structure.
3. Exactly when $a \le b$. If $a \le b$, both sides are $b - a$. If $a > b$, the left side is the cast of $0$, which is $0$, and the right side is $b - a < 0$.
:::

::: answer chk:cls-decidable
1. A Boolean `decide`, and a proof `reflects_decide` that the Boolean is `true` when `p` holds and `false` when `p` fails.
2. The bounded quantifier has an instance that tests the twenty numbers $n < 20$ one by one. A quantifier over all of `ℕ` would need infinitely many tests, and Lean has no instance for it.
3. The test `x = 0` needs an instance of `Decidable (x = 0)`, and the only one is `Real.decidableEq`, which comes from the axiom of choice and has no code. Lean cannot compile `F4.f`, so it reports an error. With `noncomputable`, Lean makes no code: the definition is still a function in the logic, and you can prove facts about it, but you cannot `#eval` it.
:::

## Solutions to the exercises

::: solution exr:cls-point-frac
```lean
namespace F4
structure Interval where
  lo : ℝ
  hi : ℝ
  lo_le : lo ≤ hi
def I01 : Interval := ⟨0, 1, by norm_num⟩
def Interval.length (I : Interval) : ℝ := I.hi - I.lo
theorem Interval.length_nonneg (I : Interval) : 0 ≤ I.length := by
  unfold Interval.length
  linarith [I.lo_le]
structure PFrac where
  num : ℕ
  den : ℕ
  num_pos : 0 < num
  den_pos : 0 < den
def a₁ : PFrac := PFrac.mk 3 4 (by norm_num) (by norm_num)
def a₂ : PFrac := ⟨3, 4, by norm_num, by norm_num⟩
def a₃ : PFrac := { num := 3, den := 4, num_pos := by norm_num, den_pos := by norm_num }
end F4
```

The proof of `length_nonneg` takes the field `I.lo_le` out of the interval and gives it to `linarith`. Each interval carries this proof, so the lemma needs no hypothesis.
:::

::: solution exr:cls-add-zero
```lean
namespace F4
structure IVec where
  x : ℤ
  y : ℤ
deriving Repr
instance : Add IVec := ⟨fun v w => ⟨v.x + w.x, v.y + w.y⟩⟩
instance : Zero IVec := ⟨⟨0, 0⟩⟩
#eval (⟨1, 2⟩ + ⟨3, 4⟩ : IVec)
theorem IVec.add_zero' (v : IVec) : v + 0 = v := by
  show (⟨v.x + 0, v.y + 0⟩ : IVec) = v
  simp
theorem IVec.add_comm' (v w : IVec) : v + w = w + v := by
  show (⟨v.x + w.x, v.y + w.y⟩ : IVec) = ⟨w.x + v.x, w.y + v.y⟩
  rw [Int.add_comm v.x, Int.add_comm v.y]
end F4
```

```text
{ x := 4, y := 6 }
```

Each `show` unfolds the instances to the anonymous constructor, which they are by definition. After that the proofs are about integers. In the first, `simp` removes the `+ 0`, and the eta rule closes `⟨v.x, v.y⟩ = v`.
:::

::: solution exr:cls-synth-five
```lean
#synth Mul ℤ
#synth LinearOrder ℝ
#synth CommRing ℤ
#synth Fintype Bool
#synth DecidableEq String
```

```text
Int.instMul
Real.linearOrder
Int.instCommRing
Bool.fintype
instDecidableEqString
```

`Int.instMul` gives the multiplication of integers, which each `*` between integers uses. `Real.linearOrder` gives the order of the real numbers with its axioms, and the lemma that any two numbers are comparable; `linarith` needs it. `Int.instCommRing` gives the ring axioms of `ℤ`, which `ring` needs. `Bool.fintype` gives the finite list of the values of `Bool`, which `decide` uses for a statement `∀ b : Bool, ...`. `instDecidableEqString` gives a test of equality of strings, which `if s = "a" then ... else ...` needs.
:::

::: solution exr:cls-read-print
(a) The data are `One.one`, `Mul.mul` and `NPow.npow`. The other five fields are proofs: their types are propositions. (b) `NPow.npow` has the default `npowRecAuto`, the power by repeated multiplication, and the two proofs `npow_zero` and `npow_succ` have the default `by intros; rfl`. (c) The proofs `mul_assoc`, `one_mul` and `mul_one`. The instance of `NPow M` is found by search, and `Monoid` gets one from its default; the last two proofs are filled by their tactic. (d) A type can have a faster power than repeated multiplication, such as the power of natural numbers in the core library. With a field, the instance for that type puts its own function in the field, and the two axioms make sure that it agrees with the definition. This is the pattern of @exr:cls-forgetful.
:::

::: solution exr:cls-subtype
```lean
def F4.double (n : ℕ) : {k : ℕ // Even k} := ⟨2 * n, even_two_mul n⟩
#eval (F4.double 21).val
```

```text
42
```

The definition `F4.bad` needs a proof of `Even 3`, and `decide` computes the instance of `Decidable (Even 3)` to `false`. So it reports that the proposition is false:

```text
error: Tactic `decide` proved that the proposition
  Even 3
is false
```
:::

::: solution exr:cls-complex
```lean
@[ext] structure F4.Complex' where
  re : ℝ
  im : ℝ
namespace F4.Complex'
instance : Zero Complex' := ⟨⟨0, 0⟩⟩
instance : One Complex' := ⟨⟨1, 0⟩⟩
instance : Add Complex' := ⟨fun z w => ⟨z.re + w.re, z.im + w.im⟩⟩
instance : Neg Complex' := ⟨fun z => ⟨-z.re, -z.im⟩⟩
instance : Mul Complex' := ⟨fun z w => ⟨z.re * w.re - z.im * w.im, z.re * w.im + z.im * w.re⟩⟩
def i : Complex' := ⟨0, 1⟩
example : i * i = -1 := by
  ext
  · show (0 : ℝ) * 0 - 1 * 1 = -1
    norm_num
  · show (0 : ℝ) * 1 + 1 * 0 = -0
    norm_num
end F4.Complex'
```

`ext` splits the equation into the two parts, by the lemma that the attribute made. Each `show` states the part after the instances unfold, and `norm_num` computes it.
:::

::: solution exr:cls-zmod5
```lean
structure F4.Z5 where
  val : Fin 5
deriving DecidableEq, Fintype
namespace F4.Z5
instance : Mul Z5 := ⟨fun a b => ⟨a.val + b.val⟩⟩
instance : One Z5 := ⟨⟨0⟩⟩
instance : Inv Z5 := ⟨fun a => ⟨-a.val⟩⟩
instance : Group Z5 := Group.ofLeftAxioms (by decide) (by decide) (by decide)
end F4.Z5
#eval ((⟨3⟩ : F4.Z5) * ⟨4⟩).val
```

```text
2
```

Each axiom is a statement `∀ a b c : Z5, ...` about a finite type with a test of equality. The instance `Fintype Z5` gives the list of the five values, and `DecidableEq Z5` the test, so the statement is decidable, and `decide` checks the $125$ cases of associativity and the $5$ cases of each other axiom. The product of `⟨3⟩` and `⟨4⟩` is $3 + 4 = 7 = 2$ in `Fin 5`.
:::

::: solution exr:cls-push-cast
```lean
example (n : ℕ) : (n : ℝ) * 2 = ((2 * n : ℕ) : ℝ) := by push_cast; ring
example (n : ℕ) : (((n + 1) ^ 2 : ℕ) : ℝ) = (n : ℝ) ^ 2 + 2 * n + 1 := by push_cast; ring
```

`push_cast` turns the casts of products, sums and powers into products, sums and powers of casts, and `ring` closes what is left. For `((n - 1 : ℕ) : ℝ) = n - 1` there is no such lemma, since the statement is false for $n = 0$: the left side is $0$ and the right side is $-1$. With a hypothesis `h : 1 ≤ n`, `push_cast [h]` works.
:::

::: solution exr:cls-decidable-pred
`List.filter` takes a function to `Bool`. Lean turns a predicate into such a function with `decide`, but only when it finds an instance of `Decidable`. Without one, it reports that the types do not match:

```text
def F4.IsSmall (n : ℕ) : Prop := n < 10
#eval (List.range 15).filter F4.IsSmall
```

```text
error: Application type mismatch: The argument
  F4.IsSmall
has type
  ℕ → Prop
but is expected to have type
  ℕ → Bool
in the application
  List.filter F4.IsSmall
```

Instance search does not unfold the definition of `F4.IsSmall`, so it does not see `n < 10`. The instance tells it:

```lean
def F4.IsSmall (n : ℕ) : Prop := n < 10
instance : DecidablePred F4.IsSmall := fun n => inferInstanceAs (Decidable (n < 10))
#eval F4.IsSmall 7
example : F4.IsSmall 7 := by decide
#eval (List.range 15).filter F4.IsSmall
```

```text
true
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

`inferInstanceAs` searches for an instance of `Decidable (n < 10)` and gives it the type `Decidable (F4.IsSmall n)`, which is the same type after unfolding.
:::

::: solution exr:cls-coefun
```lean
structure F4.Affine where
  a : ℝ
  b : ℝ
instance : CoeFun F4.Affine (fun _ => ℝ → ℝ) := ⟨fun f x => f.a * x + f.b⟩
example : (⟨2, 1⟩ : F4.Affine) 3 = 7 := by
  show (2 : ℝ) * 3 + 1 = 7
  norm_num
set_option pp.coercions false in
#check fun (f : F4.Affine) => f 3
```

```text
fun f => (fun x => f.a * x + f.b) (OfNat.ofNat 3) : F4.Affine → ℝ
```

The second argument of `CoeFun` gives the type of the function for each value; here it is `ℝ → ℝ` for all of them. Lean inserts the function of the instance in front of `3`, and unfolds it in the output, since the instance is a plain function and not a projection such as `DFunLike.coe`.
:::

::: solution exr:cls-search-fails
A second table holds the goals that failed. The search checks it before it tries the rules, and it adds a goal to it when no rule works:

```go file=examples/F4/instances/fails.go region=fails
// Search finds a derivation of goal. It remembers the goals that fail.
func (s *FailSearcher) Search(goal *Term) (*Node, bool) {
    if s.solved == nil {
        s.solved = map[string]bool{}
        s.failed = map[string]bool{}
    }
    return s.search(goal, 0)
}

func (s *FailSearcher) search(goal *Term, depth int) (*Node, bool) {
    key := goal.String()
    if s.solved[key] {
        return &Node{Goal: goal, Again: true}, true
    }
    if s.failed[key] {
        return nil, false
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
            s.solved[key] = true
            return node, true
        }
    }
    s.failed[key] = true
    return nil, false
}
```

```go file=examples/F4/instances/fails_test.go region=fails-run
s := &FailSearcher{Searcher: Searcher{Rules: table}}
node, _ := s.Search(C("AddCommMonoid", nat))
node.Print(os.Stdout)
fmt.Println("rules tried:", s.Tried)
```

```text
AddCommMonoid ℕ  by Semiring.toAddCommMonoid
  Semiring ℕ  by CommSemiring.toSemiring
    CommSemiring ℕ  by Nat.instCommSemiring
rules tried: 8
```

The search now tries $8$ rules in place of $10$: the second visit to `Ring ℕ` costs nothing, and so the rules `CommRing.toRing` and `Field.toCommRing` are not tried again. The test `TestFailSame` checks that the answers do not change on six goals.

Yes, it can. With a cycle, the search can go round it until the bound on the depth, and meet a goal $G$ there for the first time. If a goal that $G$ needs lies below the bound, that branch is cut, and $G$ is marked as failed, although $G$ has a derivation. Each later search for $G$, at any depth, then fails. The plain search does not make this error, since it searches for $G$ again. Lean 4 needs no bound on the depth for cycles. It keeps a table of the goals that it has started. When a branch comes back to a started goal, it waits for the answers of that goal in place of going round the cycle again [@selsam2020].
:::

::: solution exr:cls-monoid-class
```lean
class F4.MonoidC (α : Type) where
  op : α → α → α
  e : α
  op_assoc : ∀ a b c, op (op a b) c = op a (op b c)
  e_op : ∀ a, op e a = a
  op_e : ∀ a, op a e = a
instance (β : Type) : F4.MonoidC (List β) where
  op := List.append
  e := []
  op_assoc := List.append_assoc
  e_op := List.nil_append
  op_e := List.append_nil
theorem F4.MonoidC.e_unique {α : Type} [F4.MonoidC α] (f : α) (h : ∀ a, F4.MonoidC.op f a = a) :
    f = F4.MonoidC.e := by
  calc f = F4.MonoidC.op f F4.MonoidC.e := (F4.MonoidC.op_e f).symm
    _ = F4.MonoidC.e := h _
#check F4.MonoidC.e_unique (α := List ℕ)
```

```text
F4.MonoidC.e_unique : ∀ (f : List ℕ), (∀ (a : List ℕ), F4.MonoidC.op f a = a) → f = F4.MonoidC.e
```

The proof is the one on paper: $f = f e = e$. It uses only the fields of the class, so it holds for each instance, and for lists Lean finds the instance by itself.
:::

::: solution exr:cls-module-q2
```lean
@[instance_reducible]
def F4.myModule : Module ℚ (Fin 2 → ℚ) where
  smul c v := fun i => c * v i
  one_smul v := by funext i; exact one_mul (v i)
  mul_smul c d v := by funext i; exact mul_assoc c d (v i)
  smul_zero c := by funext i; exact mul_zero c
  smul_add c v w := by funext i; exact mul_add c (v i) (w i)
  add_smul c d v := by funext i; exact add_mul c d (v i)
  zero_smul v := by funext i; exact zero_mul (v i)
example : F4.myModule = Pi.Function.module (Fin 2) ℚ ℚ := rfl
```

Each axiom is an equation of functions, so `funext` reduces it to an equation of rational numbers at each `i`, which is an axiom of the field `ℚ`. The two values are equal by `rfl`. The scalar multiplication of Mathlib is the same function `fun i => c * v i`, and the proofs are equal since any two proofs of a proposition are equal by definition. So the instance of Mathlib, which instance search builds by `Pi.Function.module`, is the module of A1 with the operations entry by entry.
:::

::: solution exr:cls-diamond
```lean
example : (AddCommGroup.toIntModule ℤ) = Semiring.toModule := by rfl
#check (inferInstance : Subsingleton (Module ℤ ℤ))
```

```text
inferInstance : Subsingleton (Module ℤ ℤ)
```

The `rfl` holds since both scalar multiplications reduce to the multiplication of `ℤ`. With no computation: a module over `ℤ` is fixed by its addition, since $1 \cdot x = x$, and $n \cdot x$ for $n > 0$ is $x + \dots + x$ by the distributive law, and $(-n) \cdot x = -(n \cdot x)$. So any two structures of a `ℤ`-module on one additive group are equal, and Mathlib has this as the instance `Subsingleton (Module ℤ M)`. This gives a proof of equality, not a definitional equality, and Lean needs the second to unify; that is why the instances are built so that `rfl` works.
:::

::: solution exr:cls-bundled
```lean
example (f g : ℝ → ℝ) (hf : IsLinearMap ℝ f) (hg : IsLinearMap ℝ g) :
    IsLinearMap ℝ (fun x => f x + g x) := by
  constructor
  · intro x y
    rw [hf.map_add, hg.map_add]
    ring
  · intro c x
    rw [hf.map_smul, hg.map_smul, smul_add]
example (f g : ℝ →ₗ[ℝ] ℝ) : ℝ →ₗ[ℝ] ℝ := f + g
example (f g : ℝ →ₗ[ℝ] ℝ) (x : ℝ) : (f + g) x = f x + g x := rfl
```

The unbundled form needs a proof of both rules for the sum. In the bundled form, `f + g` is already a linear map: Mathlib has an instance of `Add (ℝ →ₗ[ℝ] ℝ)`, and the proof of the two rules is inside that instance, written once for all modules. The value of the sum at `x` holds by `rfl`, since the instance defines the function of `f + g` as `fun x => f x + g x`.
:::

::: solution exr:cls-forgetful
Each additive commutative monoid `M` is a module over `ℕ`, with $n \cdot x = x + \dots + x$. For `M = ℤ` there is a second module over `ℕ`: the ring `ℤ` is a module over itself, and `ℕ` acts through the cast, $n \cdot x = \uparrow n \cdot x$. Both instances are in Mathlib, and each lemma about modules over `ℕ` can meet either of them. So they must be equal by definition.

If the multiple were defined from the addition, by recursion on $n$, the first instance would compute $x + \dots + x$, and the second would compute a product. The two are equal by a proof by induction, and not by definition. The field `nsmul` fixes this. The instance of `AddMonoid ℤ` puts the multiplication of integers in the field, and the module over `ℕ` uses the field. Then both paths give the same function:

```lean
#check @NSMul.nsmul
example (n : ℕ) (x : ℤ) : n • x = n * x := nsmul_eq_mul n x
example : (AddCommMonoid.toNatModule : Module ℕ ℤ) = Semiring.toModule.compHom ℤ (Nat.castRingHom ℤ) := by
  exact Subsingleton.elim _ _
```

```text
@NSMul.nsmul : {M : Type u_1} → [self : NSMul M] → ℕ → M → M
```

The last example shows the two instances equal by `Subsingleton.elim`, since a module over `ℕ` has one value. The axioms `nsmul_zero` and `nsmul_succ` of the class make each value of the field agree with repeated addition. This is forgetful inheritance [@affeldt2020]: the projection from a ring to an additive monoid forgets the structure and keeps the data, and builds nothing new. Mathlib uses the same pattern for `zsmul`, for `npow`, and for the casts `natCast` and `intCast` [@mathlib2020].
:::

::: solution exr:cls-outparam
```lean
class F4.Container (C : Type) (E : outParam Type) where
  elems : C → List E
instance : F4.Container String Char := ⟨String.toList⟩
#eval F4.Container.elems "abc"
```

```text
['a', 'b', 'c']
```

Without `outParam`, the same `#eval` fails:

```text
class F4.Container2 (C : Type) (E : Type) where
  elems : C → List E
instance : F4.Container2 String Char := ⟨String.toList⟩
#eval F4.Container2.elems "abc"
```

```text
error: typeclass instance problem is stuck
  F4.Container2 String ?m.3

Note: Lean will not try to resolve this typeclass instance problem because the second type argument to `F4.Container2` is a metavariable. This argument must be fully determined before Lean will try to resolve the typeclass.

Hint: Adding type annotations and supplying implicit arguments to functions can give Lean more information for typeclass resolution. For example, if you have a variable `x` that you intend to be a `Nat`, but Lean reports it as having an unresolved type like `?m`, replacing `x` with `(x : Nat)` can get typeclass resolution un-stuck.
```

Lean waits until each argument of a class is known before it searches, unless the argument is an output. With `outParam`, the search starts with `E` unknown, and the instance fixes it to `Char`. Without it, the type of the result must come from elsewhere, as in `(F4.Container2.elems "abc" : List Char)`, which works. In `HAdd α β γ`, the type `γ` of the sum is an output for the same reason. In `a + b`, the types of `a` and `b` are known, and the instance says what the type of the sum is.
:::
