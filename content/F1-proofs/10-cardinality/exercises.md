---
title: Exercises
---

::: exercise exr:card-explicit-bijections {level=1}
Give a bijection between each pair of sets, and give its inverse. Check that the two functions are inverse to each other.

1. $\mathbb{N}$ and $\{5, 6, 7, \dots\}$.
2. $\mathbb{N}$ and the set $\{0, 3, 6, 9, \dots\}$ of the multiples of 3 in $\mathbb{N}$.
3. $\mathbb{Z}$ and the set of the odd integers.
4. $[0, 1]$ and $[2, 5]$.
5. $\{1, 2, 3\} \times \{1, 2\}$ and $\{1, 2, 3, 4, 5, 6\}$.
:::

::: exercise exr:card-finite-or-not {level=1}
Decide whether each set is finite, countably infinite or uncountable. Give a short reason, with a result of the chapter where you can.

1. $\{n \in \mathbb{N} \mid n^2 < 1000\}$.
2. The set of the prime numbers.
3. The set of the rational numbers in $[0, 1]$.
4. The set of the irrational numbers in $[0, 1]$.
5. $\mathcal{P}(\{1, 2, \dots, 10\})$.
6. The set of all words of finite length in the letters a to z.
7. $\mathcal{P}(\mathbb{N})$.
:::

::: exercise exr:card-pairing-compute {level=1 compute=true}
Let $\pi(m, n) = T(m + n) + n$ be the Cantor pairing of @prop:card-pairing, with $T(d) = d(d + 1)/2$.

1. Compute $\pi(5, 2)$ and $\pi(0, 10)$.
2. Find the pairs at the places 50 and 1000.
3. Prove that $T(d) \leq p$ holds if and only if $2d + 1 \leq \sqrt{8p + 1}$. Conclude that the diagonal of the place $p$ is $d = \big\lfloor (\sqrt{8p + 1} - 1)/2 \big\rfloor$, where $\lfloor x \rfloor$ is the largest integer at most $x$.
4. Write a program that computes the inverse of $\pi$ with this formula. Use an integer square root, such as `math/big` in Go or `math.isqrt` in Python, so that no rounding error enters. Test it against `Unpair` of @alg:pairing for $p = 0, 1, \dots, 10^5$.
:::

::: exercise exr:card-pigeonhole-apply {level=1}
Use the pigeonhole principle (@cor:card-pigeonhole). Name the pigeons and the holes in each part.

1. In each group of 367 people, two have the same birthday.
2. Choose six different numbers from $\{1, 2, \dots, 10\}$. Prove that two of them have the sum 11.
3. Of any five integers, two have a difference that is a multiple of 4.
4. Choose 51 different numbers from $\{1, 2, \dots, 100\}$. Prove that two of them are consecutive.
:::

::: exercise exr:card-diagonal-list {level=1}
A list of sequences of 0s and 1s starts as follows. Only the first five terms of each sequence are shown.

| | | | | | |
| --- | --- | --- | --- | --- | --- |
| $f(0)$ | 0 | 0 | 0 | 0 | 0 |
| $f(1)$ | 1 | 1 | 1 | 1 | 1 |
| $f(2)$ | 0 | 1 | 0 | 1 | 0 |
| $f(3)$ | 1 | 0 | 1 | 0 | 1 |
| $f(4)$ | 1 | 1 | 0 | 0 | 1 |

1. Write the first five terms of the sequence $d$ of @thm:cantor-diagonal.
2. For each $k \leq 4$, find the first place where $d$ differs from $f(k)$.
3. Your friend adds $d$ to the list as a new first row and moves the other rows down. Does the new list contain all sequences? Explain.
:::

::: exercise exr:card-lean-pigeonhole {level=1 lean=true}
Complete the proof in Lean with Mathlib:

```lean
example (f : Fin 10 → Fin 9) : ∃ x y, x ≠ y ∧ f x = f y := by
  sorry
```

Use the lemma of @sec:cardinality-in-lean. Say in words what the statement means for 10 pigeons and 9 holes.
:::

::: exercise exr:card-finite-subsets {level=2}
Let $F$ be the set of the finite subsets of $\mathbb{N}$.

1. For a finite set $S \subseteq \mathbb{N}$, let $b(S) = \sum_{n \in S} 2^n$, with $b(\varnothing) = 0$. Compute $b(\{0, 2, 3\})$, and find the set $S$ with $b(S) = 100$.
2. Prove that $b \colon F \to \mathbb{N}$ is a bijection. (Use the writing of a number in base 2.)
3. Conclude that the set of the infinite subsets of $\mathbb{N}$ is uncountable.
:::

