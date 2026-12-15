---
title: Solutions
---

## Check yourself

::: answer chk:pf-what
1. No line names it, but each line uses it: each law that we cite holds for all real numbers, so it holds for $a$ and $b$. For integers the same proof works, because the same laws hold for the integers.
2. No. It checks three pairs, and the statement speaks of infinitely many pairs. The checks give a guess, not a proof.
3. The hypothesis is "the triangle has a right angle". The conclusion is "its two other angles add up to $90°$".
:::

::: answer chk:pf-direct
1. $-11 = 2 \cdot (-6) + 1$, so the witness is $k = -6$. $100 = 2 \cdot 50$, so the witness is $k = 50$.
2. Let $m = 2k$ and $n = 2l + 1$ with integers $k$ and $l$. Then $m + n = 2(k + l) + 1$, and $k + l$ is an integer, so $m + n$ is odd.
3. The last step: the witness $k + l + 1$ must be an integer, because @def:even asks for an integer $k$. With a witness that is not an integer, the step would prove nothing, as the non-example $\frac12$ shows.
:::

::: answer chk:pf-contrapositive
1. The contrapositive is "if $n$ is even, then $n^2$ is even". Proof: if $n = 2k$, then $n^2 = 2(2k^2)$.
2. The contrapositive is "if $m$ is even or $n$ is even, then $mn$ is even". Proof by cases: if $m = 2k$, then $mn = 2(kn)$; if $n = 2l$, then $mn = 2(ml)$.
3. The second statement is the converse of the first, not its contrapositive, so the proof of the first does not prove it. The second statement is true, but it needs its own proof: if $n + 1 = 2k + 1$, then $n = 2k$.
:::

::: answer chk:pf-contradiction
1. Suppose that $r$ is the smallest positive rational number. Then $\frac{r}{2}$ is rational and positive, and $\frac{r}{2} < r$. This contradicts the choice of $r$.
2. In the last step: "$p$ and $q$ are both even" is a contradiction only because we chose $p$ and $q$ not both even.
3. From $p^2 = 4q^2$ we get that $p$ is even, $p = 2k$, and then $4k^2 = 4q^2$, so $q^2 = k^2$. This does not show that $q$ is even, so there is no contradiction. Indeed $\sqrt4 = 2 = \frac21$ is rational.
:::

::: answer chk:pf-cases
1. If $n = 2k$, then $n^2 + n + 1 = 2(2k^2 + k) + 1$. If $n = 2k + 1$, then $n^2 + n + 1 = 4k^2 + 6k + 3 = 2(2k^2 + 3k + 1) + 1$. In both cases the number is odd.
2. Two cases. If $x \ge 0$, then $|x| = x \ge x$. If $x < 0$, then $|x| = -x > 0 > x$. Each real number is in one of the two cases.
3. No. $4444447 = 4 \cdot 1111111 + 3$ has the form $4j + 3$, and it ends in the digit 7. Each of the two facts shows that it is not a square.
:::

::: answer chk:pf-counterexamples
1. $a = 1$ and $b = -1$: then $a^2 = b^2 = 1$, but $a \ne b$.
2. No: 4 is not prime, so it does not satisfy the hypothesis. The number 2 is a counterexample: it is prime and even.
3. Yes. It is a statement with "there exists", so one witness proves it: $n = 40$ gives $1681 = 41 \cdot 41$.
:::

::: answer chk:pf-lean
1. The context is `m n k l : ℤ`, `hk : m = 2 * k + 1` and `hl : n = 2 * l + 1`. The goal is `⊢ Even (m + n)`.
2. The last line becomes `exact ⟨k - l, by omega⟩`, because $m - n = 2k - 2l = (k - l) + (k - l)$.
3. The theorem `Odd.mul` has two hypotheses, one for each factor of the product. For `n * n` both of them are `Odd n`.
:::

## Exercises

::: solution exr:pf-parity-facts
1. Let $m = 2k$. Then $mn = 2(kn)$, and $kn$ is an integer.
2. Let $m = 2k$ and $n = 2l + 1$. Then $m + n = 2(k + l) + 1$.
3. Let $n = 2k + 1$. Then $n + 1 = 2(k + 1)$.
4. Let $m = 2k + 1$ and $n = 2l + 1$. Then $m - n = 2(k - l)$.
5. Let $n = 2k$. Then $-n = 2(-k)$.
:::

::: solution exr:pf-odd-square
Let $n = 2k + 1$. Then $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, which is odd.

