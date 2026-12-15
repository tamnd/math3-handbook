---
title: Solutions
---

## Answers to the checks

::: answer chk:auto-simp
1. It replaces the goal by the normal form and stops. The proof goes on with the new goal. `simp` fails only when it can rewrite nothing at all, with `simp made no progress`.
2. It rewrites `2 * n` to `F4.double n`, and `F4.double_eq` rewrites `F4.double n` back to `2 * n`, so the two lemmas loop. Its right side is also not simpler than its left side.
3. The line `simp only [...]` that `simp?` prints. It names its lemmas, so a change of the simp set does not change what it does.
:::

::: answer chk:auto-numbers
1. `decide` evaluates the instance of `Decidable (Nat.Prime n)` by unfolding definitions in the kernel, and for 1009 this reaches the limit of recursion. `norm_num` proves primality with a smallest factor and the fast arithmetic of the kernel on numerals, so the size of the number matters much less.
2. Yes for the first: the equation $2x = 1$ has no integer solution, since $2x$ is even, and this is linear reasoning over `ℤ`. No for the second: for `omega`, `x * x` is an atom $a$, and it reports the possible counterexample $a \le -1$. Use `nlinarith` or `positivity`.
3. No. For $a = 5$ and $b = 7$ the left side is $0$ and the right side is $-2$. It is true when $b \le a$.
:::

::: answer chk:auto-algebra
1. Yes for the first, since it holds in every commutative ring. No for the second: `ring` leaves `a * b * 2 + a ^ 2 + b ^ 2 = a ^ 2 + b ^ 2`, since its normal form does not use that $2 = 0$ in `ZMod 2`. The tactic `grind` proves it.
2. The difference of the two equations: `linear_combination h1 - h2`, where `h1 : 2 * x + y = 3` and `h2 : x + y = 2`.
3. In Lean, $x / 0 = 0$, so `x * (x + 1) / x = x + 1` is false for $x = 0$. A tactic cannot prove a false goal. `field_simp` uses the hypotheses in the context and proves side conditions such as $2 \ne 0$ about numerals, but $x \ne 0$ is not a fact that it can compute.
:::

::: answer chk:auto-inequalities
1. Write the hypotheses as $x - 2 \le 0$, $y - 3 \le 0$ and $6 - x - y \le 0$. The sum with coefficients $1, 1, 1$ is $1 \le 0$.
2. The point $x = 8/7$, $y = 10/7$ satisfies $x + 2y = 4$ and $3x - y = 2$, and $x > 1$. A certificate for `x ≤ 1` would prove that $x \le 1$ holds at every point of the set, so it cannot exist.
3. `0 < x ^ 2` is false for $x = 0$, and a square gets only the sign $\ge 0$. In `x ^ 2 + 1` the square is $\ge 0$ and $1 > 0$, so the sum is $> 0$.
:::

::: answer chk:auto-search
1. No. For $p$ false and $q$ true, $p \to q$ and $\neg p$ hold, and $\neg q$ does not. `tauto` fails, and its message shows the goal.
2. The classes are $\{b, f(a)\}$, $\{c, f(b)\}$, $\{a\}$ and $\{f(c)\}$, and the negated goal $f(c) \ne c$ does not meet a contradiction. The goal is not provable: take $f(n) = n + 1$, $a = 0$, $b = 1$ and $c = 2$.
3. Propositional logic is decidable, and `tauto` is complete for it. `aesop` searches with a finite set of rules and limits, in a logic where no complete search exists, so it can stop before it finds a proof.
:::

::: answer chk:auto-limits
1. The goal is false; the goal is outside the class of the tactic, for example through an atom; or the tactic is incomplete or out of time. A counterexample, such as the one that `omega` prints, shows the first. The atoms in the error message show the second. A smaller case, or a larger `maxHeartbeats`, shows the third.
2. Heartbeats count the allocated memory, which is the same on each machine. Seconds depend on the machine and its load, so a limit in seconds would make a proof pass on one machine and fail on another.
3. Name the lemma, or ask `simpa` to close the goal:

