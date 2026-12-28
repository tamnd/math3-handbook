---
title: Solutions
---

## Check yourself

::: answer chk:dmet-opening
1. $W(\psi) = (0, 1)$. Let $0 < \xi < 1$. For all large primes $q$ the number $q\xi$ is no integer. Then the open interval from $q\xi - 1$ to $q\xi + 1$ contains two consecutive integers, and one of them is not divisible by $q$. For $\xi = 0$ the condition is $\lvert a\rvert < 1$, so $a = 0$, and $q = 1$ is the only solution.
2. No. For $q \geq 3$ the distance of $\frac12$ from a reduced fraction $\frac aq$ is at least $\frac1{2q}$. But $\frac1{q^2\log q} < \frac1{2q}$, since $q\log q \geq 3\log3 > 2$.
3. No. For $q = 2^k$ with $k \geq 1$ we have $\frac{\varphi(q)}q = \frac12$. So infinitely many terms are $\frac1{200}$, and the sum diverges.
:::

::: answer chk:dmet-zero-one
1. The density of $D_j$ at $x$ is a limit for intervals round $x$ whose lengths tend to $0$. The proof applies it to $[x - \ell_k, x + \ell_k]$ for infinitely many $k$.
2. Here $q = 6$ and $q' = 3$, so the class is $1$. The map $x \mapsto 2x + \frac12$ sends $\frac56$ to $\frac{13}6$, which is $\frac16$ on the circle.
3. It sends $\frac aq$ to $\frac a{q/p}$, a reduced fraction with another denominator. The value $\psi(q/p)$ has nothing to do with $\psi(q)$.
:::

::: answer chk:dmet-duffin-schaeffer
1. For $q = r$ the difference $k = 0$ occurs, for the $\varphi(q)$ pairs with $a = b$. Their intersections have the full measure $\frac{2\psi(q)\varphi(q)}q$, which is not bounded by a multiple of $\psi(q)^2$.
2. $S_Q = \frac Q2$ and $D_Q = \frac{Q^2}2$, so the lemma gives $\operatorname{leb}(E) \geq \frac12$. This is the exact value.
3. Exactly for $c \leq \frac12$. We have $\frac{\varphi(q)}q = \frac12$ for the powers $q \geq 2$ of $2$. If the sum of $\psi$ diverges, the term $q = 1$ does not help a larger $c$.
:::

::: answer chk:dmet-koukoulopoulos-maynard
1. The convergent half, @prop:dmet-convergence. For the divergent half the chapter has only the case of @thm:dmet-duffin-schaeffer.
2. No. For these $q$ the quotient $\frac{\varphi(q)}q = \prod_{i\leq j}(1 - \frac1{p_i})$ tends to $0$. So the mean of the quotients of the first $J$ such $q$ tends to $0$, and @eq:dmet-average fails for each $c > 0$.
3. Let $\psi_1 = \frac12$ at these infinitely many $q$ and $\psi_1 = 0$ elsewhere. Then $\sum\psi_1(q) = \infty$, and @eq:dmet-average holds with $c = \frac1{10}$. So $\operatorname{leb}(W(\psi_1)) = 1$ by @thm:dmet-duffin-schaeffer, and $W(\psi_1) \subseteq W(\psi)$.
:::

::: answer chk:dmet-jarnik
1. $\frac23$ and $\frac1{100}$.
2. For $\tau = 2$ we have $\rho_k = \frac1{4n_k^2} > g_k$ for each $n_k$, so the choice 1 is impossible: the intervals of one level need not have gaps.
3. The number $\rho_{k-1}$ is fixed before $n_k$, and $\log\frac1{\rho_k} = \tau\log(2n_k)$ tends to infinity with $n_k$.
:::

