---
title: Solutions
---

## Check yourself

::: answer chk:wmx-opening
1. By the argument of @eq:wmx-translation the measure is $\frac12 - \lVert \frac n3 \rVert_{\mathbb{Z}}$. This is $\frac16$, $\frac16$ and $\frac12$ for $n = 1, 2, 3$.
2. It is $\frac14$ for each $n \ge 0$. The function $1_B$ has only the waves $e_{(0, l)}$. By the formula for $M^n$ the function $1_B \circ T^n$ has the waves $e_k$ with $k = (l F_{2n}, l F_{2n-1})$, where $F_{-1} = 1$. For $l \ne 0$ the second coordinate is not $0$, but $1_A$ has only waves with the second coordinate $0$. So only the constant wave is common.
:::

::: answer chk:wmx-averages
1. Yes. The equation $\pi_2 = \frac12 \pi_2$ for the last state gives $\pi_2 = 0$, and then $\pi = (\frac25, \frac35, 0)$. The part $P_S$ has the rows $(\frac12, \frac12)$ and $(\frac13, \frac23)$, which are positive, so it is irreducible. The matrix itself is not irreducible.
2. For all $a$ with $\lvert a \rvert \ge 2$. The eigenvalue of the $1 \times 1$ matrix is $a$, and it is a root of unity exactly for $a = \pm 1$.
3. For $A = [0, \frac12)$ the terms are $\frac12, 0, \frac12, 0, \dots$, so the limit is $\frac14 = m(A)^2$. For $A = [0, \frac14)$ the terms are $\frac14, 0, \frac14, 0, \dots$, so the limit is $\frac18$ and not $\frac1{16}$. The first value shows nothing: @prop:wmx-cesaro asks for all pairs of sets, and the second value shows that $R$ is not ergodic.
:::

::: answer chk:wmx-mixing
1. If $\mu(A) = 0$, both sides are $0$. If $\mu(A) = 1$, then $\mu(A \cap T^{-n}B) = \mu(T^{-n}B) = \mu(B)$.
2. Only in a trivial case. For $B = A$ the condition is $\mu(A) = \mu(A)^2$, so each measurable set has the measure $0$ or $1$. The system with one point is an example.
3. By @ex:wmx-markov it is $\frac56 (P^n)_{01} = \frac56 \cdot \frac16 (1 - 0.4^n)$. The limit is $\frac{5}{36} = \mu[0]\mu[1]$.
:::

::: answer chk:wmx-weak
1. The powers of $2$ have density $0$, since at most $1 + \log_2 N$ of them are at most $N$. The other set does not. For $N = 2 \cdot 10^m$ it contains all $n$ with $10^m \le n < N$, which is half of the numbers below $N$.
2. Yes. The two exceptional sets have density $0$, and so has their union. Outside the union both sequences converge.
3. Yes. If $T^{-1}A = A$, then $A \times Y$ is invariant under $T \times S$ and has the measure $\mu(A)$. So this is $0$ or $1$. The same holds for $S$.
:::

::: answer chk:wmx-eigenfunctions
1. Let $f = \sum_k c_k e_k$. Then $f \circ T = \sum_k c_k e_{2k}$. Compare with $\lambda f$, where $\lambda \ne 0$: for odd $k$ we get $c_k = 0$, and for each $k$ we get $c_k = \lambda c_{2k}$. So $c_{2^s k} = \lambda^{-s} c_k = 0$ for odd $k$ and $s \ge 0$. Each integer but $0$ has this form, so $f = c_0$.
2. The function is bounded, so it is an eigenfunction and constant. Its value is not $0$, so $\lambda = 1$.
3. The $q$-th roots of unity. From $f(x + 1) = \lambda f(x)$ we get $f(x) = f(x + q) = \lambda^q f(x)$, so $\lambda^q = 1$. For each such $\lambda$ the function $f(x) = \lambda^x$ is an eigenfunction.
:::

::: answer chk:wmx-orders
1. We have $u_{n+h} \overline{u_n} = e^{2 \pi i h^2 \alpha} e^{2 \pi i n \cdot 2h\alpha}$. For $h \ge 1$ the number $2h\alpha$ is not an integer, so the means over $n$ of this geometric sequence tend to $0$, and $\gamma_h = 0$. Only $\gamma_0 = 1$ is left, so the lemma gives $\frac1N \sum_{n<N} e^{2 \pi i n^2 \alpha} \to 0$. The same holds for $k\alpha$ with each integer $k \ne 0$. So the means of each trigonometric polynomial at the points $n^2 \alpha \bmod 1$ tend to its integral, and by uniform approximation the same holds for each continuous function on the circle.
2. For $k = 2$ the equation is $\langle u_{n+h}, u_n \rangle = \int F_1 (F_2 \circ T^n) \, d\mu$ with $F_1 = (f_1 \circ T^h) \overline{f_1}$ and $F_2 = (f_2 \circ T^{2h}) \overline{f_2}$. The left side is the integral of $f_1(T^{n+h}x) f_2(T^{2n+2h}x) \overline{f_1(T^n x)} \, \overline{f_2(T^{2n}x)}$. This is $F_1(T^n x) F_2(T^{2n}x)$, so it is the function $F_1 (F_2 \circ T^n)$ at the point $T^n x$. The map $T^n$ keeps $\mu$.
:::

