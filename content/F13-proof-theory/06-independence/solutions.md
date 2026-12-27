---
title: Solutions
---

## Check yourself

::: answer chk:indp-opening

1. Base 2: $2$ with $\omega$. Base 3: $3 - 1 = 2$ with $2$. Base 4: $1$. Base 5: $0$. The last base is 5.
2. $19 = 2^{2^2} + 2 + 1$ and $19 = 3^2 \cdot 2 + 1$.
3. In base 11 we get $11^2 \cdot 2 + 11 + 1 - 1 = 253$. In base 12 we get $12^2 \cdot 2 + 12 - 1 = 299$, which is $12^2 \cdot 2 + 11$.
4. $2 + 1000 = 1002$.
:::

::: answer chk:indp-cichon

1. The ordinal is $\omega^2 \cdot 2 + \omega \cdot 2$, a limit. One limit step with the number 5 gives $\omega^2 \cdot 2 + \omega + 6$, and the successor step gives $\omega^2 \cdot 2 + \omega + 5$ with the number 6. This is $83 = 6^2 \cdot 2 + 6 + 5$. The ordinal of 41 is a successor, so there is no limit step.
2. Only $\omega^\omega = o_2(4)$. In base 2 all coefficients at all depths are 1. The first code has the coefficient 2, and the third one has it in the exponent.
3. $4 = 3 + 1$, so $o_3(4) = \omega + 1$ and $H_{\omega + 1}(3) = H_\omega(4) = 9$. The sequence is $4, 4, 4, 3, 2, 1, 0$ in the bases $3, 4, \dots, 9$.
4. For $K(\gamma') \le b$. If $\omega^\eta$ occurred in $\gamma$, its coefficient there would be added to the $b$ new terms, and the sum could be larger than $b$.
:::

::: answer chk:indp-goodstein

1. $t(0) = 2_2 + 2_1 = 4 + 2 = 6$ with $\omega^\omega + \omega = e_1 + e_0$. $t(1) = 2_3 + 2_2 = 16 + 4 = 20$ with $\omega^{\omega^\omega} + \omega^\omega = e_2 + e_1$.
2. The last base would be $F_{e_n}(2)$. For $n > 2$ this is smaller than $F_{e_n}(n)$, and the comparison with $F_{\varepsilon_0}(n)$ fails.
3. The next term $m'$ stands in base $b + 1$. The hypothesis is used for the ordinal $\hat{o}(b + 1, m')$ in this base.
4. $\alpha = o_2(16) = \omega^{\omega^\omega}$. All starts below 16 have smaller ordinals.
:::

::: answer chk:indp-hydra

1. The root has two children. The child on the left has three children: a neck with one head, and two heads. The child on the right has one head. So there are 4 heads.
2. The branch had the ordinal $\omega^3$ in the sum at the root. After the cut there are 4 branches with two heads each, so $\omega^3$ is replaced by $\omega^2 \cdot 4$.
3. Terms on the left can be lost in the ordinary sum: $1 + \omega = \omega$. With this sum the cut of a head on the root could leave the ordinal unchanged.
4. Yes. Each cut makes the ordinal smaller, and for the second cut of a step this is true too. If only one head is left, he needs only one cut.
:::

::: answer chk:indp-hydra-unprovable

1. $(\omega + 1, 1) \to (\omega, 2) \to (3, 3) \to (2, 4) \to (1, 5) \to (0, 6)$. These are 5 steps.
2. $B_{\omega \cdot 2 + 1}(1) = B_{\omega \cdot 2}(2) = 2^2 \cdot 4 - 2 = 14$.
3. At the start of the induction: $B_0(n) = n$ and $H_0(n + 1) = n + 1$.
4. No. The equation speaks only about the head on the right, and a cut on the left gives another code. The battle ends by @thm:indp-hydra-ends, which holds for each strategy.
:::

::: answer chk:indp-ramsey

1. $\{1\}$, $\{2, 3\}$ and $\{0\}$ are relatively large. $\{5, 6, 7, 8\}$ has only 4 members and is not.
2. $N = 5$. For $N = 4$ give 2 one colour and 3, 4 the other one. For $N = 5$, if some number has the colour of 2, the two form a relatively large set. If not, $\{3, 4, 5\}$ has one colour.
3. The colour of $\{x_i\} \cup s$ must depend only on $x_i$. This is a statement about the sets with the smallest member $x_i$, and $f_0$ knows only those with the smallest member $x_0$.
4. In step 4. The smallest member $a$ of $H$ can be any number, and $H$ must have at least $a$ members.
:::

