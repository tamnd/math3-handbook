---
title: Solutions
---

## Check yourself

::: answer chk:erg-averages
1. The orbit runs through $0, \frac14, \frac12, \frac34$ with the values $1, 0, -1, 0$. So $A_n \varphi(0) = 1/n$ when $n \equiv 1$ or $2 \pmod 4$, and $0$ otherwise.
2. The orbit tends to $0$ at the rate $S(x) \approx 3x^2$, so $\sum_k x_k$ converges to about $2.128$, and $A_n = (\sum_{k<n} x_k)/n$.
3. $|\omega^n - 1| \le 2$ and $|\omega - 1| = |e^{\pi i k \alpha}| \, |e^{\pi i k \alpha} - e^{-\pi i k \alpha}| = 2|\sin \pi k\alpha|$.
:::

::: answer chk:erg-invariant-integrals
1. The functionals $(1 - t)\varphi(0) + t\varphi(1)$, $t \in [0, 1]$. If $\psi \ge 0$ vanishes outside $[c^2, c]$, $0 < c < 1$, the supports of $\psi \circ f^k$ overlap only at end points. So $J(\psi) = J(A_n \psi) \le \|\psi\|/n$, and $J$ kills every function that vanishes near $0$ and $1$.
2. The diagonal argument handles countably many functions; uncountably many subsequences cannot be nested this way.
3. No in both cases: $T(\frac12) = L(\frac12) = 1$, so $\frac12$ is not fixed.
:::

::: answer chk:erg-unique
1. A one-point space has only $J(\varphi) = \varphi(p)$, so yes. A two-point space has $(1 - t)\varphi(p) + t\varphi(q)$ for all $t$, so no.
2. Only for integer $\alpha$, when $R_\alpha$ is the identity; otherwise $\varphi(0) \ne \varphi(\alpha)$ for some $\varphi$.
3. By @thm:erg-unique-uniform, $\max_x A_n \varphi(x) \to J(\varphi) = 0$, and $A_n \varphi \ge 0$.
:::

::: answer chk:erg-weyl
1. The sorted points $0, \frac13, \frac23$ give the inner maxima $\frac13, \frac13, \frac13$, so $D_3^* = \frac13$.
2. No. $e^{2\pi i k/n} \to 1$, so the averages in condition 3 tend to $1$.
3. If $x_{(i)} = x_{(i+1)}$, the count jumps by $2/N$ at that point, and both terms of @eq:erg-sorted at $i$ and $i + 1$ cover the jump.
:::

::: answer chk:erg-applications
1. $2^{10} = 1024$ has the leading digit $1$, and $10 \log_{10} 2 = 3.0103$, so the fractional part $0.0103$ lies in $[0, \log_{10} 2)$.
2. $3^n$ does, since $\log_{10} 3$ is irrational ($3^q \ne 10^p$). $10^n$ does not: its leading digit is always $1$.
3. The arcs among the fibres are disjoint, so for each $k \ge 1$ fewer than $k + 1$ of them are longer than $1/k$. Every arc is longer than some $1/k$.
:::

::: answer chk:erg-recurrence
1. The minimal sets are $\{0\}$ and $\{1\}$, and the recurrent points are $0$ and $1$, since every other orbit tends to $0$.
2. No. If $M$ is minimal and $p \in M$ is isolated, the orbit of $f(p)$ is dense in $M$, so it hits $p$, and $p$ is periodic. Then the orbit of $p$ is a closed invariant subset, so it is $M$, which is finite. The given set is infinite.
3. The repelling cycle $\{0, \frac13, \frac23\}$ of @fig:erg-minimal is a minimal set of a homeomorphism of the circle, and it has three points.
:::

## Exercises

::: solution exr:erg-periodic-average
1. The first $mp$ points of the orbit run $m$ times through the cycle, so the sum is $m p J_x(\varphi)$.
2. The values along the orbit $0, \frac13, \frac23$ are $1, -\frac12, -\frac12$. So $A_n = 1/n$ for $n \equiv 1 \pmod 3$, $\frac1{2n}$ for $n \equiv 2$, and $0$ for $n \equiv 0$.
:::

::: solution exr:erg-identity-integrals
1. Since $\varphi \circ \mathrm{id} = \varphi$, invariance is automatic. On a finite set a positive $J$ with $J(1) = 1$ is $J(\varphi) = \sum_i t_i \varphi(i)$ with $t_i = J(\mathbf{1}_{\{i\}}) \ge 0$ and $\sum_i t_i = 1$.
2. The same reason. The identity is uniquely ergodic exactly when $X$ has one point, since two points $p \ne q$ give the two integrals $\varphi(p)$ and $\varphi(q)$.
:::