::: answer chk:wmx-chacon
1. $B_2 = 0010\,0010\,1\,0010$, with $9$ zeros and $4$ ones.
2. Exactly the numbers $\lambda$ with $\lambda^{3^n} = 1$ for some $n \ge 0$. The towers have the heights $3^n$ and fill the first interval, and the top level of tower $n$ goes into its bottom level. So if $\lambda^{3^n} = 1$, the function with the value $\lambda^i$ on the level $i$ of tower $n$ is an eigenfunction. Conversely, the map is ergodic by the same proof, and the proof of weak mixing gives $\lambda^{3^n} \to 1$, because @lem:wmx-full-level has a level in each large tower. Let $\lambda^{3^n} = e^{2 \pi i t_n}$ with $\lvert t_n \rvert \le \frac12$ and $t_n \to 0$. For large $n$ we have $t_{n+1} = 3 t_n$. Such a sequence tends to $0$ only if $t_n = 0$ for large $n$.
3. At one place: the middle third needs $h + 1$ steps to come back, and the left third needs $h$. So $\lambda^h$ and $\lambda^{h+1}$ are both near $1$, and $\lambda$ is.
:::

::: answer chk:wmx-generic
1. Yes. For an interval $A$ the sets $R_{\alpha_j}A$ and $R_\alpha A$ differ in a set of measure at most $2 \lVert \alpha_j - \alpha \rVert_{\mathbb{Z}}$. So the convergence holds for finite unions of intervals. For each Borel set $A$ and $\varepsilon > 0$ there is a finite union $D$ of intervals with $m(A \mathbin{\triangle} D) < \varepsilon$ (@lem:indep-approximation), and all the maps keep $m$. So the upper limit of $m(R_{\alpha_j}A \mathbin{\triangle} R_\alpha A)$ is at most $2 \varepsilon$.
2. No. By @thm:baire-category the intersection of the two sets would be dense in $G$, but it is empty.
:::

::: answer chk:wmx-computing
1. $B_1 = 0010$ and $h_1 = 4$. The place $0$ goes to $2$, a spacer. The place $1$ goes to $3$, a zero, and adds $2$. The place $3$ goes to $5$, outside. The places $5 - 4 = 1$ and $0$ have zeros, and each adds $1$. So $p = 4$, and the measure is $\frac49$.
2. $2.5 \cdot 10^7$ points. Since $\hat p (1 - \hat p) \le \frac14$, the error is at most $\frac{1}{2 \sqrt N}$, and this is at most $10^{-4}$ for $\sqrt N \ge 5000$.
:::

## Solutions

::: solution exr:wmx-doubling
For $n = 0$ the measure is $\frac12$. For $n \ge 1$ the set $A \cap T^{-n}A$ is the set of the $x$ whose binary digits number $1$ and number $n + 1$ are both $0$. By @prop:mps-digits the measure is $\frac14$.
:::

::: solution exr:wmx-rotation-sets
Take $A = B = [0, \frac14)$. The points $0, \alpha, \dots, j\alpha$ of the circle are different, and some two of them have a distance of at most $\frac1j$. So there are $n_j \ge 1$ with $\lVert n_j \alpha \rVert_{\mathbb{Z}} \le \frac1j$, and these numbers take infinitely many values because no $n\alpha$ is an integer. If $\lVert n\alpha \rVert_{\mathbb{Z}} \le \frac14$, then $m(A \cap R_\alpha^{-n}A) = \frac14 - \lVert n\alpha \rVert_{\mathbb{Z}}$. Along the $n_j$ this tends to $\frac14$ and not to $\frac{1}{16}$.
:::

::: solution exr:wmx-order-four
No. The eigenvalues are $\pm i$, and $i^4 = 1$, so @thm:wmx-toral applies. The map is $(x, y) \mapsto (-y, x)$. The function $\cos 2 \pi x + \cos 2 \pi y$ is invariant and not constant.
:::

::: solution exr:wmx-three-states
Let the states go around: $P_{01} = P_{12} = P_{20} = 1$ and all other entries $0$, with $\pi = (\frac13, \frac13, \frac13)$. The matrix is irreducible, so the shift is ergodic by @thm:wmx-markov. Each power of $P$ is a permutation matrix, so it has entries $0$. Hence $P$ is not primitive, and the shift is not mixing by @thm:wmx-mixing-examples.
:::

