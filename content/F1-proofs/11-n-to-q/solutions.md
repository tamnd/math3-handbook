---
title: Solutions
---

## Check yourself

::: answer chk:nq-peano
1. No. The start 1 is a value of the step, since $1 = 0 + 1$, so axiom 2 fails. The induction axiom fails too: the set $\{1, 2, 3, \dots\}$ contains 1 and is closed under the step, but it is not all of $\mathbb{N}$. The step is injective, so axiom 1 holds.
2. In the step from $n$ to $s(n)$. A pair $(s(m), g(w))$ that equals $(s(n), y)$ has $s(m) = s(n)$, and injectivity gives $m = n$. Then the value at $n$ is single, so $w = x$ and $g(w) = g(x)$.
3. $f(n) = 5 + 3n$: $f(0) = 5$, and $f(n + 1) = f(n) + 3$.
:::

::: answer chk:nq-arith
1. $2 \cdot 2 = 2 \cdot s(1) = 2 \cdot 1 + 2 = (2 \cdot 0 + 2) + 2 = (0 + 2) + 2$. Next $0 + 2 = s(0 + 1) = s(s(0 + 0)) = s(s(0)) = 2$. Last, $2 + 2 = s(2 + 1) = s(s(2 + 0)) = s(s(2)) = s(3) = 4$.
2. In the last step of the induction step, $s(k + m) = s(k) + m$.
3. $m + n = m + n$ shows $m \leq m + n$ with $k = n$. And $n = 0 + n$ by part 1 of @lem:nq-add-left, so $0 \leq n$.
:::

::: answer chk:nq-int
1. $[(1 \cdot 5 + 4 \cdot 2, \; 1 \cdot 2 + 4 \cdot 5)] = [(13, 22)]$, which is $-9$. Check: $[(1, 4)] = -3$, $[(5, 2)] = 3$, and $(-3) \cdot 3 = -9$.
2. Let $x = [(a, b)]$. Then $-x = [(b, a)]$ and $-(-x) = [(a, b)] = x$.
3. The test $a \leq c$ is not well defined. The pairs $(0, 0)$ and $(1, 1)$ are both in the class of 0. Compare 0 with itself. With the pairs $(1, 1)$ and $(0, 0)$ the test reads $1 \leq 0$, which is false. With the pairs $(0, 0)$ and $(0, 0)$ it reads $0 \leq 0$, which is true. So the answer depends on the pairs. The test $a + d \leq b + c$ compares the differences, and those do not depend on the pairs.
:::

::: answer chk:nq-rat
1. $2 \cdot 2 = 4$ and $(-4) \cdot (-1) = 4$, so $(2, -4) \sim (-1, 2)$. The lowest terms are $(-1, 2)$, the number $-\frac12$.
2. $\frac12 + \frac13 = \frac{1 \cdot 3 + 2 \cdot 1}{2 \cdot 3} = \frac56$. $\frac23 \cdot \frac94 = \frac{18}{12} = \frac32$.
3. Start the cycle at the remainder 2: the digits are $2, 8, 5, 7, 1, 4$, and then the remainder 2 comes back. So $\frac27 = 0.\overline{285714}$.
:::

::: answer chk:nq-gap
1. $N(\frac32) = \frac{9/4 + 2}{3} = \frac{17}{12}$, and $\left(\frac{17}{12}\right)^2 = \frac{289}{144} > \frac{288}{144} = 2$.
2. Part 3. Its proof uses that no upper bound has the square 2. For the new set, the upper bound 2 has the square 4, the bound in the definition, so neither case of the proof applies. The map $\frac{b^2 + 4}{2b}$ that replaces $N$ sends 2 to 2, and gives no smaller bound.
3. The number 1 is an upper bound. Let $b < 1$. Then $\frac{b + 1}{2}$ is in the set and larger than $b$, so $b$ is not an upper bound. So 1 is the least upper bound. For each $q < 1$, the number $\frac{q + 1}{2}$ is a larger element, so the set has no greatest element.
:::

