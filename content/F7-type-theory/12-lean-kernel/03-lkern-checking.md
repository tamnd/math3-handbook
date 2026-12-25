---
title: "Inference, reduction and definitional equality"
---

The kernel of Lean has three functions that call each other: one infers the type of an expression, one puts an expression in weak head normal form, and one decides definitional equality. They are the three algorithms of Chapter 9 (@alg:cic-kernel, @alg:cic-whnf, @alg:cic-defeq), with more reductions, more equations and some shortcuts for numbers.

## Type inference

Inference follows the constructors of @def:lkern-expression, as in @alg:cic-kernel. A constant has the type of its declaration, with its level parameters replaced by the levels of the `const` node. A binder is opened with a new free variable, and the result is closed again. An application `app f a` needs the type of `f` in weak head normal form, a Π-type $\Pi x{:}A.\,B$, and the type of `a` must be definitionally equal to $A$. A projection `proj S i e` needs the type of `e` in weak head normal form, an application of the structure `S` to its parameters, and takes the type of field $i$ from the one constructor of `S`. Each local definition `letE x A v b` checks `v : A` and goes on with the body, where $x$ is a new free variable that carries the value `v`.

Inside the test of definitional equality, the kernel only needs a type, so it trusts that the term is well typed and skips the test on each argument.

## Weak head normal form

::: definition def:lkern-whnf (Weak head normal form in Lean) {lean="none: the steps for recursors, projections and literals on Lean.Expr need the full kernel environment, which is long to write"}
The kernel puts an expression $e$ in weak head normal form by repeating the first step that applies, until none does:

1. β: $(\lambda x{:}A.\,b)\,a\,\vec{c} \to b[x := a]\,\vec{c}$;
2. ζ: $(\mathrm{let}\ x : A := v;\ b)\,\vec{c} \to b[x := v]\,\vec{c}$;
3. ι: a recursor applied to a constructor, as in @def:indt-recursor, and the computation rule of `Quot.lift` and `Quot.ind` (@def:lkern-quot);
4. projection: $\mathrm{proj}\,S\,i\,(S.\mathrm{mk}\,\vec{p}\,\vec{a}) \to a_i$, the field number $i$;
5. arithmetic: `Nat.succ`, `Nat.add` and the other operations of @prop:lkern-nat-literals applied to literals are replaced by the literal of the result;
6. δ: a constant $c$ with a value, defined as $c := t$, at the head is replaced by $t$, with its level parameters instantiated.

Metadata is dropped at each step. The function `whnf_core` of the kernel takes the steps 1 to 4 only; the function `whnf` takes all six.
:::

A step 6 is a **δ-reduction**, and a step 2 is a **ζ-reduction**. Chapter 9 had β, δ and ι (@def:cic-judgement). The ζ-step, new in Lean, is the β-step of $(\lambda x{:}A.\,b)\,v$ with one difference in typing. In the body of a `let`, the variable $x$ is equal to $v$ by definition, so the body may need the value of $x$ to be well typed. For example, `let n := 2; (rfl : n = 2)` is well typed, but `(fun n => (rfl : n = 2)) 2` is not, since in the λ-term `n` is a variable with no value.

In step 3, the major premise of a recursor is put in weak head normal form first. A literal there becomes a constructor: $0$ becomes `Nat.zero`, and $n + 1$ becomes `Nat.succ` applied to the literal $n$ (@prop:lkern-nat-literals).

## Definitional equality

::: definition def:lkern-defeq (The definitional equality check of Lean) {lean="none: this library has only seven examples of equations that hold by rfl, not the check itself"}
The kernel decides $t \equiv s$ by the first of these steps that gives an answer:

1. a quick test: the same expression, or two sorts, two λ-terms, two Π-types or two literals, compared part by part;
2. if $s$ is `Bool.true` and $t$ has no free variables, answer yes if the weak head normal form of $t$ is `Bool.true`, and go on otherwise;
3. reduce both sides by `whnf_core`, with no δ, and repeat the quick test;
4. proof irrelevance: if the type of $t$ is a proposition, answer whether the types of $t$ and $s$ are equal;
5. lazy δ: unfold definitions on the two sides in the order of @fig:lkern-lazy, until the heads agree, with arithmetic on literals tried first;
6. the same constant with equal levels, the same free variable, or two projections of the same field whose structures are equal;
7. two applications with equal heads and equal arguments;
8. η for functions: compare $\lambda x{:}A.\,b$ with $f$ by comparing $b$ with $f\,x$;
9. η for structures (@prop:lkern-eta-structure);
10. expand a string literal and compare;
11. if the type of $t$ is a structure with no fields, answer yes when the types are equal.
:::

