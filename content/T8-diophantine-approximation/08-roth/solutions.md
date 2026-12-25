---
title: Solutions
---

## Check yourself

::: answer chk:drot-opening
1. The error is $\frac{29}{23} - \sqrt[3]2 = 9.485\cdot10^{-4}$, and $\log(1/(9.485\cdot10^{-4}))/\log23 = 2.22$ (the more exact value is $2.2199\ldots$). Here $a_4 = 1$ and $q_3 = 23$, so the bound $2 + \log a_4/\log q_3$ is $2$. The exponent is a little larger, because the error is $1/(tq_3^2)$ with $a_4 < t < a_4 + 2$, and $\log t$ is not small compared with $\log23$.
2. The primitive minimal polynomial of $\frac{\sqrt2}3$ is $9x^2 - 2$, so $a = 9$. Then $a\alpha = 3\sqrt2$, with the minimal polynomial $x^2 - 18$.
3. Yes: there are only finitely many. If $q^{\varepsilon/2} \geq 10$, then $10q^{-2-\varepsilon} \leq q^{-2-\varepsilon/2}$, and the theorem with $\frac\varepsilon2$ applies. For each of the remaining $q$ there are finitely many $p$.
:::

::: answer chk:drot-index
1. The value at $(1, 1, 1)$ is $0$, and $\partial_{(1,0,0)}$ gives $x_2x_3$ with the value $1$. So the index is $1$.
2. At least $\frac m2 - \frac1{d_1}$, by rule 3 of @prop:drot-index-rules.
3. Take $P = (x_1 - \beta_1)^{d_1}\cdots(x_m - \beta_m)^{d_m}$. It has one nonzero Taylor coefficient at $\beta$, of the weight $1 + \dots + 1 = m$.
:::

::: answer chk:drot-counting
1. There are $1 + 2 + 3 + 4 = 10$ points among $25$. The condition is $\frac{i_1}4 + \frac{i_2}4 \leq \frac34 = 1 - 2\varepsilon$, so $\varepsilon = \frac18$. The bound is $e^{-4/64}\cdot25 = e^{-1/16}\cdot25 \approx 23.5$.
2. We need $m \geq 50\log6 = 89.58\ldots$, so $m \geq 90$.
3. It replaces the sum of the $e^{ty_i}$ by that of the $\cosh(ty_i)$. The terms of odd order cancel, and the bound is quadratic in $t$ for small $t$. Without this the exponent would have a term linear in $t$.
:::

::: answer chk:drot-polynomial
1. From $\alpha^3 = 2$ we get $\alpha^4 = 2\alpha$ and $\alpha^5 = 2\alpha^2$. The largest coefficient is $2$. As $H(f) = 2$, the bound of @eq:drot-powers is $3^4 = 81$ and $3^5 = 243$.
2. For $\sqrt[3]2$ we have $f = x^3 - 2$, $H(f) = 2$ and $c = 12$. For $\frac{1+\sqrt5}2$ we have $f = x^2 - x - 1$, $H(f) = 1$ and $c = 8$.
3. Both factors vanish at the point, and each has a nonzero first derivative there. So each has the index $\frac12$, and the product has the index $1$ by rule 2. Directly: $(x - y)(xy - 2) = x^2y - xy^2 - 2x + 2y$, and $\partial_{(2,0)}$ gives $y$ with the value $\sqrt2 \neq 0$, of the weight $\frac22 = 1$.
:::

::: answer chk:drot-small-value
1. The polynomial $f$ is irreducible of degree $n \geq 2$, so it has no rational root. The proof says that $q^nf(p/q)$ is a nonzero integer, so $\lvert f(p/q)\rvert \geq q^{-n}$. This is the lower bound of Liouville's proof.
2. Here $q_1^{d_1} = 10^{12}$ and $q_1^{(1+\eta)d_1} = 10^{14}$. So $12 \leq 4d_2 \leq 14$ and $12 \leq 12d_3 \leq 14$. The solutions are $d_2 = 3$ and $d_3 = 1$.
3. It is $\frac12 - \frac1{12} - \frac13\bigl(\frac{13}{12}\bigr)^2 = \frac{180 - 169}{432} = \frac{11}{432}$.
:::

