---
title: Solutions
---

## Check yourself

::: answer chk:pcpg-opening
1. $69$, since $0.99^{68} = 0.5049\ldots$ and $0.99^{69} = 0.4998\ldots$.
2. The number becomes a hundred times larger, and the part stays the same.
3. At least the part $\frac1m$, since at least one clause is violated.
:::

::: answer chk:pcpg-verifiers
1. At most $3 \cdot 2^{10} = 3072$.
2. At most $2^3 - 1 = 7$: one first place, two possible second places and four possible third places.
3. The value is $1$. The proof that $V$ accepts for all coins satisfies all constraints. With a smaller completeness $c < 1$ we would only know $\mathrm{val}(I_x) \geq c$.
:::

::: answer chk:pcpg-constraint-graphs
1. It is $\frac13$. Two of the three vertices get the same colour, and one violated edge is enough.
2. The proof counts the edges between a set $S_a$ and its complement. The sum over all letters $a$ counts each edge at most twice, for every number of letters.
3. A best assignment could use a letter that some loop rejects. Then the unsat value $0$ would not stay $0$, and the loss in Part 3 would have to be computed again. Also @thm:pcpg-powering needs such loops.
:::

::: answer chk:pcpg-powering
1. $n d^t = 10 \cdot 4^3 = 640$.
2. The pairs $(J, k_0)$ are $(0, 0)$, $(1, 0)$, $(0, 1)$ and $(3, 3)$.
3. In the second moment. The sum of the powers of $\frac{\lambda}{d}$ is at most $\frac{d}{d - \lambda}$, and this does not depend on $t$. For $\lambda = d$ the sum would grow like the length of the window.
:::

::: answer chk:pcpg-linearity
1. There is a linear function that agrees with $f$ on at least three quarters of the points.
2. The test compares $1 + 1 = 0$ with $1$, so $\delta = 1$. The function differs from $0 \cdot x$ everywhere and from each other linear function at half of the points. So $\mathrm{dist}(f) = \frac12$.
3. The place $x$ is given, and $f$ may be wrong there. The places $z$ and $x + z$ are both uniform, so $f$ is wrong there with probability at most $\eta$.
:::

::: answer chk:pcpg-exponential
1. $2^5 + 2^{25} = 33\,554\,464$.
2. $z_1 z_2 + z_3 = 1$.
3. The matrix $A_c$ is not uniform. For one equation it is $0$ or $A_1$. The table $g$ could be wrong at such a place, and the other tests would notice it with small probability only.
:::

::: answer chk:pcpg-testers
1. The relative distance is $\frac12$. At least the part $\frac{1}{400}$ of the edges is violated.
2. Nothing. Each word $a$ is accepted, so it has the distance $0$ from an accepted word, and it is not $\delta$-far for any $\delta > 0$.
3. Only Test 4.
:::

::: answer chk:pcpg-composition
1. $h = 10$, since $2^9 < 1000 \leq 2^{10}$. A long word has $2^{10} = 1024$ bits.
2. The proof of Part 3 uses that each accepted word consists of two long words. If $D_e$ accepted other words, a block could hold a word that suits all edges at its vertex and belongs to no letter.
3. In the step "$a \neq \sigma(u)$ or $b \neq \sigma(v)$" with $u = v$. An accepted word can have $a \neq b$. But $(\sigma(v), \sigma(v)) \notin C_e$, so one of the letters is different from $\sigma(v)$, and its half of the word is far from $w_v$.
:::

::: answer chk:pcpg-proof
1. $\lceil \log_2 1000 \rceil = 10$.
2. The size after all rounds is bounded by $K |E_0|^{1 + \log_2 K}$. If $K$ grew with $|E_0|$, this would not be a polynomial.
3. The constraint rejects $2^{20} - 2^{10} = 1\,047\,552$ words. Each gives $18$ clauses, together $18\,855\,936$.
:::

