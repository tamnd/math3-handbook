---
title: Numbers
---

A proof on paper says "since $2^{10} = 1024$" or "since 97 is prime" and goes on. In Lean, a numeral such as `1024` is a term like any other, and an equation of numerals needs a proof. This section gives the tactics that compute such proofs, and `omega`, which decides linear arithmetic over the integers.

## norm_num

The tactic `norm_num` evaluates expressions built from numerals with the operations of arithmetic, in any type where they make sense:

```lean
example : (2 : ℝ) ^ 10 = 1024 := by norm_num
example : (3 : ℚ) / 4 + 1 / 4 = 1 := by norm_num
example : (17 : ℤ) ∣ 289 := by norm_num
example : Nat.Prime 97 := by norm_num
example : ¬ Nat.Prime 91 := by norm_num
```

It proves each step of the computation with a lemma, and it computes with the numerals as the machine stores them, not as successors of zero. The kernel has fast built-in operations on these numerals, so the check of the proof is fast too. Mathlib adds extensions for more functions. For `Nat.Prime`, the extension computes the smallest factor of the number that is larger than 1, with a proof. The number is prime when this factor is the number itself. For $91 = 7 \cdot 13$ the factor is 7. With this extension, `norm_num` proved that 1 000 003 is prime on the server of this book, within a limit of 1000 heartbeats, the measure of work of Section 7.6.

`norm_num` also runs `simp` with the simp set, so it closes many goals that mix numerals and variables, such as `x + 0 * 3 = x`. Use `norm_num [h]` to give it more lemmas, as with `simp`.

## decide

Section 4.7 met the class `Decidable`. An instance of `Decidable p` is an algorithm that returns a proof of `p` or a proof of `¬ p`. The tactic `decide` runs this algorithm in the kernel. When the answer is "true", the proof of `p` is the result:

```lean
example : 2 ^ 10 = 1024 := by decide
example : ∀ n < 10, n * n < 100 := by decide
example : Nat.Prime 97 := by decide
```

The second goal quantifies over a bounded range, and the instance checks the ten cases one by one. The kernel computes by unfolding definitions, which is slow, and `decide` stops at a limit. For `Nat.Prime 1009` it failed with `maximum recursion depth has been reached`. The variant `decide +kernel` skips the first evaluation by the elaborator and asks the kernel directly; it proved `Nat.Prime 1009` without the limit. For large numbers, `norm_num` is the better tool.

`decide` needs a goal without free variables, and a decidable instance. A goal with a free variable of type `ℝ` has neither:

```text
example (x : ℝ) : x ^ 2 = 4 → x = 2 := by decide
error: Expected type must not contain free variables
  x ^ 2 = 4 → x = 2
```

The two tactics show two ideas of automation. `norm_num` builds a proof step by step from lemmas. `decide` runs an algorithm whose correctness is a theorem, and the kernel trusts the result because it has the theorem. The next definition covers the second idea.

::: definition def:auto-decision-procedure (Decision procedure) {lean="none: a notion about algorithms and classes of statements, not one declaration"}
A **decision procedure** for a class of statements is an algorithm that takes a statement of the class, stops after finitely many steps, and answers "true" exactly when the statement is true. In Lean, a decision procedure is a tactic that also returns a proof when it answers "true".
:::

## omega

The tactic `omega` decides linear arithmetic over `ℕ` and `ℤ`. Its goals and hypotheses are equations, inequalities and divisibility by constants, between linear expressions in integer variables. A linear expression is a sum of constants times variables. `omega` also knows `/` and `%` by a constant, and the subtraction of `ℕ`, which stops at zero:

```lean
example (n : ℕ) (h : n % 2 = 1) : (n + 1) % 2 = 0 := by omega
example (a b : ℕ) (h : a ≤ b) : b - a + a = b := by omega
example (a b : ℕ) (h : a - b = 3) : a = b + 3 := by omega
example (x y : ℤ) (h1 : 2 * x + 3 * y = 7) (h2 : x - y = 1) : x = 2 := by omega
example (x : ℤ) (h : 3 * x = 5) : False := by omega
```

