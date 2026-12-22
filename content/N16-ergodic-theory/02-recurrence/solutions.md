---
title: Solutions
---

## Check yourself

::: answer chk:prc-opening
1. Modulo $2$ the matrix is $A = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$, and $A^2 = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$, $A^3 = I$. The period is $3$.
2. The picture is back when each pixel lies at a place that had the same color. The pixels need not be at their own places. A picture of one color returns after one step.
:::

::: answer chk:prc-poincare
1. In the step $N\mu(B) \le 1$. With $\mu(X) = \infty$ the disjoint sets of equal measure give no bound.
2. Each point is back at each time $n \ge 1$, and $B = \emptyset$.
3. There is none. The point $T^n x$ is in $[0, \frac12)$ exactly if the binary digit of $x$ with the number $n + 1$ is $0$. If the orbit of $x \in [0, \frac12)$ never returned, the digits of $x$ would be $0, 1, 1, 1, \dots$ Then $x = \frac12$, which is not in the set.
:::

::: answer chk:prc-return
1. $T^4$ is the identity, and $A$ is disjoint from $T^{-n}A$ for $n = 1, 2, 3$. So $r_A = 4$ on $A$, and the integral is $4 \cdot \frac18 = \frac12$. The points that ever enter $A$ are those of the four intervals $[\frac j4, \frac j4 + \frac18)$, with the measure $\frac12$.
2. For $00$ we have $e_0 = 1 + \frac12 e_1 + \frac12 e_0$ and $e_1 = 1 + \frac12 e_0$, so $e_0 = 6$. For $01$ we wait $2$ tosses on average for the first $0$, and then $2$ for the first $1$, together $4$. The mean return time is $4$ for both.
3. By Kac's theorem $\int_A \big( \frac{1}{\mu(A)} - r_A \big) \, d\mu = 1 - 1 = 0$. The integrand is not negative, so it is $0$ almost everywhere on $A$.
:::

::: answer chk:prc-towers
1. $B = [0, \frac14) \cup [\frac12, \frac34)$, and $T^{-1}B$ is the rest of the circle. The theorem does not apply because the rotation by $\frac14$ is not ergodic.
2. With $k = 0$ the set $B$ would contain $A = E_0$. A point $x$ of $A$ can enter $B$ again after fewer than $n$ steps, for example if $Tx \in A$. Then $B$ and $T^{-1}B$ are not disjoint.
:::

::: answer chk:prc-return-bounds
1. No. The $9 \cdot 10^{2j}$ numbers with $2j + 1$ digits are a block without an element of the set, and $j$ is as large as we like.
2. For the doubling map $\mu(A \cap T^{-n}A) = \frac14$ for each $n \ge 1$, since this set is given by two binary digits. So $R_A$ contains all $n \ge 1$. In the second case $T^{-n}A = A$ for even $n$, and $T^{-n}A$ is disjoint from $A$ for odd $n$. So $R_A$ consists of the even numbers.
:::

::: answer chk:prc-vdw
1. The distance of $T^{jn}x$ and $x$ is the distance of $jn\alpha$ to the nearest integer. It does not depend on $x$. So all points satisfy it for the same $n$, namely those for which $jn\alpha$ is nearer than $\varepsilon$ to an integer for $1 \le j \le k$. It is enough that $n\alpha$ is nearer than $\frac\varepsilon k$ to an integer.
2. $W(r, 2) = r + 1$, because two numbers of the same color are a progression, and $r$ numbers can have different colors. $W(1, k) = k$.
:::

::: answer chk:prc-infinite
1. $D = \{ y \ne 0 \}$ up to a null set, and $C$ is a null set. For $y \ne 0$ the map moves the point by $y$ in its row. The sets $\{ 0 \le x < y \}$ and $\{ y < x \le 0 \}$ are wandering, and their images under all $T^n$ fill $\{ y \ne 0 \}$.
2. Yes. For $0 \le i < j$ we have $T^{-i}W \cap T^{-j}W = T^{-i}(W \cap T^{-(j-i)}W) = \emptyset$.
:::