::: answer chk:indp-paris-harrington

1. The first is 3: at $\omega^\omega$ the coefficients agree, and at $\omega^3$ they are 2 and 1. The second is $\omega + 1$, which has the coefficient 1 in the first code and 0 in the second.
2. For $\{5, 6, 7\}$ the differences are 1 and 0, so the colour is $>$. For $\{3, 5, 6\}$ they are 0 and 1, so the colour is $<$.
3. The code for the base $n$ is $e_d$, and it is not below $e_d$. The claim in step 2 of the lemma would fail for row 0.
4. Only the sets $\{x_j, x_{j + 1}, \dots, x_{j + d + 1}\}$ of neighbours in $H$.
:::

::: answer chk:indp-outlook

1. Not in the star. The images of the three nodes must lie one behind the other on a path from the root, and such a path in the star has only two nodes. In the path with five nodes it is embeddable.
2. $|1000|_1 = 10$, $|1000|_2 = 4$ and $|1000|_3 = 3$. The next value is 2, so $\operatorname{inv}(1000) = 4$.
3. The second and the third. For the twin primes: for each $x$ there is a $y > x$ such that $y$ and $y + 2$ are prime. Nobody can give a bound for this $y$ in advance, since the conjecture is open. In Goldbach's conjecture the two primes are smaller than the even number. So a program can check all pairs, and the sentence has the form "for all $x$, $R(x)$".
:::

::: answer chk:indp-computing

1. The base. It enters at the limit steps, where $\omega$ is replaced by the base plus 1.
2. The ordinal is not affected, since the natural sum does not depend on the order. @eq:indp-right-cut is affected: if $q$ has other branches, the new hydra need not be in order. Hercules first uses up the damaged branch, which still stands on the right. After that the head on the right belongs to an older and larger branch, and not to a copy.
3. There are 21 pairs and $2^{21} = 2\,097\,152$ colourings.
:::

## Exercises

::: solution exr:indp-from-five

| Base | Number | Ordinal |
| --- | --- | --- |
| 2 | $5 = 2^2 + 1$ | $\omega^\omega + 1$ |
| 3 | $27 = 3^3$ | $\omega^\omega$ |
| 4 | $255 = 4^3 \cdot 3 + 4^2 \cdot 3 + 4 \cdot 3 + 3$ | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 3$ |
| 5 | $467 = 5^3 \cdot 3 + 5^2 \cdot 3 + 5 \cdot 3 + 2$ | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 2$ |
| 6 | $775 = 6^3 \cdot 3 + 6^2 \cdot 3 + 6 \cdot 3 + 1$ | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 1$ |
:::

::: solution exr:indp-small-ordinals
$5 = 2^2 + 1$ gives $\omega^\omega + 1$, and $6 = 2^2 + 2$ gives $\omega^\omega + \omega$. $7$ gives $\omega^\omega + \omega + 1$. $8 = 2^{2 + 1}$ gives $\omega^{\omega + 1}$, $9$ gives $\omega^{\omega + 1} + 1$, and $10$ gives $\omega^{\omega + 1} + \omega$. The even numbers 6, 8 and 10 give limits.
:::

::: solution exr:indp-two-heads
The hydra has the ordinal $\omega^2$. At stage 1 Hercules cuts one of the two heads, and at stage 2 the hydra has two necks: $\omega \cdot 2$. The cut at stage 2 gives $\omega + 3$ at stage 3. Three cuts of heads on the root lead to $\omega$ at stage 6. The cut at stage 6 gives 7 heads on the root at stage 7, and after 7 more steps the battle is over at stage 14. So it takes 13 steps. The three cuts that hit a head not on the root are at the stages 1, 2 and 6.
:::

::: solution exr:indp-large-subsets
With the smallest member 1 all sets count: 16. With 2 there must be at least one more member among 3, 4, 5: 7 sets. With 3 only $\{3, 4, 5\}$ is large enough: 1 set. With 4 or 5 there are not enough numbers left. The sum is 24.
:::

::: solution exr:indp-last-phase