::: answer chk:dmet-schmidt-game
1. Yes. It contains $\mathrm{Bad}$, and a strategy that reaches $\mathrm{Bad}$ reaches each larger set.
2. No. Let the interval of Bob have the center $\frac12$ and the radius $\rho$. The center of the answer of Alice has a distance of at most $(1 - \alpha)\rho < \alpha\rho$ from $\frac12$. If $\beta \leq \frac{2\alpha-1}\alpha$, then Bob can choose the center $\frac12$ again, because $(1 - \alpha)\rho + \alpha\beta\rho \leq \alpha\rho$. So he reaches $\xi = \frac12$.
3. It gives $\gamma > 0$ for every $\beta$. For $\alpha > \frac12$ the number $\gamma$ is not positive if $\beta$ is small.
:::

::: answer chk:dmet-groshev
1. For $\tau \leq \frac mn$, because $\sum_rr^{m-1-\tau n}$ diverges exactly for these $\tau$.
2. With the first coordinate $x$ of the row the sets are $\lVert x\rVert < \frac18$ and $\lVert2x\rVert < \frac18$. Both have the measure $\frac14$. The second set consists of the $x$ with a distance less than $\frac1{16}$ from $0$ or from $\frac12$. The intersection has the measure $\frac18$, twice the product $\frac1{16}$.
3. In the divergent half. For $m = 1$ all $q$ are parallel, and $P = \{1\}$.
:::

::: answer chk:dmet-littlewood
1. If $\alpha$ is irrational, then $q\lVert q\alpha\rVert < 1$ for infinitely many $q$, so $q\lVert q\alpha\rVert^2 < \frac1q$. If $\alpha$ is rational, the product is $0$ for infinitely many $q$.
2. No. For infinitely many $q$ we have $\lVert q\sqrt2\rVert < \frac1q$, and this is less than $(\frac cq)^i$ if $q$ is large, because $i < 1$. And $\lVert q \cdot 0\rVert = 0$.
3. Almost every $\xi$ has only finitely many $q$ with $\lVert q\xi\rVert < q^{-1-\varepsilon}$. The error of the reduced form of $\frac pq$ is also less than its denominator to the power $-2 - \varepsilon$. So this is @prop:dmet-convergence for $\psi(q) = q^{-1-\varepsilon}$.
:::

::: answer chk:dmet-link-dynamics
1. $a_{k+1} \geq \log q_k$, because the error is less than $\frac1{a_{k+1}q_k^2}$.
2. A solution $\frac aq$ has an error less than $\frac1{100q^2}$, so it is a convergent $\frac{p_k}{q_k}$ by Legendre's theorem. It needs a prime $q_k$ and a partial quotient $a_{k+1} > 98$ at the same place $k$. The digits $a_1, \dots, a_k$ determine $q_k$, but no simple condition on them says that $q_k$ is a prime.
:::

## Exercises

::: solution exr:dmet-twelve
The fractions are $\frac1{12}, \frac5{12}, \frac7{12}, \frac{11}{12}$. By @eq:dmet-measure $\operatorname{leb}(A_{12}) = 2\psi(12)\frac4{12}$. This is $\frac16$ for $\psi(12) = \frac14$ and $\frac13$ for $\psi(12) = \frac12$.
:::

::: solution exr:dmet-square
Since $\frac{\varphi(q)}q \leq 1$, the sum in @prop:dmet-convergence is at most $\sum\frac1{q^2} < \infty$. The union has at most the measure $\sum_{q\geq10}\frac2{q^2} < 2\sum_{q\geq10}\frac1{q(q-1)} = \frac29$. Let $\xi = \frac br$ with $r \geq 1$. For a reduced fraction $\frac aq \neq \xi$ the distance is at least $\frac1{qr}$. This is larger than $\frac{\psi(q)}q = \frac1{q^3}$ for $q^2 > r$. So $\xi$ lies in $A_q$ for only finitely many $q$.
:::

::: solution exr:dmet-coprime
The map $(a, b) \mapsto ar - bq$ from $\mathbb{Z}/q \times \mathbb{Z}/r$ to $\mathbb{Z}/qr$ is a homomorphism. If $ar - bq \equiv 0$ modulo $qr$, then $q \mid a$ and $r \mid b$, so the map is injective, and by the number of elements bijective. A prime divisor of $q$ divides $ar - bq$ exactly if it divides $a$, and a prime divisor of $r$ exactly if it divides $b$. So $k$ is prime to $qr$ exactly if $a$ is prime to $q$ and $b$ is prime to $r$.

