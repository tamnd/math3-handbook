---
title: "Mathlib's model"
---

Mathlib, the library of mathematics for the Lean prover [@mathlib2026], builds computability on the partial recursive functions, not on machines. This section reads its definitions against the chapter. The names below were checked with `#check` against the Mathlib of the volume.

## Partial values

A partial function needs a way to say that a value may be missing. Mathlib uses the type `Part α`: an element is a proposition `Dom`, which says that the value exists, together with the value, given a proof of `Dom`. A partial function `ℕ →. ℕ` is a function `ℕ → Part ℕ`, and `x ∈ f n` says that `f n` is defined with the value `x`. This is the $f(n) \downarrow$ and $f(n) = x$ of Chapter 1. The proposition `Dom` need not be decidable, and for a function that searches it is not: this is the point of a partial function.

The search is `Nat.rfind : (ℕ →. Bool) → Part ℕ`. Its value is the least `n` with `true ∈ p n`, with `p m` defined and `false` for every `m < n`, which is @def:murec-minimization for the predicate `p`. The two halves of the definition are the theorems `Nat.rfind_spec`, the value passes the test, and `Nat.rfind_min`, no smaller number passes it.

## The class

`Nat.Partrec : (ℕ →. ℕ) → Prop` is the class of partial recursive functions of one argument. Several arguments are packed into one by the pairing `Nat.pair`, as in Chapter 3. Its eight rules are:

- `zero`, `succ`, and `left` and `right`, the two halves of a pair, `(Nat.unpair n).1` and `(Nat.unpair n).2`;
- `pair`: from `f` and `g`, the function `n ↦ Nat.pair (f n) (g n)`;
- `comp`: from `f` and `g`, the function `n ↦ f (g n)`;
- `prec`: primitive recursion on the second half of a pair, with the step applied to `Nat.pair a (Nat.pair y h)`;
- `rfind`: the search `Nat.rfind` for the first zero of `f (Nat.pair a n)`.

So the projections are built from `left` and `right`, and composition with several functions is built from `pair`. The class is the one of @def:murec-partial-recursive, read through the pairing. `Nat.Partrec'` works on vectors of $k$ arguments, with rules close to those of this chapter: every primitive recursive function, composition, and the search over a total function, with the search variable first. It has no rule of primitive recursion for partial functions, and `Nat.Partrec'.part_iff` proves that it gives the same functions as `Partrec`, the version for any types with a coding into $\mathbb{N}$. Total functions get `Computable f`, which says that `f`, seen as a partial function, is `Partrec`, and `Primrec` is the primitive recursive class of Chapter 3.

## Codes as a programming language

The type `Nat.Partrec.Code` makes the terms into data. Its constructors are the rules above: `zero`, `succ`, `left`, `right`, `pair`, `comp`, `prec` and `rfind'`, a search that starts from a given number. The function `Code.eval : Code → ℕ →. ℕ` gives the meaning of a code, and `Code.exists_code` says that `Nat.Partrec f` holds exactly when `f = Code.eval c` for some code `c`. So `Code` is a programming language for the partial recursive functions, with `eval` as its interpreter. The function `Code.encodeCode` numbers the codes, as @prop:rgm-numbering numbers the register programs.

@fig:murec-code-tree draws the code `prec Code.id (comp succ (comp right right))`, where `Code.id = pair left right`. On the input `Nat.pair a n` it starts from `a` and adds $1$ in each of $n$ steps, so it computes $a + n$. Its number under `encodeCode` is $1\,215\,777\,621$.

::: figure fig:murec-code-tree {fig=f5-murec-code-tree width=1.0}
The code `prec Code.id (comp succ (comp right right))` of `Nat.Partrec.Code` as a tree. The base `Code.id = pair left right` is applied to `a` and returns it. The step reads the right half of the right half of `Nat.pair a (Nat.pair y h)`, which is `h`, and adds $1$. On `Nat.pair 3 4` = $19$ it gives $7$. Beside each node is its number under `encodeCode`: $1$, $2$, $3$, $48$, $66$, $17\,434$, and $1\,215\,777\,621$ at the root.
:::

The function `Code.evaln : ℕ → Code → ℕ → Option ℕ` is the evaluator with a budget of @alg:murec-eval. `evaln k c n` is `some x` when the run of `c` on `n` finishes within the budget `k`, and `none` otherwise; Mathlib's budget also bounds the inputs of the calls, which must stay below `k`. The theorems `evaln_sound` and `evaln_complete` say that `x ∈ eval c n` exactly when `evaln k c n = some x` for some `k`, and `evaln_mono` that a larger budget keeps the answer. For the code of @fig:murec-code-tree on `Nat.pair 3 4`, the budget $1\,000$ gives `none` and $2\,000$ gives `some 7`: the step is called on `Nat.pair 3 (Nat.pair 3 6)` = $1\,524$, and the budget must exceed it.

## How the proofs follow the chapter

The theorem `Code.primrec_evaln` says that `evaln` is primitive recursive, as a function of the budget, the code and the input. This is the role of @thm:murec-step-primitive and of the predicate $T$: a bounded run is primitive recursive, and an unbounded search over the budget gives every partial recursive function. Mathlib's proof that the interpreter is itself partial recursive, the theorem `Code.eval_part`, goes through `evaln` in this way, and so it is a universal function in the sense of Chapter 6.

The other direction, from terms to machines, is `Turing.PartrecToTM2.tr_eval`. It compiles a code into a machine with several stacks, and proves that the machine halts with the value of `eval` exactly when the code is defined. Its codes are those of `Turing.ToPartrec.Code`, a variant on lists of numbers rather than on pairs, so it is the analogue of @thm:murec-recursive-computable for a slightly different language, not for `Nat.Partrec.Code` itself.

::: check chk:murec-mathlib
1. What is `Code.eval Code.id (Nat.pair 5 2)`?
2. Which rule of `Nat.Partrec` replaces the composition $g \circ (f_1, f_2)$ of this chapter, and how?
3. Why does `evaln 20` give `none` on the code of @fig:murec-code-tree at `Nat.pair 3 4`, although the value is defined?
:::