1. If the term $g$ is at least $b$, then a power $b^e$ with $e \ge 1$ occurs in its form. The bump makes it larger, so $B_b(g) \ge g + 1$, and the next term is at least $g$. If $0 < g < b$, then $g$ is a digit, $B_b(g) = g$, and the next term is $g - 1$.
2. Let $g \ge b$ be the term. The next term $B_b(g) - 1$ is smaller than its base $b + 1$, so $B_b(g) \le b + 1$. The bump is strictly increasing by @lem:oar-hereditary, and $B_b(b) = b + 1$. So $g \le b$, and $g = b$.
3. The next term is $b$ in base $b + 1$. From there each step subtracts 1, and the term 0 comes in base $2b + 1$. If a term is smaller than its base, so are all later terms. So by part 1 the terms do not fall up to the base $b$, and after the base $b + 1$ they fall. So $b$ is the largest term. For the start 4, $L = 3 \cdot 2^{402\,653\,211} - 1$, and the largest term is $(L - 1)/2 = 3 \cdot 2^{402\,653\,210} - 1$.
:::

::: solution exr:indp-other-bases

1. Let $\alpha = o_{b_i}(m_i)$, where $m_i > 0$ is the term. Its coefficients are at most $b_i - 1 \le b_{i + 1} - 1$. So by @eq:indp-back the number $v_{b_{i + 1}}(\alpha)$ has the ordinal $\alpha$ in base $b_{i + 1}$. The next term is smaller by 1, and since $o_{b_{i + 1}}$ is strictly increasing, its ordinal is smaller than $\alpha$. So the ordinals fall until the term is 0.
2. With the constant base 2 each step only subtracts 1, and there are 3 steps. For $b_i = 2^{i + 1}$ the terms are $3 = 2 + 1$ in base 2, then $4$ in base 4, then $8 - 1 = 7$ in base 8. From there each step subtracts 1. So there are $2 + 7 = 9$ steps.
3. No. After one step the term is $b_1$ in base $b_1$, and after two steps it is $b_2 - 1$. This is a digit, so there are $b_2 + 1$ steps, and the opponent can choose $b_2$ as large as he likes. Each single sequence of this kind is finite, and there is no common bound.
:::

::: solution exr:indp-hardy-omega-one

1. $(\omega + 1, 2) \to (\omega, 3) \to (4, 3) \to (3, 4) \to (2, 5) \to (1, 6) \to (0, 7)$. The terms of the sequence are $\omega + 1$, $\omega$, $3$, $2$, $1$, $0$ in the bases 2 to 7. The state $(4, 3)$ is left over. It comes from the limit step, which only prepares the subtraction in the step from base 3 to base 4.
2. We have $o_b(m) = \omega \cdot a + c$. By @thm:indp-cichon the last base is $H_{\omega \cdot a}(H_c(b))$ with $H_c(b) = b + c$. Since $H_\omega(x) + 1 = 2(x + 1)$, the function $H_{\omega \cdot a}$ doubles $x + 1$ for $a$ times. So the last base is $2^a (b + c + 1) - 1$.
3. $a = c = 9$ and $b = 10$ give the last base $2^9 \cdot 20 - 1 = 10\,239$. The number of steps is $10\,229$.
:::

::: solution exr:indp-star-hydra

1. The cut of the head on a neck at stage $n_i$ turns this neck into $n_i + 1$ heads on the root. All these heads have to be cut, and nothing grows from them. So the number of steps is $c + (n_1 + 1) + \dots + (n_c + 1)$.
2. Always $n_i \ge i$. If Hercules cuts the heads on the necks first, then $n_i = i$ for all $i$, and this is the shortest battle, with $2c + c(c + 1)/2 = c(c + 5)/2$ steps. For the longest one we need an upper bound for the $n_i$. Before the stage $n_{i + 1}$ Hercules has made $i$ cuts on necks, and at most $n_1 + 1, \dots, n_i + 1$ cuts of new heads on the root. So
$$ n_{i + 1} \le 1 + i + \sum_{j = 1}^i (n_j + 1) = 1 + \sum_{j = 1}^i (n_j + 2) . $$
From this, $n_i + 2 \le 3 \cdot 2^{i - 1}$ follows by induction on $i$: the right side is at most $1 + 3(2^i - 1) = 3 \cdot 2^i - 2$. There is equality for all $i$ if he always clears the root first. The number of steps is then
$$ \sum_{i = 1}^c (n_i + 2) = 3 (2^c - 1) = 3 \cdot 2^c - 3 . $$
:::

