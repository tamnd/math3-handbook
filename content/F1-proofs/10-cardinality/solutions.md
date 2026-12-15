---
title: Solutions
---

## Check yourself

::: answer chk:card-same-size
1. $n \mapsto n - 1$. Its inverse is $n \mapsto n + 1$.
2. $f(x) = 4x + 3$, with the inverse $f^{-1}(y) = \frac{y - 3}{4}$. Both are increasing linear functions, and $f(0) = 3$, $f(1) = 7$.
3. $k(3) = \frac{3}{1 + 3} = \frac34$ and $h(-\frac12) = \frac{-1/2}{1 - 1/2} = -1$. Check: $k(-1) = \frac{-1}{1 + 1} = -\frac12$.
:::

::: answer chk:card-finite
1. Case 2. There $f(k) = n + 1$ for some $k \leq n + 1$. Since $k \neq n + 2$ and $f$ is injective, $f(n + 2) \neq f(k) = n + 1$.
2. The pigeons are the 13 people and the holes are the 12 months. A function from a set of 13 elements to a set of 12 elements is not injective, so two people share a month.
3. The function $n \mapsto n^2$ from $\mathbb{N}$ to this set is injective, since $n^2 = m^2$ with $n, m \geq 0$ gives $n = m$. By @prop:card-nat-infinite the set is infinite.
:::

::: answer chk:card-countable
1. $\pi(2, 5) = T(7) + 5 = 28 + 5 = 33$. For the place 20: $T(5) = 15 \leq 20 < 21 = T(6)$, so $d = 5$, $n = 20 - 15 = 5$ and $m = 0$. The pair is $(0, 5)$.
2. $\frac57 \leftarrow \frac52 \leftarrow \frac32 \leftarrow \frac12 \leftarrow \frac11$. A fraction less than 1 is a left child, so its parent is $\frac{a}{b - a}$. A fraction more than 1 is a right child, with the parent $\frac{a - b}{b}$.
3. The function $n \mapsto 2n + 1$ is a bijection from $\mathbb{N}$ to the positive odd numbers. Another reason: the set is a subset of $\mathbb{N}$ (@cor:card-subset-countable).
:::

::: answer chk:card-unions
1. Room $\pi(3, 2) = T(5) + 2 = 17$.
2. $c(a_1, a_2, a_3) = 2^{a_1 + 1} 3^{a_2 + 1} 5^{a_3 + 1}$, so $a_1 + 1 = 2$, $a_2 + 1 = 4$ and $a_3 + 1 = 1$. The list is $(1, 3, 0)$.
3. It is $\mathbb{Q} \times \mathbb{Q}$, a product of two countable sets (@prop:card-product-countable).
:::

::: answer chk:card-diagonal
1. The diagonal is $f(0)_0 = 1$, $f(1)_1 = 0$, $f(2)_2 = 1$. Flip each one: $d$ begins $(0, 1, 0)$.
2. $(1, 0, 0, 1, 0, 0, 1)$. The places 0, 3 and 6 are multiples of 3.
3. Yes. A sequence that is 0 from some place on is given by a finite list of 0s and 1s, its terms up to the last 1. The finite lists of natural numbers form a countable set (@prop:card-finite-sequences), so these sequences do too.
:::

::: answer chk:card-cantor
1. $1 \notin f(1) = \varnothing$, so $1 \in D$. And $2 \in f(2)$, so $2 \notin D$. Hence $D = \{1\}$, which is neither $f(1)$ nor $f(2)$.
2. Each $n$ lies in $f(n) = \{0, \dots, n\}$, so $D = \varnothing$. Each value $f(n)$ contains 0, so $\varnothing$ is no value.
3. The inclusion $n \mapsto n$ from $\mathbb{N}$ to $\mathbb{Q}$ is injective.
:::

::: answer chk:card-sb
1. $h(6) = 7$ since 6 is even, and $h(7) = 6$ since 7 is odd.
2. $g(B)$ is the set of even numbers, so $C_0$ is the set of odd numbers. Then $C_1 = g(f(C_0)) = \{4m \mid m \text{ odd}\}$ and $C_2 = \{16m \mid m \text{ odd}\}$.
3. The inclusion $\mathbb{N} \to \mathbb{Z}$, and $n \mapsto 2n$ for $n \geq 0$ with $n \mapsto -2n - 1$ for $n < 0$ from $\mathbb{Z}$ to $\mathbb{N}$.
:::