::: solution exr:wmx-factor
Let $\varphi : X' \to Y$ be a factor map to $(Y, \mathcal{C}, \nu, S)$ and $A, B \in \mathcal{C}$. Put $A' = \varphi^{-1}A$ and $B' = \varphi^{-1}B$, two subsets of $X'$. For $x \in X'$ we have $\varphi(T^n x) = S^n \varphi(x)$, so $\varphi^{-1}(A \cap S^{-n}B) = A' \cap T^{-n}B'$, up to points outside $X'$. The set $X'$ has full measure, so
$$ \nu(A \cap S^{-n}B) = \mu(A' \cap T^{-n}B') \to \mu(A')\mu(B') = \nu(A)\nu(B) . $$
In the same way a factor of a weakly mixing system is weakly mixing.
:::

::: solution exr:wmx-power-mixing
The numbers $\mu(A \cap T^{-kn}B)$ with $n = 1, 2, \dots$ are a subsequence of the numbers $\mu(A \cap T^{-n}B)$, so they have the same limit $\mu(A)\mu(B)$.
:::

::: solution exr:wmx-power-weak
Let $T$ be weakly mixing and $b_m = \lvert \mu(A \cap T^{-m}B) - \mu(A)\mu(B) \rvert$. The numbers $kn$ with $n < N$ are among the $m < kN$, so
$$ \frac1N \sum_{n<N} b_{kn} \le k \cdot \frac{1}{kN} \sum_{m<kN} b_m \to 0 , $$
and $T^k$ is weakly mixing.

Let $T^k$ be weakly mixing and $f \circ T = \lambda f$. Then $f \circ T^k = \lambda^k f$, so $f$ is an eigenfunction of $T^k$ and constant by @thm:wmx-eigenfunctions. The same theorem shows that $T$ is weakly mixing.

For "ergodic" only one direction is true. If $T^k$ is ergodic, then so is $T$, since a $T$-invariant set is $T^k$-invariant. But the system of @ex:wmx-swap is ergodic, and its square is the identity on two points of measure $\frac12$, up to a null set.
:::

::: solution exr:wmx-dense-family
*From 1 to 3.* Take the family of the indicator functions. Its span is dense, and $\langle U^n 1_B, 1_A \rangle = \mu(A \cap T^{-n}B)$.

*From 3 to 2.* Let $b_n(f, g) = \langle U^n f, g \rangle - \int f \, d\mu \int \overline{g} \, d\mu$. It is linear in $f$, conjugate linear in $g$, and $\lvert b_n(f, g) \rvert \le 2 \lVert f \rVert \lVert g \rVert$. So $b_n(f, g) \to 0$ for all $f, g$ in the span. Let $f, g \in L^2$ and $0 < \varepsilon < 1$, and take $f', g'$ in the span with $\lVert f - f' \rVert < \varepsilon$ and $\lVert g - g' \rVert < \varepsilon$. Then
$$ \lvert b_n(f, g) \rvert \le \lvert b_n(f', g') \rvert + \lvert b_n(f - f', g) \rvert + \lvert b_n(f', g - g') \rvert \le \lvert b_n(f', g') \rvert + 2 \varepsilon \lVert g \rVert + 2 (\lVert f \rVert + 1) \varepsilon . $$
The upper limit of the left side is at most a constant times $\varepsilon$, for each $\varepsilon$.

*From 2 to 1.* Take $f = 1_B$ and $g = 1_A$.
:::

::: solution exr:wmx-simple
Let $f \circ T = \lambda f$. Since $\lvert \lambda \rvert = 1$, the function $\lvert f \rvert$ is invariant. So it is constant almost everywhere, by @thm:mps-ergodic-forms, and the constant is not $0$.

Let also $g \circ T = \lambda g$, with $g$ not $0$ almost everywhere. Then $\lvert g \rvert = r > 0$ almost everywhere. The function $f \overline{g}$ satisfies $(f \overline{g}) \circ T = \lambda \overline{\lambda} f \overline{g} = f \overline{g}$, so it is a constant $c$. Multiply by $g$: $r^2 f = c g$.
:::

::: solution exr:wmx-rotation-test
If $T$ is weakly mixing, all these products are ergodic by form 4 of @thm:wmx-forms.

Let $T$ be ergodic and not weakly mixing. By @thm:wmx-eigenfunctions there is an eigenfunction $f$ that is not constant, with an eigenvalue $\lambda$. Here $\lambda \ne 1$, because the invariant functions of an ergodic system are constant. By @exr:wmx-simple we may assume $\lvert f \rvert = 1$. Write $\lambda = e^{2 \pi i \alpha}$.

If $\alpha$ is irrational, let $S = R_\alpha$, which is ergodic, and $F(x, y) = f(x) e^{-2 \pi i y}$. Then $F(Tx, Sy) = \lambda f(x) e^{-2 \pi i \alpha} e^{-2 \pi i y} = F(x, y)$. The function $F$ has the modulus $1$ and the integral $0$, since the integral over $y$ is $0$. So it is invariant and not constant, and $T \times S$ is not ergodic.

If $\alpha = p/q$ in lowest terms, then $q \ge 2$ since $\lambda \ne 1$. Let $S$ be the cyclic system with $q$ points and $F(x, y) = f(x) e^{-2 \pi i p y / q}$. This is well defined modulo $q$ and invariant under $T \times S$. It has the modulus $1$, and its sum over $y$ is $0$. So $T \times S$ is not ergodic.
:::

::: solution exr:wmx-doubling-orders
Let $T$ be the doubling map. First let each $A_i$ be a union of dyadic intervals of length $2^{-s}$, for one $s$. Then $x \in T^{-n}A_i$ depends only on the binary digits $n + 1, \dots, n + s$ of $x$. Put $n_1 = 0$. If all gaps $n_{i+1} - n_i$ are at least $s$, the sets $T^{-n_i}A_i$ depend on different digits. By @prop:mps-digits the digits are independent, so
$$ m(A_1 \cap T^{-n_2}A_2 \cap \dots \cap T^{-n_k}A_k) = m(A_1) m(A_2) \cdots m(A_k) . $$
Now let the $A_i$ be Borel sets and $\varepsilon > 0$. By @lem:indep-approximation there are $s$ and unions $A_i'$ of dyadic intervals of length $2^{-s}$ with $m(A_i \mathbin{\triangle} A_i') < \varepsilon$. Replace the sets one after the other. The left side changes by at most $k \varepsilon$, since $T$ keeps $m$, and the product on the right side changes by at most $k \varepsilon$ too. So for all gaps of at least $s$ the two sides differ by at most $2k\varepsilon$.