::: solution exr:indp-stupid

1. The first cut is forced. It gives two necks at stage 2, and at stage 2 there are only heads on necks. So $n_1 = 2$ in the notation of @exr:indp-star-hydra, and after this cut there are three heads on the root and one neck. The second neck is cut at stage $n_2 \in \{3, 4, 5, 6\}$, after 0, 1, 2 or 3 of the heads. The number of steps is $1 + (n_1 + 2) + (n_2 + 2) = n_2 + 7$. So the lengths are 10, 11, 12 and 13. For the longest battle he clears the root before he touches a neck.
2. After the first cut there are $s + 1$ necks at stage $s + 1$. The formula of the last exercise becomes $1 + \sum_{i = 1}^{s + 1} (n_i + 2)$ with $n_1 = s + 1$. In the shortest battle $n_i = s + i$, and the number of steps is
$$ 1 + (s + 1)(s + 2) + \frac{(s + 1)(s + 2)}{2} = 1 + \frac{3 (s + 1)(s + 2)}{2} . $$
For the longest battle the bound of the last exercise becomes $n_i + 2 \le (s + 3) 2^{i - 1}$, with equality if he always clears the root first. The number is
$$ 1 + (s + 3)(2^{s + 1} - 1) = 2^{s + 1}(s + 3) - s - 2 = B_{\omega^2}(s) - s . $$
For $s = 1$ this gives 10 and 13. The shortest battle grows like a polynomial of degree 2, and the longest one faster than $2^s$.
:::

::: solution exr:indp-embedding

1. We use induction on the number of nodes of $S$. If $S$ has one node, its ordinal is 0. Let $S$ have the root $r$ with the branches $S_1, \dots, S_k$, let $f$ be the embedding, and let $t = f(r)$. A node $x$ of $S$ has $r \wedge x = r$, so $t \wedge f(x) = t$. Thus $f(x)$ lies above $t$ or is $t$. If $x$ and $y$ are in different branches, then $f(x) \wedge f(y) = f(x \wedge y) = t$. So $f(x)$ and $f(y)$ are in different branches at $t$. If they are in the same branch, then $x \wedge y \ne r$ and $f(x) \wedge f(y) \ne t$, so their images are in the same branch. So $f$ embeds the trees $S_i$ in different branches $T_1, \dots, T_k$ at $t$. By the hypothesis $\operatorname{ord}(S_i) \le \operatorname{ord}(T_i)$, where $\operatorname{ord}$ is the ordinal. The natural sum is increasing in each place, so
$$ \operatorname{ord}(S) = \omega^{\operatorname{ord}(S_1)} \oplus \dots \oplus \omega^{\operatorname{ord}(S_k)} \le \omega^{\operatorname{ord}(T_1)} \oplus \dots \oplus \omega^{\operatorname{ord}(T_k)} \le \beta , $$
   where $\beta$ is the ordinal of the node $t$ in $T$. If $y$ is a child of $x$ with the ordinal $\eta$, then the ordinal of $x$ is at least $\omega^\eta \ge \eta$. So from $t$ down to the root the ordinals do not fall, and $\beta \le \operatorname{ord}(T)$.
2. Let $S$ be a root with two heads, and let $T$ be a path with three nodes and the root at one end. The ordinals are $2$ and $\omega$. In $T$ no node has two branches, so $S$ is not embeddable.
3. By @thm:indp-hydra-ends a later hydra of the battle has a smaller ordinal. By part 1 it cannot contain an earlier one.
:::

::: solution exr:indp-finite-ramsey

1. Suppose that for some $k$, $c$ and $m$ each $N$ has a colouring without a homogeneous set with $m$ members. The steps 1 to 3 in the proof of @thm:indp-paris-harrington-true work with this meaning of "bad", because a restriction of a bad colouring is again bad. So there is a colouring $F$ of all $k$-subsets of $\{1, 2, 3, \dots\}$ such that each restriction to $\{1, \dots, N\}$ is bad. By @thm:indp-ramsey there is an infinite homogeneous set for $F$. Its first $m$ members are a homogeneous set for some restriction. This is a contradiction.
2. A number $N$ with $[1, N] \to_* (m)^k_c$ has the property, because the homogeneous set there has at least $m$ members, and each subset of a homogeneous set is homogeneous.
:::