For $\psi = \frac12$ the set $A_4$ consists of the intervals from $\frac18$ to $\frac38$ and from $\frac58$ to $\frac78$. The set $A_5$ fills the interval from $\frac1{10}$ to $\frac9{10}$ up to three points. So the intersection has the measure $\operatorname{leb}(A_4) = \frac12$. The product is $\frac12 \cdot \frac45 = \frac25$.
:::

::: solution exr:dmet-vwa
If $\xi \in W(\tau)$ with $\tau > 2$, then $\xi \in W(2 + \frac1n)$ for some integer $n \geq 1$. For $\tau = 2 + \frac1n$ the sum in @prop:dmet-convergence is at most $\sum q^{1-\tau} = \sum q^{-1-1/n} < \infty$. So each $W(2 + \frac1n)$ has measure $0$, and so has the union of these countably many sets.
:::

::: solution exr:dmet-primes
For a prime $p$ we have $\frac12 \leq \frac{\varphi(p)}p = 1 - \frac1p \leq 1$, so each sum is at most twice the other. If $\sum_p\psi(p) = \infty$, then @eq:dmet-average holds with $c = \frac12$ for all $Q$. So $\operatorname{leb}(W(\psi)) = 1$ by @thm:dmet-duffin-schaeffer. If the sum converges, the measure is $0$ by @prop:dmet-convergence. The sum $\sum\frac1p$ diverges (T1, @prop:cheb-reciprocals), so the first measure is $1$. The sum $\sum p^{-1.1} \leq \sum_{n\geq1}n^{-1.1}$ converges, so the second is $0$.
:::

::: solution exr:dmet-block
Here $\psi(q) = \frac q{300}$ for $q = 2, 3, 5, 6, 10, 15, 30$. The first sum is $\frac{2 + 3 + 5 + 6 + 10 + 15 + 30}{300} = \frac{71}{300}$. The second is $\frac1{300}\sum\varphi(q) = \frac{30 - 1}{300} = \frac{29}{300}$. The condition $\lVert q\xi\rVert < \frac q{300}$ means that $\xi$ has a distance less than $\frac1{300}$ from a fraction with the denominator $q$, reduced or not. For all $q$ together these are the fractions $\frac b{30}$. On the circle there are $30$ of them, and their intervals of length $\frac2{300}$ are disjoint. So the measure is $\frac{60}{300} = \frac15$.
:::

::: solution exr:dmet-digit
Let $I$ be the set of all numbers of $[0, 1)$ with $k$ given first digits, an interval of length $10^{-k}$. The first digits do not matter for $E$, so $E \cap I$ is a copy of $E$, scaled by $10^{-k}$. Hence $\operatorname{leb}(E \cap I) = 10^{-k}\operatorname{leb}(E)$. Suppose that $\operatorname{leb}(E) > 0$, and let $x$ be a point of density of $E$. For the intervals $I$ with $x \in I$ the part of $[x - 10^{-k}, x + 10^{-k}]$ outside $E$ has a measure $\varepsilon_k10^{-k}$ with $\varepsilon_k \to 0$. So $\operatorname{leb}(E) \geq 1 - \varepsilon_k$, and $\operatorname{leb}(E) = 1$.

The set of the $\xi$ with no digit $7$ after the place $k$ has the measure $\lim_j(\frac9{10})^j = 0$. The complement of $E$ is the union of these sets for $k \geq 0$. So $\operatorname{leb}(E) = 1$.
:::

::: solution exr:dmet-constant
We have $D_Q \leq KS_Q^2 + S_Q$, where the second term comes from $q = r$. So $\frac{S_Q^2}{D_Q} \geq \frac{S_Q}{KS_Q + 1} \to \frac1K$, and @lem:dmet-quasi-independence gives the claim. For equality let all $A_q$ be the interval $[0, \frac1K)$. Then $\operatorname{leb}(A_q \cap A_r) = \frac1K = K \cdot \frac1{K^2}$, and $E = [0, \frac1K)$.
:::

