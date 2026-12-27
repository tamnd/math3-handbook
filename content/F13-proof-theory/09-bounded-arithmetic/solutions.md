---
title: Solutions
---

## Check yourself

::: answer chk:barm-opening

1. At most 15. The number $x \cdot x + x = x \cdot (x + 1)$ is at most $99999 \cdot 100000$, so it has at most ten digits, and the last factor has five.
2. The claim is about large $x$. For $x = 5$ the exponents are 9 and 5. If $x \ge 37$, then $|x| \cdot |x|$ is smaller than $x$, and $2^x$ is the larger number.
3. It makes at most $x + 1$ steps, and this is a polynomial in $x$. If $x$ has $n$ binary digits, then $\sqrt{x}$ is at least $2^{(n - 1) / 2}$. This grows faster than each polynomial in $n$.
:::

::: answer chk:barm-parikh

1. We know the step from $\varphi(x)$ to $\varphi(S(x))$ only for $x$ in $I$. For the elements of $M$ outside of $I$ we know nothing. With $x \le a$ in front, the step is true for them for a simple reason: the premise $S(x) \le a$ is false.
2. The term $x$, since $y \le y \cdot y \le x$.
3. Yes. By induction on $x$ one shows that there is a power of two $y$ with $x < y \le 2x + 1$: if $y = S(x)$, take $2y$ for $S(x)$, and otherwise keep $y$. By the theorem no proof gives a power of two that is larger than each polynomial in $x$.
:::

::: answer chk:barm-smash

