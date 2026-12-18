---
title: Solutions
---

## Check yourself

::: answer chk:symb-sequences
1. The sequences differ at the places $2$ and $3$, so $d(s, t) = \frac14 + \frac18 = \frac38$.
2. The radius $\frac14$ is $2^{-(3-1)}$, so by @prop:symb-cylinders the ball lies in the cylinder $[101]$.
3. The set is $[00] \cup [11]$, a union of two cylinders, so it is open. Its complement $[01] \cup [10]$ is open too, so the set is also closed.
:::

::: answer chk:symb-shift
1. The eight points are $\overline{w}$ for the words $w$ of length $3$. The orbits are $\{ \overline{0} \}$, $\{ \overline{1} \}$, $\{ \overline{001}, \overline{010}, \overline{100} \}$ and $\{ \overline{011}, \overline{110}, \overline{101} \}$.
2. The preimages are $0\overline{0} = \overline{0}$, $1\overline{0}$ and $2\overline{0}$.
3. The sequence begins $0\,1\,0\,0\,0\,1\,1\,0\,1\,1 \ldots$, with the places counted from $0$. The first $11$ starts at the place $5$, inside the words $01\, 10$, so $k = 5$.
:::

::: answer chk:symb-sft
1. The matrix is $J - I$, with $0$s on the diagonal and $1$s elsewhere. It has $\operatorname{tr}(J - I) = 0$, so there is no fixed point.
2. $\operatorname{tr} B^3 = 4$, and the points are $\overline{0}$, $\overline{012}$, $\overline{120}$ and $\overline{201}$.
3. The set is not closed: the points $0^k 1 1 \overline{0}$ lie in it and converge to $\overline{0}$, which does not. It is not mapped into itself either, since $\sigma(1 1 \overline{0}) = 1 \overline{0}$.
:::

::: answer chk:symb-perron
1. The eigenvalues are $2$ and $0$, so $\lambda = 2$. Every word is allowed, and $W_n = 2^n$.
2. No. The symbol $0$ may follow $0$, and $1$ may follow $0$ and $1$, but $0$ never follows $1$. So $\Sigma_A$ consists of $\overline{0}$ and the points $0^k \overline{1}$ for $k \ge 0$. No point of $[1]$ is ever mapped into $[0]$, and $A$ is reducible.
3. $W_{21} \approx \varphi \cdot 17711 = 28657.0$, and in fact $W_{21} = F_{23} = 28657$.
:::

::: answer chk:symb-logistic
1. $1 - 4/\mu = \frac19$, so $a = (1 - \frac13)/2 = \frac13$, and $1 - a = \frac23$.
2. The itinerary $\overline{0}$ belongs to the fixed point $0$, and $\overline{1}$ to the fixed point $1 - 1/\mu$ in $I_1$.
3. By the conjugacy and @thm:symb-shift there are $2^4 = 16$ points with $f^4(x) = x$. Of these, $2^2 = 4$ have $f^2(x) = x$, so $12$ have the prime period $4$.
:::

::: answer chk:symb-markov
1. $\pi(\overline{01}) = 0.0101\ldots$ in binary, which is $\frac13$. Then $D(\frac13) = \frac23 = 0.1010\ldots = \pi(\overline{10})$.
2. No. The tent map is not monotone on $[\frac13, 1]$, which contains its peak $\frac12$, and $T(\frac13) = \frac23$ is not one of the points.
3. $M^2$ has the diagonal $2, 1, 2$, so $\operatorname{tr} M^2 = 5$. The closed walks give the codes $\overline{1}$ for the point $0$, $\overline{13}$ and $\overline{31}$ for the orbit $\{ \frac25, \frac45 \}$, and $\overline{23}$ and $\overline{32}$, which both code the point $\frac23$. So the five codes name the four points with $T^2(x) = x$.
:::

::: answer chk:symb-zeta
1. $\Sigma_A$ has the two points $\overline{01}$ and $\overline{10}$, so $N_n = 0$ for odd $n$ and $N_n = 2$ for even $n$. The definition gives $\exp(\sum_k t^{2k}/k) = 1/(1 - t^2)$, and $\det(I - tA) = 1 - t^2$.
2. Here $N_n = 3^n$, so $N_1 = 3$ and $N_2 = 9$, and there are $9 - 3 = 6$ points of prime period $2$.
3. The coefficients are $1, 1, 1$. The shift of $B$ has one fixed point $\overline{0}$ and no orbit of length $2$, since $N_2 = 1$. So the only sums of orbit lengths are the empty one for $t^0$, $\overline{0}$ for $t^1$ and $\overline{0}$ twice for $t^2$.
:::