::: answer chk:prc-computing
1. After $01$ the state is $01$. At $t = 1$ half of the mass is at $10$ and half at $11$. At $t = 2$ the state $10$ sends $\frac14$ to $00$ and $\frac14$ to $01$, and $11$ sends $\frac14$ to $10$ and $\frac14$ to $11$. So $P(r = 2) = \frac14$, and this mass is taken away. At $t = 3$ the states $00$ and $10$ send $\frac18$ each to $01$, so $P(r = 3) = \frac14$.
2. The coloring of $1, \dots, m$ is good, so each progression in it has two colors. A new one must contain $m + 1$, and this is its last term.
:::

## Solutions

::: solution exr:prc-permutation
Let $\ell$ be the length of the cycle of $x \in A$. Then $T^{j\ell}x = x$ for all $j \ge 1$, so $x$ returns to $A$ infinitely often. No null set is needed.

For $A = \{x\}$ we have $r_A(x) = \ell$. The integral in @eq:prc-kac is $\ell \cdot \frac1n$. The points that ever enter $A$ are the $\ell$ points of the cycle, with the measure $\frac{\ell}{n}$. For a point of the cycle outside $A$, $r_A$ is the number of steps to $x$, and outside the cycle $r_A = \infty$.
:::

::: solution exr:prc-doubling
Let $x \in A$ have the binary digits $0, d_2, d_3, \dots$ Then $T^n x \in A$ exactly if $d_{n+1} = 0$. So $r_A(x) = n$ exactly if $d_2 = \dots = d_n = 1$ and $d_{n+1} = 0$. These are $n$ conditions on independent digits, so $\mu_A(r_A = n) = 2^{-n}$. The mean is $\sum_{n \ge 1} n 2^{-n} = 2 = 1/m(A)$, as Kac's theorem says.
:::

::: solution exr:prc-integers
The sets $T^{-n}B$ are still disjoint and have the same measure as $B$. The step $N \mu(B) \le \mu(X)$ gives nothing for $\mu(X) = \infty$. The set $A = \{0\}$ is a counterexample: $0$ never returns.

The orbit of $x$ is $x, x + 1, x + 2, \dots$ So $x$ returns to $A$ infinitely often exactly if $A$ has infinitely many elements above $x$. This holds for each $x \in A$ exactly if $A$ is empty or not bounded above.
:::

::: solution exr:prc-cat-square
By @thm:prc-kac the mean is $1/m(S) = 16$.

For $(x, y) \in S$ we have $2x + y < \frac34$ and $x + y < \frac12$, so nothing is reduced modulo $1$. Hence $T(x, y) \in S$ exactly if $2x + y < \frac14$, and then $x + y < \frac14$ also holds. These points form a triangle with the legs $\frac18$ and $\frac14$. Its area is $\frac{1}{64}$, a quarter of $m(S) = \frac{1}{16}$. So the mean $16$ comes from many early returns and some late ones.
:::

::: solution exr:prc-soon-sharp
Let $X = \mathbb{Z}/N$, give each point the measure $\frac1N$, and let $Tx = x + 1$ and $A = \{0\}$. Then $T^{-n}A = \{-n\}$, and this is disjoint from $A$ for $1 \le n < N$. So the first $n$ in @prop:prc-soon can be as large as $1/\mu(A)$.
:::

::: solution exr:prc-induced-ergodic
Let $E \subseteq A$ have positive measure, and let $T_A^{-1}E = E$ up to a null set. We show that $\mu_A(E) = 1$. Let $F = \bigcup_{n \ge 0} E_n(E)$ be the set of the points that enter $A$ first at a point of $E$. The first part of @lem:prc-entry gives
$$ T^{-1}F = \bigcup_{n \ge 1} E_n(E) \cup T_A^{-1}E , \qquad F = \bigcup_{n \ge 1} E_n(E) \cup E . $$
So $T^{-1}F = F$ up to a null set. The system is ergodic, so $\mu(F)$ is $0$ or $1$ by @thm:mps-ergodic-forms. Since $E \subseteq F$, it is $1$. The sets $E_n(E)$ with $n \ge 1$ do not meet $A$, so $F \cap A = E$. Hence $\mu(E) = \mu(F \cap A) = \mu(A)$.
:::