::: answer chk:nq-reals
1. Completeness. The set $A$ of the rationals with square less than 2 is bounded above and has no least upper bound in $\mathbb{Q}$ (@prop:rationals-gap).
2. The cut $\{q \in \mathbb{Q} : q < \frac12\}$.
3. The decimal with $n$ nines is $1 - 10^{-n}$. So $0.999\ldots$ is at least $1 - 10^{-n}$ for each $n$, and at most 1. A real number $d \geq 0$ with $d \leq 10^{-n}$ for each $n$ is 0, so $1 - 0.999\ldots = 0$.
:::

::: answer chk:nq-lean
1. Axiom 1, which says that the successor map is injective: from `succ n = succ m`, it gives `n = m`.
2. The goal is `add (succ m) (succ k) = succ (add m (succ k))`. The rewrite `add_succ` changes the left side to `succ (add (succ m) k)`, and then the hypothesis `ih` applies.
3. It prints `2`. The quotient $10/(-4)$ is $-5/2$ in lowest terms. The sign goes into the numerator, since the denominator has the type `ℕ`.
:::

## Solutions

::: solution exr:nq-peano-or-not
1. Yes. The step $x \mapsto 2x$ is injective, and $2x = 1$ has no solution among the powers of 2. A set that contains 1 and is closed under doubling contains $2^n$ for each $n$, by induction on $n$ in $\mathbb{N}$.
2. No. Axiom 2 fails, since $0 = s(-1)$. The induction axiom fails: $\mathbb{N}$ contains 0 and is closed under $s$, but $\mathbb{N} \neq \mathbb{Z}$. The step is injective.
3. No. The step is injective, and 0 is not a value, since $n + 2 \geq 2$. The induction axiom fails: the even numbers contain 0 and are closed under $s$.
4. No. Axiom 2 fails, since $s(0) = 0$. The other two axioms hold.
5. No. Axiom 2 fails, since $s(0) = 1$, and the induction axiom fails, since $\{1, 2, 3, \dots\}$ contains 1 and is closed under $s$. The step is injective.
:::

::: solution exr:nq-compute-recursion
1. $2 + 3 = s(2 + 2) = s(s(2 + 1)) = s(s(s(2 + 0))) = s(s(s(2))) = s(s(3)) = s(4) = 5$. And $3 \cdot 2 = 3 \cdot 1 + 3 = (3 \cdot 0 + 3) + 3 = (0 + 3) + 3 = 3 + 3$, and $3 + 3 = s(s(s(3))) = 6$ in the same way.
2. $f(0) = 3$, $f(1) = 9$, $f(2) = 81$, $f(3) = 6561$. In general $f(n) = 3^{2^n}$: this holds for $n = 0$, and $f(n + 1) = \left(3^{2^n}\right)^2 = 3^{2^{n + 1}}$.
3. The values alternate: $0, 1, 0, 1, \dots$. By induction on $k$, $f(2k) = 0$ and $f(2k + 1) = 1$. So $f(n) = 1$ exactly for the odd numbers $n$.
:::

::: solution exr:nq-add-assoc
Fix $k$ and $m$, and use induction on $n$. For $n = 0$: $(k + m) + 0 = k + m = k + (m + 0)$. Assume $(k + m) + j = k + (m + j)$. Then
$$ (k + m) + s(j) = s((k + m) + j) = s(k + (m + j)) = k + s(m + j) = k + (m + s(j)) , $$
by @eq:nq-add, the induction hypothesis, and @eq:nq-add twice. The rule $n + 1 = s(n)$ is the case $n = 0$ of @eq:nq-add, as in @sec:nat-arithmetic. And $1 + n = s(0) + n = s(0 + n) = s(n)$ by @lem:nq-add-left.
:::

::: solution exr:nq-pairs-compute
1. $[(3, 7)] + [(5, 1)] = [(8, 8)] = 0$. $[(3, 7)] \cdot [(5, 1)] = [(15 + 7, \; 3 + 35)] = [(22, 38)] = -16$. Check: $(-4) \cdot 4 = -16$.
2. $-[(4, 9)] = [(9, 4)] = 5$. And $x = [(1, 8)] + [(2, 6)] = [(3, 14)] = -11$. Check: $-11 + 4 = -7$.
3. $\frac23 + \frac{-1}{6} = \frac{2 \cdot 6 + 3 \cdot (-1)}{18} = \frac{9}{18} = \frac12$. $\frac{3}{-4} \cdot \frac89 = \frac{24}{-36} = -\frac23$.
4. The inverse is $\frac{6}{-4}$, and $(6, -4) \sim (-3, 2)$. So the inverse is $-\frac32$.
:::

