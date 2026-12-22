---
title: Exercises
---

::: exercise exr:lkern-expr-succ {level=1}
Write the kernel expression of `fun x : Nat => x + 1` as a tree of the constructors of @def:lkern-expression, with the arguments that the elaborator makes explicit (@sec:lkern-expressions). Which nodes are `const`, which is `bvar`, and which are `lit`? Check your tree with `set_option pp.all true` and `#check`.
:::

::: exercise exr:lkern-beta-rfl {level=1}
Which step of @def:lkern-whnf makes `(fun x => x) 3 ≡ 3`, and which makes `(let y := 3; y) ≡ 3`? At which step of @def:lkern-defeq does the kernel use it?
:::

::: exercise exr:lkern-print-small {level=1}
Without Lean, predict what `#print axioms` prints for `theorem t1 (p q : Prop) (hp : p) : p ∨ q := Or.inl hp` and for `theorem t2 (p : Prop) (h : ¬¬p) : p := (Classical.em p).elim id (fun hn => absurd hn h)`. Then check in Lean.
:::

::: exercise exr:lkern-heights {level=1}
Take `def a : Nat := 1`, `def b : Nat := a + a` and `def c : Nat := b`. Which of the three has the greatest height? In the check of `c ≡ b`, which definition does the kernel unfold first, and does it ever unfold `a`?
:::

::: exercise exr:lkern-eta-pair {level=2}
For `p : Nat × Nat`, list the steps of @def:lkern-defeq that prove `p ≡ (p.1, p.2)`, and the steps that prove `(fun q : Nat × Nat => q) ≡ (fun q => (q.1, q.2))`. Which step needs η for functions, and which η for structures?
:::

::: exercise exr:lkern-axioms-std {level=2}
`#print axioms Nat.add_comm` prints that it depends on no axioms, and `#print axioms Classical.em` prints the three. Explain both answers from the proofs: how is `Nat.add_comm` proved, and where does each axiom enter `Classical.em`?
:::

::: exercise exr:lkern-funext-steps {level=2}
Let `f := fun n : Nat => 0 + n` and `g := fun n : Nat => n`, and `h : ∀ n, f n = g n` the proof `Nat.zero_add`. Are `f` and `g` definitionally equal? Write the term `funext h` as in @thm:lkern-funext, and list the steps by which the kernel checks that its type is `f = g`.
:::

::: exercise exr:lkern-quot-iota {level=2}
Let `r x y := x % 2 = y % 2` on `Nat`, and `F := Quot.lift (fun n => n % 2) (fun x y h => h)`. Reduce `F (Quot.mk r 7)` step by step. Why does Lean accept `F (Quot.mk r 7) = 1` by `rfl` but refuse `F q = 1` by `rfl` for a variable `q : Quot r`?
:::

::: exercise exr:lkern-read-export {level=2}
The lines below are part of the export of `Tiny.lean` (@sec:lkern-print-axioms), with the expressions 4, 5, 10, 16 and 22 being `P`, `z`, `bvar 0`, `s` and `two`. Rebuild the type and the value of the theorem as trees, and name it.

```text
{"app":{"arg":5,"fn":16},"ie":19}
{"app":{"arg":19,"fn":16},"ie":20}
{"app":{"arg":20,"fn":4},"ie":21}
{"app":{"arg":22,"fn":4},"ie":23}
{"forallE":{"binderInfo":"default","body":23,"name":16,"type":21},"ie":24}
{"ie":25,"lam":{"binderInfo":"default","body":10,"name":16,"type":21}}
{"thm":{"all":[15],"levelParams":[],"name":15,"type":24,"value":25}}
```
:::

::: exercise exr:lkern-native-decide {level=2}
A theorem `nd` is proved by `native_decide`. What does `#print axioms nd` print in Lean 4.36.0, and what is the type of the axiom? Why does `checkaxioms` of math3-lean refuse `nd` (@prop:m3l-axioms-check), though the statement is true? Give a statement that `native_decide` proves and that is false, and say which attribute makes it possible.
:::

::: exercise exr:lkern-compute-axioms {level=2 compute=true}
Write a Lean file with three theorems: one proved by `rfl`, one with `funext` and one with `Classical.em`. Export it with `leanexport` and the names of the three theorems, run `lkern -axioms` on the export, and compare each line with `#print axioms` in Lean. Then run `lkern -check` and say where it stops, and why.
:::

::: exercise exr:lkern-diaconescu-lean {level=2 lean=true}
Write the proof of @thm:lkern-diaconescu in Lean with `Classical.choose` and `Classical.choose_spec`, not with `Classical.em`, and check with `#print axioms` that it depends on `propext`, `Classical.choice` and `Quot.sound`.
:::

::: lean exr:lkern-diaconescu-lean
:::

::: exercise exr:lkern-diaconescu-bool {level=3}
Prove @thm:lkern-diaconescu with the predicates $U\,b := (b = \mathrm{true}) \vee p$ and $V\,b := (b = \mathrm{false}) \vee p$ on `Bool` in place of `Prop`. Which steps change? Is `propext` still needed?
:::

::: exercise exr:lkern-funext-proof {level=3}
Prove @thm:lkern-funext in a kernel with no η for functions (no step 8 of @def:lkern-defeq): show that the same term then proves $(\lambda x.\,f\,x) = (\lambda x.\,g\,x)$. Show that in such a kernel, `funext` follows for all $f$ and $g$ if and only if $f = \lambda x.\,f\,x$ is provable for all $f$.
:::

::: exercise exr:lkern-axiom-closure-go {level=3}
Prove that @alg:lkern-axioms gives each declaration $d$ of an export the set $D(d)$ of @def:lkern-axiom-dependency. Use that Tarjan's method finishes each strongly connected component after the components it has edges to.
:::

::: exercise exr:lkern-eta-structure-proof {level=3}
The proof of @prop:lkern-eta-structure assumes that the check reaches step 9 with $t$ as it is. Prove the proposition for a term $t$ whose head is a definition, by induction on the number of δ-steps that the check takes on $t$. Prove it also for a $t$ whose weak head normal form is a constructor application $S.\mathrm{mk}\,\vec{p}\,\vec{a}$.
:::

::: exercise exr:lkern-diaconescu1975 {level=4 source=diaconescu1975}
Diaconescu proved that a topos in which the axiom of choice holds is Boolean. Write his argument in set theory: for a statement $p$, let $A = \{x \in \{0, 1\} \mid x = 0 \vee p\}$ and $B = \{x \in \{0, 1\} \mid x = 1 \vee p\}$, and take a choice function on $\{A, B\}$. Prove $p \vee \neg p$, and say which axiom of set theory takes the place of `propext` and of `funext`.
:::

::: exercise exr:lkern-carneiro2019 {level=4 source=carneiro2019}
Carneiro shows that the check of the kernel, used in the rule of conversion in place of definitional equality, loses subject reduction. Let $\alpha$, $\beta$ and $\gamma$ be types with $\alpha \Leftrightarrow \beta$ and $\beta \Leftrightarrow \gamma$ in the check but not $\alpha \Leftrightarrow \gamma$, as in @sec:cic-limits, and let $e : \gamma$. Using $\mathrm{id}_\alpha$ and $\mathrm{id}_\beta$, build a term that the check accepts at the type $\alpha$ and that reduces to a term it refuses at the type $\alpha$.
:::