## Exercises

::: solution exr:symb-distance
1. $s = 0101\ldots$ and $t$ differ at the odd places, so $d(s, t) = \frac12 + \frac18 + \cdots = \frac23$. The sequences $t$ and $r$ differ at every place $i \ge 1$, so $d(t, r) = 1$. The sequences $s$ and $r$ differ at the even places $i \ge 2$, so $d(s, r) = \frac14 + \frac1{16} + \cdots = \frac13$. The triangle inequality $d(t, r) \le d(t, s) + d(s, r)$ holds with equality, and the other two are strict.
2. $r$ and $s$ agree at the places $0$ and $1$ and differ at the place $2$, so $n = 2$. The first difference at the place $2$ gives $\frac14 \le d(s, r) \le \frac12$, and $\frac13$ lies between.
3. The map $\beta$ is a bijection, with the inverse that reads the binary digits in pairs. If $s$ and $t$ agree in their first $n$ symbols, then $\beta(s)$ and $\beta(t)$ agree in their first $2n$ symbols, and conversely agreement in $2n$ symbols gives agreement in $n$. By @prop:symb-cylinders both $\beta$ and $\beta^{-1}$ are continuous.
:::

::: solution exr:symb-period-three
1. The points are the eight sequences $\overline{w}$ with $w$ of length $3$, in the four orbits of @chk:symb-shift.
2. $\pi(\overline{0}) = 0$ and $\pi(\overline{1}) = 0.111\ldots = 1 \equiv 0$. The others give $\pi(\overline{001}) = \frac17$, $\pi(\overline{010}) = \frac27$, $\pi(\overline{100}) = \frac47$, $\pi(\overline{011}) = \frac37$, $\pi(\overline{110}) = \frac67$ and $\pi(\overline{101}) = \frac57$. These are the $2^3 - 1 = 7$ points $\frac{k}{7}$ of @prop:orb-doubling-periodic. There are only seven, because the two fixed points of the shift both go to $0$.
3. $\Sigma_3$ has $27$ points with $\sigma^3(s) = s$, and $3$ of them are fixed. So $24$ points have the prime period $3$, in $8$ orbits.
:::

::: solution exr:symb-golden-trace
1. $A^2 = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$, $A^4 = \begin{bmatrix} 5 & 3 \\ 3 & 2 \end{bmatrix}$ and $A^5 = \begin{bmatrix} 8 & 5 \\ 5 & 3 \end{bmatrix}$, so $\operatorname{tr} A^5 = 11$.
2. The points are $\overline{w}$ for the cyclic words $w$ of length $5$ without two neighbouring $1$s. They are $00000$; the five words with one $1$, from $10000$ to $00001$; and the five words with two $1$s, $10100$, $01010$, $00101$, $10010$ and $01001$. Three $1$s cannot be placed on a cycle of length $5$ without two of them adjacent.
3. $A$ has the eigenvalues $\varphi$ and $-1/\varphi$, and the trace of $A^n$ is the sum of their $n$th powers. At $n = 5$, $\varphi^5 = 11.0902$ and $(-1/\varphi)^5 = -0.0902$.
:::

::: solution exr:symb-prime-six
1. With $N_d = 2^d$, $P_6 = N_6 - N_3 - N_2 + N_1 = 64 - 8 - 4 + 2 = 54$, in $54/6 = 9$ orbits.
2. With $N_d = \operatorname{tr} A^d$, the Lucas numbers $1, 3, 4, \ldots, 18$, $P_6 = 18 - 4 - 3 + 1 = 12$, in $2$ orbits. They are the orbits of $\overline{000001}$ and $\overline{000101}$, the cyclic words of length $6$ without $11$ that are not repetitions.
3. Each orbit of prime period $n$ has $n$ points, so the number of orbits is $P_n / n$, and @eq:orb-divisor-sum gives the formula. An orbit $\{ \overline{w}, \overline{\sigma w}, \ldots \}$ is the set of the rotations of the word $w$, a necklace. The prime period is $n$ exactly when $w$ is not a repetition of a shorter word.
:::