```lean
example (a b : ℕ) (h : a = b) : a + 0 = b := by rw [add_zero]; exact h
example (a b : ℕ) (h : a = b) : a + 0 = b := by simpa using h
```

The second form still uses the simp set, but it closes the goal, so a change of the simp set cannot leave a different goal for the next line.
:::

## Solutions

::: solution exr:auto-one-tactic
`ring` proves the identity, and `norm_num` the numerals and the prime. `omega` proves the remainders, `linarith` the chain, and `positivity` the sum of an exponential and a square. `tauto` proves the logic, `fun_prop` the continuity, `field_simp` the fraction with `hx`, and `gcongr` the sum.

```lean
example (x : ℝ) : (x + 1) ^ 2 = x ^ 2 + 2 * x + 1 := by ring
example : (7 : ℝ) / 2 - 1 / 2 = 3 := by norm_num
example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := by omega
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by linarith
example (x : ℝ) : 0 < Real.exp x + x ^ 2 := by positivity
example (p q : Prop) : p ∧ q → q ∧ p := by tauto
example : Continuous (fun x : ℝ => Real.exp x * x) := by fun_prop
example : Nat.Prime 101 := by norm_num
example (x : ℝ) (hx : x ≠ 0) : 1 / x * x = 1 := by field_simp
example (a b c : ℝ) (h : a ≤ b) : a + c ≤ b + c := by gcongr
```
:::

::: solution exr:auto-simp-question
At the pin of this book, `simp?` printed these lines, in order:

```text
simp only [List.append_nil]
simp only [mul_one, add_zero, pow_one]
simp only [lt_add_iff_pos_left, Order.lt_add_one_iff, zero_le]
simp only [Std.le_refl, inf_of_le_left]
simp only [ne_eq, Decidable.not_not]
```

The third and fourth are hard to guess. For `0 < n + 1`, the simp set rewrites the goal through a lemma on orders, and `s ∩ s` is the infimum `s ⊓ s` of the lattice of sets. Another version of Mathlib may print other names.
:::

::: solution exr:auto-which-tactic
The table gives the result at the pin; a mark means that the tactic proves the goal.

| goal | `ring` | `linarith` | `omega` | `positivity` |
| --- | --- | --- | --- | --- |
| $(a + b)^2 = a^2 + 2ab + b^2$ | yes | yes | | |
| $2x \le x + y$ | | yes | | |
| $n - 3 \le n$ in `ℕ` | | | yes | |
| $0 \le x^2 + y^2$ | | | | yes |
| $n \% 2 = 0 \lor n \% 2 = 1$ | | | yes | |
| $x < 3 \to x \le 2$ in `ℤ` | | yes | yes | |
| $0 < 2^n$ | | | | yes |
| $a/2 + a/2 = a$ | | yes | | |
| $0 \le x^2 - 2x + 1$ | | | | |
| $n \cdot 0 + 5 = 5$ | yes | yes | yes | |

`omega` works only over `ℕ` and `ℤ`, and `positivity` only on goals of the form `0 < e`, `0 ≤ e` or `e ≠ 0`. Two marks are surprising. `linarith` proves the first equation, since it multiplies out products and powers into monomials before it starts. Each monomial of degree two becomes an atom, and then the two sides are the same linear expression in these atoms. `linarith` also proves the sixth goal, since over `ℤ` it replaces $x < 3$ by $x + 1 \le 3$. The goal $0 \le x^2 - 2x + 1$ needs the square $(x - 1)^2$: `positivity` sees a difference, and the others see no square.

```lean
example (x : ℝ) : 0 ≤ x ^ 2 - 2 * x + 1 := by nlinarith [sq_nonneg (x - 1)]
```
:::

::: solution exr:auto-simp-lemma
```lean
def F4.triple (n : ℕ) : ℕ := 3 * n

@[simp] theorem F4.triple_add (a b : ℕ) :
    F4.triple (a + b) = F4.triple a + F4.triple b := by
  unfold F4.triple; ring

example (a b c : ℕ) :
    F4.triple (a + b + c) = F4.triple a + F4.triple b + F4.triple c := by
  simp only [F4.triple_add]
```