::: solution exr:dmet-parts
Since $\frac{\varphi(n)}n \geq \frac{\varphi(n)}q$ for $n \leq q$, we have $F(q) \geq \frac{\Phi(q)}q$. The quotient $\frac{\Phi(q)}{q^2}$ is positive and tends to $\frac3{\pi^2}$ (T1, @prop:arf-phi-sum), so it is at least some $c > 0$ for all $q \geq 1$. Then $F(q) \geq cq$. As $\psi(q) - \psi(q + 1) \geq 0$,
$$ \begin{aligned} \sum_{q\leq Q}\psi(q)\frac{\varphi(q)}q &= \psi(Q)F(Q) + \sum_{q<Q}\bigl(\psi(q) - \psi(q+1)\bigr)F(q) \\ &\geq c\Bigl(\psi(Q)Q + \sum_{q<Q}\bigl(\psi(q) - \psi(q+1)\bigr)q\Bigr) = c\sum_{q\leq Q}\psi(q) . \end{aligned} $$
So @eq:dmet-average holds for all $Q$. If $\sum\psi(q) = \infty$, the theorem gives the measure $1$.
:::

::: solution exr:dmet-upper
On the circle $A_q$ consists of at most $q$ intervals of length $\frac{2\psi(q)}q$. The point $0$ may cut one of them in two. So $W(\psi)$ is covered, for each $Q$, by at most $2q$ intervals of at most this length for every $q \geq Q$. The sum of the powers $s$ of the diameters is at most $2^{1+s}\sum_{q\geq Q}q(\frac{\psi(q)}q)^s$, and it tends to $0$ for $Q \to \infty$. The terms of a convergent sum tend to $0$, so the lengths tend to $0$ too. Hence $\mathcal{H}^s(W(\psi)) = 0$ and $\dim_HW(\psi) \leq s$.

For $\psi(q) = q^{1-\tau}$ the sum is $\sum q^{1-\tau s}$, which converges for $s > \frac2\tau$.
:::

::: solution exr:dmet-exponent-three
Since $X \subseteq W(3)$, the dimension is at most $\frac23$. Let $E$ and $\mu$ belong to $\tau = 3$, so $h(d) = d^{2/3}\log\frac1d$. Let $n \geq 1$ and $d_q = 2q^{-3-1/n}$. The set $W(3 + \frac1n)$ is covered by at most $2q$ closed intervals of length $d_q$ for each $q \geq Q$. By @prop:dmet-mass
$$ \mu\bigl(W(3 + \tfrac1n)\bigr) \leq \sum_{q\geq Q}2q \cdot 32\,h(d_q) \leq 128\sum_{q\geq Q}q^{-1-\frac2{3n}}\log\bigl(q^{3+1/n}\bigr) $$
for large $Q$. The series converges, so the sum tends to $0$ for $Q \to \infty$. Hence $\mu(W(3 + \frac1n)) = 0$ for all $n$, and $\mu(X) \geq \mu(E \setminus \bigcup_nW(3 + \frac1n)) = 1$. For each $s < \frac23$ the bound $\mu(U) \leq 32\,h(d) \leq 32bd^s$ of the text holds, and the mass distribution principle gives $\dim_HX \geq s$.
:::

::: solution exr:dmet-liouville
Let $\xi \in [0, 1)$ be a Liouville number and $\tau \geq 2$. For each $n \geq \tau$ there is a fraction $\frac pq$ with $q \geq 2$ and $0 < \lvert\xi - \frac pq\rvert < q^{-n} \leq q^{-\tau}$. Its reduced form has a denominator $q' \leq q$, so the error is less than $q'^{-\tau}$ too. The errors are positive and less than $2^{-n}$, so infinitely many different fractions occur. So $\xi \in W(\tau)$. Hence the dimension of the set of the Liouville numbers in $[0, 1)$ is at most $\frac2\tau$ for every $\tau \geq 2$, and it is $0$. The set of all Liouville numbers is the union of the translates by integers. By countable stability (N6, @prop:haus-countable-stability) its dimension is $0$.
:::