::: solution exr:erg-n-sevenths
1. No. The interval $[\frac1{14}, \frac2{14})$ contains no point, so its counting ratio is $0$, not $\frac1{14}$.
2. The points $0, \frac17, \ldots, \frac67$ each occur $10$ times. At $x_{(1)} = 0$ the first term of @eq:erg-sorted is $\frac1{70} - 0$, and at $x_{(10)} = 0$ it is $\frac{10}{70} = \frac17$. The other terms are at most $\frac17$, so $D_{70}^* = \frac17$, as the code gives. For any $N$ the arcs between distinct points of the sequence have the length $\frac17$ or more, so $D_N^* \ge g_{\max}/2 \ge \frac1{14}$.
:::

::: solution exr:erg-benford-seven
1. By the proof of @prop:erg-benford the digit is $7$ when $n \log_{10} 2 \bmod 1 \in [\log_{10} 7, \log_{10} 8)$, an interval of length $\log_{10} \frac87 = 0.05799$. The count $5797$ is $0.05797 \cdot 10^5$. The least $n$ is $46$: $2^{46} = 70368744177664$, and $46 \log_{10} 2 = 13.8474$.
2. $2^n$ begins with $77$ when the fractional part lies in $[\log_{10} 7.7, \log_{10} 7.8)$, so the limit is $\log_{10} \frac{78}{77} = 0.00560$.
:::

::: solution exr:erg-tent-average
1. $T(\frac15) = \frac25$, $T(\frac25) = \frac45$ and $T(\frac45) = \frac25$. From $n = 2$ on the orbit runs through the $2$-cycle, so the averages tend to $\frac12 (\frac25 + \frac45) = \frac35$.
2. $L^k(h(y)) = h(T^k y)$ by @prop:orb-tent-logistic, so the two sums agree term by term.
3. The double nearest to $0.3$ is $m/2^{54}$ for an integer $m$. Both $2y$ and $2 - 2y$ are exact in floating point and halve the denominator, so after $53$ steps the point is a multiple of $\frac12$, then $1$, then $0$. The orbit stays at the fixed point $0$, and its averages tend to $0$. This is @pit:erg-float-orbit in its worst form.
:::

::: solution exr:erg-unique-not-minimal
1. Let $\varphi \in C[0, 1]$. By uniform continuity $|\varphi(x/2^k) - \varphi(0)| \le \sup_{|t| \le 2^{-k}} |\varphi(t) - \varphi(0)|$ for all $x$, which tends to $0$. So $A_n \varphi \to \varphi(0)$ uniformly, and the converse in @thm:erg-unique-uniform gives unique ergodicity. The set $\{0\}$ is closed and invariant, so $[0, 1]$ is not minimal.
2. $f(x) = x + c \sin^2 \pi x \bmod 1$ with $0 < c < 1/\pi$, so that $F' > 0$. Its only fixed point is $0$, and every orbit tends to $0$. Each orbit visits a closed arc $K \subset (0, 1)$ at most $C(K)$ times, so every invariant integral kills the functions supported in $K$, and $J(\varphi) = \varphi(0)$.
:::

::: solution exr:erg-logistic-invariance
1. The derivative of $\frac2\pi \arcsin \sqrt c$ is $\frac2\pi \cdot \frac1{\sqrt{1 - c}} \cdot \frac1{2\sqrt c} = \rho(c)$, and both sides vanish at $c = 0$.
2. $4x(1 - x) \le c$ exactly when $x \le u$ or $x \ge 1 - u$, the roots of $4x^2 - 4x + c$. By symmetry the mass of the preimage is $\frac4\pi \arcsin \sqrt u$. Let $\theta = \arcsin \sqrt u \le \frac\pi4$. Then $\sin 2\theta = 2\sqrt{u(1 - u)} = \sqrt{L(u)} = \sqrt c$, so $2\theta = \arcsin \sqrt c$ and the masses agree. Differences give every interval $[a, b]$.
:::

