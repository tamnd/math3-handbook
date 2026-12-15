---
title: Exercises
---

::: exercise exr:nq-peano-or-not {level=1}
Decide whether each set with a start $z$ and a step $s$ is a Peano system (@def:peano-system). If it is not, name each axiom that fails, and give a reason.

1. The powers of 2, $\{1, 2, 4, 8, \dots\}$, with $z = 1$ and $s(x) = 2x$.
2. $\mathbb{Z}$ with $z = 0$ and $s(n) = n + 1$.
3. $\mathbb{N}$ with $z = 0$ and $s(n) = n + 2$.
4. The set $\{0\}$ with $z = 0$ and $s(0) = 0$.
5. $\mathbb{N}$ with $z = 1$ and $s(n) = n + 1$.
:::

::: exercise exr:nq-compute-recursion {level=1}
1. Compute $2 + 3$ and $3 \cdot 2$ from @eq:nq-add and @eq:nq-mul, step by step, as in @sec:nat-arithmetic. Write each number as a successor, such as $3 = s(2)$, when you need it.
2. The recursion theorem (@thm:recursion-theorem) with $X = \mathbb{N}$, $a = 3$ and $g(x) = x^2$ gives a function $f$. Compute $f(0)$, $f(1)$, $f(2)$ and $f(3)$, and find a formula for $f(n)$.
3. Which function $f$ does the theorem give for $X = \{0, 1\}$, $a = 0$ and $g(x) = 1 - x$? Describe the set of the $n$ with $f(n) = 1$.
:::

::: exercise exr:nq-add-assoc {level=1}
Prove that $(k + m) + n = k + (m + n)$ for all $k, m, n \in \mathbb{N}$. Use induction on $n$ and only @eq:nq-add. Then prove $s(n) = n + 1$ and $n + 1 = 1 + n$ from the results of @sec:nat-arithmetic.
:::

::: exercise exr:nq-pairs-compute {level=1}
Compute with representatives, and give each result as a usual integer or as a fraction in lowest terms.

1. $[(3, 7)] + [(5, 1)]$ and $[(3, 7)] \cdot [(5, 1)]$ in $\mathbb{Z}$.
2. $-[(4, 9)]$, and the integer $x$ with $x + [(6, 2)] = [(1, 8)]$.
3. $\frac23 + \frac{-1}{6}$ and $\frac{3}{-4} \cdot \frac{8}{9}$ in $\mathbb{Q}$, with @eq:nq-rat-ops.
4. The inverse of $\frac{-4}{6}$, and a pair $(a, b)$ with $b > 0$ in its class.
:::

::: exercise exr:nq-decimals-compute {level=1 compute=true}
1. Use long division to find the decimal expansions of $\frac{1}{13}$, $\frac37$ and $\frac{1}{12}$. Mark the block that repeats.
2. Write $0.\overline{36}$ and $0.1\overline{6}$ as fractions in lowest terms.
3. Use the function `Expand` of @sec:rationals to find each $q$ with $3 \leq q \leq 50$ for which the block of $\frac{1}{q}$ has $q - 1$ digits, the largest length that @prop:nq-decimal-repeats allows. What do these numbers have in common?
:::

::: exercise exr:nq-lean-add-assoc {level=1 lean=true}
In the setting of @sec:numbers-in-lean, complete the proof that addition on `MyNat` is associative:

```lean
theorem add_assoc' (a b c : MyNat) : add (add a b) c = add a (add b c) := by
  induction c with
  | zero => sorry
  | succ k ih => sorry
```

Compare the steps with your proof of @exr:nq-add-assoc.
:::

::: exercise exr:nq-mul-comm {level=2}
Prove the parts 1, 3 and 4 of @prop:nq-mul-rules. For part 3, use induction on $n$, and use part 1 in the step.
:::

::: exercise exr:nq-int-order {level=2}
For integers, let $[(a, b)] \leq [(c, d)]$ mean $a + d \leq b + c$, as in @sec:integer-pairs.