::: solution exr:dmet-bad-null
By Dirichlet's theorem each irrational $\xi$ satisfies $\lvert\xi - \frac aq\rvert < \frac1{q^2}$ for infinitely many fractions, and we may reduce them. List the intervals of radius $\frac1{q^2}$ round the reduced fractions $\frac aq$ with $0 \leq a \leq q$ as $I_1, I_2, \dots$, by the size of $q$. Their lengths tend to $0$. Almost every $\xi \in [0, 1)$ lies in infinitely many $I_k$. Let $n \geq 1$, and let $U_k$ have the same center as $I_k$ and the part $\frac1n$ of the length. By @lem:dmet-cassels almost every $\xi$ lies in infinitely many $U_k$. So for almost every $\xi$ this holds for all $n$ at once. Such a $\xi$ is not in $\mathrm{Bad}$: for each $c > 0$ take $n > \frac1c$. The set $\mathrm{Bad}$ is the union of the translates of $\mathrm{Bad} \cap [0, 1)$ by integers.
:::

::: solution exr:dmet-dense
Let $S$ be winning and $I$ an open interval. Bob begins with $B_0 \subseteq I$, and Alice plays by a winning strategy. The result lies in $S \cap I$.

Let $\alpha \leq \frac12$, and let $z$ be a point. In each round Alice moves away from $z$ as in the proof of @thm:dmet-bad-winning. After $t$ rounds each point of the interval has a positive distance from $z$. So $\mathbb{R} \setminus \{z\}$ is $\alpha$-winning. For a countable set take the intersection of these sets for its points $z$ and use @prop:dmet-winning-intersection.
:::

::: solution exr:dmet-sum-of-two
If $\eta \in \mathrm{Bad}$, then $-\eta \in \mathrm{Bad}$ with the same $c$. So $x_i - \xi \in \mathrm{Bad}$ means $\xi - x_i \in \mathrm{Bad}$, or $\xi \in \mathrm{Bad} + x_i$. By @thm:dmet-bad-winning and @prop:dmet-winning-intersection the set
$$ \mathrm{Bad} \cap \bigcap_{i\geq1}(\mathrm{Bad} + x_i) $$
is $\frac12$-winning. So it is not empty, and any $\xi$ in it has the property. If all $x_i$ are the number $x$, then $x = \xi + (x - \xi)$ is a sum of two badly approximable numbers.
:::

::: solution exr:dmet-littlewood-half
*The first claim.* Let $\beta \notin \mathrm{Bad}$. If $\beta$ is rational, the product is $0$ for all multiples of the denominator. Otherwise all numbers $q\lVert q\beta\rVert$ are positive, but their infimum is $0$. So there is a sequence of $q$ that tends to infinity with $q\lVert q\beta\rVert \to 0$. As $\lVert q\sqrt2\rVert \leq \frac12$, the products tend to $0$ along it. The argument holds for every $\alpha$ in place of $\sqrt2$.

*Almost every pair.* So all pairs with $\beta \notin \mathrm{Bad}$ satisfy @eq:dmet-littlewood. The set $\mathbb{R} \times \mathrm{Bad}$ has measure $0$, by @exr:dmet-bad-null and the theorem of Tonelli.

*The factor $\log q$.* Let $\psi(q) = \frac1{q\log q\log\log q}$ for $q \geq 16$, and let $\psi$ be constant for $q \leq 16$. This function does not increase. Its sum diverges, because the integral $\log\log\log x$ is unbounded. By @cor:dmet-khinchin almost every $\beta$ has infinitely many $q$ with $\lVert q\beta\rVert < \psi(q)$. For these $q$ we have $q(\log q)\lVert q\sqrt2\rVert\lVert q\beta\rVert < \frac1{2\log\log q}$, which tends to $0$.
:::