::: answer chk:drot-lemma
1. Take $J_1 = (0, 0)$, $J_2 = (1, 0)$ and $J_3 = (0, 1)$. The rows are $(1, x, x^2 + y)$, $(0, 1, 2x)$ and $(0, 0, 1)$, and the determinant is $1$.
2. We have $P = (x_1 + 2) + (x_1 + 2)x_2$, so $P_0 = P_1 = x_1 + 2$. Hence $l = 1$, $\varphi_1 = x_1 + 2$ and $\psi_1 = 1 + x_2$.
3. Hypothesis 1 allows $\omega \leq 10^{-2}$. For $\omega = \frac1{100}$ the bound is $10\,\omega^{1/2} = 1$.
:::

::: answer chk:drot-proof
1. We need $m > 144\log4 = 199.62\ldots$, so $m = 200$ is the least choice.
2. Hypothesis 1 of @prop:drot-index-at-fractions needs $\lvert\alpha - p_h/q_h\rvert < q_h^{-2-\varepsilon}$ for every $h$. An integer that is not the denominator of a solution gives no such fraction.
3. Step 5: it takes $m$ solutions with step 4 together, and each must be far beyond the one before.
:::

::: answer chk:drot-places
1. Roth's theorem is the case $S = T = \emptyset$ and $\mu = \nu = 1$. For denominators $10^n$ take $S = \emptyset$, $T = \{2, 5\}$, $\mu = 1$ and $\nu = 0$. The exponent is $1 + \varepsilon$.
2. We have $e^{-16.3} \approx 8.3\cdot10^{-8}$, and $\lVert(3/2)^{163}\rVert \approx 0.0045$ is much larger.
3. For $c > 2$. The error of the partial sum with the denominator $q$ is about $q^{-c}$, and Roth's theorem needs an exponent above $2$.
:::

::: answer chk:drot-beyond
1. It is $a_{35} = 534$. The estimate is $2 + \log534/\log q_{34} = 2.1627\ldots$
2. For a convergent $\lvert\alpha - p_n/q_n\rvert > 1/((a_{n+1} + 2)q_n^2)$. If $a_{n+1} \leq (\log q_n)^3$, the right side is at least $1/(((\log q_n)^3 + 2)q_n^2)$. So every $k > 3$ works for all large $n$.
3. Its continued fraction does not end: each $a_{n+1} = \lfloor q_n^{1/10}\rfloor$ is at least $1$.
:::

## Exercises

::: solution exr:drot-quadratic
Let $f = ax^2 + bx + e \in \mathbb{Z}[x]$ be the primitive minimal polynomial of $\alpha$ with $a \geq 1$, and let $\alpha'$ be the other root. Let $p/q$ be a fraction with $q \geq 1$.