::: solution exr:erg-doubling-many
1. Each periodic orbit gives one by @prop:erg-periodic-integral, and $D$ has periodic orbits of every period (@prop:orb-doubling-periodic).
2. While $D^k(x)$ is in a block of zeros with at least $j$ zeros left, $D^k(x) < 2^{-j}$ and $\cos 2\pi D^k(x)$ is close to $1$. Inside a block of $01$ with $j$ pairs left, $D^k(x)$ is within $2^{-2j}$ of $\frac13$ or $\frac23$, where the cosine is $-\frac12$. With $m_k = k!$ the $k$-th block has at least $k!$ digits, and the earlier blocks have at most $2 \sum_{j<k} j! \le 4 (k-1)!$ in all. So the block that ends at time $n$ is at least a fraction $k/(k + 4)$ of the first $n$ digits. So the averages at the end of the zero blocks tend to $1$, and at the end of the other blocks to $-\frac12$. Since $-\frac12 \le \cos 2\pi D^k(x) \le 1$ for all but a vanishing fraction of $k$, these are the lower and upper limits.
:::

::: solution exr:erg-kac-two-state
1. The first return takes one step with the probability $1 - a$. For $k \ge 2$ the chain must go to the second state, stay there $k - 2$ steps and come back, with the probability $a (1 - b)^{k-2} b$.
2. The mean is $(1 - a) + a \sum_{k \ge 2} k (1 - b)^{k-2} b = (1 - a) + a(1 + 1/b) = 1 + a/b$. Since $q_1 = b/(a + b)$, this is $(a + b)/b = 1/q_1$.
:::

::: solution exr:erg-sqrt-n
1. $\sqrt n - m \in [a, b)$ means $(m + a)^2 \le n < (m + b)^2$. This interval has the length $2m(b - a) + b^2 - a^2$, and it contains this many integers up to $1$.
2. For $M^2 \le N < (M + 1)^2$ the complete blocks $m < M$ contribute $(b - a) M^2 + O(M)$, and the last block at most $2M + 1$. Dividing by $N = M^2 + O(M)$ gives $b - a + O(1/M)$, uniformly in $a, b$.
3. The values with $\log n \bmod 1 \in [0, \frac12)$ are the $n$ in $[e^m, e^{m + 1/2})$. At $N = \lfloor e^{m + 1/2} \rfloor$ their proportion tends to $(e^{1/2} - 1)/(e^{1/2} - e^{-1/2}) = 0.62$, not $\frac12$.
:::

::: solution exr:erg-compute
1. For the golden number $N D_N^* = 1.098, 2.078, 1.347, 2.908, 2.613$, and for $\sqrt2$ it is $1.289, 1.893, 1.908, 2.511, 2.821$. Both grow about like $\log N$, and $N D_N^* / \log N$ stays below $\frac12$ for the golden number. Both numbers have bounded partial quotients.
2. The two tables agree, with the counts of @sec:erg-applications. The closest approach for $4 \le n \le 10^5$ is $1.66 \times 10^{-6}$.
3. The plain sum misses $10^6$ by $1.61 \times 10^{-4}$, and the compensated sum gives $10^6$ to the last bit.
:::

::: solution exr:erg-lean
```lean
import Mathlib.Dynamics.BirkhoffSum.Basic

open Function

/-- At a fixed point the Birkhoff sum over `n` steps is `n • g x`. -/
theorem birkhoffSum_fixed {α M : Type*} [AddCommMonoid M] {f : α → α} {x : α}
    (h : IsFixedPt f x) (g : α → M) (n : ℕ) :
    birkhoffSum f g n x = n • g x := by
  induction n with
  | zero => simp
  | succ n ih => rw [birkhoffSum_succ_apply, ih, (h.iterate n).eq, succ_nsmul]

/-- The same statement from Mathlib. -/
example {α M : Type*} [AddCommMonoid M] {f : α → α} {x : α}
    (h : IsFixedPt f x) (g : α → M) (n : ℕ) :
    birkhoffSum f g n x = n • g x :=
  h.birkhoffSum_eq g n
```

The step uses that $x$ is a fixed point of every iterate, `IsFixedPt.iterate`, so the new term `g (f^[n] x)` is `g x`. This is part 1 of @exr:erg-periodic-average with $p = 1$. The file was checked against Mathlib.
:::

::: solution exr:erg-krylov-limits
1. The polynomials are dense in $C[0, 1]$ by Weierstrass's theorem, and the averages of a polynomial converge when those of each $x^m$ do. Choose the subsequence for $x^0, x^1, x^2, \ldots$ by the diagonal argument; the rest of the proof is unchanged.
2. If $A_{n_i} \varphi(x) \to c$, apply @thm:erg-krylov-bogolyubov to $x_i = x$ and $n_i$. A further subsequence gives an invariant integral $J$, and $J(\varphi) = c$.
3. Every limit point of the bounded sequence $A_n \varphi(x)$ is the common value $J(\varphi)$, so the sequence converges.
:::