::: solution exr:symb-not-mixing
1. The graph has the edges $0 \to 1$, $1 \to 0$, $0 \to 2$ and $2 \to 0$. Each vertex reaches each other through $0$, so $A$ is irreducible. Every edge joins $0$ to $\{ 1, 2 \}$, so the walks alternate between $0$ and $\{ 1, 2 \}$. A walk of odd length from $0$ ends in $\{ 1, 2 \}$, so $(A^n)_{00} = 0$ for odd $n$, and no power of $A$ is positive.
2. Closed walks have even length by part 1. $A^2$ has the blocks $2$ and $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, so $A^{2k}$ has the blocks $2^k$ and $2^{k-1} \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, with the trace $2^k + 2^k = 2^{k+1}$.
3. Transitivity follows from @thm:symb-transitive. In every point of $\Sigma_A$ the symbol $0$ stands either at all the even places or at all the odd places. Let $U = V = [0] \cap \Sigma_A$. If $s \in U$, then $\sigma^n(s)$ begins with $1$ or $2$ for odd $n$, so $\sigma^n(U) \cap V = \emptyset$.
4. A point of $\Sigma_A \cap [0]$ is $0\, a_1\, 0\, a_2\, 0 \ldots$ with $a_k \in \{ 1, 2 \}$, and $\sigma^2$ maps it to $0\, a_2\, 0\, a_3 \ldots$. The map $s \mapsto a_1 a_2 \ldots$, with $1, 2$ renamed $0, 1$, is a homeomorphism onto $\Sigma_2$ that turns $\sigma^2$ into $\sigma$.
:::

::: solution exr:symb-golden-entropy
1. An allowed word of length $n + 2$ ends in $0$ or in $01$. In the first case the rest is any allowed word of length $n + 1$, and in the second case any allowed word of length $n$. So $W_{n+2} = W_{n+1} + W_n$, and with $W_1 = 2 = F_3$ and $W_2 = 3 = F_4$ we get $W_n = F_{n+2}$.
2. By Binet's formula $F_{n+2} = (\varphi^{n+2} - (-1/\varphi)^{n+2})/\sqrt5$, so $\log W_n = (n + 2) \log \varphi - \log \sqrt5 + o(1)$, and $\frac1n \log W_n \to \log \varphi = 0.4812$.
3. The forbidden words are $11$ and $101$. Take the allowed words $00$, $01$, $10$ of length $2$ as symbols, with $ab \to bc$ allowed when $abc$ is allowed. Then $00 \to 00$, $00 \to 01$, $01 \to 10$ and $10 \to 00$, which is the matrix $B$ of @eq:symb-matrix-b. So the growth rate is $1.4656$, the real root of $t^3 - t^2 - 1$.
:::

::: solution exr:symb-tent-third
1. A point of $[0, 1]$ stays in $[0, 1]$ under $T_3$ exactly when it lies in $I_0 \cup I_1$. On $I_0$ the map is $x \mapsto 3x$, and on $I_1$ it is $x \mapsto 1 - (3x - 2)$. Both send the ternary digits of $x$ one place to the left, and the second also exchanges the digits $0$ and $2$. So the orbit stays in $[0, 1]$ exactly when no ternary digit is $1$, that is, when $x \in C$.
2. $\frac13 \in I_0$, $T_3(\frac13) = 1 \in I_1$ and $T_3(1) = 0$, which is fixed: the itinerary is $01\overline{0}$. $\frac14 \in I_0$ and $T_3(\frac14) = \frac34$, a fixed point in $I_1$: the itineraries are $0\overline{1}$ and $\overline{1}$.
3. The proof of @thm:symb-logistic works with $c = 3$: the inverse branches $y \mapsto y/3$ and $y \mapsto 1 - y/3$ contract by $\frac13$, so the intervals of the words of length $n$ have length $3^{-n}$. The point with $\overline{01}$ satisfies $x \in I_0$ and $3 - 9x = x$, so $x = \frac{3}{10}$, with the orbit $\{ \frac{3}{10}, \frac{9}{10} \}$.
:::

