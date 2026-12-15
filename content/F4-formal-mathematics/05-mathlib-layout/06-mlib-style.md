---
title: Style and the linters
---

A library of 2.4 million lines written by hundreds of people stays readable only if it has one style. Mathlib has a style guide, and most of its rules are checked by programs called *linters*, which run on each pull request. Some linters run as you type, and others run on demand with the command `#lint`. This section shows the rules that a reader of Mathlib meets first.

## Rules of form

Each file starts with the header of Section 5.3, and each definition has a docstring, a comment `/-- ... -/` that says what it is. A line has at most 100 characters. A proof by tactics starts with `by` at the end of the line of the statement, and its tactics are indented by two spaces. A function is written `fun x ↦ x + 1`, with the arrow `↦`.

The linters of style are on in Mathlib and off in other projects unless you turn them on. With the long-line linter on, a statement of more than 100 characters gives this warning:

```text
warning: This line exceeds the 100 character limit, please shorten it!

Note: This linter can be disabled with `set_option linter.style.longLine false`
```

Other linters are part of Lean and are on everywhere. The linter of unused variables warns about a hypothesis that the proof does not use, as `h` in `theorem F4.foo (n : ℕ) (h : 0 < n) : 0 ≤ n := Nat.zero_le n`. Remove such a hypothesis: each user of the theorem would have to prove it.

## The command #lint

The command `#lint` runs the linters of the library on the declarations of the current file. This file has three faults.

```text
namespace F4

def triple (n : ℕ) : ℕ := 3 * n

theorem triple_pos (n : ℕ) (h : 0 < n) (k : ℕ) : 0 < triple n := by
  unfold triple
  omega

@[simp] theorem triple_zero_add (n : ℕ) : triple (0 + n) = 3 * n := by
  simp [triple]

end F4

#lint only docBlame unusedArguments simpNF
```

The command finds all three. Its report is an error, so that a project cannot build with faults in it.

```text
-- Found 3 errors in 3 declarations (plus 2 automatically generated ones) in the current file with 3 linters

/- The `docBlame` linter reports:
DEFINITIONS ARE MISSING DOCUMENTATION STRINGS:
This linter can be disabled with `@[nolint docBlame]`. -/
#check F4.triple /- definition missing documentation string -/

/- The `simpNF` linter reports:
SOME SIMP LEMMAS ARE NOT IN SIMP-NORMAL FORM.
Please change the lemma to make sure their left-hand sides are in simp normal form.
To learn about simp normal forms, see
https://leanprover-community.github.io/extras/simp.html#simp-normal-form
and https://lean-lang.org/doc/reference/latest/The-Simplifier/Simp-Normal-Forms/.
This linter can be disabled with `@[nolint simpNF]`. -/
#check F4.triple_zero_add /- Left-hand side simplifies from
  F4.triple (0 + n)
to
  F4.triple n
using
  simp only [*, @zero_add]
Try to change the left-hand side to the simplified term! -/

/- The `unusedArguments` linter reports:
UNUSED ARGUMENTS.
This linter can be disabled with `@[nolint unusedArguments]`. -/
#check F4.triple_pos /- 1 unused argument:
  argument 3: (k : ℕ) -/
```

The first and the last faults are clear: `triple` has no docstring, and `triple_pos` has an argument `k` that it never uses. The second needs a word on `simp`. The attribute `@[simp]` adds a theorem to the rules of the tactic `simp`, which rewrites from left to right. The *simp normal form* of a term is what `simp` makes of it. A simp rule whose left side is not in simp normal form is useless: `simp` first rewrites `0 + n` to `n` by `zero_add`, and after that the left side `triple (0 + n)` never occurs. Chapter 7 explains `simp`. Here is the file with the three faults repaired. Now `#lint` reports that all checks passed.

```lean
namespace F4

/-- Three times a natural number. -/
def triple (n : ℕ) : ℕ := 3 * n

theorem triple_pos (n : ℕ) (h : 0 < n) : 0 < triple n := by
  unfold triple
  omega

@[simp] theorem triple_add (m n : ℕ) : triple (m + n) = triple m + triple n := by
  unfold triple
  ring

end F4

#lint only docBlame unusedArguments simpNF
```

## Deprecation

Names in Mathlib change, as the case of `add_le_add_left` in Section 5.5 shows. A change of name would break each project that uses the old name, so the old name stays for some months as a *deprecated* alias. At the pin, the theorem that there are infinitely many primes has a new name, and the file `Mathlib/Data/Nat/PrimeFin.lean` keeps the old one with this line:

```text
@[deprecated (since := "2026-07-09")] alias infinite_setOf_prime := infinite_setOfPred_prime
```

A proof that uses the old name still works, with a warning that gives the new name:

```text
example : {p | Nat.Prime p}.Infinite := Nat.infinite_setOf_prime
```

```text
warning: `Nat.infinite_setOf_prime` has been deprecated: Use `Nat.infinite_setOfPred_prime` instead

Hint: Replace the deprecated name:
  Nat.infinite_setOfP̲r̲e̲d̲_prime
```

```lean
example : {p | Nat.Prime p}.Infinite := Nat.infinite_setOfPred_prime
```

The date says when the old name may go. A project that moves to a new version of Mathlib should first remove each deprecation warning, then move on. At the pin, Mathlib holds 5820 deprecated names, counted by a program like the one of Section 5.1 that tests each declaration for the attribute `deprecated`.

## One place for each fact

Mathlib states each fact once, in its most general form, in the lowest file where the statement makes sense. The fact `a < b → a ≤ b` is `le_of_lt` for each preorder, in the folder `Order`, not one theorem for `ℕ`, one for `ℤ` and one for `ℝ`. A user with `h : (2 : ℝ) < 3` writes `h.le`, and the class instances of Chapter 4 find the preorder of `ℝ`. Two copies of one fact would split the theorems built on them, and each user would have to know both.

A reviewer asks of a new theorem: is it already in the library, maybe in a more general form? Is its file low enough for all the files that need it? Does it import more than it needs? The last question is the reason for `assert_not_exists` (Section 5.3).

::: check chk:mlib-style
1. Why does `#lint` report an error, not a warning?
2. A simp rule has the left side `x * 1`. Why is it useless?
3. Why does Mathlib keep a deprecated name for some months, and not remove it at once?
:::
