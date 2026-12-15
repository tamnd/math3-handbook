---
title: Exercises
---

::: exercise exr:div-gcd-by-hand {level=1}
For each pair, compute the gcd with @alg:euclid, then find integers $x$ and $y$ with $ax + by = \gcd(a, b)$ with the extended algorithm. Check each answer.

1. $a = 84$, $b = 60$.
2. $a = 1001$, $b = 221$.
3. $a = 377$, $b = 233$. (These are Fibonacci numbers; count the divisions.)
:::

::: exercise exr:div-division-practice {level=1}
1. Find the quotient and the remainder of $a$ on division by $b$ for $(a, b) = (47, 6)$, $(-47, 6)$, $(0, 6)$ and $(6, 47)$.
2. For $b < 0$, there are unique $q$ and $r$ with $a = qb + r$ and $0 \leq r < \lvert b \rvert$. Prove this from @thm:division-algorithm, and find $q$ and $r$ for $a = 47$ and $b = -6$.
:::

::: exercise exr:div-true-false {level=1}
True or false? Prove each true statement from @def:divides, and give a counterexample to each false one.

1. If $a \mid b$, then $a \mid bc$ for each integer $c$.
2. If $a \mid b + c$, then $a \mid b$ or $a \mid c$.
3. If $a \mid b$ and $c \mid d$, then $ac \mid bd$.
4. If $a \mid c$ and $b \mid c$, then $ab \mid c$.
5. If $a^2 \mid b^2$, then $a \leq b$.
:::

::: exercise exr:div-bases-convert {level=1}
1. Write 100 in base 2, base 5 and base 16.
2. Convert $(2101)_3$, $(777)_8$ and $(BEEF)_{16}$ to base 10.
3. Add $(1011)_2 + (111)_2$ in base 2, digit by digit with carries, and check the sum in base 10.
:::

::: exercise exr:int-order-proofs {level=1}
Prove parts 1, 2 and 4 of @prop:int-order-rules from the rules of @def:integers and @def:int-order.
:::

::: exercise exr:div-gcd-scaling {level=2}
Let $a$ and $b$ be integers, not both 0, and let $d = \gcd(a, b)$.

1. Prove that $\gcd(ka, kb) = k \gcd(a, b)$ for each integer $k \geq 1$. Use @thm:bezout and @cor:div-divides-gcd.
2. Prove that $\gcd(a/d, b/d) = 1$.
3. Compute $\gcd(4200, 3600)$ with part 1, without Euclid's algorithm.
:::

::: exercise exr:div-fibonacci-coprime {level=2}
Let $F_n$ be the Fibonacci numbers of @def:fibonacci.

1. Prove by induction that $\gcd(F_{n+1}, F_n) = 1$ for each $n \geq 1$.
2. Prove that @alg:euclid makes exactly $n$ divisions on the pair $(F_{n+2}, F_{n+1})$ for each $n \geq 1$.
:::

::: exercise exr:div-remainders {level=2}
1. Prove that the square of each odd integer leaves the remainder 1 on division by 8.
2. Prove that $n^3 - n$ is divisible by 6 for each integer $n$, by cases over $n \bmod 6$, or by a shorter argument with @cor:div-coprime-product.
3. Prove that no integer of the form $8k + 7$ is a sum of three squares. (Find the remainders of squares on division by 8 first.)
:::

::: exercise exr:div-gcd-sum {level=2}
Prove that $\gcd(a, b) = \gcd(a, b + ka)$ for all integers $a$, $b$ and $k$. Then compute $\gcd(n, 2n + 1)$ and $\gcd(2n + 1, 3n + 1)$ for each integer $n \geq 1$.
:::

::: exercise exr:div-lean-division {level=2 lean=true}
In Lean the quotient and the remainder of integers are `a / b` and `a % b`. Mathlib proves `Int.mul_ediv_add_emod a b : b * (a / b) + a % b = a`, `Int.emod_nonneg a : b ≠ 0 → 0 ≤ a % b` and `Int.emod_lt_of_pos a : 0 < b → a % b < b`. Use them to prove the existence half of @thm:division-algorithm:

```lean
theorem div_alg (a b : ℤ) (hb : 0 < b) :
    ∃ q r : ℤ, a = q * b + r ∧ 0 ≤ r ∧ r < b := by
  sorry
```

Give the witnesses with `refine ⟨a / b, a % b, ?_, ?_, ?_⟩`, and close the first goal with `linear_combination`.
:::

::: exercise exr:div-steps-compute {level=2 compute=true}
Use the Go function `GCD` of @sec:gcd, which also returns the number of divisions.