::: solution exr:indp-pigeonhole-formulas
Work in $\mathsf{PA}$. Suppose that the hypotheses hold and that for no $i < c$ the formula $A(x) \wedge F(x, i)$ is unbounded. So for each $i < c$ there is a $y$ such that no $x > y$ satisfies $A(x) \wedge F(x, i)$. We show by induction on $j$: *if $j \le c$, there is one $y$ such that for all $i < j$ no $x > y$ satisfies $A(x) \wedge F(x, i)$.* For $j = 0$ take $y = 0$. From $j$ to $j + 1$ take the larger one of the $y$ for $j$ and the $y$ for the single $i = j$.

For $j = c$ there is a $y$ that works for all $i < c$. Since $A$ is unbounded, there is an $x > y$ with $A(x)$. It has some $i < c$ with $F(x, i)$, a contradiction.

The induction is for the formula "$j \le c \rightarrow \exists y \, \forall i < j \, \forall x > y \; \neg ( A(x) \wedge F(x, i) )$", which contains $A$ and $F$. So the more quantifiers the colouring has, the stronger is the induction.
:::

::: solution exr:indp-smallest-member

1. Let $n = 2$. Each set $H \subseteq \{2, \dots, N\}$ has at most $\max H - 1$ members. So no set satisfies the condition, and no $N$ works.
2. Only step 4 of the proof of @thm:indp-paris-harrington-true changes. Let $a = \min H$, and let $H'$ consist of the first $\max(f(a), m, 1)$ members of $H$.
3. Yes. Let $a_2$ be the second smallest member of $H$. Take the first $\max(a_2, m, 2)$ members of $H$. The size may depend on any finite part of the beginning of $H$, because $H$ is infinite.
4. No condition on the members at all, only $|H| \ge m$. $\mathsf{PA}$ proves this theorem, as @sec:indp-ramsey says.
:::

::: solution exr:indp-good-colourings
There are 24 bad colourings. The test of `examples/F13/largesets` finds this number.

Each of them belongs to two different numbers $a$ and $b$ from 4, 5, 6, 7. With the colours called red and blue, the pattern is this.

- The pair $\{2, 3\}$ is red.
- $\{2, a\}$ and $\{3, b\}$ are red, and all other pairs $\{2, x\}$ and $\{3, x\}$ with $x \ge 4$ are blue.
- $\{a, b\}$ is blue, and all other pairs of 4, 5, 6, 7 are red.

There are $4 \cdot 3 = 12$ choices for $(a, b)$ and 2 choices for the names of the colours. This gives 24.

*Proof.* A triple with the smallest member 2 or 3 is relatively large, so no such triple may be homogeneous. Among 4, 5, 6, 7 a homogeneous triple is allowed, and the whole set is not. Let $\{2, 3\}$ be red, let $R_2$ be the set of the $x \ge 4$ with $\{2, x\}$ red, and let $R_3$ be the same for 3. The triples $\{2, 3, x\}$ show that $R_2$ and $R_3$ have no common member. The triples $\{2, x, y\}$ show that all pairs in $R_2$ are blue and all pairs outside of $R_2$ are red. The same holds for $R_3$. Now $R_2$ is outside of $R_3$, so its pairs are red and blue at the same time. So $R_2$ has at most one member, and in the same way $R_3$. If $R_2$ were empty, all pairs of 4 to 7 would be red, and this is not allowed. So $R_2 = \{a\}$ and $R_3 = \{b\}$ with $a \ne b$. All pairs without $a$ are red, and all pairs without $b$ are red. Only $\{a, b\}$ is left, and it must be blue. In the other direction, a colouring of this form has no homogeneous triple with 2 or 3, and $\{4, 5, 6, 7\}$ has two colours. So it is bad.
:::

::: solution exr:indp-lean-values
The file below was checked with Lean 4 and Mathlib. It has no `sorry` and uses only the standard axioms of Lean. The recursion for the bump goes into the digits and into the exponents. We give it a limit for the depth, so that Lean sees at once that it ends. The limit $2n$ is large enough for each base from 2 on. If $n$ has a digit other than 0 at the exponent $i$, then $n \ge 2^i$. The recursion needs $i + 1$ calls to come to this digit and to its exponent, and at most $2i$ more for the bump of $i$. And $3i + 1 \le 2 \cdot 2^i \le 2n$.