::: solution exr:prc-differences
Choose $N$ with $N \mu(A) > 1$. The sets $T^{-n_1}A, \dots, T^{-n_N}A$ all have the measure $\mu(A)$. If they met pairwise in null sets, their union would have the measure $N\mu(A) > 1$. So there are $i < j$ for which $T^{-n_i}A \cap T^{-n_j}A = T^{-n_i}(A \cap T^{-(n_j - n_i)}A)$ has positive measure. This is the measure of $A \cap T^{-(n_j - n_i)}A$.
:::

::: solution exr:prc-vdw-finite
Suppose that for some $r$ and $k$ each $N$ has a coloring $c_N$ of $1, \dots, N$ without a progression of $k$ terms in one color. Infinitely many of the $c_N$ give the same color to $1$. Among these, infinitely many give the same color to $2$, and so on. Let $c(m)$ be the color found in step $m$. This is a coloring of all positive integers. For each $m$ some $c_N$ with $N \ge m$ agrees with $c$ on $1, \dots, m$.

By @thm:prc-vdw the coloring $c$ has a progression of $k$ terms in one color. Let $m$ be its last term. A coloring $c_N$ that agrees with $c$ on $1, \dots, m$ has the same progression, and this is a contradiction.
:::

::: solution exr:prc-colorings
Let $c_i$ be the color of $i$. After an exchange of the colors, $c_5 = \mathrm{R}$.

*Case $c_4 = \mathrm{R}$.* The progressions $3, 4, 5$ and $4, 5, 6$ force $c_3 = c_6 = \mathrm{B}$. The conditions that are left are: not both $c_2, c_8$ are R (from $2, 5, 8$), not both $c_1, c_7$ are R (from $1, 4, 7$), not both $c_7, c_8$ are B (from $6, 7, 8$), and not both $c_1, c_2$ are B (from $1, 2, 3$). If $c_8 = \mathrm{R}$, then $c_2 = \mathrm{B}$, $c_1 = \mathrm{R}$ and $c_7 = \mathrm{B}$. If $c_8 = \mathrm{B}$, then $c_7 = \mathrm{R}$, $c_1 = \mathrm{B}$ and $c_2 = \mathrm{R}$. This gives RBBRRBBR and BRBRRBRB.

*Case $c_4 = \mathrm{B}$.* If $c_3 = \mathrm{R}$, then $1, 3, 5$ and $3, 5, 7$ force $c_1 = c_7 = \mathrm{B}$, and $1, 4, 7$ are all B. So $c_3 = \mathrm{B}$. Then $c_2 = \mathrm{R}$ (from $2, 3, 4$), $c_8 = \mathrm{B}$ (from $2, 5, 8$), $c_6 = \mathrm{R}$ (from $4, 6, 8$), $c_7 = \mathrm{B}$ (from $5, 6, 7$) and $c_1 = \mathrm{R}$ (from $1, 4, 7$). This gives RRBBRRBB.

A check of the $12$ progressions in $1, \dots, 8$ shows that all three colorings are good. With the exchange of the colors there are six.
:::

::: solution exr:prc-waiting
For $n \ge 1$ and $x \in X$ we have $r_A(x) = n$ exactly if the orbit of $Tx$ enters $A$ first at the time $n - 1$. So $\{ x \in X : r_A(x) = n \} = T^{-1}E_{n-1}$. By @eq:prc-kac-tail its measure is $\mu(E_{n-1}) = \mu(A \cap \{ r_A \ge n \})$. Since the system is ergodic, $r_A < \infty$ almost everywhere (@thm:mps-ergodic-forms). Hence
$$ \int_X r_A \, d\mu = \sum_{n \ge 1} n \, \mu( A \cap \{ r_A \ge n \} ) = \int_A \sum_{n = 1}^{r_A} n \, d\mu = \frac12 \int_A r_A (r_A + 1) \, d\mu . $$
The terms are not negative, so the sum and the integral can be exchanged (@prop:mct-series). Both sides may be $\infty$.