::: solution exr:erg-strictly-ergodic
1. This is @thm:erg-unique-uniform with the maximum written out; argue by contradiction with @thm:erg-krylov-bogolyubov.
2. Let $x \in X$ and let $U$ be a nonempty open set. Choose $\psi \ge 0$, not identically $0$, that vanishes outside $U$. Then $A_n \psi(x) \to J(\psi) > 0$, so $f^k(x) \in U$ for some $k$. Every open set meets the orbit.
3. Let $\psi \ge 0$ with $\psi(x_0) = 2c > 0$, and $U = \{\psi > c\}$. Every orbit meets $U$, so the open sets $f^{-j}(U)$ cover $X$, and by compactness $j \le N$ suffice. Then $\sum_{j \le N} \psi \circ f^j \ge c$, and invariance gives $(N + 1) J(\psi) \ge c$. For $x \mapsto x/2$ the orbits of $x > 0$ miss $(x, 1]$, and $J(\psi) = \psi(0) = 0$ when $\psi$ vanishes at $0$.
:::

::: solution exr:erg-weyl-torus
1. The proof of @thm:erg-weyl carries over with the products $e_k(x) e_l(y)$. Their combinations are dense in the continuous functions of period $1$ in each variable (@thm:sw-stone-weierstrass), and boxes $[a, b) \times [c, d)$ are squeezed between continuous functions.
2. The average of $e^{2\pi i n (k\alpha + l\beta)}$ over $n \le N$ tends to $0$ when $k\alpha + l\beta \notin \mathbb{Z}$, by the geometric sum, and it is $1$ otherwise.
3. If $k(\sqrt2 - 1) + l(\sqrt3 - 1) = m$, then $k\sqrt2 + l\sqrt3$ is an integer. Squaring gives $2k^2 + 3l^2 + 2kl\sqrt6$, so $kl = 0$, and then $k = l = 0$ since $\sqrt2$ and $\sqrt3$ are irrational. So the orbit is equidistributed, every box gets points of the orbit with indices as large as we like, and $(0, 0) \in \omega((0, 0))$.
:::

::: solution exr:erg-recurrence-proofs
1. Each $Y_m$ is nonempty, closed and invariant, so $M = \bigcap_m Y_m$ is too, by compactness. If $K \subsetneq M$ were nonempty, closed and invariant, pick $x \in M \setminus K$ and a $U_m$ with $x \in U_m$ and $U_m \cap K = \emptyset$. Then $K \subseteq Y_{m-1}$ misses $U_m$, so $Y_m$ misses $U_m$ by construction, which contradicts $x \in M \subseteq Y_m$.
2. The set $M \setminus \bigcup_{n \ge 0} f^{-n}(U)$ is closed and invariant, and it misses $U \cap M \ne \emptyset$. By minimality it is empty. So the open sets $f^{-n}(U)$ cover the compact set $M$, and finitely many suffice.
3. Apply part 2 to the point $f^k(x) \in M$: some $f^{k + j}(x)$ with $0 \le j \le N$ lies in $U$.
:::

::: solution exr:erg-weyl-paper
1. Weyl approximates the indicator of an interval from above and below by continuous functions, and these by trigonometric polynomials, as in the proof of @thm:erg-weyl, (3) implies (1). The steps are the same, in the language of Riemann integrals.
2. Let $u_n = e^{2\pi i k n^2 \alpha}$ and $1 \le H \le N$. Writing $\sum_{n \le N} u_n$ as an average over the shifts $u_{n + h}$, $0 \le h < H$, and applying the Cauchy-Schwarz inequality gives
$$ \Bigl| \frac1N \sum_{n \le N} u_n \Bigr|^2 \le \frac{C}{H} + \frac{C}{H} \sum_{h = 1}^{H} \Bigl| \frac1N \sum_{n \le N} u_{n + h} \overline{u_n} \Bigr| + \frac{CH}{N} . $$
Here $u_{n + h} \overline{u_n} = e^{2\pi i k (2hn\alpha + h^2\alpha)}$, whose average over $n$ is at most $1/(N |\sin 2\pi h k \alpha|)$. Let $N \to \infty$ with $H$ fixed, then $H \to \infty$.
:::

::: solution exr:erg-birkhoff-paper
1. Birkhoff's recurrent motions are the uniformly recurrent points of part 3 of @exr:erg-recurrence-proofs. Each of them lies in a minimal set, its orbit closure. @def:erg-recurrent asks less: only that the orbit return near its start, with no bound on the gaps.
2. Birkhoff passes to smaller closed invariant sets while this is possible, and the countability of a base makes the process end. Part 1 arranges the same idea as one sequence indexed by the base. Zorn's lemma replaces it by a maximal element.
:::