`simp?` prints `simp only [F4.triple_add, Nat.add_left_cancel_iff]`. When we run that line, the linter for unused simp arguments says that `Nat.add_left_cancel_iff` is not necessary, so the proof above keeps only `F4.triple_add`. The lemma pushes `F4.triple` inward, onto the variables, as `Nat.cast_add` pushes a cast. Then the other simp lemmas can work on the sums. With the other direction in the same simp set, the two lemmas rewrite back and forth, as `F4.f_eq` and `F4.g_eq` do.
:::

::: solution exr:auto-linear-combination
(a) $(x + 2y - 5) + 2(3x - y - 1) = 7x - 7$, so the goal $x - 1 = 0$ is the sum divided by 7. (b) The goal is $(a - 1)^2 - 4 = 0$. From $a - b - 1 = 0$ times $a - 1 + b$ you get $(a - 1)^2 - b^2$, and $b^2 - 4$ is the second hypothesis.

```lean
example (x y : ℝ) (h1 : x + 2 * y = 5) (h2 : 3 * x - y = 1) : x = 1 := by
  linear_combination (h1 + 2 * h2) / 7
example (a b : ℝ) (h1 : a = b + 1) (h2 : b ^ 2 = 4) : a ^ 2 - 2 * a + 1 = 4 := by
  linear_combination (a - 1 + b) * h1 + h2
```
:::

::: solution exr:auto-casts
```lean
example (n : ℕ) : ((n * (n + 1) : ℕ) : ℝ) = (n : ℝ) ^ 2 + n := by push_cast; ring
example (n : ℕ) (h : 1 ≤ n) : ((n - 1 : ℕ) : ℤ) = (n : ℤ) - 1 := by push_cast [h]; ring
example (n : ℕ) (h : 1 ≤ n) : ((n - 1 : ℕ) : ℤ) = (n : ℤ) - 1 := by omega
example : ¬ ∀ n : ℕ, ((n - 1 : ℕ) : ℤ) = (n : ℤ) - 1 := by
  intro h
  have h0 := h 0
  norm_num at h0
example (n : ℕ) (h : ((n : ℝ) - 1) ^ 2 = 0) : n = 1 := by
  have : (n : ℝ) = 1 := by nlinarith [sq_nonneg ((n : ℝ) - 1)]
  exact_mod_cast this
```

For (c), $n = 0$ gives $0 - 1 = 0$ in `ℕ`, so the left side is $0$ and the right side is $-1$. In (d), `nlinarith` proves the equation over `ℝ` from two inequalities, and `exact_mod_cast` removes the cast.
:::

::: solution exr:auto-gcongr
```lean
example (x y : ℝ) (hx : 0 ≤ x) (h : x ≤ y) : x ^ 3 + 1 ≤ y ^ 3 + 1 := by gcongr
example (b c : ℝ) (hb : 0 < b) (h : b ≤ c) : 1 / c ≤ 1 / b := by gcongr
example (x y : ℝ) (h : x ≤ y) : Real.exp x ≤ Real.exp y := by gcongr
```

Without `hb`, `gcongr` leaves the goal `0 < b`. The statement is false then: for $b = -1$ and $c = 1$ it says $1 \le -1$.
:::

::: solution exr:auto-congruence-by-hand
Write $f^k(a)$ for $f$ applied $k$ times. By the first hypothesis and congruence, $f^5(a) = f^2(f^3(a)) = f^2(a)$, so the second hypothesis gives $f^2(a) = a$. Then $f^3(a) = f(f^2(a)) = f(a)$, and the first hypothesis gives $f(a) = a$.

```lean
example (f : ℕ → ℕ) (a : ℕ) (h1 : f (f (f a)) = a)
    (h2 : f (f (f (f (f a)))) = a) : f a = a := by grind
example (f : ℕ → ℕ) (a : ℕ) (h1 : f (f (f a)) = a)
    (h2 : f (f (f (f (f a)))) = a) : f a = a := by
  have h3 : f (f a) = a := by rw [h1] at h2; exact h2
  rw [h3] at h1; exact h1
```