For the word $000$ the right side is $12$. Now start the count after the first toss of $x$. The word is then complete after $r_A + 2$ tosses, and this gives the $14$ tosses of @ex:prc-coin.
:::

::: solution exr:prc-aperiodic
*The sets $F_i$.* Since the space is standard, we may take for $X$ a Borel subset of a compact metric space (@def:mps-standard). Let $U_1, U_2, \dots$ be a countable base of its open sets. Choose $N > \frac{n}{\varepsilon}$ and put
$$ F_i = U_i \setminus \bigcup_{1 \le j < N} T^{-j}U_i . $$
For $x \in F_i$ and $1 \le j < N$ the point $T^j x$ is not in $U_i$, so $F_i \cap T^{-j}F_i = \emptyset$. If $x$ is not periodic, then the points $Tx, \dots, T^{N-1}x$ differ from $x$. So some $U_i$ contains $x$ and none of them, and $x \in F_i$. Hence the $F_i$ cover almost all of $X$.

*A small set that almost every orbit enters.* Let $i(x)$ be the least $i$ such that $T^m x \in F_i$ for infinitely many $m$. Almost every $x$ is in some $F_i$ and returns to it infinitely often (@thm:prc-poincare), so $i(x)$ exists almost everywhere. Also $i(Tx) = i(x)$. Let
$$ A = \bigcup_{i \ge 1} \{ x \in F_i : i(x) = i \} . $$
Let $0 \le a < b < N$, and suppose that $x \in T^{-a}A \cap T^{-b}A$. With $i = i(x) = i(T^a x) = i(T^b x)$ both $T^a x$ and $T^b x$ are in $F_i$. But $F_i \cap T^{-(b-a)}F_i = \emptyset$. So $A, T^{-1}A, \dots, T^{-(N-1)}A$ are pairwise disjoint, and $\mu(A) \le \frac1N < \frac\varepsilon n$. If $i(x) = i$, the orbit of $x$ visits $F_i$ infinitely often, and each such visit is a visit to $A$. So almost every $x$ enters $A$.

*The tower.* The proof of @thm:prc-rokhlin uses only two facts about $A$: that $\mu(A) < \frac{\varepsilon}{n}$, and that almost every point enters $A$. So it gives the tower without a change.
:::

::: solution exr:prc-conservative
*Part 1.* Let $T$ be conservative and $A \in \mathcal{B}$. The set $B = A \setminus \bigcup_{n \ge 1} T^{-n}A$ is wandering, as the proof of @thm:prc-poincare shows. So $\mu(B) = 0$. A point of $A$ that returns only finitely often is in $\bigcup_{n \ge 0} T^{-n}B$, a null set. For the converse let $W$ be wandering. No point of $W$ returns to $W$. By assumption almost every point of $W$ returns, so $\mu(W) = 0$.

*Part 2.* Let $T$ be invertible. For $E \in \mathcal{B}$ let $O(E) = \bigcup_{n \in \mathbb{Z}} T^n E$. This set satisfies $T O(E) = O(E)$. Let $D$ be the union of the wandering sets $W_1, W_2, \dots$, and put
$$ P_i = W_i \setminus \bigcup_{j < i} O(W_j) , \qquad W = \bigcup_{i \ge 1} P_i . $$

The sets $T^n W$ are pairwise disjoint. For this it is enough that no $x \in W$ has $T^n x \in W$ with $n \ge 1$. Let $x \in P_i$ and $T^n x \in P_j$. If $i = j$, then $x$ and $T^n x$ are in the wandering set $W_i$, which is impossible. If $i < j$, then $T^n x \in O(W_i)$, and if $i > j$, then $x \in O(W_j)$. The definitions of $P_j$ and $P_i$ exclude this.