::: answer chk:pcpg-link-codes
1. $2^{30} = 1\,073\,741\,824$.
2. Without the repetition the added part can be almost the whole word. The tester does not say what happens to a word $(a, \pi)$ with $a \in C_0$ and a $\pi$ that is far from $\pi_a$. Such a word is far from the code, and the test might accept it almost always.
:::

## Exercises

::: solution exr:pcpg-log-questions
Let $V$ have no coins and $q = c \lceil \log_2(n + 2) \rceil$ questions. For given $x$ there is one list of places. A machine runs $V$ with all answers in $\{0, 1\}^q$ that give equal bits at equal places. There are at most $2^q \leq (2n + 4)^c$ of them. If $x \in A$, one of them is accepted. If $x \notin A$, each proof is rejected with probability at least $\frac12$, and without coins this means always. So the machine decides $A$ in polynomial time.

Conversely, for $A \in \mathrm{P}$ the verifier decides $x$ itself. It asks for the place $1$ again and again until its list is full, and ignores the answers.
:::

::: solution exr:pcpg-log-coins
Without questions the proof has no influence. A machine runs $V$ with all $2^{r(n)}$ coin words, which are polynomially many. For $x \in A$ all are accepted, and for $x \notin A$ at least half of them are rejected. So $A \in \mathrm{P}$. For the other inclusion let $V$ decide $A$ itself and ignore its coins.

With $\mathrm{poly}(n)$ coins there are too many coin words. The class then has the sets with a randomized machine in polynomial time that always accepts members and rejects each other word with probability at least $\frac12$. These are the sets whose complement is in $\mathrm{RP}$.
:::

::: solution exr:pcpg-small-cycles
*Two colours.* For even $n$ the colours alternate, and the unsat value is $0$. This includes $n = 2$. For odd $n$ they cannot alternate, so at least one edge is violated. Colour the vertices alternately along the cycle. Then only the last edge is violated, and the unsat value is $\frac1n$. For $n = 1$ the loop is always violated, and $\frac1n = 1$ is right again.

*Three colours.* For $n = 1$ the value is $1$. For $n \geq 2$ it is $0$: alternate two colours, and for odd $n \geq 3$ give the last vertex the third colour.
:::

::: solution exr:pcpg-four-ones
Take $z = x_1 + x_2$ and $z + x_3 + x_4 = 1$. The first equation fails exactly for the words $(z, x_1, x_2)$ with an odd number of ones, and the second for the words $(z, x_3, x_4)$ with an even number. Each word is excluded by one clause:
$$ (\neg z \vee x_1 \vee x_2) \wedge (z \vee \neg x_1 \vee x_2) \wedge (z \vee x_1 \vee \neg x_2) \wedge (\neg z \vee \neg x_1 \vee \neg x_2) , $$
$$ (z \vee x_3 \vee x_4) \wedge (z \vee \neg x_3 \vee \neg x_4) \wedge (\neg z \vee x_3 \vee \neg x_4) \wedge (\neg z \vee \neg x_3 \vee x_4) . $$
If the equation holds, $z = x_1 + x_2$ satisfies all eight clauses. If it fails, at least one of the two equations with $z$ fails for each $z$, and then exactly one of its four clauses is violated. The sum of the two equations is the given equation, so exactly one of them fails. So exactly one clause in eight is violated, for both values of $z$.
:::

::: solution exr:pcpg-length
For the input $x$ the machine runs $V$ with all coin words and lists the places. There are at most $q(n) \, 2^{r(n)}$ of them. It guesses one bit for each place, runs $V$ again with all coin words and these bits, and accepts if $V$ accepts each time. For $x \in A$ the right guess exists. For $x \notin A$ each guess is rejected by some coin word. Since $V$ writes its list in polynomial time, $q$ is at most a polynomial. A run with the search in the list costs polynomial time if the list is sorted, since its places can be found with $O(r(n) + \log q(n))$ comparisons. So the time is at most $2^{r(n)} p(n)$.