::: answer chk:card-ch
1. The size $\aleph_0$ of $\mathbb{N}$ and the size of the continuum, the size of $\mathbb{R}$, which is also the size of $\mathcal{P}(\mathbb{N})$. The hypothesis says that no size lies strictly between them.
2. The countable union of countable sets (@prop:card-countable-union) used countable choice. Cantor's theorem and the Schröder-Bernstein theorem need no choice.
:::

::: answer chk:card-lean
1. The value is 5. The line `invFun m := m.1 / 2` computes it: $10 / 2 = 5$.
2. It is $d_n$, the flip of the diagonal entry $f(n)_n$, so $d_n = 1 - f(n)_n$ with 0 and 1 for `false` and `true`.
3. The goal is `False`, with the hypothesis `hf` that `f` is surjective.
:::

## Exercises

::: solution exr:card-explicit-bijections
1. $n \mapsto n + 5$, with the inverse $m \mapsto m - 5$.
2. $n \mapsto 3n$, with the inverse $m \mapsto m / 3$.
3. $n \mapsto 2n + 1$, with the inverse $m \mapsto \frac{m - 1}{2}$. Each odd integer $m$ gives an integer $\frac{m - 1}{2}$.
4. $x \mapsto 3x + 2$, with the inverse $y \mapsto \frac{y - 2}{3}$.
5. $(a, b) \mapsto 2(a - 1) + b$. The inverse sends $k$ to $(\lceil k/2 \rceil, 2 - (k \bmod 2))$, where $\lceil x \rceil$ is the least integer at least $x$. In a table: $1 \mapsto (1, 1)$, $2 \mapsto (1, 2)$, $3 \mapsto (2, 1)$, $4 \mapsto (2, 2)$, $5 \mapsto (3, 1)$, $6 \mapsto (3, 2)$.

In each case, compose the two functions in both orders and check that you get the identity.
:::

::: solution exr:card-finite-or-not
1. Finite, with 32 elements $0, 1, \dots, 31$, since $31^2 = 961$ and $32^2 = 1024$.
2. Countably infinite. It is a subset of $\mathbb{N}$, and it is infinite by Euclid's theorem (@thm:infinitely-many-primes).
3. Countably infinite. It is a subset of $\mathbb{Q}$, and $n \mapsto \frac{1}{n + 1}$ is an injection from $\mathbb{N}$ into it.
4. Uncountable. See @exr:card-irrationals-uncountable.
5. Finite, with $2^{10} = 1024$ elements.
6. Countably infinite. A word is a finite list of letters, so @prop:card-finite-sequences applies, and the words a, aa, aaa, and so on, show that the set is infinite.
7. Uncountable, by @cor:card-power-nat-uncountable.
:::

::: solution exr:card-pairing-compute
1. $\pi(5, 2) = T(7) + 2 = 30$ and $\pi(0, 10) = T(10) + 10 = 65$.
2. $T(9) = 45 \leq 50 < 55 = T(10)$, so $d = 9$, $n = 5$, $m = 4$: the pair $(4, 5)$. And $T(44) = 990 \leq 1000 < 1035 = T(45)$, so $d = 44$, $n = 10$, $m = 34$: the pair $(34, 10)$.
3. $T(d) \leq p$ means $d^2 + d \leq 2p$, that is, $4d^2 + 4d + 1 \leq 8p + 1$, that is, $(2d + 1)^2 \leq 8p + 1$. Both sides are positive, so this is $2d + 1 \leq \sqrt{8p + 1}$, or $d \leq (\sqrt{8p + 1} - 1)/2$. The diagonal of $p$ is the largest $d$ with $T(d) \leq p$, which is the floor of the right side. For $p = 1000$: $\sqrt{8001} \approx 89.45$, and $(89.45 - 1)/2 \approx 44.2$, so $d = 44$.
4. In Python: `d = (math.isqrt(8*p + 1) - 1) // 2`, then `n = p - d*(d + 1)//2` and `m = d - n`. The integer square root gives $\lfloor \sqrt{8p + 1} \rfloor$, and since $2d + 1$ is an integer, $2d + 1 \leq \sqrt{8p+1}$ holds exactly when $2d + 1 \leq \lfloor \sqrt{8p+1} \rfloor$. So the formula is exact for all $p$.
:::

::: solution exr:card-pigeonhole-apply
1. The pigeons are the 367 people, and the holes are the at most 366 days of the year.
2. The holes are the five pairs $\{1, 10\}$, $\{2, 9\}$, $\{3, 8\}$, $\{4, 7\}$ and $\{5, 6\}$, and each number goes into its pair. Six numbers in five holes: two lie in the same pair, and their sum is 11.
3. The holes are the four remainders $0, 1, 2, 3$ on division by 4. Two of the five integers have the same remainder, so their difference is a multiple of 4.
4. The holes are the fifty pairs $\{1, 2\}, \{3, 4\}, \dots, \{99, 100\}$. Two of the 51 numbers lie in the same pair, so they are consecutive.
:::