::: exercise exr:card-interval-bijection {level=2}
1. Prove that $x \mapsto \frac{x}{1 - x}$ is a bijection from $(0, 1)$ to $(0, \infty)$, and find its inverse.
2. Prove that $x \mapsto \frac1x$ is a bijection from $(0, 1)$ to $(1, \infty)$.
3. Give a bijection from $\mathbb{R}$ to $(0, \infty)$.
4. Use parts 1 and 3 and @prop:card-equinumerous-equivalence to give a second proof of $(0, 1) \approx \mathbb{R}$, different from @ex:card-interval-line.
:::

::: exercise exr:card-union-finite {level=2}
1. Let $A$ and $B$ be disjoint finite sets with $\lvert A \rvert = m$ and $\lvert B \rvert = n$. Build a bijection from $A \cup B$ to $\{1, \dots, m + n\}$, and conclude $\lvert A \cup B \rvert = m + n$.
2. For any finite sets $A$ and $B$, prove that $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$. (Write $A \cup B$ as the union of the disjoint sets $A$ and $B \setminus A$.)
3. Prove that $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$ by induction on $\lvert B \rvert$.
:::

::: exercise exr:card-equinumerous-power {level=2}
Let $h \colon A \to B$ be a bijection.

1. Prove that $S \mapsto h(S)$ is a bijection from $\mathcal{P}(A)$ to $\mathcal{P}(B)$. (Find its inverse.)
2. Prove that $(a, a') \mapsto (h(a), h(a'))$ is a bijection from $A \times A$ to $B \times B$.
3. Conclude that $\mathcal{P}(\mathbb{Q}) \approx \mathcal{P}(\mathbb{N})$ and $\mathbb{Q} \times \mathbb{Q} \approx \mathbb{N}$.
:::

::: exercise exr:card-calkin-wilf-compute {level=2}
Use the Calkin-Wilf tree of @fig:calkin-wilf-tree.

1. Write the 16 fractions of the fifth level, from left to right.
2. The parent of $\frac ab$ is $\frac{a}{b - a}$ if $a < b$, and $\frac{a - b}{b}$ if $a > b$. Explain why, and follow the parents of $\frac37$ up to the root.
3. Write the path from the root down to $\frac37$ as a word in L (left child) and R (right child). Read the word as a number in base 2, with L as 0 and R as 1. Compare it with the place of $\frac37$ in its level, counted from 0 on the left.
4. At which place does $\frac37$ appear in the list of all the positive rationals, counted from 1?
:::

::: exercise exr:card-irrationals-uncountable {level=2}
1. Prove that the set $\mathbb{R} \setminus \mathbb{Q}$ of the irrational numbers is uncountable. (If it were countable, what would @prop:card-union-two say about $\mathbb{R}$?)
2. Prove that each interval $(a, b)$ with $a < b$ contains uncountably many irrational numbers.
3. A real number is algebraic if it is a root of a polynomial with integer coefficients that is not zero, and transcendental otherwise. Assume the result of @exr:card-algebraic-countable. Prove that there are transcendental numbers.
:::

::: exercise exr:card-no-universal-set {level=2}
Suppose that there is a set $V$ that contains every set as an element.

1. Prove that $\mathcal{P}(V) \subseteq V$.
2. Use the inclusion $\mathcal{P}(V) \to V$ to build a surjective function from $V$ to $\mathcal{P}(V)$.
3. Conclude with @thm:cantor-power-set that no such set $V$ exists.
4. Write the set $D$ of the proof of Cantor's theorem for your surjection of part 2, and compare it with Russell's set of @thm:russell.
:::

::: exercise exr:card-lean-cantor {level=2 lean=true}
The proof `diagonal` of @sec:cardinality-in-lean works for any type in place of `ℕ`. Complete the proof:

```lean
example {α : Type} (f : α → α → Bool) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨a, ha⟩ := hf (fun x => !f x x)
  sorry
```

Then explain why this result, for $\alpha = \mathbb{N}$, is @thm:cantor-diagonal, and why, for any $\alpha$, it is a form of @thm:cantor-power-set.
:::