::: solution exr:dmet-exact-order
The upper bound is $\dim_HW(3) = \frac23$. For the lower bound take $E$, $\mu$ and $h(d) = d^{2/3}\log\frac1d$ for $\tau = 3$. Let $V$ be the set of the $\xi \in [0, 1)$ with $\lvert\xi - \frac aq\rvert < q^{-3}(\log q)^{-4}$ for infinitely many reduced fractions. For each large $Q$ it is covered by at most $2q$ closed intervals of length $d_q = 2q^{-3}(\log q)^{-4}$ for every $q \geq Q$. Since $\log\frac1{d_q} \leq 3\log q + 4\log\log q \leq 7\log q$, @prop:dmet-mass gives
$$ \mu(V) \leq \sum_{q\geq Q}2q \cdot 32 \cdot 2^{2/3}q^{-2}(\log q)^{-8/3} \cdot 7\log q = 448 \cdot 2^{2/3}\sum_{q\geq Q}\frac1{q(\log q)^{5/3}} . $$
The series converges because $\frac53 > 1$, so $\mu(V) = 0$. The set $X$ contains $E \setminus V$, and $\mu(E \setminus V) = 1$. For each $s < \frac23$ we have $\mu(U) \leq 32bd^s$ for the closed sets $U$ of small diameter $d$. So $\dim_HX \geq s$ by the mass distribution principle, and $\dim_HX = \frac23$.

The logarithm in $h$ costs one power of $\log q$. Every exponent greater than $3$ in place of $4$ works in the same way. Bugeaud proved much more exact results with other Cantor sets [@bugeaud2003].
:::

::: solution exr:dmet-lean
The set of the exercise is the limit superior of the unions `A q` of $q + 1$ intervals of length $\frac{2\psi(q)}q$. For $q \geq 1$ its measure is at most $4\psi(q)$.

```lean
import Mathlib.MeasureTheory.OuterMeasure.BorelCantelli
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

open MeasureTheory Filter

example (ψ : ℕ → ℝ) (h0 : ∀ q, 0 ≤ ψ q) (h : Summable ψ) :
    volume {x : ℝ | ∃ᶠ q : ℕ in atTop, ∃ a ≤ q, |x - a / q| < ψ q / q} = 0 := by
  let A : ℕ → Set ℝ := fun q =>
    ⋃ a ∈ Finset.range (q + 1), Metric.ball ((a : ℝ) / q) (ψ q / q)
  have hA : ∀ q, volume (A q) ≤ ENNReal.ofReal (4 * ψ q) := by
    intro q
    calc volume (A q)
        ≤ ∑ a ∈ Finset.range (q + 1),
            volume (Metric.ball ((a : ℝ) / q) (ψ q / q)) :=
          measure_biUnion_finset_le _ _
      _ = ENNReal.ofReal (((q + 1 : ℕ) : ℝ) * (2 * (ψ q / q))) := by
          rw [ENNReal.ofReal_mul (Nat.cast_nonneg _), ENNReal.ofReal_natCast]
          simp [Real.volume_ball]
      _ ≤ ENNReal.ofReal (4 * ψ q) := by
          apply ENNReal.ofReal_le_ofReal
          rcases Nat.eq_zero_or_pos q with rfl | hq
          · simpa using h0 0
          · have h1 : (1 : ℝ) ≤ q := by exact_mod_cast hq
            have h2 : ψ q / q * q = ψ q := div_mul_cancel₀ _ (by positivity)
            have h3 : 0 ≤ ψ q / q := div_nonneg (h0 q) (by positivity)
            push_cast
            nlinarith [mul_le_mul_of_nonneg_left h1 h3]
  have hs : ∑' q, volume (A q) ≠ ⊤ := by
    refine ne_top_of_le_ne_top ?_ (tsum_le_tsum hA)
    rw [← ENNReal.ofReal_tsum_of_nonneg
      (fun q => mul_nonneg (by norm_num) (h0 q)) (h.mul_left 4)]
    exact ENNReal.ofReal_ne_top
  have hE : {x : ℝ | ∃ᶠ q : ℕ in atTop, ∃ a ≤ q, |x - a / q| < ψ q / q}
      = limsup A atTop := by
    ext x
    simp [mem_limsup_iff_frequently_mem, A, Real.dist_eq]
  rw [hE]
  exact measure_limsup_atTop_eq_zero hs
```
:::