::: solution exr:nq-decimals-compute
1. $\frac{1}{13} = 0.\overline{076923}$, $\frac37 = 0.\overline{428571}$ and $\frac{1}{12} = 0.08\overline{3}$.
2. $0.\overline{36} = \frac{36}{99} = \frac{4}{11}$. For $x = 0.1\overline{6}$: $10x = 1.\overline{6} = 1 + \frac23 = \frac53$, so $x = \frac16$.
3. $q = 7, 17, 19, 23, 29, 47$. All are prime. Each block length divides $q - 1$ when $q$ is a prime other than 2 and 5, and these primes are the ones where the block is as long as possible.
:::

::: solution exr:nq-lean-add-assoc
```lean
theorem add_assoc' (a b c : MyNat) : add (add a b) c = add a (add b c) := by
  induction c with
  | zero => rfl
  | succ k ih => rw [add_succ, add_succ, add_succ, ih]
```

For `zero`, both sides reduce to `add a b`, and `rfl` checks this. For `succ k`, the three rewrites move each `succ` to the outside, as the three uses of @eq:nq-add in the proof of @exr:nq-add-assoc do. Then `ih` closes the goal.
:::

::: solution exr:nq-mul-comm
Part 1. First $0 \cdot n = 0$, by induction: $0 \cdot 0 = 0$, and $0 \cdot s(k) = 0 \cdot k + 0 = 0 + 0 = 0$. Next $s(m) \cdot n = mn + n$, by induction on $n$. For $n = 0$ both sides are 0. Assume $s(m) \cdot k = mk + k$. Then
$$ s(m) \cdot s(k) = s(m) \cdot k + s(m) = (mk + k) + s(m) = s(mk + k + m) , $$
and $m \cdot s(k) + s(k) = (mk + m) + s(k) = s(mk + m + k)$. The two agree, since addition is commutative and associative. Last, $1 \cdot n = s(0) \cdot n = 0 \cdot n + n = n$.

Part 3. Induction on $n$. For $n = 0$: $m \cdot 0 = 0 = 0 \cdot m$ by part 1. Assume $mk = km$. Then $m \cdot s(k) = mk + m = km + m = s(k) \cdot m$, by part 1.

Part 4. Induction on $n$. For $n = 0$ both sides are 0. Assume $(km)j = k(mj)$. Then $(km) \cdot s(j) = (km)j + km = k(mj) + km = k(mj + m) = k(m \cdot s(j))$, by part 2.
:::

::: solution exr:nq-int-order
In $\mathbb{N}$, $x + t \leq y + t$ gives $x \leq y$: from $y + t = (x + t) + k$, cancellation gives $y = x + k$.

1. Let $a + b' = a' + b$ and $c + d' = c' + d$, and assume $a + d \leq b + c$. Add $b' + c'$ to both sides:
$$ (a + b') + (d + c') \leq (b + c) + (b' + c') . $$
The left side is $(a' + b) + (c + d') = (a' + d') + (b + c)$. Cancel $b + c$ to get $a' + d' \leq b' + c'$. The converse is the same with the roles swapped.
2. Reflexive: $a + b \leq b + a$. Antisymmetric: $a + d \leq b + c$ and $c + b \leq d + a$ give $a + d = b + c$, which says $(a, b) \sim (c, d)$. Transitive: add $a + d \leq b + c$ and $c + f \leq d + e$, and cancel $c + d$, to get $a + f \leq b + e$. Total: $a + d$ and $b + c$ are comparable in $\mathbb{N}$.
3. Let $x = [(a, b)]$, $y = [(c, d)]$ and $w = [(e, f)]$. The claim is $(a + e) + (d + f) \leq (b + f) + (c + e)$, which is $a + d \leq b + c$ with $e + f$ added.
:::