For $r(n) = n^c + c$ this is at most $2^{p'(n)}$ for a polynomial $p'$. So $\mathrm{PCP}(\mathrm{poly}(n), O(1))$ is contained in $\mathrm{NEXP}$, the class of the sets that a nondeterministic machine decides in such a time.
:::

::: solution exr:pcpg-constants
(a) With $p = \frac12$ and $s = 1024$
$$ \begin{aligned} \log_{10} \kappa &= - \frac{\ln 2048 + 2 (4 + \sqrt{2048})}{\ln 10} = -46.093\ldots , \\ \log_{10} \beta &= 4 \log_{10} \kappa - \log_{10} \Bigl( 4 + \frac{520}{8 - 5 \sqrt 2} \Bigr) = -187.125\ldots . \end{aligned} $$
So $\log_{10} t = 2 (\log_{10} 13\,440\,000 - \log_{10} \beta) = 388.507\ldots$, and $t$ has $389$ digits. The test `TestRoundConstants` in `examples/D14/pcp` repeats this.

(b) We have $h > 130^t$, so $\log_{10} h > t \log_{10} 130 > 2t > 10^{388}$. The circuits $D_e$ have $k = 2 \cdot 2^h$ inputs, and the system of the tester has $s \geq k$ variables. So $K \geq K_h = 10 R > 2^{2 s^2} \geq 2^{8 \cdot 2^{2h}} > 2^{2^h}$.

(c) $t = 13\,440\,000^2 = 180\,633\,600\,000\,000$, about $1.8 \cdot 10^{14}$.
:::

::: solution exr:pcpg-two-queries
(a) Take one vertex for each variable and one for each constraint. The first bit of the letter of a variable is its value. The letter of a constraint proposes the $q$ answers. For each $h \leq q$ there is an edge from the constraint to its variable number $h$. It is satisfied if the proposed answers are accepted and the answer number $h$ is the value of the variable. This is the construction of @lem:pcpg-tester-graph. An assignment of $I$ that satisfies all constraints gives an assignment of $G$ without violated edges. Conversely, take any assignment of $G$. Its values violate at least $\varepsilon m$ constraints of $I$, and each of these has at least one violated edge. There are $qm$ edges, so $\mathrm{UNSAT}(G) \geq \frac{\varepsilon}{q}$.

(b) We decide whether $\mathrm{val}(I) = 1$. This separates the two sets of the promise problem. A constraint with two bits rejects at most four words, and each rejected word is excluded by a clause with two literals. So $\mathrm{val}(I) = 1$ says that a formula with at most $4m$ clauses of two literals is satisfiable. If the two variables of a constraint are equal, a clause can contain one literal twice, or a variable and its negation. The first is a clause with one literal, and the second is always true. By @prop:ckl-two-sat this is decided in polynomial time.
:::

::: solution exr:pcpg-three-bits
(a) The formula $\varphi_x$ of @cor:pcpg-max-three-sat is an instance with three bits in each constraint. Its value is $1$ for $x \in A$ and at most $1 - \varepsilon$ for $x \notin A$. The second part of the proof of @thm:pcpg-equivalence gives a verifier with $O(\log n)$ coins. One run reads three bits and rejects with probability at least $\frac{\varepsilon}{2}$.

(b) Let $V$ be such a verifier for $A$. For each of the polynomially many coin words list the answers in $\{0, 1\}^3$ that $V$ accepts and that have equal bits at equal places. We claim: $x \in A$ exactly if no list is empty. This can be checked in polynomial time.

If $x \in A$, the good proof gives an entry of each list. Now let no list be empty, and choose the bits of the proof independently and uniformly. For each coin word the proof agrees with a fixed entry of the list at the three places with probability at least $\frac18$. So the expected part of the coin words that accept is at least $\frac18$, and some proof is accepted with probability at least $\frac18$. By assumption, then $x \in A$. So each $A \in \mathrm{NP}$ is in $\mathrm{P}$.
:::

::: solution exr:pcpg-no-expander
(a) Each vertex has two edges in its triangle and one loop, so $d = 3$. The function that is $1$ on the first triangle, $-1$ on the second and $0$ on the others is orthogonal to $\mathbf{1}$ and has the eigenvalue $3$. So $\lambda(G_m) = 3 = d$. There are $6m$ edges. In the first triangle one edge is violated, and more is not necessary. So $\mathrm{UNSAT}(G_m) = \frac{1}{6m}$.

(b) Give all opinions on all vertices the first letter. A walk that starts outside the first triangle stays outside, and all its constraints are satisfied. Only the part $\frac{1}{m}$ of the walks starts in the first triangle.

(c) Let $\beta > 0$ satisfy the inequality for all $m$ and $t$. For $m = t \geq 2$ it says
$$ \frac1t \geq \beta \sqrt t \, \min \Bigl( \frac{1}{6t}, \frac1t \Bigr) = \frac{\beta \sqrt t}{6 t} . $$
So $\sqrt t \leq \frac{6}{\beta}$ for all $t \geq 2$. This is false for $t > \frac{36}{\beta^2}$.
:::

::: solution exr:pcpg-self-correction
(a) Let two linear functions have at most the distance $\frac18$ from $f$. Then their distance from each other is at most $\frac14$. Different linear functions have the distance $\frac12$. So they are equal.

(b) Let $r = \lceil 8 \ln \frac1\varepsilon \rceil$. Choose $z_1, \dots, z_r$ independently and uniformly, and take the value that occurs more often among $f(x + z_i) + f(z_i)$. By @lem:pcpg-correct each of these values is right with probability at least $\frac34$. The answer is wrong only if at most $\frac r2$ values are right, which is at least $\frac r4$ below the expected number. By @thm:hoeffding this has probability at most $\exp \bigl( - \frac{2 (r/4)^2}{r} \bigr) = e^{-r/8} \leq \varepsilon$.

(c) The function is $\ell(x) = u \cdot x$ with $u_i = \ell(e_i)$. Find each of the $k$ values with $\varepsilon = \frac{1}{100k}$. By the union bound all are right with probability at least $0.99$. This takes $2k \lceil 8 \ln(100k) \rceil$ questions.
:::

::: solution exr:pcpg-tensor-rank
Since the tables are linear, $g(B + y {y'}^T) + g(B) = w \cdot y {y'}^T$ for all $B$. By @eq:pcpg-tensor the test rejects exactly if $M \cdot y {y'}^T = y^T M y' = 1$. The words $y$ with $y^T M = 0$ form a subspace of dimension $s - r$, so they are the part $2^{-r}$ of all $y$. For each other $y$ exactly half of all $y'$ give $1$. So the probability is $\frac12 (1 - 2^{-r})$.

For $M \neq 0$ the rank is $1, 2, \dots, s$, and the values are $\frac14, \frac38, \frac{7}{16}, \dots$ The least one is $\frac14$. In @ex:pcpg-two-equations, $u u^T$ has the single entry $1$ at $(1, 1)$, so $M$ has the single entry $1$ at $(1, 2)$ and the rank $1$. This gives $\frac14 \cdot 16\,384 = 4096$ coin words.
:::

::: solution exr:pcpg-random-functions
(a) Fix $x$ and $y$. If $x$, $y$ and $x + y$ are three different points, then the three values of a uniform function are independent, and their sum is $1$ with probability $\frac12$. If $x = y$ or one of $x, y$ is $0$, then two of the three points are equal and the third one is $0$. So the sum is $f(0)$, which is $1$ with probability $\frac12$. Each pair is rejected by half of all functions, so the mean of $\delta$ is $\frac12$.

(b) The test `TestRandomFunctions` in `examples/D14/pcp` uses the generator PCG with the seed $(11, 2026)$ and finds the following means.

| $k$ | $4$ | $6$ | $8$ | $10$ |
| --- | --- | --- | --- | --- |
| rejection | $0.4875$ | $0.5097$ | $0.5029$ | $0.5002$ |
| distance | $0.2750$ | $0.3578$ | $0.4117$ | $0.4504$ |

(c) Fix $\alpha$. The number of the points with $f(x) \neq \alpha \cdot x$ is a sum of $2^k$ independent fair bits. By @thm:hoeffding it is at most $(\frac12 - s) 2^k$ with probability at most $e^{-2 s^2 2^k}$. The union bound over all $\alpha$ gives
$$ \Pr \bigl[ \mathrm{dist}(f) \leq \tfrac12 - s \bigr] \leq 2^k e^{- 2 s^2 2^k} , $$
and this tends to $0$ for each fixed $s > 0$. On the other side, $\mathrm{dist}(f) \leq \frac12$ always. If $\mathrm{dist}(f) > \frac12$, all coefficients would be negative. Their absolute values would have the sum $|F(0)| = 1$ by @eq:pcpg-parseval, and their squares have the sum $1$ too. Then only one coefficient is not zero, but there are at least two.
:::

::: solution exr:pcpg-parseval
Multiply the square out and exchange the sums. The product $\chi_\alpha(x) \chi_\alpha(y)$ is $\chi_\alpha(x + y)$. For $z = x + y \neq 0$ there is a place $i$ with $z_i = 1$. Changing $\alpha_i$ changes the sign of $\chi_\alpha(z)$, so the sum over $\alpha$ is $0$. For $x = y$ it is $2^n$.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

open Finset

def chi {n : ℕ} (a x : Fin n → ZMod 2) : ℝ := if ∑ i, a i * x i = 0 then 1 else -1

theorem parseval {n : ℕ} (f : (Fin n → ZMod 2) → ℝ) :
    ∑ a, (∑ x, f x * chi a x) ^ 2 = 2 ^ n * ∑ x, f x ^ 2 := by
  have two : ∀ u v : ZMod 2, (if u = 0 then (1 : ℝ) else -1) * (if v = 0 then 1 else -1)
      = if u + v = 0 then 1 else -1 := by
    intro u v
    have h : ∀ w : ZMod 2, w = 0 ∨ w = 1 := by decide
    have h2 : (1 : ZMod 2) + 1 = 0 := by decide
    rcases h u with rfl | rfl <;> rcases h v with rfl | rfl <;> simp [h2]
  have mul : ∀ a x y : Fin n → ZMod 2, chi a x * chi a y = chi a (x + y) := fun a x y => by
    simp only [chi, two, Pi.add_apply, mul_add, sum_add_distrib]
  have flip : ∀ z : Fin n → ZMod 2, z ≠ 0 → ∑ a, chi a z = 0 := fun z hz => by
    obtain ⟨i, hi⟩ := Function.ne_iff.1 hz
    have h1 : z i = 1 := (by decide : ∀ u : ZMod 2, u ≠ 0 → u = 1) _ hi
    have step : ∀ a, chi (a + Pi.single i 1) z = -chi a z := fun a => by
      have e : ∑ j, (a + Pi.single i 1 : Fin n → ZMod 2) j * z j = ∑ j, a j * z j + 1 := by
        simp [add_mul, sum_add_distrib, Pi.single_apply, h1]
      rw [chi, e, ← two, chi]
      simp
    have := Equiv.sum_comp (Equiv.addRight (Pi.single i (1 : ZMod 2))) fun a => chi a z
    simp only [Equiv.coe_addRight, step, sum_neg_distrib] at this
    linarith
  have same : ∀ x y : Fin n → ZMod 2, ∑ a, chi a (x + y) = if x = y then 2 ^ n else 0 := by
    intro x y
    have add0 : x + y = 0 ↔ x = y := by
      rw [add_eq_zero_iff_eq_neg, show -y = y from funext fun i => ZMod.neg_eq_self_mod_two _]
    split_ifs with h
    · rw [add0.2 h]
      simp [chi]
    · exact flip _ fun h0 => h (add0.1 h0)
  calc ∑ a, (∑ x, f x * chi a x) ^ 2
      = ∑ a, ∑ x, ∑ y, f x * f y * chi a (x + y) := by
        refine sum_congr rfl fun a _ => ?_
        rw [sq, sum_mul_sum]
        exact sum_congr rfl fun x _ => sum_congr rfl fun y _ => by rw [← mul a x y]; ring
    _ = ∑ x, ∑ y, f x * f y * ∑ a, chi a (x + y) := by
        rw [sum_comm]
        refine sum_congr rfl fun x _ => ?_
        rw [sum_comm]
        exact sum_congr rfl fun y _ => (mul_sum _ _ _).symm
    _ = 2 ^ n * ∑ x, f x ^ 2 := by
        simp only [same, mul_ite, mul_zero, sum_ite_eq, mem_univ, ite_true, mul_sum]
        exact sum_congr rfl fun x _ => by ring
```
:::

::: solution exr:pcpg-lower-curve
(a) Since $\ell$ is linear, the test rejects exactly if an odd number of the three points $x$, $y$, $x + y$ is in $S$. Let $X_1, X_2, X_3$ be the indicators of the three events. For numbers $X_i \in \{0, 1\}$
$$ X_1 + X_2 + X_3 - 2 (X_1 X_2 + X_1 X_3 + X_2 X_3) + 4 X_1 X_2 X_3 $$
is $1$ if the sum is odd and $0$ if it is even: for one, two and three ones it is $1$, $2 - 2 = 0$ and $3 - 6 + 4 = 1$. Each of the points is uniform, and any two of them are independent. So the mean is $3 \eta - 6 \eta^2 + 4T$. The event for $T$ is contained in "$x \in S$ and $y \in S$", so $T \leq \eta^2$.

(b) The first bound is @thm:pcpg-blr, and the second one is Part (a) with $T \geq 0$. We have $3 \eta - 6 \eta^2 > \eta$ exactly for $0 < \eta < \frac13$.

(c) For the majority $\eta = \frac14$ and $3 \eta - 6 \eta^2 = \frac38 = \delta$, so $T = 0$. For $x_1 x_2 + x_3 x_4$ we have $\eta = \frac38$, so $3 \eta - 6 \eta^2 = \frac{9}{32}$ and $\delta = \frac{15}{32}$. So $T = \frac14 \cdot \frac{6}{32} = \frac{3}{64}$.
:::

::: solution exr:pcpg-square-root
(a) Put $c = \frac k2 + \frac J4$. In the sum use $\Pr[M = m]$ for $m \geq c$ and $\Pr[M' = m]$ for $m < c$. So the sum is at most $\Pr[M \geq c] + \Pr[M' < c]$. The means are $\frac k2$ and $\frac{k + J}{2}$, both at the distance $\frac J4$ from $c$, and the variances are $\frac k4$ and $\frac{k + J}{4}$. By @thm:chebyshev-inequality the sum is at most
$$ \frac{k / 4}{J^2 / 16} + \frac{(k + J)/4}{J^2 / 16} = \frac{4 (2k + J)}{J^2} . $$

(b) The bound is $\frac{8k}{J^2} + \frac4J \leq \frac{8}{100} + \frac{4}{100}$, because $J^2 \geq 100 k$ and $J \geq 10 \sqrt{k} \geq 100$.

(c) The proof compares the probabilities $P_{k_0 + j}(m)$ and $P_{k_0}(m)$ for the typical numbers $m$, by @eq:pcpg-ratio. The exponent there contains $\frac{j^2}{k_0 p}$. It is bounded only if $j$ is at most a constant times $\sqrt{k_0}$. By Part (b) this is not a weakness of the estimate. For a much longer window the typical numbers of steps that are not idle for the two lengths are almost disjoint. So a letter that is popular after $k_0$ steps can be rare after $k_0 + j$ steps, as far as this comparison can tell.
:::

::: solution exr:pcpg-colour-gap
*Construction.* The graph $H$ has three vertices $T$, $F$, $B$, two vertices $x$ and $\neg x$ for each variable $x$, and six vertices for each clause. It has these edges.

- The triangle $T, F, B$, each edge $m$ times. These are $3m$ edges.
- For each variable $x$ the triangle $x, \neg x, B$, each edge as often as $x$ occurs in $\varphi$. The variables occur $3m$ times in total, so these are $9m$ edges.
- For the clause $\lambda_1 \vee \lambda_2 \vee \lambda_3$ two triangles $p, q, r$ and $p', q', r'$ and the edges $\lambda_1 p$, $\lambda_2 q$, $r p'$, $\lambda_3 q'$, $r' F$, $r' B$. These are $12$ edges for each clause.

Together there are $24m$ edges.

*A triangle as an OR.* Let the colours of $T, F, B$ be different, and call them by the same names. Let $\lambda_1, \lambda_2$ have colours in $\{T, F\}$, and let no edge of the first triangle and no edge to it from $\lambda_1$ and $\lambda_2$ be violated. If both have the colour $F$, then $p, q$ have the colours $T, B$, and $r$ has the colour $F$. If one of them has the colour $T$, then $r$ can have the colour $T$: $p$ and $q$ get $F$ and $B$, where the one next to a vertex with the colour $F$ gets $B$.

*Satisfiable formulas.* Colour the literals by their values. In each clause, give $r$ the value of $\lambda_1 \vee \lambda_2$ and $r'$ the value $T$. This is possible by the last paragraph. No edge is violated.

*The gap.* Take any assignment of colours, and let it violate $k$ edges. If $k \geq m$, nothing has to be shown, since $\varepsilon \leq 1$. Let $k < m$. Then the triangle $T, F, B$ has no violated edge, because each edge there counts $m$ times. Call a variable *spoiled* if its triangle has a violated edge. The other variables have one of the colours $T$ and $F$ at $x$ and the other one at $\neg x$. This gives them values. Spoiled variables get any values.

A clause without a spoiled variable and without a violated edge among its $12$ edges is satisfied. If all its literals had the colour $F$, then $r$ would have the colour $F$ and then $r'$ too, against the edge $r' F$. So each violated clause has a violated edge of its own or a spoiled variable. A spoiled variable that occurs in $o$ clauses costs at least $o$ violated edges. So at most $k$ clauses are violated, and $k \geq \varepsilon m$.

The unsat value of the constraint graph is at least $\frac{\varepsilon}{24}$ in this case. So it is $\mathrm{NP}$-hard to tell graphs with a $3$-colouring from graphs for which each assignment of three colours violates at least the part $\frac{\varepsilon}{24}$ of the edges, where parallel edges are counted.
:::

::: solution exr:pcpg-three-elements
Put $\chi_\alpha(x) = \omega^{\alpha \cdot x}$ and $\hat F(\alpha) = 3^{-k} \sum_x F(x) \overline{\chi_\alpha(x)}$. For $z \neq 0$ the sum $\sum_\alpha \chi_\alpha(z)$ is $0$, and for $z = 0$ it is $3^k$. So
$$ \sum_\alpha |\hat F(\alpha)|^2 = 3^{-2k} \sum_{x, y} F(x) \overline{F(y)} \sum_\alpha \chi_\alpha(y - x) = 3^{-k} \sum_x |F(x)|^2 = 1 , $$
and in the same way $F = \sum_\alpha \hat F(\alpha) \chi_\alpha$.

For $a \in \mathbb{F}_3$ the number $\frac13 (1 + \omega^a + \omega^{-a}) = \frac13 (1 + 2 \, \mathrm{Re} \, \omega^a)$ is $1$ for $a = 0$ and $0$ otherwise. Take $a = f(x) + f(y) - f(x + y)$ and the mean over $x$ and $y$. Inserting the sums for $F$ leaves only equal indices, as in @thm:pcpg-blr, and
$$ 1 - \delta = \frac13 \Bigl( 1 + 2 \, \mathrm{Re} \sum_\alpha \hat F(\alpha)^2 \, \overline{\hat F(\alpha)} \Bigr) = \frac13 \Bigl( 1 + 2 \sum_\alpha |\hat F(\alpha)|^2 \, \mathrm{Re} \, \hat F(\alpha) \Bigr) \leq \frac13 \Bigl( 1 + 2 \max_\alpha \mathrm{Re} \, \hat F(\alpha) \Bigr) . $$
Now take $a = f(x) - \alpha \cdot x$ and the mean over $x$. The part of the points at which $f$ agrees with $\alpha \cdot x$ is $\frac13 (1 + 2 \, \mathrm{Re} \, \hat F(\alpha))$. For the best $\alpha$ this is at least $1 - \delta$.
:::

::: solution exr:pcpg-long-code
The functions $\varphi \colon \{0, 1\}^k \to \mathbb{F}_2$ are the vectors of a space of dimension $2^k$, so the table $L$ has $N = 2^{2^k}$ bits. The test reads the eight bits $L(\varphi)$, $L(\psi)$, $L(\varphi + \psi)$, $L(\chi)$, $L(\chi + \varphi \psi)$, $L(\varphi + C)$, $L(\varphi + x_i)$ and $a_i$.

*Accepted words.* Let $C(a) = 1$ and $L(\varphi) = \varphi(a)$. Then all four equations hold, the third one because $C(a) = 1$.

*Words that are far.* Let $a$ be $\delta$-far from $C$, let $L$ be any table, and $\theta = \frac{1}{20}$. If $\mathrm{dist}(L) \geq \theta$, Test 1 rejects with probability at least $\theta$ by @thm:pcpg-blr. Otherwise $L$ has less than the distance $\theta$ from a linear function $\Lambda$. The linear functions on this space are $\Lambda(\varphi) = \sum_{w \in T} \varphi(w)$ for the subsets $T$ of $\{0, 1\}^k$.

- *$T$ has at least two elements.* Then $\Lambda(\varphi) \Lambda(\psi) + \Lambda(\varphi \psi)$ is the sum of $\varphi(w) \psi(w')$ over all $w \neq w'$ in $T$. This is a bilinear form that is not zero. As in the proof of @lem:pcpg-long-proof it is $1$ with probability at least $\frac14$. The values $L(\varphi)$, $L(\psi)$ are both those of $\Lambda$ with probability at least $1 - 2 \theta$, and $L(\chi + \varphi \psi) + L(\chi) = \Lambda(\varphi \psi)$ with probability at least $1 - 2\theta$ by @lem:pcpg-correct. So Test 2 rejects with probability at least $\frac14 - 4 \theta = \frac{1}{20}$.
- *$T$ is empty, or $T = \{w\}$ with $C(w) = 0$.* Then $\Lambda(C) = 0$, and by @lem:pcpg-correct Test 3 rejects with probability at least $1 - 2 \theta = \frac{9}{10}$.
- *$T = \{w\}$ with $C(w) = 1$.* Then $\Lambda(x_i) = w_i$, and $a_i \neq w_i$ for at least the part $\delta$ of all $i$. For each such $i$ Test 4 rejects with probability at least $\frac{9}{10}$, so in total with probability at least $\frac{9}{10} \delta$.

If $C$ accepts no word, the last case does not occur. In all cases the probability is at least $\frac{\delta}{20}$. The added proof has $2^{2^k}$ bits. It does not depend on the number of the gates.
:::