For a one-sided Bernoulli shift use the same proof with the symbols $x_n, \dots, x_{n+s-1}$ in place of the digits. For a two-sided one take sets $A_i'$ that depend on $x_{-s}, \dots, x_s$, and gaps of at least $2s + 1$.
:::

::: solution exr:wmx-blum-hanson
Subtract the constant $\int f \, d\mu$, so that $\int f \, d\mu = 0$. Let $b_m = \lvert \langle U^m f, f \rangle \rvert$. By @prop:wmx-dense-family $b_m \to 0$, and $b_m \le \lVert f \rVert^2$. For $i \ge j$ we have $\langle U^{n_i} f, U^{n_j} f \rangle = \langle U^{n_i - n_j} f, f \rangle$, because $U$ keeps inner products. So
$$ \Big\lVert \frac1N \sum_{i=1}^{N} f \circ T^{n_i} \Big\rVert^2 \le \frac{1}{N^2} \sum_{i, j = 1}^{N} b_{\lvert n_i - n_j \rvert} . $$
Let $\varepsilon > 0$ and choose $K$ with $b_m < \varepsilon$ for $m \ge K$. The numbers $n_i$ are different integers in increasing order, so $\lvert n_i - n_j \rvert \ge \lvert i - j \rvert$. There are at most $2KN$ pairs with $\lvert i - j \rvert < K$. The right side is at most $\frac{2K}{N} \lVert f \rVert^2 + \varepsilon$, and its upper limit is at most $\varepsilon$.
:::

::: solution exr:wmx-isometry
Let $T$ be weakly mixing. The distance $d : X \times X \to \mathbb{R}$ is continuous, and $d(Tx, Ty) = d(x, y)$. So it is an invariant function of $T \times T$. This product is ergodic by @thm:wmx-forms, so $d$ is equal to a constant $c$ almost everywhere. The set $\{ (x, y) : d(x, y) \ne c \}$ is open. If it is not empty, it contains a product $V \times W$ of nonempty open sets, which has the measure $\mu(V)\mu(W) > 0$. So it is empty, and $d = c$ everywhere. On the diagonal $d = 0$, so $c = 0$, and $X$ is one point.
:::

::: solution exr:wmx-chacon-measure
1. We have $h_0 = 1 = \frac12 (3 - 1)$. If $h_n = \frac12 (3^{n+1} - 1)$, then $3h_n + 1 = \frac12 (3^{n+2} - 3 + 2) = \frac12 (3^{n+2} - 1) = h_{n+1}$. Let $a$ be the length of the first interval. The step from tower $n$ to tower $n + 1$ adds one spacer of the length $3^{-n-1} a$. The sum over $n \ge 0$ is $a (\frac13 + \frac19 + \cdots) = \frac{a}{2}$. For $a = \frac23$ the whole space has the measure $\frac23 + \frac13 = 1$.
2. In step $n$ the spacers have the length $3^{-n-1}$. So the measure of the whole space is $1 + \sum_{n \ge 0} s_n 3^{-n-1}$, and it is finite exactly if $\sum_n s_n 3^{-n} < \infty$. If $s_n = h_n$, then $h_{n+1} = 4 h_n$ and $s_n = 4^n$. The terms $(\frac43)^n$ do not even tend to $0$, so the measure is infinite. The map is then a map with an infinite invariant measure.
:::