These are the steps of the function `is_def_eq_core` in the file `type_checker.cpp` of Lean 4.36.0, in its order. Step 2 is the path of `decide`: its proof term gives `Eq.refl true` the type `decide p = true`, and step 2 computes `decide p` to the end. Steps 1, 3 and 5 to 8 do the work of @alg:cic-defeq, made faster. Steps 4, 9 and 11 are new: they are equations that no reduction gives. In Lean, all of these are shown by `rfl`:

```lean
example : (fun x : Nat => x) 3 = 3 := rfl                -- β
example : (let y := 5; y + y) = 10 := rfl              -- ζ, then arithmetic
example : 2 + 2 = 4 := by decide                       -- step 2
example (p : Nat × Nat) : p = (p.1, p.2) := rfl        -- η for structures
example (u v : Unit) : u = v := rfl                    -- a structure with no fields
example (f : Nat → Nat) : f = fun x => f x := rfl      -- η for functions
example (p : Prop) (h1 h2 : p) : h1 = h2 := rfl        -- proof irrelevance
```

Lean 4.36.0 accepts each line. @fig:lkern-defeq follows the check on one pair of terms.

::: figure fig:lkern-defeq {fig=f7-lkern-defeq width=1.0}
The check of `(fun p : Nat × Nat => (p.1, p.2)) q ≡ q`, with `q` a variable. The β-step gives `(q.1, q.2)`, a constructor applied to two projections, while `q` is in weak head normal form. No δ-step applies, and the heads differ, so the check reaches η for structures, which compares `q.1` with `q.1` and `q.2` with `q.2`.
:::