The first `rw` replaces the inner `f (f (f a))` of `h2` by `a`, and the second replaces the inner `f (f a)` of `h1` by `a`.
:::

::: solution exr:auto-farkas-two
(a) $1 \cdot (3 - 2x) + 2 \cdot (x - 1) = 1$, so the sum of $3 - 2x \le 0$ and twice $x - 1 \le 0$ is $1 \le 0$. (b) With the coefficients $1, 1, 2$ for $4 - x - y \le 0$, $x - y \le 0$ and $y - 1 \le 0$, the sum is $2 \le 0$. (c) The upper bound is $y \le 1$, and the lower bounds are $y \ge 4 - x$ and $y \ge x$. The two pairs give $4 - x \le 1$ and $x \le 1$, that is $x \ge 3$ and $x \le 1$. The elimination of $x$ gives $3 \le 1$. The multipliers that this elimination collects are again $1, 1, 2$.

```lean
example (x : ℝ) (h1 : 2 * x ≥ 3) (h2 : x ≤ 1) : False := by linarith
example (x y : ℝ) (h1 : x + y ≥ 4) (h2 : x - y ≤ 0) (h3 : y ≤ 1) : False := by linarith
```
:::

::: solution exr:auto-simp-loop
`add_comm` only permutes its variables, and `simp` uses such a lemma only when the result is smaller in a fixed order on terms. So it rewrites `b + a` to `a + b` or the other way, but never back. `F4.f_eq` and `F4.g_eq` are not permutations: they change the function, and both results are equally large, so `simp` uses them each time. Keep one direction and unfold the other function:

```lean
example (a b : ℕ) : a + b = b + a := by simp [add_comm]

def F4.f (n : ℕ) : ℕ := n
def F4.g (n : ℕ) : ℕ := n
theorem F4.f_eq (n : ℕ) : F4.f n = F4.g n := rfl

example (n : ℕ) : F4.f n = n := by simp [F4.f_eq, F4.g]
```
:::

::: solution exr:auto-omega-linarith
`omega` proves all three goals. `linarith` fails on (a) and (b), even with the hypothesis $b \le a$: for it, `a - b` is an atom, a new variable with no relation to $a$ and $b$. `omega` knows the rule of the subtraction of `ℕ`: it splits into the case $b \le a$, where $a - b$ is the usual difference, and the case $a < b$, where $a - b = 0$. Over `ℝ`, `linarith` proves $(a - b) + b = a$ at once. The lemma for (b) is `Nat.sub_add_cancel`.

```lean
example (a b : ℕ) : a ≤ a - b + b := by omega
example (a b : ℕ) (h : b ≤ a) : a - b + b = a := by omega
example (a b : ℕ) : a - (a - b) = min a b := by omega
example (a b : ℝ) : a - b + b = a := by linarith
example (a b : ℕ) (h : b ≤ a) : a - b + b = a := Nat.sub_add_cancel h
```
:::

::: solution exr:auto-ringnf-compute
The function `counts` in the tests of the package computes the powers with the variables $a, b, c, d$, and the test `TestCounts` prints its results:

```go file=examples/F4/ringnf/ringnf_test.go region=count
// counts returns the number of monomials and the sum of the coefficients
// of the normal form of (x1 + ... + xk)^n, with the variables a, b, c, d.
func counts(k, n int) (int, *big.Int) {
    vars := []string{"a", "b", "c", "d"}
    sum := variable(vars[0])
    for _, v := range vars[1:k] {
        sum = Add(sum, variable(v))
    }
    p := Pow(sum, n)
    total := new(big.Int)
    for _, c := range p {
        total.Add(total, c)
    }
    return len(p), total
}
```