For the second part, $n^2 + 3n = n(n + 3)$. With $n = 2k + 1$ we get $n + 3 = 2(k + 2)$, so $n(n + 3) = 2(2k + 1)(k + 2)$ is even.
:::

::: solution exr:sum-of-two-evens
On paper: let $m = 2a$ and $n = 2b$ with integers $a$ and $b$. Then $m + n = 2(a + b)$ is even. In Lean:

```lean
example : ∀ m n : ℤ, Even m → Even n → Even (m + n) := by
  intro m n hm hn
  rcases hm with ⟨r, hr⟩
  rcases hn with ⟨s, hs⟩
  exact ⟨r + s, by omega⟩
```

Here `hr : m = r + r` and `hs : n = s + s`, and `omega` proves $m + n = (r + s) + (r + s)$.
:::

::: solution exr:pf-write-contrapositive
1. Contrapositive: if $n$ is even, then $n^2$ is even. It is easier. Proof: if $n = 2k$, then $n^2 = 2(2k^2)$.
2. Contrapositive: if $n$ is even, then $3n + 1$ is odd. It is easier. Proof: if $n = 2k$, then $3n + 1 = 2(3k) + 1$.
3. Contrapositive: if $x \ge 0$, then $x^2 + x \ge 0$. It is easier. Proof: $x^2 \ge 0$ and $x \ge 0$, so the sum is at least 0.
:::

::: solution exr:pf-find-counterexamples
1. $n = 3$: $2^3 + 1 = 9 = 3 \cdot 3$. (The values for $n = 0, 1, 2$ are 2, 3 and 5, which are prime.)
2. $a = 4$ and $b = 2$: 4 divides $b^2 = 4$, but 4 does not divide 2.
3. $x = \frac12$: then $\frac1x = 2 > \frac12$.
4. $4$: the only ways to write 4 as a sum of two positive integers are $1 + 3$ and $2 + 2$. The number 1 is not prime, and $2 + 2$ uses one prime twice.
:::

::: solution exr:pf-lean-change-line
1. Change the statement to `Even (m - n)` and the last line to `exact ⟨k - l, by omega⟩`.
2. Change the statement to `Even (m + n + 4)` and the last line to `exact ⟨k + l + 3, by omega⟩`, since $m + n + 4 = 2k + 2l + 6 = 2(k + l + 3)$.
:::

::: solution exr:pf-sqrt-three
First the lemma, by contrapositive: if $n$ is not a multiple of 3, then $n^2$ is not a multiple of 3. Division with remainder gives $n = 3k + 1$ or $n = 3k + 2$. In the first case $n^2 = 3(3k^2 + 2k) + 1$. In the second case $n^2 = 9k^2 + 12k + 4 = 3(3k^2 + 4k + 1) + 1$. A number $3i + 1$ is not a multiple $3j$ of 3: else $3(j - i) = 1$ and $j - i = \frac13$.

Now suppose that $x = \frac{p}{q}$ and $x^2 = 3$. Cancel the factors 3, so that $p$ and $q$ are not both multiples of 3. Then $p^2 = 3q^2$, so 3 divides $p^2$, and by the lemma $p = 3k$. Then $9k^2 = 3q^2$, so $q^2 = 3k^2$, and by the lemma 3 divides $q$. Both are multiples of 3, which is a contradiction.
:::

::: solution exr:pf-sqrt-six
Suppose that $x = \frac{p}{q}$ with $p$ and $q$ not both even, and $x^2 = 6$. Then $p^2 = 6q^2 = 2(3q^2)$ is even, so $p$ is even by @prop:square-even-iff. Write $p = 2k$. Then $4k^2 = 6q^2$, so $2k^2 = 3q^2$. So $3q^2$ is even. If $q$ were odd, then $q^2$ would be odd and $3q^2$ would be odd, by @prop:pf-odd-product. So $q$ is even. Both $p$ and $q$ are even, a contradiction.
:::

::: solution exr:pf-two-and-three
Let $a$ and $b$ be positive integers. Then $2^a = 2 \cdot 2^{a-1}$ is even. The number $3^b$ is a product of $b$ factors 3, and each factor is odd. By @prop:pf-odd-product, used again and again, $3^b$ is odd. By @prop:even-or-odd no integer is both even and odd, so $2^a \ne 3^b$.

The condition "positive" matters: for $a = b = 0$ both sides are 1.
:::