```lean
import Mathlib.Data.Nat.Notation

/-- The second argument is a limit for the depth of the recursion. The digits of `n` in base `b`
stand at the exponents `i`, `i + 1`, and so on. -/
def bumpFrom (b : ℕ) : ℕ → ℕ → ℕ → ℕ
  | 0, _, _ => 0
  | d + 1, n, i =>
    if n = 0 then 0
    else n % b * (b + 1) ^ bumpFrom b d i 0 + bumpFrom b d (n / b) (i + 1)

def bump (b n : ℕ) : ℕ := bumpFrom b (2 * n) n 0

/-- The first `k` terms of the sequence from `m` in base `b`. -/
def goodstein : ℕ → ℕ → ℕ → List ℕ
  | 0, _, _ => []
  | k + 1, b, m => m :: goodstein k (b + 1) (bump b m - 1)

example : goodstein 8 2 4 = [4, 26, 41, 60, 83, 109, 139, 173] := by decide

example : goodstein 6 2 3 = [3, 3, 3, 2, 1, 0] := by decide

example : bump 2 100 = 3 ^ (3 ^ 3 + 3) + 3 ^ (3 ^ 3 + 1) + 3 ^ 3 := by decide

theorem bumpFrom_zero (b d i : ℕ) : bumpFrom b d 0 i = 0 := by
  cases d <;> simp [bumpFrom]

theorem bump_of_lt {b n : ℕ} (h : n < b) : bump b n = n := by
  cases n with
  | zero => exact bumpFrom_zero b _ 0
  | succ n =>
    have e : 2 * (n + 1) = 2 * n + 1 + 1 := by omega
    simp [bump, e, bumpFrom, Nat.mod_eq_of_lt h, Nat.div_eq_of_lt h]
```
:::

::: solution exr:indp-square-by-hand

1. In base $x$ the term is $M + x$, where $M$ belongs to $\gamma$. The next term is $M' + x$ in base $x + 1$, where $M'$ comes from $M$ by the bump, and now $x$ is a digit. After $x$ more steps the digit is 0. So the ordinal $\gamma$ comes in base $x + 1 + x = 2x + 1$.
2. We apply part 1 $e$ times, and each time $x + 1$ is doubled. So $\gamma$ comes in base $2^e (x + 1) - 1$.
3. In base $x$ the term is $M + x^2$. The next term is $M' + (x + 1)^2 - 1 = M' + x (x + 1) + x$ in base $x + 1$. Its ordinal is $\gamma + \omega \cdot x + x$. After $x$ steps the digit $x$ is used up, and the ordinal is $\gamma + \omega \cdot x$ in base $2x + 1$. By part 2, $\gamma$ comes in base $2^x (2x + 2) - 1 = 2^{x + 1}(x + 1) - 1$.
4. The number 26 in base 3 has the ordinal $\omega^2 \cdot 2 + \omega \cdot 2 + 2$. After two steps the digit is used up, and we have $\omega^2 \cdot 2 + \omega \cdot 2$ in base 5. By part 1, $\omega^2 \cdot 2 + \omega$ comes in base 11 and $\omega^2 \cdot 2$ in base 23. By part 3, $\omega^2$ comes in base
$$ 2^{24} \cdot 24 - 1 = 3 \cdot 2^{27} - 1 = 402\,653\,183 , $$
   and 0 comes in base
$$ 2^{402\,653\,184} \cdot 402\,653\,184 - 1 = 3 \cdot 2^{27} \cdot 2^{402\,653\,184} - 1 = 3 \cdot 2^{402\,653\,211} - 1 . $$
:::

::: solution exr:indp-ph-pairs

