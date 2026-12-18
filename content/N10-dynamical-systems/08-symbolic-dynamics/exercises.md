---
title: Exercises
---

::: exercise exr:symb-distance {level=1}
Let $s = \overline{01}$, $t = \overline{0}$ and $r = 0\overline{1}$ in $\Sigma_2$.

1. Compute $d(s, t)$, $d(t, r)$ and $d(s, r)$ with @eq:symb-metric, and check the triangle inequality for the three points.
2. Find the largest $n$ with $r \in [s_0 \ldots s_{n-1}]$, and compare $d(s, r)$ with the bounds of @prop:symb-cylinders.
3. Let $\beta \colon \Sigma_4 \to \Sigma_2$ write each symbol $j$ as its two binary digits, so that $\beta(2\,0\,3\ldots) = 10\,00\,11\ldots$. Show that $\beta$ is a homeomorphism.
:::

::: exercise exr:symb-period-three {level=1}
1. List the eight points $s \in \Sigma_2$ with $\sigma^3(s) = s$, and group them into orbits of $\sigma$.
2. Through the map $\pi(s) = \sum_k s_k 2^{-(k+1)} \bmod 1$ of @sec:symb-markov, find the points of the circle that they give, and compare with the points of period $3$ of the doubling map in @prop:orb-doubling-periodic. Why are there only seven?
3. How many points of prime period $3$ does the shift of $\Sigma_3$ have, and how many orbits do they form?
:::

::: exercise exr:symb-golden-trace {level=1}
Let $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ be the matrix of the golden mean shift.

1. Compute $A^2$, $A^4$ and $A^5$, and show that $\operatorname{tr} A^5 = 11$.
2. List the $11$ points of the golden mean shift with $\sigma^5(s) = s$, as repeated words of length $5$ in which $11$ does not appear, also around the end.
3. Show that $\operatorname{tr} A^n = \varphi^n + (-1/\varphi)^n$, and check the value at $n = 5$.
:::

::: exercise exr:symb-prime-six {level=2}
1. Use @eq:orb-divisor-sum and @thm:symb-shift to find the number of points of prime period $6$ of the shift of $\Sigma_2$, and the number of their orbits.
2. Do the same for the golden mean shift, with @thm:symb-trace.
3. Show that the number of orbits of prime period $n$ in $\Sigma_2$ is $\frac1n \sum_{d \mid n} \mu_M(n/d) 2^d$, with the Möbius function $\mu_M$. Show that this is the number of binary necklaces of length $n$ that are not a repetition of a shorter word.
:::

::: exercise exr:symb-not-mixing {level=2}
Let
$$ A = \begin{bmatrix} 0 & 1 & 1 \\ 1 & 0 & 0 \\ 1 & 0 & 0 \end{bmatrix} . $$

1. Draw the graph of $A$, and show that $A$ is irreducible and not primitive.
2. Show that $\operatorname{tr} A^n = 0$ for odd $n$ and $\operatorname{tr} A^n = 2^{n/2 + 1}$ for even $n$.
3. Show that the shift of $\Sigma_A$ is topologically transitive and not topologically mixing, by finding open sets $U$ and $V$ with $\sigma^n(U) \cap V = \emptyset$ for all odd $n$.
4. Show that $\sigma^2$ maps the set $\Sigma_A \cap [0]$ into itself, and that it is conjugate there to the full shift on two symbols.
:::