::: solution exr:symb-tent-markov
1. Let $J_1 = [0, \frac13]$, $J_2 = [\frac13, \frac12]$, $J_3 = [\frac12, \frac23]$ and $J_4 = [\frac23, 1]$. The tent map is monotone on each, and it maps $0, \frac13, \frac12, \frac23, 1$ to $0, \frac23, 1, \frac23, 0$. So $T(J_1) = T(J_4) = J_1 \cup J_2 \cup J_3$ and $T(J_2) = T(J_3) = J_4$, and
$$ M = \begin{bmatrix} 1 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 1 \\ 1 & 1 & 1 & 0 \end{bmatrix} . $$
2. With $\ell = (\frac13, \frac16, \frac16, \frac13)$, $M \ell = (\frac23, \frac13, \frac13, \frac23) = 2 \ell$.
3. The characteristic polynomial is $t^2 (t - 2)(t + 1)$, so $\operatorname{tr} M^n = 2^n + (-1)^n$: $1, 5, 7$ against $2, 4, 8$. The fixed point $0$ has the one code $\overline{1}$, and the points of the cycles $\{ \frac25, \frac45 \}$, $\{ \frac29, \frac49, \frac89 \}$ and $\{ \frac27, \frac47, \frac67 \}$ have one code each, such as $\overline{24}$, $\overline{124}$ and $\overline{134}$. The fixed point $\frac23$ lies in $J_3$ and $J_4$, with $M_{33} = M_{44} = 0$. Its codes are $\overline{34}$ and $\overline{43}$, counted twice for even $n$ and never for odd $n$.
:::

::: solution exr:symb-invariants
1. If $\sigma^n(s) = s$, then $\sigma^n(h(s)) = h(\sigma^n(s)) = h(s)$, and the same holds for $h^{-1}$. So $h$ is a bijection between the two sets of points with $\sigma^n = \mathrm{id}$, and @thm:symb-trace gives $\operatorname{tr} A^n = \operatorname{tr} A'^n$.
2. The numbers of fixed points are $2$, $1$ and $1$, and the numbers of points of period $2$ are $4$, $3$ and $\operatorname{tr} B^2 = 1$. So the three shifts are pairwise not conjugate.
3. $\operatorname{tr} (A^{\mathsf T})^n = \operatorname{tr} (A^n)^{\mathsf T} = \operatorname{tr} A^n$. A two-sided sequence $s$ lies in $\Sigma_A$ when $A_{s_i s_{i+1}} = 1$ for all $i$. For $t = R(s)$ this reads $(A^{\mathsf T})_{t_{i} t_{i+1}} = A_{s_{-i-1} s_{-i}} = 1$, so $R$ maps $\Sigma_A$ onto $\Sigma_{A^{\mathsf T}}$, and $R^{-1} = R$. Finally $(R \sigma s)_i = s_{1-i} = (R s)_{i-1} = (\sigma^{-1} R s)_i$, so $R \circ \sigma = \sigma^{-1} \circ R$.
:::

::: solution exr:symb-zeta-golden
1. $1/(1 - t - t^2) = 1 + t + 2t^2 + 3t^3 + 5t^4 + 8t^5 + 13t^6 + \cdots$. The traces $1, 3, 4, 7, 11, 18$ give the numbers of orbits $O_1 = O_2 = O_3 = O_4 = 1$ and $O_5 = O_6 = 2$. The product $(1 - t)^{-1} (1 - t^2)^{-1} (1 - t^3)^{-1} (1 - t^4)^{-1} (1 - t^5)^{-2} (1 - t^6)^{-2}$ has the same coefficients up to $t^6$. For example, $t^4$ comes from $4 = 1{+}1{+}1{+}1 = 1{+}1{+}2 = 2{+}2 = 1{+}3 = 4$, five ways.
2. $\frac{d}{dt} \log \zeta(t) = \frac{1 + 2t}{1 - t - t^2} = 1 + 3t + 4t^2 + 7t^3 + 11t^4 + \cdots$, and the coefficient of $t^{n-1}$ is $\operatorname{tr} A^n$.
3. The logarithmic derivative is $\frac{2 + 2t}{1 - 2t - t^2} = 2 + 6t + \cdots$, so $N_1 = 2$ and $N_2 = 6$. The map has $2$ fixed points and $4$ points of prime period $2$.
:::

::: solution exr:symb-count-compute
1. For the matrix of @exr:symb-not-mixing, $W_n = 3, 4, 6, 8, 12, 16, \ldots$ and $N_n = 0, 4, 0, 8, 0, 16, \ldots$. For $C$, $W_n = 4, 7, 13, 24, 44, 81, 149, 274, 504, 927, 1705, 3136$ and $N_n = 1, 3, 7, 11, 21, 39, 71, 131, 241, 443, 815, 1499$. `Search` gives the same numbers.
2. $W_{12}/W_{11} = 1.8393$. Here $\det(tI - C) = t (t^3 - t^2 - t - 1)$, whose largest root is $1.8393$. The matrix $C$ codes the sequences without $111$, with the words $00, 01, 10, 11$ as symbols.
3. $\det(I - tC) = 1 - t - t^2 - t^3$, and the coefficients of its inverse are $1, 1, 2, 4, 7, 13, 24, 44, 81$, the same as those of $\exp(\sum N_n t^n/n)$ in exact arithmetic.
:::