::: solution exr:nq-minus-times-minus
1. $x \cdot 0 = x(0 + 0) = x \cdot 0 + x \cdot 0$. Add $-(x \cdot 0)$ to both sides to get $0 = x \cdot 0$. Next, $(-x)y + xy = (-x + x)y = 0 \cdot y = 0$. A number $v$ with $u + v = 0$ is $-u$, since $v = v + (u + (-u)) = (v + u) + (-u) = -u$. So $(-x)y = -(xy)$. Then $(-x)(-y) = -(x(-y)) = -(-(xy)) = xy$, using the rule twice and @chk:nq-int.
2. The proof of part 1 uses only the rules 1 and 2, so it holds for $\odot$. Each integer is $m$ or $-m$ with $m \in \mathbb{N}$ (@prop:int-from-pairs). For $m, n \in \mathbb{N}$:
$$ (-m) \odot n = -(m \odot n) = -(mn) = (-m)n, \qquad (-m) \odot (-n) = m \odot n = mn = (-m)(-n) , $$
and $m \odot (-n) = m(-n)$ in the same way.
3. Any multiplication on $\mathbb{Z}$ that obeys the usual rules and extends the product of $\mathbb{N}$ must give $(-1)(-1) = 1$. The rule is forced by the distributive law, and it is not a convention.
:::