The union of the $T^n W$ is $O(W)$. It contains $D$: if $W_j \subseteq O(W)$ for all $j < i$, then $O(W_j) \subseteq O(W)$ for these $j$, and $W_i \subseteq P_i \cup \bigcup_{j < i} O(W_j) \subseteq O(W)$. For the other inclusion $W \subseteq D$, and $T^{-1}D = D$ up to a null set by part 1 of the theorem. The maps $T$ and $T^{-1}$ carry null sets to null sets, so $T^n D = D$ up to null sets for all $n \in \mathbb{Z}$. Hence $O(W) \subseteq D$ up to a null set.
:::

::: solution exr:prc-divergence
Let $W$ be wandering and $0 \le n \le N$. The map $T^{N-n}$ keeps $\mu$, so
$$ \int_W f(T^n x) \, d\mu = \int_X (1_W \cdot f \circ T^n) \circ T^{N-n} \, d\mu = \int_{T^{-(N-n)}W} f(T^N x) \, d\mu . $$
The sets $T^{-(N-n)}W$ with $0 \le n \le N$ are disjoint. We add the equations and get
$$ \int_W \sum_{n=0}^{N} f(T^n x) \, d\mu \le \int_X f(T^N x) \, d\mu = \int_X f \, d\mu < \infty . $$
For $N \to \infty$ the sum on the left grows to $\infty$ almost everywhere. By monotone convergence (@thm:mct-monotone) the left side would tend to $\infty$ if $\mu(W) > 0$. So $\mu(W) = 0$. The map need not be invertible.
:::

::: solution exr:prc-cat-period
We compute with matrices modulo $N$. The matrix $A$ has the trace $3$ and the determinant $1$, so $A^2 = 3A - I$. By induction each power of $A$ is in the set $R = \{ aI + bA : a, b \in \mathbb{Z}/N \}$. This set has at most $N^2$ elements, and one of them is the zero matrix. A power of $A$ is invertible, so it is not zero.

Let $p$ be the period. The powers $A, A^2, \dots, A^p$ are different, because $A^i = A^j$ with $i < j$ gives $A^{j-i} = I$ and so $j - i \ge p$. Hence $p \le N^2 - 1$. The proof does not use that $N$ is a prime, only that $N \ge 2$.
:::

::: solution exr:prc-boshernitzan
Let $H = \mathcal{H}^\beta(X) < \infty$. For each $\delta > 0$ the space has a countable cover by sets of diameter at most $\delta$, so it is separable. Hence $x \mapsto d(T^n x, x)$ is a Borel function. Let $Z$ be the set of the $x$ with $n^{1/\beta} d(T^n x, x) \to \infty$, and suppose that $\mu(Z) > 0$. Choose $K > 0$ with $K^{-\beta}(H + 1) < \frac13 \mu(Z)$.

*A good part of $Z$.* For $x \in Z$ there is a $p$ with $n^{1/\beta} d(T^n x, x) \ge K$ for all $n \ge p$. The sets of the $x \in Z$ for which a given $p$ works increase to $Z$ for $p \to \infty$. So there is a $p$ whose set $A$ has $\mu(A) \ge \frac12 \mu(Z)$. No point of $Z$ is periodic, since a periodic point has $d(T^n x, x) = 0$ for infinitely many $n$. So for each $x \in A$ the distances $d(T^n x, x)$ with $1 \le n < p$ have a positive minimum. Hence there is a $\delta > 0$ such that the set $A'$ of the $x \in A$ with $d(T^n x, x) \ge \delta$ for $1 \le n < p$ has $\mu(A') \ge \frac13 \mu(Z)$.

*A cover.* By the definition of $\mathcal{H}^\beta$ there is a cover of $X$ by sets $U_1, U_2, \dots$ with diameters $\rho_i < \delta$ and $\sum_i \rho_i^\beta \le H + 1$. We may take closed sets, because a set and its closure have the same diameter. Let $B_i = A' \cap U_i$.