::: solution exr:symb-lean
```lean
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Notation

def goldenMean : Matrix (Fin 2) (Fin 2) ℕ := !![1, 1; 1, 0]

theorem goldenMean_trace_pow_five : Matrix.trace (goldenMean ^ 5) = 11 := by
  rw [show (5 : ℕ) = 0 + 1 + 1 + 1 + 1 + 1 from rfl]
  simp only [pow_succ, pow_zero, one_mul]
  simp [goldenMean, Matrix.trace_fin_two]
```

The first two lines write the fifth power as a product of five copies of the matrix. Then `simp` multiplies the $2 \times 2$ matrices of the notation `!![...]` entry by entry and adds the diagonal by `Matrix.trace_fin_two`. The file was checked against Mathlib.
:::

::: solution exr:symb-shift-proof
1. If $s \in [w_0 \ldots w_{n-1}]$, then $\sigma(s)$ begins with $w_1 \ldots w_{n-1}$. Conversely, a point $t$ of $[w_1 \ldots w_{n-1}]$ is $\sigma(w_0 t)$, and $w_0 t \in [w_0 \ldots w_{n-1}]$. For $n = 1$ every $t$ is $\sigma(w_0 t)$. The preimages of $s$ are the sequences $j s$, one for each symbol $j$.
2. Every open set is a union of cylinders by @prop:symb-cylinders, and each cylinder is mapped onto a cylinder or onto $\Sigma_N$, which are open.
3. $\sigma^n(s)$ and $\sigma^n(t)$ differ at the place $0$, so $d(\sigma^n(s), \sigma^n(t)) \ge 1$.
4. For the two-sided shift, let $s \ne t$ differ at the place $n \in \mathbb{Z}$. Then $\sigma^n(s)$ and $\sigma^n(t)$ differ at the place $0$, and their distance is at least $1$. For the one-sided shift, take $s = \overline{0}$ and $t = 0^m 1 \overline{0}$ with $m \ge 1$. The distances $d(\sigma^n(s), \sigma^n(t))$ are $2^{n - m} \le 1$ for $n \le m$, and $0$ after. So no constant larger than $1$ works for all pairs.
:::

::: solution exr:symb-edge-shift
1. The edges are the symbols, and $A_{ef} = 1$ exactly when the edge $e$ ends at the vertex where $f$ begins. Then the sequences of $\Sigma_A$ are the walks of edges.
2. A point with $\sigma^n(s) = s$ is a closed walk of $n$ edges, and $(M^n)_{ii}$ counts the closed walks of $n$ edges at $i$, counting parallel edges separately. The sum is $\operatorname{tr} M^n$.
3. By part 2 and @thm:symb-trace, $\operatorname{tr} A^n = \operatorname{tr} M^n$ for all $n$. So $\det(I - tA) = 1/\zeta(t)$ by @eq:symb-zeta-det. The proof of @thm:symb-zeta uses only the traces of the powers, so it gives $\det(I - tM) = 1/\zeta(t)$ for the matrix $M$ of nonnegative integers too. Both hold as power series, and both determinants are polynomials.
4. Let $a, b$ be the two loops at $1$, $c$ the edge $1 \to 2$, $d$ the edge $2 \to 1$ and $e$ the loop at $2$. The edges that may follow $a$, $b$ or $d$ are $a, b, c$, and those that may follow $c$ or $e$ are $d, e$. So
$$ A = \begin{bmatrix} 1 & 1 & 1 & 0 & 0 \\ 1 & 1 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 \\ 1 & 1 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 \end{bmatrix} , $$
and $\operatorname{tr} A^n = \operatorname{tr} M^n = \lambda^n + \lambda^{-n}$ with $\lambda = \varphi^2$.
:::