For $k = 3$ it prints the counts $3, 6, 10, 15, 21, 28$ and the sums $3, 9, 27, 81, 243, 729$; for $k = 4$ the counts $4, 10, 20, 35, 56, 84$ and the sums $4^n$. The number of monomials is $\binom{n + k - 1}{k - 1}$, and the sum of the coefficients is $k^n$.

A monomial of degree $n$ in $k$ variables is a list of exponents $e_1 + \dots + e_k = n$ with $e_i \ge 0$. Write $n$ stars and $k - 1$ bars in a row; the stars before the first bar give $e_1$, the stars between the first two bars give $e_2$, and so on. This is a bijection, and there are $\binom{n + k - 1}{k - 1}$ such rows. For the sum, put each variable equal to $1$: the power becomes $k^n$, and each monomial becomes its coefficient.

For $(a + b + c)^n$ the count is $(n + 1)(n + 2)/2$, which grows from 6 to 153 between $n = 2$ and $n = 16$, and the coefficients grow like $3^n$. `ring` builds the normal form of both sides, so its time grows with both, faster than the count: in @fig:auto-timing it grows by a factor of about 70.
:::

::: solution exr:auto-fm-compute
The test `TestPugh` writes each bound as an `Ineq`, solves the system, eliminates $y$ and searches the integer points near the shadow:

```go file=examples/F4/fm/fm_test.go region=pugh
sys := []Ineq{
    ineq(false, -27, -11, -13), // 27 <= 11x + 13y
    ineq(false, 45, 11, 13),    // 11x + 13y <= 45
    ineq(false, 10, -7, 9),     // -10 <= 7x - 9y
    ineq(false, 4, 7, -9),      // 7x - 9y <= 4
}
x, _ := Solve(sys, 2)
t.Logf("rational solution %v", x)
// eliminate y and print the inequalities without y
rows := make([]row, len(sys))
for i, q := range sys {
    rows[i] = row{Ineq: q}
}
for _, r := range eliminate(rows, 1) {
    t.Logf("%v x <= %v", r.A[0], r.B)
}
// search the integer points with x in [0, 3] and y in [-5, 5]
found := 0
for i := int64(0); i <= 3; i++ {
    for j := int64(-5); j <= 5; j++ {
        if Satisfies(sys, []*big.Rat{rat(i), rat(j)}) {
            found++
        }
    }
}
t.Logf("integer solutions: %d", found)
```

```text
rational solution [3/2 3/2]
0/1 x <= 234/1
190/1 x <= 457/1
-190/1 x <= -113/1
0/1 x <= 126/1
integer solutions: 0
```

So the rational solutions have $113/190 \le x \le 457/190$, about $0.59 \le x \le 2.41$. The integers in this interval are $1$ and $2$. For $x = 1$ the bounds on $y$ are $16/13 \le y \le 17/9$, about $1.23$ to $1.89$, and for $x = 2$ they are $10/9 \le y \le 23/13$, about $1.11$ to $1.77$. Neither interval holds an integer, so the system has no integer solution. `linarith` works over ordered fields, and by the lemma of Farkas a certificate exists only when there is no rational solution. Here $(3/2, 3/2)$ is one, so no certificate exists.
:::

::: solution exr:auto-nlinarith-hints
(a) $((a + b)/2)^2 - ab = (a - b)^2/4$. (b) $a^2 + b^2 + c^2 - ab - bc - ca = \frac{1}{2}((a - b)^2 + (b - c)^2 + (c - a)^2)$. (c) $a^3 + b^3 - a^2 b - a b^2 = (a + b)(a - b)^2$, a product of two nonnegative factors. Without hints, `nlinarith` fails on (b).

```lean
example (a b : ℝ) : a * b ≤ ((a + b) / 2) ^ 2 := by nlinarith [sq_nonneg (a - b)]
example (a b c : ℝ) : a * b + b * c + c * a ≤ a ^ 2 + b ^ 2 + c ^ 2 := by
  nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (c - a)]
example (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) : a ^ 3 + b ^ 3 ≥ a ^ 2 * b + a * b ^ 2 := by
  nlinarith [mul_nonneg (add_nonneg ha hb) (sq_nonneg (a - b))]
```
:::