::: solution exr:pf-squares-mod-three
Three cases, by division with remainder by 3. If $n = 3k$, then $n^2 = 3(3k^2)$. If $n = 3k + 1$, then $n^2 = 3(3k^2 + 2k) + 1$. If $n = 3k + 2$, then $n^2 = 3(3k^2 + 4k + 1) + 1$.

Now suppose that $3j + 2 = n^2$. Then $3j + 2 = 3i$ or $3j + 2 = 3i + 1$ for an integer $i$. So $3(i - j) = 2$ or $3(i - j) = 1$. Neither is possible, since $i - j$ would be $\frac23$ or $\frac13$.
:::

::: solution exr:pf-fourth-powers
As in @ex:pf-last-digit, the last digit of $m^2$ depends only on the last digit of $m$. By that example, the last digit of $n^2$ is 0, 1, 4, 5, 6 or 9. Now $n^4 = (n^2)^2$, so its last digit is the last digit of $0^2$, $1^2$, $4^2$, $5^2$, $6^2$ or $9^2$. These are 0, 1, 16, 25, 36 and 81, with the last digits 0, 1, 6, 5, 6 and 1. So $n^4$ ends in 0, 1, 5 or 6.
:::

::: solution exr:pf-find-the-error
1. The proof uses one letter $k$ for both numbers, so it treats only the case $m = n$ (@pit:pf-same-letter). The claim is false: $3 \cdot 5 = 15$ is not a square.
2. The proof proves the converse, "if $n$ is a multiple of 4, then $n^2$ is a multiple of 4". The claim is false: $n = 2$ gives $n^2 = 4$.
3. The proof checks four examples only. The claim is true. Proof by cases: if $n \le 0$, then $n^2 \ge 0 \ge n$. If $n \ge 1$, then $n^2 = n \cdot n \ge n \cdot 1 = n$.
:::

::: solution exr:pf-lean-parity
```lean
example (n : ℤ) (h : Odd n) : Odd (n + 2) := by
  rcases h with ⟨k, hk⟩
  exact ⟨k + 1, by omega⟩

example (n : ℤ) (h : Even n) : Even (n * n) := by
  rcases h with ⟨k, hk⟩
  exact ⟨k * n, by rw [hk]; ring⟩

example (n : ℤ) : Odd (2 * n + 7) := by
  exact ⟨n + 3, by ring⟩
```

In the second proof, `hk : n = k + k`, and the goal is $n \cdot n = kn + kn$. After `rw [hk]` both sides are polynomials in $k$, and `ring` checks that they are equal.
:::

::: hint exr:pf-sqrt2-plus-sqrt3
Suppose that $r = \sqrt2 + \sqrt3$ is rational. Square it: $r^2 = 5 + 2\sqrt6$. Solve for $\sqrt6$, and show that it is rational. Then use @exr:pf-sqrt-six.
:::

::: hint exr:pf-four-consecutive
For $n = 1, 2, 3$ you get $25$, $121$ and $361$, the squares of 5, 11 and 19. Multiply the outer factors and the inner factors: $n(n + 3) = n^2 + 3n$ and $(n + 1)(n + 2) = n^2 + 3n + 2$. Put $t = n^2 + 3n + 1$. Then the product is $(t - 1)(t + 1) = t^2 - 1$.
:::

::: hint exr:pf-sum-of-two-squares
By @ex:pf-squares-mod-four each square is $4j$ or $4j + 1$. Add two such numbers, in all the cases. The sum has the form $4j$, $4j + 1$ or $4j + 2$. Then show, as in @prop:even-or-odd, that an integer of one of these forms is not also of the form $4i + 3$.
:::

::: hint exr:pf-primes-six
Divide $p$ by 6: $p = 6k + r$ with $r$ from 0 to 5. Show that $r = 0, 2, 4$ make $p$ even and $r = 3$ makes $p$ a multiple of 3. The converse is false: try $6 \cdot 4 + 1$.
:::

::: hint exr:pf-irrational-power
Use two cases. If $\sqrt2^{\sqrt2}$ is rational, take $a = b = \sqrt2$. If it is irrational, take $a = \sqrt2^{\sqrt2}$ and $b = \sqrt2$, and compute $a^b$ with the rule $(x^y)^z = x^{yz}$. This proof is due to Dov Jarden (1953) [@jarden1953]. A much harder theorem shows that $\sqrt2^{\sqrt2}$ is irrational, but the proof above does not need to know.
:::