The last goal is false over `ℚ`, where $x = 5/3$, but true over `ℤ`, and `omega` knows the difference. For a subtraction `b - a` in `ℕ`, `omega` splits into the cases $a \le b$ and $b < a$, where `b - a` is $b - a$ or $0$.

When `omega` fails, it prints values of the variables that satisfy the hypotheses it could read but not the goal. Each product of two variables, or other term that is not linear, is an atom for `omega`: a new variable about which it knows nothing. Here it reads `a * b` as such an atom:

```text
example (a b : ℕ) (h : a * b = 6) : a ≤ 6 := by omega
error: omega could not prove the goal:
a possible counterexample may satisfy the constraints
  c ≥ 7
where
 c := ↑a
```

Over `ℝ`, `omega` reads nothing at all and says `No usable constraints found`. For the real numbers, use `linarith` of Section 7.4.

Linear arithmetic over the integers has a decision procedure. This is an old theorem of logic.

::: proposition prop:auto-presburger (Presburger) {lean="none: a theorem about a first-order theory; its proof by quantifier elimination belongs to F8"}
There is a decision procedure for the first-order statements about the integers built from variables, the constants $0$ and $1$, addition, the order $<$ and the logical connectives and quantifiers. Multiplication of two variables is not allowed.
:::

Presburger proved it in 1929 by elimination of the quantifiers, one at a time [@presburger1929]. With multiplication, no decision procedure exists, by the incompleteness theorem that F2 states and F5 proves. `omega` handles the statements without quantifiers inside, which are the common ones in proofs. Section 7.6 shows that the `omega` of Lean does not yet decide even all of these.

## Casts

The number `n : ℕ` and the number `(n : ℤ)` are different terms. The second is the cast of `n` to `ℤ`, written `↑n` in the goal display. A proof often moves between `ℕ`, `ℤ`, `ℚ` and `ℝ`, and the casts get in the way of other tactics. The tactic `push_cast` moves casts inward with lemmas such as `Nat.cast_add`, so that the cast sits on the variables:

```lean
example (n : ℕ) : ((n + 1 : ℕ) : ℤ) = (n : ℤ) + 1 := by push_cast; ring
```

The tactic `norm_cast` moves them outward, and `exact_mod_cast h` closes a goal with a hypothesis `h` that differs from it only in casts:

```lean
example (a b : ℕ) (h : (a : ℤ) + 2 = b) : a + 2 = b := by exact_mod_cast h
example (a b : ℕ) (h : a + 2 = b) : (a : ℝ) + 2 = b := by exact_mod_cast h
```

A cast from `ℕ` to `ℤ` keeps addition and multiplication. Subtraction is different: `((5 - 7 : ℕ) : ℤ)` is $0$, not $-2$. So `push_cast` moves a cast into `a - b` only when it can prove $b \le a$. Give it the hypothesis, or use `omega`, which knows the rule for the subtraction of natural numbers:

```lean
example (a b : ℕ) (h : b ≤ a) : ((a - b : ℕ) : ℤ) = (a : ℤ) - (b : ℤ) := by push_cast [h]; ring
example (a b : ℕ) (h : b ≤ a) : ((a - b : ℕ) : ℤ) = (a : ℤ) - (b : ℤ) := by omega
```

Without `[h]`, `push_cast` leaves the cast on `a - b`, and `ring` then fails on the goal `↑(a - b) = ↑a - ↑b`.

::: check chk:auto-numbers
1. Why does `decide` prove `Nat.Prime 97` but stop on `Nat.Prime 1009`, while `norm_num` proves both?
2. Does `omega` prove `∀ x : ℤ, 2 * x ≠ 1`? Does it prove `(x : ℤ) * x ≥ 0`? Why?
3. Is `((a - b : ℕ) : ℤ) = (a : ℤ) - (b : ℤ)` true for all `a b : ℕ`?
:::