If $\lvert\alpha - p/q\rvert \geq 1$, then $\lvert\alpha - p/q\rvert \geq 1/q^2$. Otherwise $\lvert p/q - \alpha'\rvert < 1 + \lvert\alpha - \alpha'\rvert$. The number $q^2f(p/q) = ap^2 + bpq + eq^2$ is an integer, and it is not $0$, since $f$ has no rational root. Hence
$$ \frac1{q^2} \leq \Bigl\lvert f\Bigl(\frac pq\Bigr)\Bigr\rvert = a\,\Bigl\lvert\frac pq - \alpha\Bigr\rvert\,\Bigl\lvert\frac pq - \alpha'\Bigr\rvert \leq a\,(1 + \lvert\alpha - \alpha'\rvert)\,\Bigl\lvert\frac pq - \alpha\Bigr\rvert . $$
In both cases $\lvert\alpha - p/q\rvert > c/q^2$ with $c = \frac1{2a(1 + \lvert\alpha - \alpha'\rvert)}$.

Now let $p/q$ satisfy @eq:drot-roth. Then $c/q^2 < q^{-2-\varepsilon}$, so $q^\varepsilon < 1/c$ and $q < c^{-1/\varepsilon}$. For each of these finitely many $q$ there are finitely many $p$. This bound for $q$ is effective.
:::

::: solution exr:drot-index-example
With $u = x - 1$ and $v = y - 1$ the polynomial is the single monomial $u^2v$. So the only nonzero Taylor coefficient at $(1, 1)$ belongs to $J = (2, 1)$, and the index is $\frac2{d_1} + \frac1{d_2}$. This is $1 + 1 = 2$ for $d = (2, 1)$, $2 + 1 = 3$ for $d = (1, 1)$ and $\frac23 + \frac13 = 1$ for $d = (3, 3)$.
:::

::: solution exr:drot-three-power
For $K \geq 0$ let $q_K = 2^{3^K}$ and $p_K = \sum_{k\leq K}2^{3^K - 3^k}$. Then
$$ q_K^{-3} = 2^{-3^{K+1}} < \xi - \frac{p_K}{q_K} = \sum_{k>K}2^{-3^k} < 2\cdot2^{-3^{K+1}} = 2q_K^{-3} . $$

*Transcendental.* The binary digits of $\xi$ have ones exactly at the places $3^k$, and the distances between them grow. So the expansion is not periodic from some place on, and $\xi$ is irrational. For $q_K \geq 4$ we have $2q_K^{-3} \leq q_K^{-5/2}$. So infinitely many different fractions $p_K/q_K$ satisfy @eq:drot-roth with $\varepsilon = \frac12$. By @thm:drot-roth the number $\xi$ is not algebraic.

*Not a Liouville number.* Let $r/s$ be a fraction with $s \geq 2$. We show that $\lvert\xi - r/s\rvert \geq \frac1{16s^3}$. Let $K \geq 0$ be the least integer with $q_K^2 \geq 4s$. As $q_0^2 = 4 < 4s$, we have $K \geq 1$, and $q_{K-1}^2 < 4s$. So $q_K = q_{K-1}^3 < (4s)^{3/2} = 8s^{3/2}$.

If $r/s \neq p_K/q_K$, then $\lvert r/s - p_K/q_K\rvert \geq 1/(sq_K)$, and $2q_K^{-3} \leq \frac1{2sq_K}$ by the choice of $K$. So
$$ \Bigl\lvert\xi - \frac rs\Bigr\rvert \geq \frac1{sq_K} - \frac2{q_K^3} \geq \frac1{2sq_K} > \frac1{16s^{5/2}} . $$
If $r/s = p_K/q_K$, we use that $p_K$ is odd, because only its last term $2^0$ is odd. So $p_K/q_K$ is in lowest terms, $s \geq q_K$, and $\lvert\xi - r/s\rvert > q_K^{-3} \geq s^{-3}$.

A Liouville number has for each $n$ a fraction with $s \geq 2$ and $\lvert\xi - r/s\rvert < s^{-n}$. For $n = 7$ this would give $s^4 < 16$, which is false for $s \geq 2$. So $\xi$ is not a Liouville number, and Liouville's theorem does not show that it is transcendental.
:::

::: solution exr:drot-epsilon-zero
For $\varepsilon = 0$ the inequality is $\lvert\alpha - p/q\rvert < 1/q^2$. By @prop:cfr-dirichlet every irrational number has infinitely many fractions with this property. So the theorem with $\varepsilon = 0$ is false for every algebraic irrational $\alpha$.
:::

::: solution exr:drot-thue-equation
Let $\beta = \sqrt[4]2$. The polynomial $x^4 - 2$ is irreducible by Eisenstein's criterion for the prime $2$, so $\beta$ is an algebraic number of degree $4$.

If $y = 0$, then $x^4 = x$, so $x = 0$ or $x = 1$. Now let $(x, y)$ be a solution with $y \neq 0$, and let $q = \lvert y\rvert$ and $t = x/y$.

*First $\lvert x\rvert < 2q$.* If $\lvert x\rvert \geq 2q$, then $2y^4 \leq \frac18x^4$ and $\lvert y\rvert \leq \frac12\lvert x\rvert$. So $\frac78x^4 \leq \lvert x + y\rvert \leq \frac32\lvert x\rvert$, and $\lvert x\rvert^3 \leq \frac{12}7$. This gives $\lvert x\rvert \leq 1$, against $\lvert x\rvert \geq 2$.

*Then $t$ is near $\beta$ or $-\beta$.* Division by $y^4$ gives $\lvert t^4 - 2\rvert = \lvert x + y\rvert/q^4 < 3/q^3$. We have $t^4 - 2 = (t^2 + \sqrt2)(t - \beta)(t + \beta)$. The first factor is at least $\sqrt2$, and the larger one of $\lvert t - \beta\rvert$ and $\lvert t + \beta\rvert$ is at least $\beta$. So the smaller one is less than $\frac3{\sqrt2\,\beta\,q^3} < \frac2{q^3}$. Hence one of the fractions $x/y$ and $-x/y$, written as $p/q$, satisfies
$$ \Bigl\lvert\beta - \frac pq\Bigr\rvert < \frac2{q^3} \leq \frac1{q^{5/2}} \qquad\text{for } q \geq 4 . $$
By @thm:drot-roth with $\varepsilon = \frac12$ only finitely many pairs $(p, q)$ with $q \geq 4$ satisfy this, and each comes from finitely many $(x, y)$. For $q < 4$ we have $\lvert x\rvert < 2q$, so these solutions are finitely many too.

The proof gives no bound for $\lvert y\rvert$. A search with $\lvert x\rvert, \lvert y\rvert \leq 400$ finds only $(0, 0)$ and $(1, 0)$.
:::

::: solution exr:drot-almost-all
Khinchin's theorem says: let $\psi$ be a positive function on the positive integers that does not increase. Then $\lvert\alpha - p/q\rvert < \psi(q)/q$ has infinitely many solutions for almost every $\alpha$ if $\sum\psi(q)$ diverges, and only finitely many for almost every $\alpha$ if it converges.

Take first $\psi(q) = \frac1{q\log q}$ for $q \geq 2$ and $\psi(1) = \psi(2)$. It decreases, and $\sum\psi(q)$ diverges by the integral test, since $\int\frac{dt}{t\log t} = \log\log t$. So for almost every $\alpha$ infinitely many pairs $(p, q)$ satisfy $\lvert\alpha - p/q\rvert < 1/(q^2\log q)$. If $\alpha$ is irrational, then only finitely many pairs give the same fraction, since the right side goes to $0$. So infinitely many fractions satisfy it.

Now take $\psi(q) = \frac1{q(\log q)^{1+\varepsilon}}$ for $q \geq 2$ and $\psi(1) = \psi(2)$. The series converges, since $\int\frac{dt}{t(\log t)^{1+\varepsilon}} = -\frac1{\varepsilon(\log t)^\varepsilon}$ is bounded for $t \geq 2$. So for almost every $\alpha$ there are only finitely many solutions. For the union over all $\varepsilon > 0$ take $\varepsilon = 1, \frac12, \frac13, \dots$: a countable union of sets of measure $0$ has measure $0$.
:::

::: solution exr:drot-count-one
Let $x = (\frac12 - \varepsilon)d \geq 0$. The integers $i$ with $0 \leq i \leq x$ are $0, 1, \dots, \lfloor x\rfloor$, so there are $\lfloor x\rfloor + 1 \leq x + 1$ of them. We claim that $x + 1 \leq (1 - 2\varepsilon^2)(d + 1)$. The difference is
$$ (1 - 2\varepsilon^2)(d + 1) - \Bigl(\frac12 - \varepsilon\Bigr)d - 1 = d\Bigl(\frac12 + \varepsilon - 2\varepsilon^2\Bigr) - 2\varepsilon^2 . $$
The bracket is $\frac12 + \varepsilon(1 - 2\varepsilon) \geq 0$, and $d \geq 1$. So the difference is at least $\frac12 + \varepsilon - 4\varepsilon^2 = \frac12(1 - 2\varepsilon)(1 + 4\varepsilon) \geq 0$. With $1 - u \leq e^{-u}$ for $u = 2\varepsilon^2$ the number is at most $e^{-2\varepsilon^2}(d + 1)$.

The Lean proof follows the same steps. The filtered set is a subset of the numbers below $\lfloor x\rfloor + 1$.

```lean
import Mathlib.Analysis.SpecialFunctions.Exp

example (d : ℕ) (hd : 1 ≤ d) (ε : ℝ) (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 2) :
    (((Finset.range (d + 1)).filter (fun i : ℕ => (i : ℝ) ≤ (1 / 2 - ε) * d)).card : ℝ)
      ≤ Real.exp (-2 * ε ^ 2) * (d + 1) := by
  have hd' : (1 : ℝ) ≤ d := by exact_mod_cast hd
  have hx : 0 ≤ (1 / 2 - ε) * (d : ℝ) :=
    mul_nonneg (by linarith) (by linarith)
  have hsub : (Finset.range (d + 1)).filter (fun i : ℕ => (i : ℝ) ≤ (1 / 2 - ε) * d)
      ⊆ Finset.range (⌊(1 / 2 - ε) * (d : ℝ)⌋₊ + 1) := by
    intro i hi
    have h := (Finset.mem_filter.mp hi).2
    exact Finset.mem_range.mpr (Nat.lt_succ_of_le (Nat.le_floor h))
  have hcard := Finset.card_le_card hsub
  rw [Finset.card_range] at hcard
  have hcard' : (((Finset.range (d + 1)).filter
      (fun i : ℕ => (i : ℝ) ≤ (1 / 2 - ε) * d)).card : ℝ)
      ≤ (⌊(1 / 2 - ε) * (d : ℝ)⌋₊ : ℝ) + 1 := by exact_mod_cast hcard
  have hfloor := Nat.floor_le hx
  have hexp := Real.add_one_le_exp (-2 * ε ^ 2)
  have hb : 0 ≤ 1 / 2 + ε - 2 * ε ^ 2 := by nlinarith
  have hc : 0 ≤ 1 / 2 + ε - 4 * ε ^ 2 := by nlinarith
  have hkey : (1 / 2 - ε) * (d : ℝ) + 1 ≤ (-2 * ε ^ 2 + 1) * (d + 1) := by
    nlinarith [mul_nonneg hb (sub_nonneg.mpr hd')]
  have hmul := mul_le_mul_of_nonneg_right hexp (by linarith : (0 : ℝ) ≤ (d : ℝ) + 1)
  linarith
```
:::

::: solution exr:drot-chebyshev
Let $w(I) = \sum_hi_h/d_h$ and $u_h(I) = i_h/d_h - \frac12$, so $w - \frac m2 = \sum_hu_h$. We bound $\sum_{I\in B}(w(I) - \frac m2)^2$. For $h \neq h'$ the sum of $u_hu_{h'}$ over the box contains the factor $\sum_{i=0}^{d_h}(\frac i{d_h} - \frac12) = 0$. So only the squares remain. With $d = d_h$,
$$ \frac1{d+1}\sum_{i=0}^d\Bigl(\frac id - \frac12\Bigr)^2 = \frac{2d + 1}{6d} - \frac14 = \frac{d + 2}{12d} \leq \frac14 . $$
Hence $\sum_{I\in B}(w(I) - \frac m2)^2 \leq \frac m4N$. Each point with $w(I) \leq \frac m2 - \varepsilon m$ contributes at least $\varepsilon^2m^2$ to this sum. So there are at most $\frac{m}{4\varepsilon^2m^2}N = \frac N{4\varepsilon^2m}$ of them.

This is enough for Roth's theorem. The lemma is used only in @prop:drot-polynomial, where the number $M$ of equations must be at most $\frac N2$. Now $M \leq \frac{nN}{4\varepsilon^2m}$, which is at most $\frac N2$ if $m \geq \frac n{2\varepsilon^2}$. This condition replaces @eq:drot-m. The rest of the proof uses only that $m$ is fixed from $\varepsilon$ and $\alpha$ before the fractions. For large $n$ this $m$ is larger than the one with $\log(2n)$, so the constants of Roth's lemma are worse.
:::

::: solution exr:drot-expansion
Write $P = \sum_Ip_Ix^I$ over the box. By @eq:drot-divided-monomial
$$ \partial_JP(r) = \sum_{I\geq J}p_I\binom IJ\prod_h\Bigl(\frac{p_h}{q_h}\Bigr)^{i_h - j_h} . $$
Since $0 \leq i_h - j_h \leq d_h$, each product becomes an integer after multiplication by $q_1^{d_1}\cdots q_m^{d_m}$. So $q_1^{d_1}\cdots q_m^{d_m}\partial_JP(r)$ is an integer.

For the bound, $\lvert r_h\rvert^{i_h-j_h} \leq \max(1, \lvert r_h\rvert)^{d_h}$ and $\lvert p_I\rvert \leq H(P)$. So $\lvert\partial_JP(r)\rvert$ is at most $H(P)\prod_h\max(1, \lvert r_h\rvert)^{d_h}$ times
$$ \sum_{I\in B}\binom IJ = \prod_{h=1}^m\,\sum_{i=0}^{d_h}\binom i{j_h} = \prod_{h=1}^m\binom{d_h+1}{j_h+1} \leq 2^{d_1+\dots+d_m} . $$
The second equality is the sum along a diagonal of Pascal's triangle. The inequality holds because $\binom{d+1}{j+1} = \binom dj + \binom d{j+1}$ is a sum of two different entries of row $d$, whose sum is $2^d$.

This is better than the bound $2^D\cdot2^DH(P)$ that the proof of @prop:drot-index-at-fractions uses, but the difference does not matter there.
:::

::: solution exr:drot-derivative-index
For $P = x^2 + y$ and $d = (2, 2)$ the weights of the two terms are $1$ and $\frac12$, so $\operatorname{ind}P = \frac12$. Let $J = (1, 0)$. Then $\partial_JP = 2x$ has the index $\frac12$, but rule 3 gives only $\frac12 - \frac12 = 0$. The derivative has removed the term $y$ of the smallest weight.

In one variable let $P = (x - \beta)^kR$ with $R(\beta) \neq 0$ and $k \geq j$. So $P = \sum_{i\geq k}a_i(x - \beta)^i$ with $a_k \neq 0$, and
$$ \partial_jP = \sum_{i\geq k}\binom ija_i(x - \beta)^{i-j} . $$
The coefficient of the lowest term is $\binom kja_k$. It is not $0$, because $k \geq j$ and the characteristic is $0$. So the index is $\frac{k-j}d = \operatorname{ind}P - \frac jd$.
:::

::: solution exr:drot-wronskian-three
Take $J_1 = (0, 0)$, $J_2 = (1, 0)$ and $J_3 = (0, 1)$. For $x$, $y$ and $xy$ the rows are $(x, y, xy)$, $(1, 0, y)$ and $(0, 1, x)$, and
$$ \det = x(0\cdot x - y\cdot1) - y(1\cdot x - y\cdot0) + xy(1\cdot1 - 0\cdot0) = -xy - xy + xy = -xy \neq 0 . $$
For the second triple $(x + y) + (x - y) - 2x = 0$, so the polynomials are linearly dependent over $\mathbb{Q}$. By the first part of the proof of @lem:drot-wronskian every generalized Wronskian is $0$.
:::

::: solution exr:drot-char-p
Let $K$ have characteristic $p$, and take $k = 1$, $\varphi_1 = 1$ and $\varphi_2 = x^p$. They are linearly independent over $K$. A generalized Wronskian has $J_1 = 0$ and $J_2 \in \{0, 1\}$. For $J_2 = 0$ the two rows are equal, so the determinant is $0$. For $J_2 = 1$ the second row is $(0, px^{p-1}) = (0, 0)$, and the determinant is $0$ too. So all generalized Wronskians are $0$, although the polynomials are independent.

The proof breaks at step 1. The chain does not grow from $W_0$ to $W_1$, but it grows again at $W_p$, since $\partial^{(p)}x^p = 1$. There the factor $j'_h + 1 = p$ is $0$ in $K$.
:::

::: solution exr:drot-lemma-one
The polynomial $qx - p$ is primitive, since $\gcd(p, q) = 1$. By Gauss's lemma (@thm:pring-gauss-lemma) its power $(qx - p)^k$ is primitive. So it divides $P$ in $\mathbb{Z}[x]$ (@lem:pring-divides-primitive), and $P = (qx - p)^kR$ with $R \in \mathbb{Z}[x]$, $R \neq 0$. The leading coefficient of $P$ is $q^k$ times that of $R$. So $q^k \leq H(P)$.

This is Roth's lemma for $m = 1$. Let $P$ have degree at most $d_1$, $H(P) \leq q_1^{\omega d_1}$ and a zero of order $k$ at $p_1/q_1$ with $q_1 > 1$. Then $q_1^k \leq q_1^{\omega d_1}$, so $k \leq \omega d_1$, and the index $k/d_1$ is at most $\omega$.

Now let $P = (qx - p)^k$ with $0 \leq p \leq q$. The coefficient of $x^i$ has the absolute value $\binom kiq^ip^{k-i}$. The sum of these numbers is $(q + p)^k \leq (2q)^k$, so $H(P) \leq (2q)^k$, and $i = k$ gives $H(P) \geq q^k$.
:::

::: solution exr:drot-ten-power
Let $n_k = \lfloor2.5^k\rfloor$ and $\xi = \sum_{k\geq1}10^{-n_k}$. The numbers $n_k$ increase strictly, and $n_{k+1} - n_k \to \infty$. The decimal digits of $\xi$ are ones at the places $n_k$ and zeros elsewhere, so they are not periodic from some place on, and $\xi$ is irrational.

Let $q = 10^{n_K}$ and $p = q\sum_{k\leq K}10^{-n_k}$. Then $n_{K+1} > 2.5^{K+1} - 1 \geq 2.5\,n_K - 1$, and
$$ 0 < \xi - \frac pq < 2\cdot10^{-n_{K+1}} < 20\,q^{-5/2} \leq q^{-9/4} \qquad\text{once } q^{1/4} \geq 20 . $$
These are infinitely many different fractions. So $\xi$ is transcendental by @thm:drot-roth with $\varepsilon = \frac14$.

For $1.5$ in place of $2.5$ the error is at least $10^{-n_{K+1}} \geq 10^{-1.5(n_K+1)} = 10^{-1.5}q^{-1.5}$. For large $q$ this is more than $q^{-2}$, so these fractions do not satisfy @eq:drot-roth. The sum is transcendental all the same, by Ridout's theorem with $T = \{2, 5\}$, as in the proof of @cor:drot-lacunary.
:::

::: solution exr:drot-tower
Let $\delta = \varepsilon/4$. By @thm:dcfr-exponent and $\mu(\alpha) = 2$ we have $a_{n+1} \leq q_n^\delta$ for all large $n$. As $q_{n-1} \leq q_n$ and $q_n^\delta \geq 1$,
$$ q_{n+1} = a_{n+1}q_n + q_{n-1} \leq (a_{n+1} + 1)q_n \leq 2q_n^{1+\delta} \leq q_n^{1+2\delta} \qquad\text{once } q_n^\delta \geq 2 . $$
Let this hold for all $n \geq n_0$, with $q_{n_0} > e$. By induction $\log q_n \leq (1 + 2\delta)^{n-n_0}\log q_{n_0}$. Hence
$$ \log\log q_n \leq (n - n_0)\log(1 + 2\delta) + \log\log q_{n_0} \leq 2\delta n + \log\log q_{n_0} . $$
Since $2\delta = \frac\varepsilon2$, the right side is at most $\varepsilon n$ for $n \geq \frac2\varepsilon\log\log q_{n_0}$.
:::

::: solution exr:drot-decreasing-degrees
Let $0 < \omega < \frac1{100}$, let $p/q$ be a fraction in lowest terms with $q \geq 64^{1/\omega}$, and let $p_1/q_1 = p_2/q_2 = p/q$. Let $d_1 = d_2 = d$ and $P = (x_1 - x_2)^d$. We check the hypotheses of @thm:drot-roth-lemma for $m = 2$.

- Hypothesis 1 is $0 < \omega \leq 10^{-2}$, which holds.
- Hypothesis 3 holds: $q_2^{d_2} = q_1^{d_1}$ and $q^\omega \geq 64$.
- Hypothesis 4 holds: $H(P) = \max_i\binom di \leq 2^d \leq 64^d \leq q^{\omega d}$.

Hypothesis 2 is false, since $d_2 = d_1 > \omega d_1$. With $u = x_1 - \frac pq$ and $v = x_2 - \frac pq$ we have $P = (u - v)^d$. Every term $u^iv^{d-i}$ has the weight $\frac id + \frac{d-i}d = 1$. So the index of $P$ at $(\frac pq, \frac pq)$ is $1$. But the conclusion of the lemma would be $\operatorname{ind}P \leq 10\sqrt\omega < 1$. So the lemma is false without hypothesis 2.
:::

::: hint exr:drot-window
For two solutions $q < q'$ use @lem:dsie-gap with $\tau = 2 + \varepsilon$.
:::

::: solution exr:drot-window
*One window.* Let $Q \geq 4^{1/\varepsilon}$, and let $p/q \neq p'/q'$ be two solutions in lowest terms with $Q \leq q \leq q'$. By @lem:dsie-gap with $\tau = 2 + \varepsilon$,
$$ q' > \tfrac12q^{1+\varepsilon} \geq q^{1+\varepsilon/2} , $$
because $q^{\varepsilon/2} \geq Q^{\varepsilon/2} \geq 2$. So different solutions have different denominators. Let $q^{(1)} < \dots < q^{(s)}$ be the denominators in $[Q, Q^k]$, with $s \geq 1$. Then $q^{(s)} \geq Q^{(1+\varepsilon/2)^{s-1}}$, and $q^{(s)} \leq Q^k$ gives $(1 + \frac\varepsilon2)^{s-1} \leq k$. So $s \leq 1 + \log k/\log(1 + \frac\varepsilon2)$.

*The number of windows.* Let $\alpha$ be an algebraic integer of degree $n$, and make the choices 1 to 3 of Section 8.7. Let $B$ be the least integer with $B^\eta \geq C_1$ and $B^\omega \geq c^2$. We consider the solutions in lowest terms with $q \geq B$. If there are any, let $p_1/q_1$ be one with the least denominator. If $p_h/q_h$ is chosen and there is a solution with $q > q_h^{2/\omega}$, let $p_{h+1}/q_{h+1}$ be such a solution with the least denominator.

This process stops with some $p_s/q_s$ where $s \leq m - 1$. If not, we get $p_1/q_1, \dots, p_m/q_m$ as in steps 4 and 5, and with the degrees of step 6 the proof of @thm:drot-roth gives a contradiction. Now let $p/q$ be any solution in lowest terms with $q \geq B$. Then $q \geq q_1$. Let $h$ be the largest index with $q_h \leq q$. If $q > q_h^{2/\omega}$, then $p_{h+1}/q_{h+1}$ exists and $q_{h+1} \leq q$, against the choice of $h$. So $q$ lies in the window $[q_h, q_h^{2/\omega}]$, and there are at most $m - 1$ windows.

*Together.* If also $B \geq 4^{1/\varepsilon}$, then the number of the solutions with $q \geq B$ is at most
$$ (m - 1)\Bigl(1 + \frac{\log(2/\omega)}{\log(1 + \varepsilon/2)}\Bigr) . $$
All numbers here can be computed from $\varepsilon$ and $f$, and there are finitely many $q < B$, with at most two $p$ for each. This proves @thm:drot-davenport-roth for algebraic integers. We still do not know where the windows are.
:::

::: solution exr:drot-cube-root-compute
Start with $f_0 = x^3 - 2$. In each step $a$ is the integer part of the root above $1$, and the next polynomial is $-x^3f(a + 1/x)$. For a cubic polynomial with a positive leading coefficient and one real root above $1$, $a$ is the last integer with $f(a) < 0$.

- $f_0(1) = -1$ and $f_0(2) = 6$, so $a_0 = 1$. From $f_0(1 + y) = y^3 + 3y^2 + 3y - 1$ we get $f_1 = x^3 - 3x^2 - 3x - 1$.
- $f_1(3) = -10$ and $f_1(4) = 3$, so $a_1 = 3$. From $f_1(3 + y) = y^3 + 6y^2 + 6y - 10$ we get $f_2 = 10x^3 - 6x^2 - 6x - 1$.
- $f_2(1) = -3$ and $f_2(2) = 43$, so $a_2 = 1$. From $f_2(1 + y) = 10y^3 + 24y^2 + 12y - 3$ we get $f_3 = 3x^3 - 12x^2 - 24x - 10$.

The next step has $f_3(5) = -55$ and $f_3(6) = 62$, so $a_3 = 5$. The program gives the $40$ quotients
$$ \begin{aligned} [1;\ &3, 1, 5, 1, 1, 4, 1, 1, 8, 1, 14, 1, 10, 2, 1, 4, 12, 2, 3, 2, \\ &1, 3, 4, 1, 1, 2, 14, 3, 12, 1, 15, 3, 1, 4, 534, 1, 1, 5, 1, \dots] . \end{aligned} $$

By @thm:dcfr-exponent the exponent of $p_n/q_n$ is close to $2 + \log a_{n+1}/\log q_n$ if $a_{n+1}$ is large. For $q_2 = 4$ and $a_3 = 5$ this is $3.16$, and the true exponent is $3.33$. For $q_{12} = 76504$ and $a_{13} = 10$ it is $2.2047\ldots$ against $2.2155\ldots$, and for $q_{34}$ and $a_{35} = 534$ both begin with $2.1627$. The number $\log a_{n+1}/\log q_n$ is above $0.3$ only for $n = 2$, $5$, $8$ and $10$ in this range. So the large quotients count less and less as $q_n$ grows, as Roth's theorem says for the limit.
:::