*Kac's theorem.* Suppose that $\mu(B_i) > 0$. By @thm:prc-kac the integral of the return time $r$ to $B_i$ over $B_i$ is at most $1$. So there is a point $x \in B_i$ with $r = r(x) \le 1/\mu(B_i)$. Both $x$ and $T^r x$ are in $U_i$, so $d(T^r x, x) \le \rho_i < \delta$. By the choice of $A'$ this excludes $r < p$. So $r \ge p$, and
$$ K \le r^{1/\beta} d(T^r x, x) \le \mu(B_i)^{-1/\beta} \rho_i . $$
Hence $\mu(B_i) \le K^{-\beta} \rho_i^\beta$. This also holds if $\mu(B_i) = 0$. We add over $i$ and get $\mu(A') \le K^{-\beta}(H + 1) < \frac13 \mu(Z)$, a contradiction. So $\mu(Z) = 0$.
:::

::: solution exr:prc-gallai
*Part 1.* We follow the proof of @lem:prc-minimal-return, with a group in place of the powers of $T$. Let $G$ be the group of all products of powers of the $T_j$, with exponents in $\mathbb{Z}$. It is countable, and its elements commute.

*A minimal set for $G$.* Let $U_1, U_2, \dots$ be a countable base of the open sets of $X$, and $Y_0 = X$. Let $Y_i = Y_{i-1} \setminus \bigcup_{g \in G} gU_i$ if this set is not empty, and $Y_i = Y_{i-1}$ else. The sets $Y_i$ are closed, not empty and decreasing, and $gY_i = Y_i$ for $g \in G$. So $M = \bigcap_i Y_i$ has these properties too. For $x \in M$ the orbit $Gx$ is dense in $M$: suppose that it does not meet $U_i$. Then $x$ lies in $Y_{i-1} \setminus \bigcup_g gU_i$, so $M \subseteq Y_i$ does not meet $U_i$ either.

Let $U \subseteq M$ be open in $M$ and not empty. Each orbit meets $U$, so the sets $g^{-1}U$ cover $M$. By compactness there are $g_1, \dots, g_q \in G$ with $M = g_1^{-1}U \cup \dots \cup g_q^{-1}U$.

*Claim.* For $l \ge 0$, for $R_1, \dots, R_l \in G$ and for each nonempty open $U \subseteq M$ there is an $n \ge 1$ such that $U \cap R_1^{-n}U \cap \dots \cap R_l^{-n}U$ is not empty.

We use induction on $l$, and for $l = 0$ there is nothing to prove. Let $l \ge 1$, and let $S_j = R_j R_l^{-1}$ for $1 \le j < l$. We build nonempty open sets $V_s$, numbers $n_s \ge 1$ and $a_s \in \{ g_1, \dots, g_q \}$ with $V_s \subseteq a_s^{-1}U$ for $s \ge 0$, and $R_j^{n_s}V_s \subseteq V_{s-1}$ for $s \ge 1$ and $1 \le j \le l$. Let $V_0 = g_1^{-1}U$ and $a_0 = g_1$. If $V_{s-1}$ is given, the claim for $S_1, \dots, S_{l-1}$ gives an $n_s \ge 1$ for which
$$ W = V_{s-1} \cap S_1^{-n_s}V_{s-1} \cap \dots \cap S_{l-1}^{-n_s}V_{s-1} $$
is not empty. The open set $R_l^{-n_s}W$ meets some $a_s^{-1}U$. Let $V_s$ be their intersection. For $y \in V_s$ the point $w = R_l^{n_s}y$ is in $W \subseteq V_{s-1}$, and $R_j^{n_s}y = S_j^{n_s}w$ is in $V_{s-1}$ for $j < l$.

Among $a_0, \dots, a_q$ two are equal, say $a_s = a_t = a$ with $s < t$. Let $n = n_{s+1} + \dots + n_t$ and $y \in V_t$. Then $R_j^n y \in V_s \subseteq a^{-1}U$ for $1 \le j \le l$, and $y \in a^{-1}U$. So $z = ay$ is in $U$, and $R_j^n z = a R_j^n y$ is in $U$ for all $j$. This proves the claim.

Now let $U$ be a ball in $M$ with radius $\frac\varepsilon2$. The claim for $T_1, \dots, T_l$ gives an $x \in U$ and an $n \ge 1$ with $T_j^n x \in U$ for all $j$. So $d(T_j^n x, x) < \varepsilon$.

*Part 2.* Let $F = \{ f_1, \dots, f_l \}$. A coloring is a point $c$ of the space $\Sigma$ of all functions from $\mathbb{Z}^d$ to a set of $r$ symbols. For $s \ne s'$ in $\Sigma$ let $d(s, s') = 2^{-m}$, where $m$ is the least value of $\max_i |v_i|$ over the points $v$ with $s(v) \ne s'(v)$. This is a metric in which convergence means that the symbols at each place are constant from some time on. By a diagonal sequence $\Sigma$ is compact. Moreover $d(s, s') < 1$ exactly if $s(0) = s'(0)$.