::: exercise exr:card-closed-open-interval {level=3}
1. Give a bijection from $[0, 1]$ to $(0, 1)$. (Move the points $0, 1, \frac12, \frac13, \frac14, \dots$ as the guests of Hilbert's hotel move, and fix all other points.)
2. Give a bijection from $[0, 1)$ to $(0, 1)$.
3. Let $A$ be an infinite set and $a \in A$. Assume that $A$ has a countably infinite subset. Prove that $A \setminus \{a\} \approx A$.
:::

::: exercise exr:card-functions-uncountable {level=3}
Let $\mathbb{N}^{\mathbb{N}}$ be the set of all functions from $\mathbb{N}$ to $\mathbb{N}$.

1. Prove by a diagonal argument that $\mathbb{N}^{\mathbb{N}}$ is uncountable. (From a list $f_0, f_1, \dots$ build $g$ with $g(n) \neq f_n(n)$.)
2. Give a second proof with an injection from $\{0, 1\}^{\mathbb{N}}$.
3. Prove that the set of the strictly increasing functions $\mathbb{N} \to \mathbb{N}$ is uncountable. (Relate such a function to its set of values, and use @exr:card-finite-subsets.)
4. Prove that the set of the functions $\mathbb{N} \to \mathbb{N}$ that are 0 from some place on is countable.
:::

::: exercise exr:card-infinite-countable-subset {level=3}
Let $A$ be an infinite set.

1. Build an injective sequence $a_0, a_1, a_2, \dots$ of elements of $A$: choose $a_0 \in A$, and choose $a_{n+1}$ in $A \setminus \{a_0, \dots, a_n\}$. Explain why this set is never empty.
2. Conclude that $A$ has a countably infinite subset. Which axiom does part 1 use?
3. Prove that $A$ is equinumerous to a proper subset of itself. (Move each $a_n$ to $a_{n+1}$, as in Hilbert's hotel.) This is the converse of @prop:card-finite-proper-subset.
:::

::: exercise exr:card-divisor-pigeonhole {level=3}
Let $n \geq 1$, and choose $n + 1$ different numbers from $\{1, 2, \dots, 2n\}$.

1. Write each chosen number as $2^k m$ with $k \in \mathbb{N}$ and $m$ odd. How many values can $m$ take?
2. Prove that one of the chosen numbers divides another.
3. Show that $n$ numbers are not enough: find $n$ numbers in $\{1, \dots, 2n\}$ of which none divides another.
4. Prove that two of the chosen numbers have no common divisor greater than 1.
:::

::: exercise exr:card-lean-odd {level=3 lean=true}
Follow `evenEquiv` of @sec:cardinality-in-lean and complete the bijection between $\mathbb{N}$ and the odd natural numbers:

```lean
def oddEquiv : ℕ ≃ {n : ℕ // Odd n} where
  toFun n := ⟨2 * n + 1, odd_two_mul_add_one n⟩
  invFun m := m.1 / 2
  left_inv n := by
    sorry
  right_inv m := by
    sorry
```

In Mathlib, `Odd n` means `∃ k, n = 2 * k + 1`. Compute `(oddEquiv 4).1` and `oddEquiv.symm ⟨11, by decide⟩` by hand, and then check them with `#eval`.
:::

::: exercise exr:card-algebraic-countable {level=4 source=cantor1874}
A real number is algebraic if it is a root of a polynomial with integer coefficients that is not zero. In 1874 Cantor proved that the algebraic numbers form a countable set, and so found a new proof that transcendental numbers exist [@cantor1874].

1. Prove that a polynomial of degree $k \geq 1$ has at most $k$ real roots. (Use the factor theorem: if $p(r) = 0$, then $p(x) = (x - r) q(x)$ for a polynomial $q$ of degree $k - 1$.)
2. Use @ex:card-polynomials and @prop:card-countable-union to prove that the set of the algebraic numbers is countable.
3. Cantor did not use a list of polynomials. He gave each polynomial $c_0 + c_1 x + \dots + c_k x^k$ with $c_k \neq 0$ the height $N = k + \lvert c_0 \rvert + \lvert c_1 \rvert + \dots + \lvert c_k \rvert$. Prove that for each $N$ only finitely many polynomials have height $N$, and give a second proof of part 2 with this fact.
4. List the polynomials of height at most 3, and the algebraic numbers that they give.
:::

::: exercise exr:card-plane-line {level=4 source=cantor1878}
In 1877 Cantor found that a square has no more points than a side of it, and wrote to Dedekind "I see it, but I do not believe it". He published the proof in 1878 [@cantor1878]. Let $Q = (0, 1) \times (0, 1)$.

1. Give an injection from $(0, 1)$ to $Q$.
2. Write each $x \in (0, 1)$ as a decimal $0.x_1 x_2 x_3 \dots$ that does not end with 9s only. Let $g(x, y) = 0.x_1 y_1 x_2 y_2 x_3 y_3 \dots$, where the digits of $x$ and $y$ alternate. Prove that $g$ is an injection from $Q$ to $(0, 1)$.
3. Prove that $g$ is not surjective. (Look at the number $0.191919\dots$.)
4. Conclude that $Q \approx (0, 1)$, and then that $\mathbb{R} \times \mathbb{R} \approx \mathbb{R}$.
:::

## Talk about it

- Hilbert's hotel is full, and still it takes a new guest. Explain to a friend which property of finite sets fails here, and find the place in @sec:finite-sets where finite sets behave differently.
- Galileo saw in 1638 that the square numbers can be paired with all numbers, and he concluded that "fewer", "equal" and "more" do not apply to infinite sets. Cantor kept the words and gave them a new meaning. Discuss with a partner who was right, and what a good definition of "the same size" must do.
- Most real numbers have no finite description (@sec:diagonal-argument). Do such numbers exist in the same sense as $\sqrt 2$ or $\pi$? Talk about what "exists" means in a proof.
- The continuum hypothesis can be neither proved nor refuted from the usual axioms. Is it true or false, or is the question empty? Collect arguments for each view.