::: solution exr:nq-rat-order
1. Let $(a, b) \sim (a', b')$ and $(c, d) \sim (c', d')$, with all four denominators positive. Assume $ad \leq bc$. Multiply by $b'd' > 0$, and use $ab' = a'b$ and $cd' = c'd$:
$$ a'd' \cdot bd = (ab') \, d d' \leq (cd') \, b b' = b'c' \cdot bd . $$
Since $bd > 0$, this gives $a'd' \leq b'c'$. The converse is the same.
2. Let $x = \frac{a}{b}$, $y = \frac{c}{d}$, $w = \frac{e}{f}$ with $b, d, f > 0$, and $ad \leq bc$. Then $x + w = \frac{af + be}{bf}$ and $y + w = \frac{cf + de}{df}$, and
$$ (af + be) \, df = ad f^2 + bdef \leq bc f^2 + bdef = bf \, (cf + de) . $$
Next, $0 \leq \frac{a}{b}$ means $0 \cdot b \leq 1 \cdot a$, that is, $a \geq 0$. If $a, c \geq 0$, then $xy = \frac{ac}{bd}$ with $ac \geq 0$ and $bd > 0$.
3. If $b > 0$, then $\frac{a}{b} > 0$ exactly when $a > 0$, by part 2. If $b < 0$, write $\frac{a}{b} = \frac{-a}{-b}$, which is positive exactly when $-a > 0$, that is, $a < 0$.
:::

::: solution exr:nq-dense
1. From $x < y$ we get $2x < x + y < 2y$, by adding $x$ and then $y$. Multiply by $\frac12 > 0$.
2. Let $m_1$ be the average of $x$ and $y$, and let $m_{k + 1}$ be the average of $x$ and $m_k$. Then $x < \dots < m_3 < m_2 < m_1 < y$, so the numbers $m_k$ are all different and lie between $x$ and $y$.
3. Let $x > 0$. Part 1, applied to $0 < x$, gives $0 < \frac{x}{2} < x$. So $\frac{x}{2}$ is a smaller positive rational.
4. Write $x = \frac{a}{b}$ with $a, b \geq 1$. Take $n = b$. Then $\frac{1}{b + 1} < \frac{a}{b}$, since $b < a(b + 1)$.
:::

::: solution exr:nq-lean-succ-mul
```lean
theorem succ_mul (m n : MyNat) : mul (succ m) n = add (mul m n) n := by
  induction n with
  | zero => rfl
  | succ k ih =>
    show add (mul (succ m) k) (succ m) = add (add (mul m k) m) (succ k)
    rw [ih, add_succ, add_succ, add_assoc, add_assoc, add_comm k m]
```

After `ih` and the two uses of `add_succ`, the goal is `succ (add (add (mul m k) k) m) = succ (add (add (mul m k) m) k)`. The two uses of `add_assoc` regroup both sides, and `add_comm k m` makes them equal. This is the second rule of part 1 of @prop:nq-mul-rules.
:::

## Hints

::: hint exr:nq-decimals-rational
1. Moving the point $l$ places gives $10^l x = B + x$.
2. Let $y = 10^k x - A$, where $A$ is the number with the digits $a_1 \cdots a_k$. Then $y$ repeats from the first place, so $x = \frac{A + y}{10^k}$.
3. One direction is part 2, the other is @prop:nq-decimal-repeats. The formula gives $0.\overline{9} = \frac{9}{9} = 1$, which agrees with @chk:nq-reals.
:::

::: hint exr:nq-gap-three
1. Follow the proof of @thm:no-rational-square-two. If 3 divides $a^2$, then 3 divides $a$: check the remainders 0, 1 and 2.
2. $M(b) = \frac{b^2 + 3}{2b}$, with $M(b)^2 - 3 = \left(\frac{b^2 - 3}{2b}\right)^2$ and $b - M(b) = \frac{b^2 - 3}{2b}$.
3. In part 2 of the proof use $p = \frac{3}{M(q)} = \frac{6q}{q^2 + 3}$, and use the bound 3 in place of 2.
4. $2 \mapsto \frac74 \mapsto \frac{97}{56} \mapsto \frac{18817}{10864}$, which is within $3 \cdot 10^{-9}$ of $\sqrt3$.
:::

::: hint exr:nq-recursion-parameter
1. Let $F \colon \mathbb{N} \to Y$ be the function of the theorem. Prove by induction that the first entry of $F(n)$ is $n$, and let $f(n)$ be its second entry. For uniqueness, a second solution $f'$ gives the function $n \mapsto (n, f'(n))$, which satisfies the same recursion as $F$.
2. $a = 1$ and $h(n, x) = s(n) \cdot x$.
3. $Y = \mathbb{N} \times \mathbb{N}$, the start $(0, 1)$ and the step $g(u, v) = (v, u + v)$.
:::

::: hint exr:nq-lean-add-cancel
Here is a proof:

```lean
theorem add_right_cancel' (m n k : MyNat) (h : add m k = add n k) : m = n := by
  induction k with
  | zero => exact h
  | succ j ih =>
    apply ih
    exact MyNat.succ.inj h
```

In the step, `h` says `succ (add m j) = succ (add n j)`, and `MyNat.succ.inj` removes the `succ`. The lemma is the injectivity of the successor, axiom 1 of @def:peano-system.
:::

::: hint exr:nq-peano-unique
1. Use the theorem with $X = P'$, $a = z'$ and $g = s'$.
2. Injective: prove by induction on $n$ that $\varphi(m) = \varphi(n)$ gives $m = n$ for all $m$. Use @lem:nq-zero-or-successor on $m$, and axioms 1 and 2 of the second system. Surjective: the image of $\varphi$ contains $z'$ and is closed under $s'$.
3. Induction on $n$: $\varphi(m + s(n)) = s'(\varphi(m + n)) = s'(\varphi(m) + \varphi(n)) = \varphi(m) + s'(\varphi(n)) = \varphi(m) + \varphi(s(n))$. Products go the same way, with sums.
:::

::: hint exr:nq-ordered-field-contains-q
1. If $1 < 0$, add $-1$ to get $0 < -1$, so $0 \leq (-1)(-1) = 1$, which contradicts $1 < 0$.
2. Prove by induction that $\iota(m + n) = \iota(m) + \iota(n)$, then that $\iota(mn) = \iota(m)\iota(n)$ and $\iota(n) \geq 0$. If $m < n$, then $n = m + s(k)$, and $\iota(n) = \iota(m) + \iota(k) + 1 > \iota(m)$.
3. If $a + d = b + c$, then $\iota(a) + \iota(d) = \iota(b) + \iota(c)$, so $\iota(a) - \iota(b) = \iota(c) - \iota(d)$. If $ad = bc$ with $b, d \neq 0$, then $\iota(b), \iota(d) \neq 0$ by the injectivity on $\mathbb{Z}$, and $\iota(a)\iota(b)^{-1} = \iota(c)\iota(d)^{-1}$.
:::