::: exercise exr:symb-golden-entropy {level=2}
1. Show that the number of words of length $n$ in the golden mean shift satisfies $W_{n+2} = W_{n+1} + W_n$, by looking at the last symbol, and deduce $W_n = F_{n+2}$.
2. Use Binet's formula to show that $\frac1n \log W_n \to \log \varphi = 0.4812$, as @thm:symb-growth says.
3. Let $X$ be the subshift of $\Sigma_2$ in which every $1$ is followed by at least two $0$s. Write $X$ as $\Sigma_{A'}$ on a suitable alphabet, and find its rate of growth.
:::

::: exercise exr:symb-tent-third {level=2}
Let $T_3(x) = 3x$ for $x \le \frac12$ and $T_3(x) = 3 - 3x$ for $x \ge \frac12$, the tent map of slope $3$, and let $I_0 = [0, \frac13]$ and $I_1 = [\frac23, 1]$.

1. Show that the set $\Lambda$ of the points whose orbits stay in $[0, 1]$ is the Cantor set $C$.
2. Find the itineraries of $\frac13$, $\frac14$ and $\frac34$ under $T_3$, with the symbols of $I_0$ and $I_1$.
3. Show that the itinerary is a conjugacy from $T_3$ on $C$ to the shift on $\Sigma_2$, and find the point with the itinerary $\overline{01}$.
:::

::: exercise exr:symb-tent-markov {level=2}
Let $T$ be the tent map, and use the points $0, \frac13, \frac12, \frac23, 1$.

1. Show that they give a Markov partition of $T$ into four intervals, and find its transition matrix $M$.
2. Show that the lengths of the intervals form an eigenvector of $M$ for the eigenvalue $2$.
3. Compute $\operatorname{tr} M^n$ for $n = 1, 2, 3$, and compare with the $2^n$ points with $T^n(x) = x$. Which periodic points have more than one code, and which codes do they have?
:::

::: exercise exr:symb-invariants {level=2}
1. Let $h$ be a conjugacy from the shift of $\Sigma_A$ to the shift of $\Sigma_{A'}$. Show that $h$ maps the points with $\sigma^n(s) = s$ onto those of $\Sigma_{A'}$, and deduce that $\operatorname{tr} A^n = \operatorname{tr} A'^n$ for all $n$.
2. Show that no two of the full shift on two symbols, the golden mean shift and the shift of the matrix $B$ of @eq:symb-matrix-b are conjugate.
3. Show that $\Sigma_A$ and $\Sigma_{A^{\mathsf T}}$ have the same numbers of periodic points. Show that reversing the sequences, $R(s)_i = s_{-i}$, is a conjugacy from the two-sided shift of $A$ to the inverse of the two-sided shift of $A^{\mathsf T}$.
:::

::: exercise exr:symb-zeta-golden {level=2}
1. Expand $1/(1 - t - t^2)$, the zeta function of the golden mean shift, up to $t^6$, and check the coefficients against @eq:symb-euler with the numbers of orbits from @thm:symb-trace.
2. Compute $\frac{d}{dt} \log \zeta(t)$ for $\zeta(t) = 1/(1 - t - t^2)$, and recover $\operatorname{tr} A^n$ for $n \le 5$.
3. A map has the zeta function $1/(1 - 2t - t^2)$. How many fixed points does it have, and how many points of prime period $2$?
:::

::: exercise exr:symb-count-compute {level=2 compute=true}
Use the functions `Words`, `Periodic`, `Search` and `Zeta` of the package `shift` (@alg:symb-count).

1. For the matrix of @exr:symb-not-mixing and the matrix
$$ C = \begin{bmatrix} 1 & 1 & 0 & 0 \\ 0 & 0 & 1 & 1 \\ 1 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix} , $$
compute $W_n$ and $N_n$ for $n \le 12$ from the powers, and check them against `Search`.
2. Estimate the Perron root of $C$ from $W_{n+1}/W_n$, and compare with the largest root of $\det(tI - C)$.
3. Compute the coefficients of $1/\det(I - tC)$ with `Zeta`, and check them against $\exp(\sum N_n t^n/n)$ up to $t^8$.
:::

::: exercise exr:symb-lean {level=2 lean=true}
In Lean, define the matrix of the golden mean shift as `!![1, 1; 1, 0]` of type `Matrix (Fin 2) (Fin 2) ℕ`. Prove that the trace of its fifth power is $11$, the number of points of period $5$ of @exr:symb-golden-trace. Unfold the power with `pow_succ`, and then let `simp` with `Matrix.trace_fin_two` compute the entries.
:::

::: exercise exr:symb-shift-proof {level=3}
Prove parts 2 and 5 of @thm:symb-shift.

1. Show that $\sigma$ maps $[w_0 w_1 \ldots w_{n-1}]$ onto $[w_1 \ldots w_{n-1}]$ for $n \ge 2$ and $[w_0]$ onto $\Sigma_N$, and that every $s$ has exactly the $N$ preimages $j s$, $0 \le j < N$.
2. Deduce that $\sigma$ maps open sets to open sets.
3. Let $s \ne t$, first different at the place $n$. Show that $d(\sigma^n(s), \sigma^n(t)) \ge 1$.
4. Show that the two-sided shift has the same property with $\sigma^n$ for some $n \in \mathbb{Z}$, and that the constant $1$ cannot be replaced by any larger number for the one-sided shift.
:::