::: solution exr:card-diagonal-list
1. The diagonal is $0, 1, 0, 0, 1$, so $d$ begins $1, 0, 1, 1, 0$.
2. $d$ differs from $f(0)$ at place 0, from $f(1)$ at place 1, from $f(2)$ at place 0, from $f(3)$ at place 3, and from $f(4)$ at place 1. The proof guarantees a difference at place $k$, but an earlier one is possible.
3. No. The new list is again a list of sequences, so @thm:cantor-diagonal applies to it, and its own flipped diagonal is missing. Adding sequences one at a time never completes the list.
:::

::: solution exr:card-lean-pigeonhole
```lean
example (f : Fin 10 → Fin 9) : ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)
```

The `by simp` proves `Fintype.card (Fin 9) < Fintype.card (Fin 10)`, that is, $9 < 10$. The statement says: if 10 pigeons sit in 9 holes, then two different pigeons $x$ and $y$ sit in the same hole.
:::

::: solution exr:card-finite-subsets
1. $b(\{0, 2, 3\}) = 1 + 4 + 8 = 13$. And $100 = 64 + 32 + 4 = 2^6 + 2^5 + 2^2$, so $S = \{2, 5, 6\}$.
2. Each natural number has exactly one writing in base 2, as a sum of different powers of 2. Existence gives that $b$ is surjective, and uniqueness gives that $b$ is injective. The inverse sends $m$ to the set of the places of the digits 1 of $m$ in base 2.
3. By part 2 the set $F$ is countable. If the set $I$ of the infinite subsets were countable too, then $\mathcal{P}(\mathbb{N}) = F \cup I$ would be countable by @prop:card-union-two. This contradicts @cor:card-power-nat-uncountable.
:::

::: solution exr:card-interval-bijection
1. For $0 < x < 1$, the value $\frac{x}{1 - x}$ is positive. For $y > 0$, the equation $y = \frac{x}{1 - x}$ gives $x = \frac{y}{1 + y}$, which lies in $(0, 1)$. So $y \mapsto \frac{y}{1 + y}$ is the inverse, and the function is a bijection by @thm:bijective-iff-inverse.
2. For $0 < x < 1$, $\frac1x > 1$. The function $y \mapsto \frac1y$ from $(1, \infty)$ to $(0, 1)$ is its inverse, since $\frac{1}{1/x} = x$.
3. $x \mapsto e^x$, with the inverse $y \mapsto \ln y$.
4. Part 1 gives $(0, 1) \approx (0, \infty)$, and part 3 gives $\mathbb{R} \approx (0, \infty)$. By symmetry and transitivity, $(0, 1) \approx \mathbb{R}$. An explicit bijection is $x \mapsto \ln \frac{x}{1 - x}$.
:::

::: solution exr:card-union-finite
1. Let $f \colon A \to \{1, \dots, m\}$ and $g \colon B \to \{1, \dots, n\}$ be bijections. Let $h(a) = f(a)$ for $a \in A$, and $h(b) = m + g(b)$ for $b \in B$. Since $A$ and $B$ are disjoint, this defines one function on $A \cup B$. Its inverse sends $k \leq m$ to $f^{-1}(k)$ and $k > m$ to $g^{-1}(k - m)$.
2. $A$ and $B \setminus A$ are disjoint with the union $A \cup B$. Also $B$ is the disjoint union of $A \cap B$ and $B \setminus A$. By part 1, $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \setminus A \rvert$ and $\lvert B \rvert = \lvert A \cap B \rvert + \lvert B \setminus A \rvert$. Subtract.
3. If $\lvert B \rvert = 0$, then $B = \varnothing$, and $A \times B = \varnothing$. Suppose the formula holds for sets with $n$ elements, and let $\lvert B \rvert = n + 1$. Choose $b \in B$ and let $B' = B \setminus \{b\}$. Then $A \times B$ is the disjoint union of $A \times B'$ and $A \times \{b\}$, which have $\lvert A \rvert n$ and $\lvert A \rvert$ elements. By part 1, $\lvert A \times B \rvert = \lvert A \rvert (n + 1)$.
:::