::: solution exr:symb-transitive-proof
1. Row $i$ contains a $1$, so some $j$ may follow $i$; row $j$ contains a $1$, and so on. This gives a point of $\Sigma_A$ that begins with $i$.
2. The sets $U$ and $V$ are open and nonempty by part 1. If $s \in U$ and $\sigma^n(s) \in V$, then $s_0 s_1 \ldots s_n$ is a walk from $i$ to $j$. So there is a path from each vertex to each vertex, and $A$ is irreducible.
3. Apply mixing to $[i] \cap \Sigma_A$ and $[j] \cap \Sigma_A$: there is a walk of every length $n \ge n_{ij}$ from $i$ to $j$, so $(A^n)_{ij} > 0$. With $m = \max_{i,j} n_{ij}$, $A^m > 0$.
4. The symbol $1$ cannot be followed by anything, so $\Sigma_A = \{ \overline{0} \}$. A space with one point has the one nonempty open set $\Sigma_A$, and the shift is mixing. The matrix is not irreducible, since there is no path from $1$ to $0$. Part 1 fails: $[1] \cap \Sigma_A$ is empty, so part 2 cannot be applied to $j = 1$.
:::

::: solution exr:symb-logistic-proof
1. $a = (1 - \sqrt{1 - 4/4.1})/2 = 0.4219$, and $|f'(a)| = \sqrt{4.1^2 - 4 \cdot 4.1} = \sqrt{0.41} = 0.640$. So $|f'| < 1$ near the inner ends $a$ and $1 - a$.
2. Each interval $I_w$ with $w$ of length $2$ is $g_{w_0}(g_{w_1}([0, 1]))$. Evaluating $|f'(x) f'(f(x))|$ at $20001$ points $x = g_{w_0}(g_{w_1}(y))$, with $y$ evenly spaced in $[0, 1]$, gives the minimum $1.733$ over the four intervals. The grid is fine enough, compared with the size of $(f^2)''$, that the minimum over the whole intervals stays above $1.7$.
3. Let $w$ have length $n$, and let $x, y \in I_w$. For $k \le n - 2$ the points $f^k(x)$ and $f^k(y)$ lie in one interval of $\Lambda_2$, so $|(f^2)'| \ge 1.7$ along both orbits for these steps. By the chain rule $|(f^{n-1})'| \ge 0.64 \cdot 1.7^{(n-2)/2}$ on $I_w$, with the factor $0.64$ for a leftover single step. The mean value theorem gives $|I_w| \le C \cdot 1.7^{-n/2}$ with $C = a \cdot 1.7 / 0.64$.
4. The proof of @thm:symb-logistic goes through with the bound of part 3 in the place of @eq:symb-length: the nested intervals shrink to points, $S$ is a homeomorphism, and $\Lambda$ contains no interval.
:::

::: solution exr:symb-morse-source
1. Morse and Hedlund cut the surface into pieces and record the pieces, or the sides, that a geodesic crosses in turn. Moving along the geodesic to the next crossing is the shift of the sequence.
2. A sequence is recurrent when every block that appears in it appears again, within a bounded distance. The sequence of Morse is recurrent and not periodic. Its orbit closure is not $\Sigma_2$: the sequence is built from the blocks $01$ and $10$ and contains no block $000$, so the open set $[000]$ misses the orbit closure.
3. The theorem states that a sequence with at most $n$ different blocks of length $n$, for some $n$, is eventually periodic. So a sequence that is not eventually periodic has at least $n + 1$ blocks of length $n$ for every $n$. The counts $W_n$ of a subshift of finite type with an irreducible matrix and $\lambda > 1$ grow like $\lambda^n$, much faster than $n + 1$.
:::

::: solution exr:symb-bowen-source
1. Bowen and Lanford treat the restrictions of the shift to closed invariant subsets, and they prove that $\zeta = 1/\det(I - tA)$ for a subshift of finite type with the matrix $A$.
2. Their argument counts. They show that the zeta functions of subshifts take uncountably many values, while there are only countably many rational functions with rational coefficients. So some subshifts have zeta functions that are not rational.
3. By the Cayley-Hamilton theorem $A^N = c_1 A^{N-1} + \cdots + c_N I$, where $\det(tI - A) = t^N - c_1 t^{N-1} - \cdots - c_N$. Multiplying by $A^{n-N}$ and taking traces gives $N_n = c_1 N_{n-1} + \cdots + c_N N_{n-N}$ for $n > N$. For $B$ this is $N_n = N_{n-1} + N_{n-3}$. Then $q(t) \sum_n N_n t^{n-1}$ is a polynomial for $q(t) = 1 - c_1 t - \cdots - c_N t^N$. So $\frac{d}{dt} \log \zeta$ is rational. That $\zeta$ itself is rational needs more, the eigenvalues of the proof of @thm:symb-zeta.
:::