::: exercise exr:symb-edge-shift {level=3}
Let $M$ be an $m \times m$ matrix with entries in $\{ 0, 1, 2, \ldots \}$, the matrix of a graph $G$ with $M_{ij}$ edges from $i$ to $j$. Its edge shift is the set $X_G$ of the sequences $e_0 e_1 \ldots$ of edges in which each edge ends where the next one begins.

1. Show that $X_G = \Sigma_{A}$ for a matrix $A$ of $0$s and $1$s indexed by the edges, and say when $A_{ef} = 1$.
2. Prove that the number of points with $\sigma^n(s) = s$ in $X_G$ is $\operatorname{tr} M^n$, generalizing @thm:symb-trace.
3. Show that $\det(I - tA) = \det(I - tM)$. (Hint: both have the zeta function of $X_G$.)
4. Apply this to the matrix $M = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ of the cat map in @sec:symb-markov: find the $5 \times 5$ matrix $A$, and $\operatorname{tr} A^n$.
:::

::: exercise exr:symb-transitive-proof {level=3}
Let $A$ be a matrix of $0$s and $1$s with a $1$ in every row and every column. Prove the converses in @thm:symb-transitive.

1. Show that every cylinder $[i]$ with one symbol meets $\Sigma_A$.
2. Suppose that the shift of $\Sigma_A$ is topologically transitive. Apply the definition to $U = [i] \cap \Sigma_A$ and $V = [j] \cap \Sigma_A$, and deduce that $A$ is irreducible.
3. Suppose that the shift is topologically mixing. Show that for all $i, j$ there is an $n_{ij}$ with $(A^n)_{ij} > 0$ for all $n \ge n_{ij}$, and deduce that $A$ is primitive.
4. Let $A = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$, with a row of $0$s. Find $\Sigma_A$, and show that its shift is topologically mixing although $A$ is not irreducible. Which step of parts 1 and 2 fails?
:::

::: exercise exr:symb-logistic-proof {level=3}
Let $f(x) = 4.1\, x (1 - x)$. Here $\mu < 2 + \sqrt5$, so the proof of @thm:symb-logistic does not apply as it stands.

1. Find $a$ and $|f'(a)|$, and show that $|f'| < 1$ on part of $I_0 \cup I_1$.
2. Check numerically that $|(f^2)'(x)| \ge 1.7$ for all $x \in \Lambda_2$. (Hint: $(f^2)'(x) = f'(x) f'(f(x))$, and $\Lambda_2$ has four intervals.)
3. Deduce that the intervals $I_w$ with $w$ of length $n$ have lengths at most $C \cdot 1.7^{-n/2}$ for a constant $C$.
4. Complete the proof of @thm:symb-logistic for $\mu = 4.1$.
:::

::: exercise exr:symb-morse-source {level=4 source=morse1938}
In the paper "Symbolic dynamics" [@morse1938], Morse and Hedlund code the geodesics of a surface of negative curvature by sequences of symbols, and then study the sequences for their own sake.

1. Find how a geodesic is turned into a sequence of symbols, and what plays the part of the shift.
2. Find their definition of a recurrent sequence, and their discussion of the sequence of Morse, $0110\,1001\,1001\,0110\ldots$. Show that its orbit closure is not the whole of $\Sigma_2$.
3. Find their theorem on the number of blocks of length $n$ that appear in a sequence that is not eventually periodic. Compare it with the counts $W_n$ of a subshift of finite type.
:::

::: exercise exr:symb-bowen-source {level=4 source=bowen1970}
Bowen and Lanford proved that the zeta functions of subshifts of finite type are rational [@bowen1970].

1. Find their statement of @thm:symb-zeta, and the class of shifts they treat.
2. They show that some subshifts have zeta functions that are not rational. Find the argument.
3. Show that the numbers $N_n$ of a subshift of finite type satisfy a linear recursion with constant coefficients, as $N_n = N_{n-1} + N_{n-3}$ does for the matrix $B$ of @eq:symb-matrix-b. Deduce again that $\zeta$ is rational.
:::