1. For each $n \leq 100$, find the largest number of divisions over the pairs $a > b \geq 1$ with $a \leq n$, and check that it rises exactly at the Fibonacci numbers, as in @fig:gcd-steps-cost.
2. Find the average number of divisions over all pairs $1 \leq b < a \leq N$ for $N = 100$, 1000 and 10000. How does it grow with $N$?
3. For $a = 10^{18}$, find a $b < a$ that makes the algorithm take as many divisions as you can, and compare with the bound of @prop:div-euclid-halving.
:::

::: exercise exr:div-lame {level=3}
This exercise proves Lamé's theorem. Let $F_n$ be the Fibonacci numbers.

1. Suppose that @alg:euclid makes $n \geq 1$ divisions on a pair $a > b \geq 1$. Prove by induction on $n$ that $b \geq F_{n+1}$ and $a \geq F_{n+2}$.
2. Use $F_{n+5} > 10 F_n$ for $n \geq 2$ to show that the number of divisions is at most five times the number of decimal digits of $b$.
:::

::: exercise exr:div-all-solutions {level=3}
Let $a$ and $b$ be integers, not both 0, let $d = \gcd(a, b)$, and let $(x_0, y_0)$ be one integer solution of $ax + by = c$.

1. Prove that the integer solutions are exactly the pairs $x = x_0 + (b/d) t$, $y = y_0 - (a/d) t$ with $t \in \mathbb{Z}$. Use @exr:div-gcd-scaling and @lem:div-coprime-divides.
2. Find all integer solutions of $3x + 5y = 1$ and of $252x + 198y = 36$.
3. Find all solutions with $x, y \geq 0$ of $7x + 11y = 100$.
:::

::: exercise exr:div-gcd-of-powers {level=3}
1. Prove that if $m = qn + r$, then $2^m - 1 = (2^n - 1) \cdot s + (2^r - 1)$ for an integer $s$.
2. Deduce that $\gcd(2^m - 1, 2^n - 1) = 2^{\gcd(m, n)} - 1$ for $m, n \geq 1$, by following Euclid's algorithm on the exponents.
3. Compute $\gcd(2^{36} - 1, 2^{24} - 1)$.
:::

::: exercise exr:div-balanced-ternary {level=3}
Prove that each integer $n$, negative ones included, can be written in exactly one way as $n = \sum_{i=0}^{k} d_i 3^i$ with $d_i \in \{-1, 0, 1\}$ and $d_k \neq 0$ when $n \neq 0$. Use the division algorithm with the remainders $-1, 0, 1$ in place of $0, 1, 2$. Write 10 and $-10$ in this form. What do these representations say about weighing objects with weights of 1, 3, 9 and 27 grams on a balance with two pans?
:::

::: exercise exr:div-lean-gcd {level=3 lean=true}
Here is Euclid's algorithm in Lean, with the proof that it stops: the second argument decreases at each call.

```lean
def euclidGcd (a b : ℕ) : ℕ :=
  if h : b = 0 then a else euclidGcd b (a % b)
termination_by b
decreasing_by exact Nat.mod_lt a (Nat.pos_of_ne_zero h)

#eval euclidGcd 252 198   -- 18

theorem euclidGcd_eq_gcd (a b : ℕ) : euclidGcd a b = Nat.gcd a b := by
  sorry
```

Prove the theorem by the induction that follows the definition, `induction a, b using euclidGcd.induct`. In the second case use `Nat.gcd_rec`, the form of @lem:gcd-step in Mathlib, and `Nat.gcd_comm`. Which part of @thm:euclid-algorithm does the `decreasing_by` line prove?
:::

::: exercise exr:div-frobenius {level=4 source=ramirezalfonsin2005}
Let $a$ and $b$ be coprime integers with $a, b \geq 2$. A natural number $n$ is payable if $n = ax + by$ with natural numbers $x$ and $y$, as with stamps of $a$ and $b$ cents in @ex:ind-stamps.

1. Prove that $ab - a - b$ is not payable.
2. Prove that each $n > ab - a - b$ is payable. Start from a solution of $ax + by = n$ in integers, and use @exr:div-all-solutions to move $x$ into the range $0 \leq x < b$.
3. Prove that exactly $(a - 1)(b - 1)/2$ natural numbers are not payable. Pair $n$ with $ab - a - b - n$.
:::

## Talk about it

- The rules of @def:integers hold for the rationals too. What goes wrong with the division algorithm and with the gcd in $\mathbb{Q}$?
- The proof of @thm:bezout shows that $x$ and $y$ exist, and the extended algorithm finds them. Which proof do you prefer, and why might a mathematician want both?
- Why does a computer store numbers in base 2 and not in base 10? What would change in the algorithms of this chapter in base 10?
- @prop:div-euclid-halving gives at most about $2 \log_2 a$ divisions, and Lamé's theorem a better bound. Why does it matter that the cost grows with the number of digits, not with the size of the numbers?