::: solution exr:auto-aesop-rule
Without a rule for `F4.Od`, `aesop` fails at once:

```text
error: Tactic `aesop` failed, made no progress
Initial goal:
  ⊢ F4.Od 5
```

With the clause, it proves the goal, and `aesop?` prints the steps:

```lean
inductive F4.Od : ℕ → Prop
  | one : F4.Od 1
  | step (n : ℕ) : F4.Od n → F4.Od (n + 2)

example : F4.Od 5 := by aesop (add safe constructors F4.Od)
example : F4.Od 5 := by
  apply F4.Od.step
  apply F4.Od.step
  apply F4.Od.one
```

A rule is safe when it never turns a provable goal into an unprovable one. The constructor `step` applies only to a goal `F4.Od (n + 2)`, and it leaves `F4.Od n`. If `F4.Od (n + 2)` is provable, its proof must end with `step`, since `one` proves only `F4.Od 1`, so `F4.Od n` is provable too. The constructor `one` leaves no goal.
:::

::: solution exr:auto-omega-shadows
In the notation of the exercise, the system has two lower bounds on $y$, $27 - 11x \le 13y$ and $7x - 4 \le 9y$, and two upper bounds, $13y \le 45 - 11x$ and $9y \le 7x + 10$. The four pairs give:

| pair | real shadow | dark shadow |
| --- | --- | --- |
| $27 - 11x \le 13 y$, $13 y \le 45 - 11x$ | $234 \ge 0$ | $234 \ge 144$ |
| $27 - 11x \le 13 y$, $9 y \le 7x + 10$ | $190x \ge 113$ | $190x \ge 209$ |
| $7x - 4 \le 9 y$, $13 y \le 45 - 11x$ | $190x \le 457$ | $190x \le 361$ |
| $7x - 4 \le 9 y$, $9 y \le 7x + 10$ | $126 \ge 0$ | $126 \ge 64$ |

The real shadow is $113/190 \le x \le 457/190$, which contains the integers 1 and 2. The dark shadow is $209/190 \le x \le 361/190$, about $1.1$ to $1.9$, which contains no integer. An integer point of the dark shadow would prove that a solution exists, and an empty real shadow would prove that none exists. Here neither holds, so the Omega test must search the grey shadow: a finite set of smaller problems, each with an equation for $y$, which it solves exactly. The `omega` of Lean at the pin has neither the dark nor the grey shadow, as its documentation says. It finds no contradiction in the real shadow, so it reports a possible counterexample.
:::

::: solution exr:auto-grind-congruence
The terms are $a, f(a), f^2(a), f^3(a), f^4(a), f^5(a)$, each in its own class at the start.

1. The hypothesis $f^3(a) = a$ merges $\{a, f^3(a)\}$.
2. Congruence: $f^3(a)$ and $a$ are in one class, so $f^4(a)$ and $f(a)$ are too: $\{f(a), f^4(a)\}$.
3. Congruence: $f^4(a)$ and $f(a)$ are in one class, so $f^5(a)$ and $f^2(a)$ are too: $\{f^2(a), f^5(a)\}$.
4. The hypothesis $f^5(a) = a$ merges $\{a, f^2(a), f^3(a), f^5(a)\}$.
5. Congruence: $f^2(a)$ and $a$ are in one class, so $f^3(a)$ and $f(a)$ are too. All six terms are now in one class, so $f(a) = a$.

Soundness: we prove by induction on the steps that any two terms of one class are equal by the hypotheses and the four rules. At the start each class has one term, and $t = t$ holds by reflexivity. A merge by a hypothesis $s = t$ joins the class of $s$ and the class of $t$. For $u$ in the first and $v$ in the second, $u = s$ and $t = v$ hold by induction, and $u = v$ follows by transitivity. A merge by congruence joins the classes of $f(s)$ and $f(t)$, where $s = t$ holds by induction; congruence gives $f(s) = f(t)$, and the rest is as before. Symmetry gives the equations in the other direction.
:::