::: solution exr:wmx-halmos
All statements are up to null sets. If $T_j \to T$ in $G$, then $m(T_j^{-1}A \mathbin{\triangle} T^{-1}A) = m(A \mathbin{\triangle} T_jT^{-1}A) = m(T(T^{-1}A) \mathbin{\triangle} T_j(T^{-1}A)) \to 0$. By induction $m(T_j^{-n}A \mathbin{\triangle} T^{-n}A) \to 0$ for each $n \ge 1$, because $T_j^{-n}A$ and $T_j^{-1}(T^{-(n-1)}A)$ differ by a set of the measure $m(T_j^{-(n-1)}A \mathbin{\triangle} T^{-(n-1)}A)$. So $T \mapsto m(C \cap T^{-n}D)$ is continuous on $G$ for all Borel sets $C, D$ and each $n$. The topology comes from a metric, so sequences are enough.

*Part 1.* Let $C_1, C_2, \dots$ be the finite unions of intervals $[a, b)$ with rational ends. For $r \ge 1$ let $O_r$ be the set of the $T \in G$ for which there is an $n \ge 1$ with
$$ \lvert m(C_i \cap T^{-n}C_j) - m(C_i)m(C_j) \rvert < \tfrac1r \qquad \text{for all } i, j \le r . $$
$O_r$ is a union over $n$ of open sets, so it is open. We show that $\bigcap_r O_r$ is the set of the weakly mixing maps.

Let $T$ be weakly mixing. By form 2 of @thm:wmx-forms each of the $r^2$ inequalities holds for all $n$ outside a set of density $0$. So some $n$ satisfies all of them, and $T \in O_r$.

Let $T \in O_r$ for each $r$, with the numbers $n_r$. Then $\langle U^{n_r} 1_D, 1_C \rangle \to m(C)m(D)$ for all sets $C, D$ of the list. The intervals with rational ends, with $\emptyset$, form a π-system, so by @lem:wmx-pi-dense the functions $1_C$ span a dense subspace, and as in @exr:wmx-dense-family $\langle U^{n_r} f, g \rangle \to \int f \, dm \int \overline{g} \, dm$ for all $f, g \in L^2$. Let $f$ be an eigenfunction with the eigenvalue $\lambda$. Then $\lvert \langle U^{n_r} f, f \rangle \rvert = \lvert \lambda^{n_r} \rvert \lVert f \rVert^2 = \lVert f \rVert^2$, so $\lvert \int f \, dm \rvert^2 = \lVert f \rVert^2$. This is equality in the inequality of Cauchy and Schwarz for $f$ and $1$, so $f$ is constant. By @thm:wmx-eigenfunctions $T$ is weakly mixing.

*Part 2.* Let $T \in G$, let $A_1, \dots, A_l$ be Borel sets and $\varepsilon > 0$. We look for a weakly mixing $S \in G$ with $m(SA_i \mathbin{\triangle} TA_i) < \varepsilon$ for all $i$. By @lem:indep-approximation we may replace the $A_i$ by unions of dyadic intervals, at the cost of a small part of $\varepsilon$. So it is enough to treat the $q = 2^s$ dyadic intervals $I_1, \dots, I_q$ of one length $2^{-s}$, with $\varepsilon / q$ in place of $\varepsilon$. We write $\varepsilon$ again.

*A permutation of intervals.* Let $0 < \delta < 1$. The sets $TI_i$ divide $[0, 1)$ into parts of measure $\frac1q$. For large $t$ there are disjoint sets $E_1, \dots, E_q$ with union $[0, 1)$, each a union of dyadic intervals of length $2^{-t}$, such that $m(E_i \mathbin{\triangle} TI_i) < \delta$. To get them, approximate the sets $TI_i$. Give each interval that lies in several approximations to the first of them, and the intervals that lie in none to $E_1$. The measure of $E_i$ differs from $\frac1q$ by less than $\delta$. Move intervals of length $2^{-t}$ from the sets that are too large to the sets that are too small, until each has the measure $\frac1q$. At most the measure $q\delta$ is moved, so now $m(E_i \mathbin{\triangle} TI_i) < (q + 1)\delta$. Let $p = 2^t$. Each $I_i$ and each $E_i$ consists of $p/q$ small intervals. So there is a permutation $Q$ of the $p$ small intervals, by translations, with $QI_i = E_i$ for each $i$.

*One cycle.* If two small intervals $J, J'$ lie in different cycles of $Q$ and we exchange their images $QJ$ and $QJ'$, the two cycles become one. If $J$ and $J'$ lie in the same $I_i$, then $QI_i$ does not change. Do this as long as it is possible. At the end each $I_i$ meets only one cycle, so there are at most $q$ cycles. Join them by at most $q - 1$ more exchanges. Each exchange changes $Q$ on a set of measure $2/p$, so $m(QI_i \mathbin{\triangle} E_i) \le 4q/p$. For small $\delta$ and large $t$ we get a $Q$ with one cycle and $m(QI_i \mathbin{\triangle} TI_i) < \varepsilon / 2$. Number the small intervals so that $QJ_j = J_{j+1}$ for $0 \le j < p - 1$ and $QJ_{p-1} = J_0$.