1. Prove that the relation is well defined: if $(a, b) \sim (a', b')$ and $(c, d) \sim (c', d')$, then $a + d \leq b + c$ holds if and only if $a' + d' \leq b' + c'$.
2. Prove that it is a total order on $\mathbb{Z}$.
3. Prove that $x \leq y$ gives $x + w \leq y + w$ for all integers $x, y, w$.
:::

::: exercise exr:nq-minus-times-minus {level=2}
1. Use only the rules 1 and 2 of @prop:nq-int-rules to prove that $x \cdot 0 = 0$, $(-x) y = -(xy)$ and $(-x)(-y) = xy$ for all integers $x, y$.
2. Let $\odot$ be any multiplication on $\mathbb{Z}$ for which the rules 1 and 2 of @prop:nq-int-rules hold, with $\odot$ in place of the product. Suppose that $\odot$ agrees with the product of $\mathbb{N}$ on the copy of $\mathbb{N}$: $m \odot n = mn$ for all $m, n \in \mathbb{N}$. Prove that $x \odot y = xy$ for all integers $x$ and $y$.
3. Explain what part 2 says about the rule "minus times minus is plus".
:::

::: exercise exr:nq-rat-order {level=2}
For rationals with positive denominators $b, d > 0$, let $\frac{a}{b} \leq \frac{c}{d}$ mean $ad \leq bc$, as in @sec:rationals.

1. Prove that the relation is well defined. Use that $u \leq v$ and $w > 0$ give $uw \leq vw$ in $\mathbb{Z}$, and the converse.
2. Prove that $x \leq y$ gives $x + w \leq y + w$, and that $0 \leq x$ and $0 \leq y$ give $0 \leq xy$.
3. Prove that $\frac{a}{b} > 0$ holds exactly when $a$ and $b$ have the same sign.
:::

::: exercise exr:nq-dense {level=2}
1. Let $x < y$ be rational numbers. Prove that $x < \frac{x + y}{2} < y$.
2. Conclude that there are infinitely many rational numbers between $x$ and $y$.
3. Prove that no rational number $x > 0$ is the least positive rational number.
4. Prove that, for each rational number $x > 0$, there is a natural number $n$ with $\frac{1}{n + 1} < x$.
:::

::: exercise exr:nq-lean-succ-mul {level=2 lean=true}
In the setting of @sec:numbers-in-lean, with `mul` as defined there, complete the proof:

```lean
theorem succ_mul (m n : MyNat) : mul (succ m) n = add (mul m n) n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    show add (mul (succ m) k) (succ m) = add (add (mul m k) m) (succ k)
    sorry
```

Use `ih`, `add_succ`, `add_assoc` and `add_comm`. Which part of @prop:nq-mul-rules is this?
:::

::: exercise exr:nq-decimals-rational {level=3}
1. Let $x = 0.\overline{b_1 b_2 \cdots b_l}$, a decimal whose block of $l$ digits repeats from the first place. Let $B$ be the natural number with the digits $b_1 b_2 \cdots b_l$. Prove that $x = \frac{B}{10^l - 1}$. You may use that $(10^l - 1) x = B$, as in the example $0.\overline{27}$ of @sec:rationals.
2. Extend this to a decimal $0.a_1 \cdots a_k \overline{b_1 \cdots b_l}$ that repeats from the place $k + 1$.
3. Conclude that a real number is rational if and only if its decimal expansion repeats. What does the formula of part 1 give for $0.\overline{9}$?
:::

::: exercise exr:nq-gap-three {level=3}
Let $B = \{q \in \mathbb{Q} : q^2 < 3\}$.

1. Prove that no rational number has the square 3.
2. Find a map $M(b)$ like the map $N$ of @sec:gaps-in-q, and prove the two identities that replace @eq:nq-newton.
3. Prove that $B$ has no least upper bound in $\mathbb{Q}$.
4. Start from 2 and apply $M$ three times. How close to $\sqrt3$ is the result?
:::