1. $|12| = 4$ and $|16| = 5$, so $12 \mathbin{\#} 16 = 2^{20} = 1048576$.
2. No. The first number has the exponent $(|x| \cdot |y| + 1) \cdot |z|$, and the second has $|x| \cdot (|y| \cdot |z| + 1)$. They differ for $|x| \ne |z|$. For $x = 1$, $y = 0$, $z = 0$ we get $2^0 = 1$ and $1 \mathbin{\#} 1 = 2$.
3. No. A proof would give a term $t$ with $2^x \le t(x)$. By @prop:barm-growth the length of $t(x)$ is at most a polynomial in $|x|$, but the length of $2^x$ is $x + 1$.
:::

::: answer chk:barm-cobham

1. $6 = 110$ and $7 = 111$ in binary. The sums are 0, then $0 + 1 + 1 = 2$, then $4 + 1 + 1 = 6$, then $12 + 0 + 1 = 13$.
2. $f(z) = 2^{|z|}$, so its length is $|z| + 1$. A bound is $z \mathbin{\#} 1$, and here it is equal to $f(z)$.
3. In the recursion. Without $k$ the length of $v$ can double in each round, as in @ex:barm-unbounded. Then no polynomial bounds the time of the last rounds.
:::

::: answer chk:barm-formulas

1. It has two quantifiers and begins with $\exists$, so it is in $\Sigma^b_2$. Its negation $\forall y \le x \, \exists z \le y \; \mathrm{rem}(x, z + \bar{2}) = 0$ is in $\Pi^b_2$.
2. A number has no zeros in front, but the word $v$ can have them. Without the 1 the words 1, 01 and 001 would be the same number.
3. $\exists y \le x \; \bigl( y \cdot y \le x \wedge z \cdot z = x \mathbin{\dot{-}} y \cdot y \bigr)$, where $z$ stands for the term "integer square root of $x \mathbin{\dot{-}} y \cdot y$".
:::

::: answer chk:barm-theories

1. $0, 1, 3, 6, 12, 25, 50, 100$. These are seven steps.
2. The step needs the root of $\lfloor x / 4 \rfloor$, and polynomial induction gives only what we know of $\lfloor x / 2 \rfloor$. The second part of $B$ carries the older root along.
3. The second jump starts at $x + e$ and not at $x$. So $C(e)$ must be known for this start too.
:::

::: answer chk:barm-witnessing

1. In the definition of $h$ in @eq:barm-witness-recursion. The bound $s(y)$ makes it a bounded recursion on notation. The proof uses it again where it shows that the cut-off does nothing: a witness for $E$ is at most $s(t_{u + 1})$.
2. There would be a function in $\mathsf{FP}$ that finds a prime number larger than $x$. We do not know any algorithm for this that needs only polynomial time in the length of $x$ in every case.
3. The numbers are $0, 1, 2, 4, 9, 18, 37$, and the pairs are $(0, 0)$, $(1, 0)$, $(1, 1)$, $(2, 1)$, $(3, 2)$, $(4, 3)$, $(6, 4)$. In the last step $b = 3$, and $7^2 > 37$.
:::

::: answer chk:barm-complexity

1. The first one. The sentence $\forall x \, \exists w \, (\dots)$ is then true, but we have no proof of it in $\mathsf{S}^1_2$. So the witnessing theorem gives no function.
2. The inclusion $\mathsf{T}^i_2 \subseteq \mathsf{S}^{i + 1}_2$ for each $i \ge 1$, by part 1 of @thm:barm-collapse. For the inclusions $\mathsf{S}^i_2 \subseteq \mathsf{T}^i_2$ we learn nothing.
3. This is not known. If $\mathrm{P} = \mathrm{NP}$ is true, then the $\Sigma^b_1$ formulas define only sets in P. But $\mathsf{S}^1_2$ need not be able to prove that they are equivalent to open formulas.
:::

::: answer chk:barm-computing

1. It needs 1000 rounds. The root of $2^{1000} - 1$ is $2^{500} - 1$, so the search needs $2^{500}$ tests.
2. The two parts have $s = 1$, $p = 2$ and $s = 2$, $p = 1$. The larger numbers are $s = p = 2$.
3. In line 2. The length of $v$ doubles in each round, so to read and write $v$ takes about $2^j$ steps in round $j$.
:::

## Exercises

::: solution exr:barm-five-lengths
The lengths are $0, 1, 5, 5, 10$. Since $x \mathbin{\#} 1 = 2^{|x|}$, only 17 and 31 have the same value, 32.
:::

::: solution exr:barm-seven
$|7| = 3$, so $7 \mathbin{\#} 7 = 2^9 = 512$, a number with 10 digits. Only the length of $y$ counts, so $y$ can be 4, 5, 6 or 7.
:::

::: solution exr:barm-four-growths

1. The function is a term itself: $S(x) \cdot S(x) \cdot S(x) \cdot S(x) \cdot S(x)$.
2. $x \mathbin{\#} (x \mathbin{\#} x)$ is $2^{n \cdot (n^2 + 1)}$ with $n = |x|$, and this is at least $2^{n^3}$.
3. $x < 2^{|x|}$ gives $x^{|x|} \le 2^{|x| \cdot |x|} = x \mathbin{\#} x$.
4. There is none. If $x$ has $n \ge 1$ digits, then $y \ge 2^{(n - 1) / 2} - 1$. So the length of $2^y$ is more than each polynomial in $n$, and @prop:barm-growth forbids this for a term.
:::

::: solution exr:barm-thousand
$0, 1, 3, 7, 15, 31, 62, 125, 250, 500, 1000$. These are ten steps, as many as $|1000|$. In binary, 1000 is 1111101000. The steps to 1, 3, 7, 15, 31 and 125 add one, since they read a digit 1.
:::

::: solution exr:barm-smash-digit
We have $|2y + 1| = |y| + 1$ for all $y$. So the exponent of $x \mathbin{\#} (2y + 1)$ is $|x| \cdot |y| + |x|$, and $x \mathbin{\#} 1 = 2^{|x|}$. For $2y$ the length is $|y| + 1$ if $y > 0$, and the equation holds. For $y = 0$ the left side is $x \mathbin{\#} 0 = 1$ and the right side is $2^{|x|}$. These are equal only for $x = 0$.
:::

::: solution exr:barm-multiplication
Let $m(x, 0) = 0$ and $m(x, z) = 2 \cdot m(x, \lfloor z / 2 \rfloor) + c(z \bmod 2, 0, x)$. This is right, since $z = 2 \lfloor z / 2 \rfloor + (z \bmod 2)$. The sum is the function of @ex:barm-addition. As a bound take $k(x, z) = (2x + 1) \mathbin{\#} (2z + 1)$. The step gives $x \cdot z$, and
$$ x \cdot z < 2^{|x| + |z|} \le 2^{(|x| + 1) \cdot (|z| + 1)} = k(x, z) . $$
So by induction on the digits of $z$ the cut-off never acts. For $z = 5$ we go through $0, 1, 2, 5$. The values are $0$, $0 + 6 = 6$, $12 + 0 = 12$ and $24 + 6 = 30$.
:::

::: solution exr:barm-no-smash

1. We use induction on the term, with the inequalities in the proof of @prop:barm-growth. For $0$ and $x$ take $c = 1$. If $c$ belongs to $t$ and $d$ to $s$, then $|S(t)| \le |t| + 1$ is good with $c + 1$, and $t + s$ and $t \cdot s$ with $c + d + 1$.
2. $|x \mathbin{\#} x| = |x|^2 + 1$. If $|x| \ge 2c$, then $c |x| + c \le 2c |x| \le |x|^2$ for $|x| \ge 1$. So $t(x)$ has fewer digits than $x \mathbin{\#} x$.
3. No. By @thm:barm-parikh there would be a term $t$ with $+$ and $\cdot$ such that $x \mathbin{\#} x \le t(x)$ for all $x$, against part 2.
:::

::: solution exr:barm-mod-three
We use induction for the formula
$$ \exists q \le x \; \bigl( x = 3q \; \vee \; x = 3q + 1 \; \vee \; x = 3q + 2 \bigr) . $$
For $x = 0$ take $q = 0$. For the step, if $x = 3q$ or $x = 3q + 1$, then the same $q$ is good for $S(x)$. If $x = 3q + 2$, then $S(x) = 3 (q + 1)$, and $q + 1 \le S(x)$.

Now let $3q + r = 3q' + r'$ with $r, r' \le 2$. If $q < q'$, then $q + 1 \le q'$, and $3q + r < 3q + 3 \le 3q' + r'$, a contradiction. In the same way $q' < q$ is impossible. So $q = q'$, and then $r = r'$.
:::

::: solution exr:barm-two-variables
By @thm:barm-parikh there is a term $t(x_1, x_2)$ with $\exists y \le t(x_1, x_2) \, \theta$ provable, and so true for all numbers. By induction on the term there is a $k$ with $t(a, b) \le (a + b + 2)^k$. For $0$, $x_1$ and $x_2$ take $k = 1$. If $k$ and $l$ belong to $t$ and $s$, then $k + l$ is good for the product. And $k + 1$ is good for $S(t)$, and $k + l + 1$ for $t + s$, since $u^k + u^l \le 2 u^{k + l} \le u^{k + l + 1}$ for $u \ge 2$.

A bound that depends on $a$ only is not always possible. Take $y = x_2$ for $\theta$.
:::

::: solution exr:barm-prime

1. $\forall y \le x \; \bigl( \bar{1} < x \wedge (y \le \bar{1} \vee y = x \vee \mathrm{rem}(x, y) \ne 0) \bigr)$. For $x = 0$ and $x = 1$ the part $\bar{1} < x$ is false. For $x = 2$ each $y \le 2$ satisfies the bracket.
2. Let $P(x)$ be the formula of part 1. Take $\exists u \le x \; \bigl( \mathrm{rem}(x, u) = 0 \wedge P(u) \wedge P(\mathrm{div}(x, u)) \bigr)$, where $\mathrm{div}$ is the sign for the quotient. The part in brackets is in $\Pi^b_1$ by @lem:barm-closure, so the formula is in $\Sigma^b_2$. If the test for primes is a function sign, then the part in brackets is open and the formula is in $\Sigma^b_1$.
:::

::: solution exr:barm-one-quantifier
One number $w = \langle u, v \rangle$ holds both witnesses.

1. $\exists w \le \langle x, y \rangle \; \bigl( \ell(w) \cdot \ell(w) = x \wedge r(w) \cdot r(w) \cdot r(w) = y \bigr)$. The witness is $\langle 6, 3 \rangle = 9^2 + 6 = 87$, and the bound is $\langle 36, 27 \rangle = 63^2 + 36 = 4005$.
2. The same formula with $\vee$. Now $\langle 0, 3 \rangle = 9$ is a witness, and the bound is $\langle 35, 27 \rangle = 62^2 + 35 = 3879$. It would also be enough to ask for one $w \le x + y$ with $w \cdot w = x$ or $w \cdot w \cdot w = y$, and then 3 is a witness.
3. $\exists w \le \langle x, x \rangle \; \bigl( r(w) \le \ell(w) \wedge \ell(w)^3 + r(w)^3 = x \bigr)$, where $u^3$ is short for $u \cdot u \cdot u$. Since $35 = 27 + 8$, the witness is $\langle 3, 2 \rangle = 5^2 + 3 = 28$. The bound is $70^2 + 35 = 4935$.
:::

::: solution exr:barm-other-proofs

1. Let $D(y)$ be $\forall x \le y \, A(x)$. $D(0)$ is $A(0)$. Suppose $D(y)$. Then $A(x)$ holds for all $x \le y$, and in particular for $\lfloor S(y) / 2 \rfloor$, which is at most $y$. So $A(S(y))$ holds, and with it $D(S(y))$. The formula $D$ is in $\Pi^b_{i + 1}$. Ordinary induction for it follows from ordinary induction for $\Sigma^b_{i + 1}$, by going down from a place where $D$ is false. So this is a proof in $\mathsf{T}^{i + 1}_2$, and @prop:barm-s-in-t needs only $\mathsf{T}^i_2$.
2. Let $C(0)$ hold, let $C(\lfloor x / 2 \rfloor)$ imply $C(x)$ for all $x$, and suppose that $C(a)$ is false. Let $D(u)$ be $\neg C(\mathrm{top}(a, |a| \mathbin{\dot{-}} u))$. This is in $\Sigma^b_i$. $D(0)$ holds, since $\mathrm{top}(a, |a|) = a$. Suppose $D(u)$. If $u < |a|$, then $\mathrm{top}(a, |a| \mathbin{\dot{-}} S(u))$ is the half of $\mathrm{top}(a, |a| \mathbin{\dot{-}} u)$. If $C$ is false for a number, it is false for its half, so $D(S(u))$ holds. If $u \ge |a|$, both numbers are 0. By induction $D(|a|)$ holds, and it says that $C(0)$ is false. This is a contradiction.
:::

::: solution exr:barm-needs-smash

1. We use induction on the definition of $f$. For the basic functions it is true: $|x + y| \le |x| + |y| + 1$ and $|x \cdot y| \le |x| + |y|$, and the others add at most one digit. For a composition put the inequalities for the inner functions into the one for the outer function. The result is again a constant times $|x_1| + \dots + |x_k|$, plus a constant. A value of a recursion is a value of $g$ or at most a value of $k$. So the larger one of the two constants is good.
2. The function $x \mathbin{\#} x$ is in $\mathsf{FP}$, and its length $|x|^2 + 1$ is not below $c |x| + c$ for large $x$. We used the bound $k$ for the recursion. Without it, @ex:barm-unbounded needs only $\cdot$ and gives values with $2^{|z|}$ digits.
3. Part 1 is a statement on the length of values. The values 0 and 1 have length at most 1, so they satisfy it in any case. To show that such a function is not in $\mathcal{C}_0$, one would need an argument on the way to the value.
:::

::: solution exr:barm-parikh-cuts

1. The main formulas of the basic axioms and of the induction rule are bounded, so they are in $\Phi$. The set $\Phi$ contains the literals and is closed under negation, parts and substitution. By part 1 of @thm:frag-free-cut there is a derivation in which all cut formulas are in $\Phi$. Each formula in it is a part of the end or of a cut formula, or it belongs to an axiom or to an induction. So it is bounded or it is $\exists y \, \theta(\vec{x}, y)$.
2. We use induction on the height. All terms grow with their arguments, so we may always take a larger term.
   - *Axiom.* Take $t = 0$. The main formulas are bounded and stay in the sequent.
   - *Rule for $\exists$ with the main formula $\exists y \, \theta$.* The premise is $\Delta, \theta(\vec{x}, s), \exists y \, \theta$ with a term $t$. Then $t + s$ is good.
   - *Other rules for $\exists$, and rules for $\wedge$ and $\vee$.* Take the term of the premise, or the sum of the terms of two premises. A cut on a bounded formula is treated in the same way. If a variable does not occur in the conclusion, put 0 for it.
   - *Rule for $\forall$.* The main formula is $\forall u \, (u \le s \rightarrow B(u))$, and the premise has a term $t(u)$. Take $t(s)$. If the main formula is false, there is a $u \le s$ with $\neg B(u)$. For this $u$ the premise gives a formula of $\Delta$, or a $y \le t(u) \le t(s)$ with $\theta$.
   - *Induction.* The premise is $\Delta, \neg A(z), A(S(z)), \exists y \, \theta$ with a term $t(z)$, and the conclusion has $\neg A(0), A(r)$. Take $t(r)$. Suppose that no formula of $\Delta$ is true and that no $y \le t(r)$ satisfies $\theta$. For $z < r$ we have $t(z) \le t(r)$, so the premise says that $A(z)$ implies $A(S(z))$. By induction for the bounded formula $z \le r \rightarrow A(z)$, $A(0)$ implies $A(r)$.

   At the end $\Delta$ is empty, and $\exists y \le t \, \theta(\vec{x}, y)$ is provable.
:::

::: solution exr:barm-shortest-witness
Let $D(w)$ be $\exists y \le t \; \bigl( B(y) \wedge |y| \le |t| \mathbin{\dot{-}} |w| \bigr)$. This is a $\Sigma^b_1$ formula. $D(0)$ holds, since there is a witness $y \le t$, and then $|y| \le |t|$.

If $D(t)$ holds, there is a witness with $|y| \le 0$. This is $y = 0$, and no length is smaller. Now let $D(t)$ be false. Then the step of the polynomial induction fails somewhere: there is a $w$ such that $D(w')$ holds for $w' = \lfloor w / 2 \rfloor$, and $D(w)$ is false. Here $w > 0$, so $|w| = |w'| + 1$. Let $y$ be a witness with $|y| \le |t| \mathbin{\dot{-}} |w'|$. For each $z \le t$ with $B(z)$ we have $|z| > |t| \mathbin{\dot{-}} |w|$, since $D(w)$ is false. Hence $|z| \ge |t| \mathbin{\dot{-}} |w'| \ge |y|$.

The induction goes through the possible lengths, and there are only $|t| + 1$ of them. To find the smallest $y$ in the same way we would go through all values up to $t$, and this is an ordinary induction. In $\mathsf{T}^1_2$ it works.
:::

::: solution exr:barm-linear-memory

1. Each quantifier has a bound $s$, which is a term in $x$ and in the variables further out. In all terms replace each variable by its bound, from the inside to the outside. This gives finitely many terms that have only the variable $x$ and are above all values. As in the proof of @cor:barm-no-exponential each one is at most $(x + 2)^k$ for some $k$, and we take the largest $k$. Since $x + 2 \le 2^{|x| + 1} = 2^n$, the values are at most $2^{kn}$ and have at most $k n + 1$ digits.
2. For a sum and a comparison the machine keeps the two numbers and a carry. For a product of $a$ and $b$ it goes through the digits of $b$, doubles the partial result, and adds $a$ if the digit is 1. It needs $a$, $b$, one number with at most $2m$ digits and a mark for the place in $b$.
3. For an atomic formula compute the terms, one operation after the other, and compare. For $\neg$, $\wedge$ and $\vee$ find the truth values of the parts one after the other in the same memory, and keep one digit for the result. For $\exists y \le s \, \psi$ compute the value of $s$. Then let $y$ run from 0 to this value, and find the truth value of $\psi$ each time, again in the same memory. For $\forall$ do the same. At each time the machine remembers one value and one bound for each quantifier around the present place, and a fixed number of partial results. This number depends only on $\varphi$. So $O(n)$ cells are enough.
4. A quantifier has at most $2^{kn} + 1$ rounds. If at most $q$ quantifiers stand inside each other, an atomic formula is tested at most $r \cdot (2^{kn} + 1)^q$ times, where $r$ is the number of atomic formulas. Each test takes a polynomial number of steps. All this is at most $2^{dn}$ for some $d$.
5. In part 1 the lengths of the values are now at most a polynomial in $n$, by @prop:barm-growth. The machine of part 3 is the same, but it needs a memory of polynomial size, and the time can be $2^{p(n)}$ for a polynomial $p$.
:::

::: solution exr:barm-gcd-steps

1. The pairs are $(99, 37)$, $(37, 25)$, $(25, 12)$, $(12, 1)$, $(1, 0)$, with the quotients $2, 1, 2, 12$. So $g = 1$. The step replaces $(p, q)$ by $(p k + q, p)$. From $(1, 0)$ we get $(2, 1)$, $(3, 2)$, $(8, 3)$, $(99, 8)$, and for $(p', q')$ from $(0, 1)$ the pairs $(1, 0)$, $(1, 1)$, $(3, 1)$, $(37, 3)$. The equation is $3 \cdot 99 = 8 \cdot 37 + 1$.
2. With `GCD` and a meter we get this table. The rounds after the last division only keep the numbers. So 4 divisions stand against the bound 12, and 17 against 24.

| $a, b$ | Rounds | Divisions | Steps |
| --- | --- | --- | --- |
| 99, 37 | 12 | 4 | 3693 |
| 4181, 2584 | 24 | 17 | 13484 |

The second pair consists of two neighbors in the sequence of Fibonacci. All quotients except the last one are 1, and so the numbers fall as slowly as possible.
:::

::: solution exr:barm-lean-binary
The numbers `a / 2 ^ (a - u)` begin with 0 for `u = 0`, since `a < 2 ^ a`. As long as `u < a`, each one is the half of the next one, and the last one is `a`. The proof in the text needs only $|a|$ steps, and this one takes `a` steps. For a proof in Lean this makes no difference.

```lean
theorem binary_induction (A : ℕ → Prop) (zero : A 0)
    (step : ∀ x, A (x / 2) → A x) (a : ℕ) : A a := by
  have climb : ∀ u, u ≤ a → A (a / 2 ^ (a - u)) := by
    intro u
    induction u with
    | zero =>
      intro _
      rw [Nat.sub_zero, Nat.div_eq_of_lt Nat.lt_two_pow_self]
      exact zero
    | succ u ih =>
      intro hu
      apply step
      rw [Nat.div_div_eq_div_mul, ← pow_succ]
      have h : a - (u + 1) + 1 = a - u := by omega
      rw [h]
      exact ih (by omega)
  simpa using climb a le_rfl
```
:::