1. The word "rich" of the proof of @thm:indp-paris-harrington-true can be written as a formula about code numbers of finite colourings. Step 2 of that proof uses bounds for finitely many numbers $M_f$. $\mathsf{PA}$ finds a common bound by an induction as in @exr:indp-pigeonhole-formulas. So $\mathsf{PA}$ proves that there is a rich colouring for $n$, and that each rich colouring for $N$ has a rich extension for $N + 1$. Let $s$ be a sequence $(f_n, \dots, f_N)$ such that $f_n$ is the rich colouring for $n$ with the smallest code number and each $f_{i + 1}$ is the rich extension of $f_i$ with the smallest code number. By induction on $N$ there is exactly one such sequence. Let $F(x, y, i)$ say: in the sequence with $N = y$ the last colouring gives the pair $\{x, y\}$ the colour $i$, where $x < y$. This is the wanted formula.
2. A finite list $x_0, c_0, x_1, c_1, \dots, x_{i - 1}, c_{i - 1}$ describes the set
$$ X_i = \{ x \ge n : x > x_j \text{ and } F(x_j, x, c_j) \text{ for all } j < i \} . $$
   Let $P(s)$ say: $s$ is such a list, each $x_j$ is the smallest member of $X_j$, and $c_j$ is the smallest colour for which $X_{j + 1}$ is unbounded. We show by induction on $i$ that there is exactly one such list with $i$ pairs, and that its set $X_i$ is unbounded. If $X_i$ is unbounded, let $x_i$ be its smallest member. The larger members $x$ of $X_i$ are coloured by the colour of $\{x_i, x\}$. By @exr:indp-pigeonhole-formulas one colour occurs for an unbounded set of them. The formula of the induction is fixed, and it contains $F$ and the word "unbounded".
3. The numbers $x_i$ form an unbounded set, and $x_i$ has the colour $c_i$. By @exr:indp-pigeonhole-formulas there is a colour $d$ such that the $x_i$ with $c_i = d$ are unbounded. All pairs of such numbers have the colour $d$. Let $a$ be the smallest one, and let $H'$ be the set of the first $\max(a, m, 1)$ of them. By induction this finite set exists as a code number. It is relatively large, has at least $m$ members, and is homogeneous for the restriction of $F$ to $N = \max H'$. This is a contradiction, since the restriction is bad.

   For a fixed $k$ one uses $k - 1$ rounds of this kind, and each round makes the formulas longer. For all $k$ together there is no single formula for the induction. If there were one proof, it would be a proof of the principle of Paris and Harrington, against @thm:indp-paris-harrington.
:::

::: solution exr:indp-ph-goodstein

1. By the facts about one step in the proof of @prop:indp-each-start, $B_b$ is increasing: if $m \le m'$, then the ordinals of the two bumped numbers in base $b + 1$ are $\hat{o}(b, m) \preceq \hat{o}(b, m')$, and so $B_b(m) \le B_b(m')$. The function $x \mathbin{\dot{-}} 1$ is increasing too. The claim follows by induction on $j$.
2. Let $\alpha_x$ be the code of the term in base $x$, for all $x \ge n$. By assumption no term is 0. So $\mathsf{PA}$ proves by the facts about one step that $\alpha_{x + 1} \prec \alpha_x$ for all $x \ge n$. By induction on $m$, all coefficients in $\hat{o}(x, m)$ are smaller than $x$, and by induction on $d$ the code at the start is $e_d$. For each $M$ we have the colouring of the subsets with $d + 2$ members of $\{n + 1, \dots, M\}$, and it has a code number. The functions $\delta$ and $K$ are primitive recursive, and (D1) and (D2) follow from the definition of the comparison (@prop:onot-arithmetization). The proof of the lemma uses an induction on $r$ for the claim of step 2, with a formula that has only bounded quantifiers. It uses inductions on $j$ for "goes strictly up" and for the coefficients. And it uses that $q + 1$ different numbers cannot all be below $q$. All this is in $\mathsf{PA}$. That codes are well-ordered is used nowhere. In the text it gave only the last base $L$, and here there is none.
3. By the principle there is an $N$ with
$$ [n + 1 + 2d, \; N] \to_* (d + 3)^{d + 2}_{c} , \qquad c = 3^d . $$
   We can take $N$ as large as we like, so let $M = N - 2d > n$. Colour the subsets with $d + 2$ members of $\{n + 1 + 2d, \dots, N\}$ by the shifted colouring. By @eq:indp-too-short a homogeneous set with at least $d + 2$ members is not relatively large. This contradicts the choice of $N$.
4. Let $m$ be any number. The number $E(2, d)$ is a tower of $d + 1$ twos, so there is a $d \ge 1$ with $E(2, d) \ge m$. By part 3 there is a $j$ with $G(2, E(2, d), j) = 0$. By part 1, $g(m, j) = G(2, m, j) = 0$. So $\mathsf{PA}$ with the principle proves @eq:indp-goodstein. If $\mathsf{PA}$ proved the principle, it would prove @eq:indp-goodstein, against @thm:indp-goodstein.
:::