*A tower.* Let $S_0$ be Chacon's map. It is in $G$, it is weakly mixing and so ergodic, and $m$ has no atoms. Let $\eta > 0$. By @thm:prc-rokhlin there is a set $D$ such that $D, S_0D, \dots, S_0^{p-1}D$ are disjoint and their union has a measure above $1 - \eta$. Then $m(D) = b$ with $\frac{1 - \eta}{p} < b \le \frac1p$. We use this fact: for Borel sets $E, F$ with $m(E) = m(F) > 0$ there is a one-to-one map of $E$ onto $F$, up to null sets, that keeps $m$ and is measurable with its inverse. For the proof it is enough to take $F = [0, m(E))$. Let $g(x) = m(E \cap [0, x))$. This function is continuous and increasing in the weak sense, and $m(E \cap \{g < u\}) = u$ for $0 \le u \le m(E)$, so $g$ carries $m$ on $E$ to $m$ on $F$. The intervals on which $g$ is constant are countably many, and they meet $E$ in null sets. On the rest of $E$ the function $g$ is one-to-one. By @lem:mps-inverse we can leave out one more null set, and then the image is a Borel set and the inverse is measurable.

Let $J' \subseteq J_0$ be an interval of length $b$ and $\varphi : D \to J'$ such a map. Put $\varphi(S_0^j x) = Q^j \varphi(x)$ for $x \in D$ and $0 \le j < p$. This maps the tower onto the union of the sets $Q^jJ' \subseteq J_j$. The rest of $[0, 1)$ has the same measure on both sides, and we extend $\varphi$ by a map of the same kind there. So $\varphi \in G$. Let $S = \varphi S_0 \varphi^{-1}$. The map $\varphi$ is a factor map from the system of $S_0$ to the system of $S$, so $S$ is weakly mixing (@exr:wmx-factor). On $Q^jJ'$ with $j < p - 1$ we have $S = Q$. So $S$ and $Q$ differ on a set of measure at most $\eta + \frac1p$, and $m(SI_i \mathbin{\triangle} QI_i) \le 2 (\eta + \frac1p)$. For small $\eta$ and large $t$ this is less than $\varepsilon / 2$, and $m(SI_i \mathbin{\triangle} TI_i) < \varepsilon$.
:::

::: solution exr:wmx-chacon-centralizer
Write $b_n = [0, w_n)$ for the bottom level of tower $n$. It is the disjoint union of its thirds $b_n^1, b_n^2, b_n^3$, and $b_n^1 = b_{n+1}$. Almost every point $x$ has an orbit $(T^t x)$ for all $t \in \mathbb{Z}$, and we use only such points. Its name is the sequence with $0$ at the times $t$ with $T^t x \in B = [0, \frac23)$ and $1$ at the other times. While $x$ goes through tower $n$ from the bottom to the top it reads the word $B_n$. Between two such passes it spends $0$ or $1$ steps outside the tower, because each $B_{m+1} = B_mB_m1B_m$ is a list of words $B_n$ with $0$ or $1$ symbols $1$ between them. So two different visits of a point in $b_n$ are at least $h_n$ steps apart.

*Changes in the word.* For $n \ge 1$ the word $B_n$ consists of words $0010$ with $0$ or $1$ symbols $1$ between them. So any four consecutive symbols contain a $1$, and they contain a $0$ because no two ones are neighbors. Hence among $l$ consecutive symbols of $B_n$ there are at least $\frac l4 - 1$ pairs of neighbors with different symbols.

*Step 1: moved words never fit.* We claim that $c = \inf_{j \ge 1} m(B \mathbin{\triangle} T^{-j}B)$ is positive. For one $j$ the measure is positive. Otherwise $B$ is invariant under $T^j$ up to a null set, but $T^j$ is weakly mixing by @exr:wmx-power-weak, so it is ergodic, and $m(B) = \frac23$. It remains to bound the measure from below for large $j$. Let $k$ be the smallest number with $h_k \ge j$. Then $j \ge h_{k-1} + 1 > \frac13 h_k$. Take $1 \le r \le j - 1$ such that $B_k$ has different symbols at the places $r - 1$ and $r$. By @ex:wmx-chacon the map $T^j$ sends one half of the level $h_k - j + r$ of tower $k$ to the level $r$ and the other half to the level $r - 1$. One of the two is in $B$ and the other is not. So one half of the level $h_k - j + r$ lies in $B \mathbin{\triangle} T^{-j}B$, whatever its own symbol is. There are at least $\frac j4 - 1$ such $r$, so
$$ m(B \mathbin{\triangle} T^{-j}B) \ge \tfrac12 w_k \left( \tfrac j4 - 1 \right) \ge \tfrac{1}{24} h_k w_k - \tfrac12 w_k \ge \tfrac{1}{36} - \tfrac12 w_k . $$
The last bound uses $h_kw_k = 1 - 3^{-k-1} \ge \frac23$. For $j \to \infty$ we have $w_k \to 0$. So the infimum is positive.