::: solution exr:card-equinumerous-power
1. Let $H(S) = h(S)$ for $S \subseteq A$, and $K(T) = h^{-1}(T)$ for $T \subseteq B$, the image under the inverse function. Then $K(H(S)) = h^{-1}(h(S)) = S$, since each element $h(s)$ goes back to $s$. In the same way $H(K(T)) = T$. So $H$ is a bijection.
2. The function $(b, b') \mapsto (h^{-1}(b), h^{-1}(b'))$ is its inverse.
3. Take a bijection $h \colon \mathbb{Q} \to \mathbb{N}$ (@thm:rationals-countable). Part 1 gives $\mathcal{P}(\mathbb{Q}) \approx \mathcal{P}(\mathbb{N})$. Part 2 gives $\mathbb{Q} \times \mathbb{Q} \approx \mathbb{N} \times \mathbb{N}$, and $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$ by @prop:card-pairing.
:::

::: solution exr:card-calkin-wilf-compute
1. $\frac15, \frac54, \frac47, \frac73, \frac38, \frac85, \frac57, \frac72, \frac27, \frac75, \frac58, \frac83, \frac37, \frac74, \frac45, \frac51$.
2. A left child $\frac{a}{a + b}$ is less than 1, and a right child $\frac{a + b}{b}$ is more than 1. So for $\frac ab$ with $a < b$ the parent $\frac{a'}{b'}$ has $a' = a$ and $a' + b' = b$, that is, it is $\frac{a}{b - a}$. The case $a > b$ is the same with the right child. The parents of $\frac37$ are $\frac34$, $\frac31$, $\frac21$ and $\frac11$.
3. From the root: $\frac21$ is a right child, $\frac31$ a right child, $\frac34$ a left child and $\frac37$ a left child. The word is RRLL, which is $1100$ in base 2, that is, 12. In part 1, the fraction $\frac37$ is at the place 12, counted from 0.
4. The first four levels have $1 + 2 + 4 + 8 = 15$ fractions, so $\frac37$ is the fraction number $15 + 13 = 28$.
:::

::: solution exr:card-irrationals-uncountable
1. $\mathbb{R} = \mathbb{Q} \cup (\mathbb{R} \setminus \mathbb{Q})$. If both parts were countable, then $\mathbb{R}$ would be countable by @prop:card-union-two, which contradicts @ex:card-reals-uncountable.
2. The function $x \mapsto a + (b - a) x$ is a bijection from $(0, 1)$ to $(a, b)$, so $(a, b)$ is uncountable. Its rational numbers form a countable set, so by the argument of part 1 its irrational numbers form an uncountable set.
3. If every real number were algebraic, then $\mathbb{R}$ would be countable. So some real number is transcendental, and by the argument of part 1 the transcendental numbers even form an uncountable set.
:::

::: solution exr:card-no-universal-set
1. Each subset $S$ of $V$ is a set, so $S \in V$.
2. $V$ is not empty, since $\varnothing \in V$. Let $r(x) = x$ if $x$ is a subset of $V$, and $r(x) = \varnothing$ otherwise. Then $r \colon V \to \mathcal{P}(V)$, and $r(S) = S$ for each $S \in \mathcal{P}(V)$, so $r$ is surjective. It is a left inverse of the inclusion, as in @prop:left-inverse-injective.
3. @thm:cantor-power-set says that no function $V \to \mathcal{P}(V)$ is surjective. So $V$ does not exist.
4. $D = \{x \in V \mid x \notin r(x)\}$. For each set $x$ that is a subset of $V$, which by part 1 is every set, $r(x) = x$, so $D = \{x \mid x \notin x\}$. This is Russell's set. Cantor's proof applied to the set of all sets gives Russell's paradox, and this is how Russell found it.
:::

::: solution exr:card-lean-cantor
```lean
example {α : Type} (f : α → α → Bool) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨a, ha⟩ := hf (fun x => !f x x)
  have h := congrFun ha a
  simp at h
```

The lines are those of `diagonal`, with `α` for `ℕ`. For $\alpha = \mathbb{N}$, a function `ℕ → Bool` is a sequence of 0s and 1s, so `f` is a list of sequences, and the result is @thm:cantor-diagonal. For any $\alpha$, a function $\alpha \to$ `Bool` is the indicator of a subset of $\alpha$, as in @sec:diagonal-argument. So `f` assigns a subset to each element of $\alpha$, and the result says that no such assignment reaches every subset. The flipped diagonal `fun x => !f x x` is the indicator of Cantor's set $D$.
:::