For $f \in \mathbb{Z}^d$ let $(T_f s)(v) = s(v + f)$. These maps are homeomorphisms of $\Sigma$ that commute. Let $X$ be the closure of $\{ T_a c : a \in \mathbb{Z}^d \}$. It is compact, and each $T_f$ maps it onto itself. Part 1 for $T_{f_1}, \dots, T_{f_l}$ on $X$ and $\varepsilon = 1$ gives $x \in X$ and $n \ge 1$ with
$$ x(nf_j) = (T_{f_j}^n x)(0) = x(0) , \qquad 1 \le j \le l . $$
Some $T_a c$ agrees with $x$ at the finitely many places $nf_1, \dots, nf_l$. So $c(a + nf_j) = x(nf_j) = x(0)$ for all $j$, and $a + nF$ has one color.
:::

::: solution exr:prc-vdw-compute
The function `Longest` of the package extends a coloring as in @alg:prc-vdw. It gives a new color only in the order $0, 1, 2, \dots$, which removes the colorings that differ only in the names of the colors. The test of a new color is this part of the program:

```go file=examples/N16/recurrence/recurrence.go region=ends
n := len(c)
for d := 1; (k-1)*d < n; d++ {
    j := 1
    for j < k && c[n-1-j*d] == c[n-1] {
        j++
    }
    if j == k {
        return true
    }
}
return false
```

The longest colorings have $8$, $26$ and $34$ places, so $W(2, 3) = 9$, $W(3, 3) = 27$ and $W(2, 4) = 35$. For $r = 2$ and $k = 3$ they are RRBBRRBB, RBRBBRBR and RBBRRBBR, as in @exr:prc-colorings. For $r = k = 3$ there are $8$, for example RRBBRRBGBGGRGRRBRBBGRGGBGB. For $r = 2$ and $k = 4$ there are $14$, for example RRBRRRBBBRBRRBRRRBBBRBRRBRRRBBBRBB.

For different lengths the names of the colors matter, so the function `Mixed` tries both colors for each number, and tests R with $3$ and B with $k$. The least $N$ is $18$ for $k = 4$, $22$ for $k = 5$ and $32$ for $k = 6$.
:::

::: solution exr:prc-lean
The permutations of a finite set form a finite group. So $\sigma$ has a finite order $n \ge 1$, and $\sigma^n$ is the identity. The number $n$ works for all $x$ at once.

```lean
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Data.Fintype.Perm

theorem exists_return {α : Type*} [Finite α] (σ : Equiv.Perm α) (x : α) :
    ∃ n : ℕ, 1 ≤ n ∧ (σ ^ n) x = x :=
  ⟨orderOf σ, orderOf_pos σ, by rw [pow_orderOf_eq_one, Equiv.Perm.one_apply]⟩
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