*Step 2: three windows.* Let $h = h_n$ with $n \ge 1$, let $y$ be a point, and let $M \ge 0$. Cut out of the name of $y$ the words at the times $[0, h)$, $[h, 2h)$ and $[2h + 1, 3h + 1)$. Suppose that the first and the second differ in at most $M$ places, and the second and the third too. We claim that $y \in T^k b_n$ for some $k$ with $\lvert k \rvert \le 4M + 5$.

Let $t_1$ be the first time $t \ge 0$ with $T^t y \in b_n$. Then $t_1 \le h$. Let $t_0 < t_1 < t_2$ be consecutive visit times in $b_n$, with $t_1 - t_0 = h + s_0$ and $t_2 - t_1 = h + s_1$, where $s_0, s_1 \in \{0, 1\}$.

Let $s_1 = 1$. At the time $t_1 + u$ with $0 \le u < h - t_1$ the point is at the place $u$ of tower $n$. After $h$ more steps it is at the place $u - 1$, if $u \ge 1$. So the first two windows differ at least at each $u$ with $B_n(u) \ne B_n(u - 1)$, and there are at least $\frac14 (h - t_1) - 1$ of them. Hence $h - t_1 \le 4M + 4$. The point $y = T^{-t_0}(T^{t_0}y)$ is in $T^kb_n$ with $k = -t_0 = h + s_0 - t_1 \le 4M + 5$.

Let $s_1 = 0$. At the time $t_1 + u$ with $h - t_1 \le u \le h - 2$, which is in the second window, the point is at the place $u$. After $h + 1$ more steps it is at the place $u + 1$. So the last two windows differ at least at each such $u$ with $B_n(u) \ne B_n(u + 1)$, and there are at least $\frac14 t_1 - 1$ of them. Hence $t_1 \le 4M + 4$, and $k = -t_1$.

*Step 3: $S$ moves $b_n^1$ along the orbit.* Remove the null set where $ST^t = T^tS$ fails for some $t \in \mathbb{Z}$. Let $D = S^{-1}B$. As in the proof of @lem:wmx-full-level there are unions $D_n$ of levels of tower $n$ with $\varepsilon_n = m(D \mathbin{\triangle} D_n) \to 0$. Let $C_n$ be the word of length $h_n$ with $0$ at the places of the levels in $D_n$ and $1$ at the other places. For $x \in b_n$ let $e(x)$ be the number of the $t \in [0, h_n)$ for which exactly one of $T^t x \in D$ and $T^t x \in D_n$ holds. Since $T^t x \in D$ means $T^t Sx \in B$, this is the number of the places where the name of $Sx$ on $[0, h_n)$ differs from $C_n$. The integral of $e$ over $b_n$ is at most $\varepsilon_n$. So $e(x) > \sqrt{\varepsilon_n} \, h_n$ holds only on a set of measure at most $\sqrt{\varepsilon_n} / h_n \le 2 \sqrt{\varepsilon_n} \, w_n$.

A point $x \in b_n^1$ is in $b_n$ at the times $0$, $h_n$ and $2h_n + 1$. Let $G_n$ be the set of the $x \in b_n^1$ for which all three points $x' = x, T^{h_n}x, T^{2h_n + 1}x$ satisfy $e(x') \le \sqrt{\varepsilon_n} \, h_n$. Then
$$ m(b_n^1 \setminus G_n) \le 6 \sqrt{\varepsilon_n} \, w_n . $$
For $x \in G_n$ the three windows of $y = Sx$ in Step 2 are all near $C_n$, so any two of them differ in at most $2 \sqrt{\varepsilon_n} \, h_n$ places. Hence $Sx \in T^k b_n$ with $\lvert k \rvert \le r_n = 8 \sqrt{\varepsilon_n} \, h_n + 5$. We have $r_n / h_n \to 0$. For large $n$ the number $k = k_n(x)$ is unique, since $2r_n < h_n$.

*Step 4: the number is the same for all $x \in G_n$.* Let $x, x' \in G_n$ have the numbers $k$ and $k + j$ with $j \ge 1$. At a time $t \in [0, h_n)$ with $0 \le t + k < h_n$ the name of $Sx$ has the symbol $B_n(t + k)$. So $C_n(t) = B_n(t + k)$ for all these $t$ up to $\sqrt{\varepsilon_n} \, h_n$ of them. The same holds for $k + j$. With $u = t + k$ we get $B_n(u) = B_n(u + j)$ for all $u \in [0, h_n - j)$, up to at most $2 \sqrt{\varepsilon_n} \, h_n + r_n$ of them. The levels of these exceptions, the $j \le 2r_n$ top levels and the rest $R_n$ cover $B \mathbin{\triangle} T^{-j}B$. So
$$ c \le m(B \mathbin{\triangle} T^{-j}B) \le w_n \left( 2 \sqrt{\varepsilon_n} \, h_n + 3 r_n \right) + 3^{-n-1} . $$
The right side tends to $0$. So for large $n$ this is impossible, and $k_n(x) = k_n$ is constant on $G_n$.