::: hint exr:card-closed-open-interval
1. Let $h(0) = \frac12$, $h(1) = \frac13$, $h(\frac1n) = \frac{1}{n + 2}$ for $n \geq 2$, and $h(x) = x$ for each other $x$. The points $0, 1, \frac12, \frac13, \dots$ play the guests, and each moves two rooms on. Check that $h$ is injective and that each point of $(0, 1)$ is a value.
2. Use the same idea with $0 \mapsto \frac12$ and $\frac1n \mapsto \frac{1}{n + 1}$ for $n \geq 2$.
3. Let $c_0, c_1, \dots$ be the elements of a countably infinite subset, chosen with $c_0 = a$. (If $a$ is not in the subset, add it.) Send $c_n$ to $c_{n+1}$ and fix all other elements. This is a bijection from $A$ to $A \setminus \{a\}$.
:::

::: hint exr:card-functions-uncountable
1. Let $g(n) = f_n(n) + 1$. Then $g(n) \neq f_n(n)$, so $g \neq f_n$ for each $n$.
2. A sequence of 0s and 1s is a function $\mathbb{N} \to \mathbb{N}$ with values 0 and 1, so the inclusion is an injection. A subset of a countable set is countable.
3. A strictly increasing function $f$ is determined by its set of values $f(\mathbb{N})$, which is an infinite subset of $\mathbb{N}$. Each infinite subset is the set of values of one strictly increasing function: list its elements in increasing order. By @exr:card-finite-subsets the infinite subsets form an uncountable set.
4. Such a function is given by the finite list of its values up to its last value that is not 0, so @prop:card-finite-sequences applies.
:::

::: hint exr:card-infinite-countable-subset
1. If $A \setminus \{a_0, \dots, a_n\}$ were empty, then $A = \{a_0, \dots, a_n\}$ would be finite. The elements are different, since each new one avoids the old ones.
2. $n \mapsto a_n$ is a bijection from $\mathbb{N}$ to $\{a_0, a_1, \dots\}$. Part 1 makes infinitely many choices with no rule, so it uses the axiom of choice, in a form called dependent choice. Without choice, some models of set theory contain infinite sets with no countably infinite subset.
3. Let $h(a_n) = a_{n+1}$, and $h(x) = x$ for each $x$ that is not in the sequence. Then $h$ is a bijection from $A$ to $A \setminus \{a_0\}$.
:::

::: hint exr:card-divisor-pigeonhole
1. The odd part $m$ lies in $\{1, 3, 5, \dots, 2n - 1\}$, which has $n$ elements.
2. Two chosen numbers have the same odd part: $2^k m$ and $2^l m$ with $k < l$. The first divides the second.
3. $\{n + 1, n + 2, \dots, 2n\}$. The quotient of two of them is more than 1 and less than 2.
4. Use the $n$ pairs $\{1, 2\}, \{3, 4\}, \dots, \{2n - 1, 2n\}$ as holes. Two consecutive numbers have no common divisor greater than 1.
:::

::: hint exr:card-lean-odd
Both proofs follow `evenEquiv`. For `left_inv` the goal is `(2 * n + 1) / 2 = n`, after `show`, and `omega` proves it. For `right_inv`, start with `obtain ⟨k, hk⟩ := m.2` and `ext`, then `show 2 * (m.1 / 2) + 1 = m.1` and `omega`. The values are `(oddEquiv 4).1 = 9` and `oddEquiv.symm ⟨11, by decide⟩ = 5`.
:::

::: hint exr:card-algebraic-countable
1. Induction on $k$. A polynomial of degree 1 has one root. If $p$ of degree $k + 1$ has a root $r$, then the other roots are roots of $q$.
2. For each polynomial $p \neq 0$ the set of its real roots is finite. The polynomials form a countable set, so the algebraic numbers are a countable union of finite sets.
3. Each $\lvert c_i \rvert \leq N$ and $k \leq N$, so there are at most $N (2N + 1)^{N + 1}$ polynomials of height $N$. List the roots of the polynomials of height 1, then of height 2, and so on, and skip repeats. This uses no choice.
4. The smallest height is 2, for $x$ and $-x$. Height 3 gives $\pm 2x$, $\pm x \pm 1$ and $\pm x^2$. The roots are $0$, $1$ and $-1$.
:::

::: hint exr:card-plane-line
1. $x \mapsto (x, \frac12)$.
2. If $g(x, y) = g(x', y')$, compare the digits at the odd places and at the even places. The decimal of $g(x, y)$ does not end with 9s only, so it is the unique such decimal of the number.
3. If $0.1919\dots = g(x, y)$, then all digits of $y$ are 9.
4. Use @thm:schroeder-bernstein with parts 1 and 2. Then $\mathbb{R} \times \mathbb{R} \approx (0, 1) \times (0, 1)$, as in @exr:card-equinumerous-power, part 2.
:::