::: proposition prop:lkern-eta-structure (η for structures)
Let $S$ be a structure: an inductive type with one constructor $S.\mathrm{mk}$, no indices and no recursive argument, with $n$ fields. If $t : S\,\vec{p}$, then
$$ t \equiv S.\mathrm{mk}\,\vec{p}\,(\mathrm{proj}\,S\,0\,t) \dots (\mathrm{proj}\,S\,(n-1)\,t), $$ {#eq:lkern-eta-structure}
and the check of @def:lkern-defeq proves it. If $n = 0$, then any two terms of $S\,\vec{p}$ are definitionally equal.
:::

::: proof
Call the right side $s$. Let $t$ be in weak head normal form, with no definition at its head and not a constructor application, as a variable is; @exr:lkern-eta-structure-proof treats the other cases. Then the kernel reaches step 9 on $t$ and $s$: $s$ is a constructor applied to $n$ fields while $t$ is not, and the steps before compare heads that differ. Step 9 checks that $s$ is the constructor applied to all its parameters and fields, that $S$ has one constructor, no indices and no recursive field, and that $t$ and $s$ have equal types. Both have the type $S\,\vec{p}$. It then compares field $i$ of $s$, the term $\mathrm{proj}\,S\,i\,t$, with $\mathrm{proj}\,S\,i\,t$, which is the same expression. So all the comparisons succeed. If $n = 0$, step 11 applies to any $t, t' : S\,\vec{p}$, since their types are equal.
:::

::: lean prop:lkern-eta-structure
:::

The rule **η for structures** is equation @eq:lkern-eta-structure. It is not a reduction: no step of @def:lkern-whnf turns $t$ into $S.\mathrm{mk}\,\vec{p}\,\dots$, nor the reverse. Lean asks for the conditions of the proposition because for a type with two constructors, or with indices, the equation would be false: a term `b : Bool` is not equal to any one constructor.

::: proposition prop:lkern-proof-irrelevance (Proof irrelevance in the kernel)
1. If $p$ is a proposition and $h_1, h_2 : p$, the check of @def:lkern-defeq answers $h_1 \equiv h_2$ at step 4, after inferring the types of $h_1$ and $h_2$, and without looking at the proofs.
2. If $h_1 : p$ and $h_2 : q$ with $p \not\equiv q$, it answers that $h_1 \not\equiv h_2$.
:::

::: proof
Step 4 infers the type $p$ of $h_1$ and asks whether $p$ is a proposition, that is, whether the type of $p$ reduces to `Sort 0`. If so, it answers the question $p \equiv q$ for the type $q$ of $h_2$, and the answer of this test is the answer for $h_1 \equiv h_2$. In part 1, $q$ is $p$, and the quick test answers yes. In part 2 the test answers no, and the check stops with this answer. In neither case does the check compare $h_1$ with $h_2$.
:::

::: lean prop:lkern-proof-irrelevance
:::

Part 1 is @prop:univ-irrelevance, seen from the kernel. With the large elimination of `Acc`, this rule makes definitional equality undecidable [@carneiro2019], so the check of Lean is sound but not complete (@sec:cic-limits).

## Lazy unfolding by height

When both sides of step 5 have a definition at the head, the kernel must choose which to unfold. It reads the hints of @def:lkern-environment. If both are regular, it unfolds the one of greater height first. If the heights are equal and both sides have the same head, it first compares the arguments, and it unfolds both only if this fails. A definition with the hint `abbrev` is unfolded before a regular one, and one with the hint `opaque`, which includes every theorem, after it. This is the rule of @alg:cic-defeq, step 3.

The rule is a heuristic: a definition of greater height is built from those of smaller height, so unfolding it first makes the two sides more alike (@fig:lkern-lazy). Another order would give the same answer, since δ-steps preserve definitional equality, but might take far more steps.

::: figure fig:lkern-lazy {fig=f7-lkern-lazy width=1.0}
Lazy unfolding by height on two checks, with `two := twice s z`. On the left, `two ≡ s (s z)`: the right side has no definition at its head, so the kernel unfolds `two`, then `twice`, and makes two β-steps. On the right, `two ≡ twice s z`: the left side has the greater height, so `two` is unfolded first. The two sides then have the same head, `twice`, and their arguments are equal, so `twice` is never unfolded.
:::

## Literals and arithmetic

::: proposition prop:lkern-nat-literals (Literals and arithmetic in the kernel) {lean="none: the statement is about the checks of the kernel on literals, which a statement in Lean cannot express"}
Read the literal `natVal n` as $\mathrm{Nat.succ}^n\,\mathrm{Nat.zero}$, and `strVal s` as `String.ofList` of the list of `Char.ofNat c` for the code points $c$ of $s$. Then:

1. a literal has the type `Nat` or `String`, and the kernel turns it into this term when a recursor or a projection needs a constructor;
2. on two literals $a$ and $b$, the kernel replaces `Nat.add a b` by the literal of the result, computed on numbers in binary. It does the same for `Nat.succ a` and for `Nat.sub`, `Nat.mul`, `Nat.div`, `Nat.mod`, `Nat.gcd`, `Nat.beq`, `Nat.ble`, `Nat.land`, `Nat.lor`, `Nat.xor`, `Nat.shiftLeft`, `Nat.shiftRight` and `Nat.pow`;
3. each replacement in part 2 gives a term that is definitionally equal to the one it replaces in the rules without the replacement.
:::

::: proof
Parts 1 and 2 describe the functions `infer_lit`, `nat_lit_to_constructor`, `string_lit_to_constructor` and `reduce_nat` of the kernel. For part 3, take `Nat.add`, defined by recursion on its second argument: $a + 0 = a$ and $a + \mathrm{succ}\,b = \mathrm{succ}\,(a + b)$. We show $\mathrm{Nat.add}\,a\,b \equiv \mathrm{succ}^{a+b}\,\mathrm{zero}$ by induction on $b$. The definition is compiled to the recursor of `Nat` (@prop:indt-compile). For $b = 0$, δ-, β- and ι-steps give $a$. For $b + 1$, the same steps give $\mathrm{succ}\,(\mathrm{Nat.add}\,a\,b)$, and by the induction hypothesis this is $\mathrm{succ}\,(\mathrm{succ}^{a+b}\,\mathrm{zero})$. `Nat.mul`, `Nat.pow` and `Nat.beq` are defined by structural recursion in the same way, and the same induction applies. `Nat.div` and `Nat.mod` recurse on a fuel argument larger than the dividend, and the induction runs on the fuel. `Nat.gcd` is defined by well-founded recursion, and the induction runs on its measure. The δ-steps reach `Acc.rec`, whose major premise is a closed proof that reduces to `Acc.intro` once the theorems in it are unfolded. The kernel computes the same values in binary, so each replacement agrees with the reduction.
:::

Part 3 is a theorem about the definitions in `Init`, and the kernel does not check it: the code of `reduce_nat` is trusted to compute what the definitions compute. The gain is large: the unary term of a numeral with 40 digits has at least $10^{39}$ symbols. Other operations, such as `Nat.log2`, have no shortcut and are unfolded.

::: check chk:lkern-checking
1. Which step of @def:lkern-defeq proves `(fun x : Nat => x) 3 = 3` by `rfl`? Which proves `(p.1, p.2) = p` for `p : Nat × Nat`?
2. Why does the kernel not compare the two proofs in @prop:lkern-proof-irrelevance?
:::