*Step 5: the number does not depend on $n$.* For large $n$ the sets $G_n$ and $G_{n+1}$ have a common point $x$. Both lie in $b_n^1 = b_{n+1}$, the set $G_n$ fills it up to the measure $6 \sqrt{\varepsilon_n} \, w_n$, and $m(G_{n+1})$ is near $\frac19 w_n$. Then $T^{-k_n}Sx \in b_n$ and $T^{-k_{n+1}}Sx \in b_{n+1} \subseteq b_n$. So $k_n - k_{n+1}$ is $0$, or its modulus is at least $h_n$. But $\lvert k_n \rvert + \lvert k_{n+1} \rvert \le r_n + r_{n+1}$, and this is less than $h_n$ for large $n$, since $h_{n+1} \le 4h_n$. So $k_n = k_{n+1}$, and there is a number $k$ with $k_n = k$ for all large $n$.

*Step 6: $S = T^k$.* Let $x \in G_n$ and $\lvert k \rvert \le i < h_n - \lvert k \rvert$, and let $z = T^ix$. Then $Sz = T^iSx \in T^{i+k}b_n$, and $T^kz = T^{i+k}x \in T^{i+k}b_n$. This set is one level of tower $n$, so $\lvert Sz - T^kz \rvert < w_n$. The points $z$ of this kind form a set $E_n$ of measure
$$ (h_n - 2 \lvert k \rvert) \, m(G_n) \ge (h_n - 2 \lvert k \rvert) \left( \tfrac13 - 6 \sqrt{\varepsilon_n} \right) w_n \to \tfrac13 . $$
The set of the points that are in infinitely many $E_n$ has a measure of at least $\frac13$, and $Sz = T^kz$ holds on it. The set $\{ z : Sz = T^kz \}$ is invariant under $T$ up to a null set, since $S$ and $T$ commute and $T$ is one-to-one. $T$ is ergodic, so the set has the measure $1$.
:::

::: solution exr:wmx-chacon-compute
Use `Correlation` of @sec:wmx-computing. At the heights $1, 4, 13, 40, 121, 364, 1093$ the program gives $\frac13, \frac49, \frac{13}{27}, \frac{40}{81}, \frac{121}{243}, \frac{364}{729}, \frac{1093}{2187}$. These are the values $\frac12 (1 - 3^{-n-1})$ of @eq:wmx-peaks.

For $1 \le n \le 2000$ the distance to $\frac49$ is larger than $\frac{1}{20}$ for $41$ values of $n$. Up to $123$ they are $1, 9, 27, 41, 42, 54, 81, 108, 120, 121, 122, 123$. From $124$ to $366$ they are $162, 216, 243, 270, 324, 363, 364, 365, 366$. Above $366$ they are $1092$, $1093$, $1094$, $1095$ and $16$ multiples of $27$. The largest value is $\frac{1214}{2187} = 0.5551$ at $n = 729$, so the values at the heights stay away from $\frac49$, but they are not the largest ones. At $n = 1095 = h_6 + 2$ the value is $0.3890$, the smallest one after $n = 1$. The mean distance for $1 \le n \le 2000$ is $0.0145$.
:::

::: solution exr:wmx-lean
```lean
import Mathlib.Dynamics.Ergodic.Ergodic
import Mathlib.MeasureTheory.Measure.Prod

open MeasureTheory

theorem ergodic_of_ergodic_prod {X : Type*} [MeasurableSpace X]
    {μ : Measure X} [IsProbabilityMeasure μ] {T : X → X}
    (hT : MeasurePreserving T μ μ)
    (h : Ergodic (Prod.map T T) (μ.prod μ)) : Ergodic T μ := by
  refine Ergodic.of_preimage_eq hT fun A hA hinv => ?_
  have hinv' : Prod.map T T ⁻¹' (A ×ˢ Set.univ) = A ×ˢ Set.univ := by
    rw [Set.preimage_prod_map_prod, hinv, Set.preimage_univ]
  have h01 := h.prob_eq_zero_or_one
    (hA.prod MeasurableSet.univ).nullMeasurableSet (by rw [hinv'])
  rw [Measure.prod_prod, measure_univ, mul_one] at h01
  rw [Filter.eventuallyEmptyOrUniv_iff']
  rcases h01 with h0 | h1
  · exact Or.inl (ae_eq_empty.2 h0)
  · exact Or.inr (ae_eq_univ.2 ((prob_compl_eq_zero_iff hA).2 h1))
```

The first line reduces the claim to measurable sets with $T^{-1}A = A$. The proof tests the set $A \times X$. If $T^{-1}A = A$, then this set is invariant under $T \times T$ (`hinv'`), and it is measurable. The ergodicity of $T \times T$ gives that its measure is $0$ or $1$ (`h01`). This measure is $\mu(A) \mu(X) = \mu(A)$. The last lines translate the two cases: a set of measure $0$ is almost everywhere equal to $\emptyset$, and a set of measure $1$ to $X$.

The code was checked with Lean 4.36.0 and Mathlib.
:::