::: exercise exr:nq-recursion-parameter {level=3}
Let $X$ be a set, let $a \in X$, and let $h \colon \mathbb{N} \times X \to X$ be a function.

1. Prove that there is exactly one function $f \colon \mathbb{N} \to X$ with $f(0) = a$ and $f(s(n)) = h(n, f(n))$ for each $n$. Apply @thm:recursion-theorem to the set $Y = \mathbb{N} \times X$, the start $(0, a)$ and the step $g(n, x) = (s(n), h(n, x))$.
2. Use part 1 to define $n!$.
3. The Fibonacci numbers satisfy $F_0 = 0$, $F_1 = 1$ and $F_{n + 2} = F_{n + 1} + F_n$. Choose a set $Y$, a start and a step so that @thm:recursion-theorem gives the pairs $(F_n, F_{n + 1})$.
:::

::: exercise exr:nq-lean-add-cancel {level=3 lean=true}
In the setting of @sec:numbers-in-lean, prove cancellation on the right:

```lean
theorem add_right_cancel' (m n k : MyNat) (h : add m k = add n k) : m = n := by
  sorry
```

Use induction on `k`. Lean makes the lemma `MyNat.succ.inj : succ a = succ b → a = b` from the definition of `MyNat`. Which axiom of @def:peano-system does this lemma express?
:::

::: exercise exr:nq-peano-unique {level=4 source=dedekind1888}
Let $(P, z, s)$ and $(P', z', s')$ be two Peano systems.

1. Use @thm:recursion-theorem to get a function $\varphi \colon P \to P'$ with $\varphi(z) = z'$ and $\varphi(s(n)) = s'(\varphi(n))$.
2. Prove that $\varphi$ is a bijection.
3. Prove that $\varphi$ keeps sums and products: $\varphi(m + n) = \varphi(m) + \varphi(n)$ and $\varphi(mn) = \varphi(m) \varphi(n)$, where each system has the arithmetic of @sec:nat-arithmetic.

So any two Peano systems differ only in the names of their elements. Dedekind proved this in 1888.
:::

::: exercise exr:nq-ordered-field-contains-q {level=4}
Let $F$ be an ordered field: a field with a total order for which $x \leq y$ gives $x + w \leq y + w$, and $0 \leq x$ and $0 \leq y$ give $0 \leq xy$.

1. Prove that $0 < 1$ in $F$.
2. Define $\iota \colon \mathbb{N} \to F$ by recursion, with $\iota(0) = 0$ and $\iota(s(n)) = \iota(n) + 1$. Prove that $\iota$ keeps sums, products and the order, and that it is injective.
3. Extend $\iota$ to $\mathbb{Z}$ by $\iota([(a, b)]) = \iota(a) - \iota(b)$, and then to $\mathbb{Q}$ by $\iota(\frac{a}{b}) = \iota(a) \, \iota(b)^{-1}$. Prove that both rules are well defined, and that the map $\mathbb{Q} \to F$ is injective and keeps sums, products and the order.

So each ordered field contains a copy of $\mathbb{Q}$. In particular, $\mathbb{R}$ does.
:::

## Talk about it

- The Peano axioms say nothing about what a number is. They only say how the numbers hang together. Is the number 3 an object, or a place in a chain? Discuss with a friend whether @exr:nq-peano-unique settles the question.
- The rule "minus times minus is plus" is often taught as a fact. After @exr:nq-minus-times-minus, how would you explain it to a younger student without pairs?
- The rational $\frac12$ is a set of infinitely many pairs in this chapter, and a reduced pair in Lean. Both give the same arithmetic. Which description do you prefer, and why?
- The rationals have gaps, and yet each measurement in practice gives a rational number. Why do we need the real numbers at all? Collect arguments for and against.
