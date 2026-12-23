---
title: Solutions
---

## Check yourself

::: answer chk:kse-opening
1. All $6^n$ words have the same probability, so we need $\log_2 6 = 2.585$ bits per symbol.
2. The word $00 \dots 0$, with the probability $0.9^n$. It is not typical: a typical word has about $\frac{n}{10}$ ones.
:::

::: answer chk:kse-partitions
1. The cells of $\xi$ have the measures $\frac12, \frac14, \frac14$, so $H(\xi) = 1.5$ bits. The cells of $\eta$ have the measures $\frac12, \frac12$, so $H(\eta) = 1$ bit. The join has the measures $\frac5{16}, \frac3{16}, \frac3{16}, \frac1{16}, \frac14$, so $H(\xi \vee \eta) = \frac5{16} \log_2 \frac{16}5 + \frac38 \log_2 \frac{16}3 + \frac14 + \frac12 = 2.1800$ bits. This is less than $2.5$, so the partitions are not independent.
2. By the chain rule $H(\xi \vee \eta) = H(\eta) + H(\xi \mid \eta)$. For finite entropies equality holds exactly if $H(\eta) = 0$, so if $\eta$ has only one cell up to null sets.
3. Cut $[0, 1)$ into intervals of the lengths $p_n = \frac{c}{n (\log n)^2}$ for $n \ge 2$, with $c$ such that the sum is $1$. Here $-\log p_n = \log n + 2 \log \log n - \log c$. This is at least $\frac12 \log n$ for large $n$, so $-p_n \log p_n \ge \frac{c}{2 n \log n}$, and the sum diverges.
:::

::: answer chk:kse-entropy
1. It is $0$. All joins $\xi_0^{n-1}$ are $\xi$, and $\frac1n H(\xi) \to 0$.
2. $a_1 = 1$ gives the bound $1$, $a_2 = 1.4$ gives $\frac{a_2}{2} = 0.7$, and $b_1 = a_2 - a_1 = 0.4$ is the best, all in bits.
3. It is $H(\xi)$, since $H(\xi_0^{n-1}) = n H(\xi)$.
:::

::: answer chk:kse-generators
1. The first has $\log_2 4 = 2$ bits. The second has $\frac12 \cdot 1 + 4 \cdot \frac18 \cdot 3 = 2$ bits.
2. No. A generator with two cells gives an entropy of at most $\log 2$.
3. The stationary vector is $\pi = (\frac13, \frac23)$. The first row has the entropy $0$ and the second $1$ bit. So the entropy is $\frac23$ bits, or $0.4621$.
:::

::: answer chk:kse-rules
1. For the square $2 \cdot 0.9624 = 1.9248$, for the inverse $0.9624$, and for the product with a rotation $0.9624$.
2. The eigenvalue of largest absolute value is $\frac{1 + \sqrt 5}{2}$, so the entropy is $0.4812$. The square of the matrix is the matrix of the cat map, and so the cat map has twice this entropy.
3. There is no direction that $A$ stretches at an exponential rate. The difference of two points of the same cell grows only linearly. So the measure of a cell of $\xi_0^{n-1}$ is not exponentially small.
:::

::: answer chk:kse-smb
1. With the share $s$ of ones it is $-s \log 0.1 - (1 - s) \log 0.9$. The strong law of large numbers gives $s \to 0.1$.
2. The systems of the two coins are the ergodic parts. The limit is $\log 2$ with the probability $\frac12$ and $0.3251$ with the probability $\frac12$. The entropy of $\mu$ is the mean of the two, $0.5091$.
:::

::: answer chk:kse-interval-maps
1. The symbols are independent with the probabilities $\frac14$ and $\frac34$, so the entropy is $H(\frac14, \frac34) = 0.5623$. The slope is $4$ on a set of measure $\frac14$ and $\frac43$ on a set of measure $\frac34$, so $\int \log T' \, dm = \frac14 \log 4 + \frac34 \log \frac43$. This is the same number.
2. The cell $[\frac1\beta, 1)$. Its image is $[0, \beta - 1)$, and $\beta - 1 = 0.618$.
:::

::: answer chk:kse-returns
1. Each word of length $10$ has the measure $2^{-10}$. Kac's theorem gives the mean $1024$ on each cylinder, so the mean is $1024$.
2. The phrases are $1$, $11$, $111$, $1111$. For length $N$ there are about $\sqrt{2N}$ phrases. So the estimate is about $\frac{\sqrt{2N} \log \sqrt{2N}}{N}$ and tends to $0$, which is the entropy of a constant sequence.
3. $\frac{\log 10^4}{\log 27} = 2.79$, so for $n \ge 3$. There are $19683$ words of three symbols, and the sequence has only $10^4$ places.
:::

::: answer chk:kse-variational
1. Here $\lambda = k$ and $r = l$ is constant, so $P_{ij} = \pi_i = \frac1k$. The Parry measure is the Bernoulli measure of $k$ symbols with equal probabilities, and its entropy is $\log k$.
2. Each invariant measure has the entropy $0$. This agrees with @ex:kse-rotation.
3. We use it for the limit $\mu_{n_l}(C) \to \mu(C)$. Weak convergence gives the limit only for sets whose boundary is a null set.
:::

## Solutions

::: solution exr:kse-dyadic
$H = \frac12 \cdot 1 + \frac14 \cdot 2 + 2 \cdot \frac18 \cdot 3 = 1.75$ bits. Ask first for the cell of measure $\frac12$, then for the cell of measure $\frac14$, then for one of the last two. The numbers of questions are $1, 2, 3, 3$ with the probabilities $\frac12, \frac14, \frac18, \frac18$. The mean is $1.75$. No strategy does better, but the exercise does not ask for a proof.
:::

::: solution exr:kse-permutation
Each partition of $X$ has at most $\lvert X \rvert$ cells. So $H(\xi_0^{n-1}) \le \log \lvert X \rvert$ for each $n$, and $\frac1n H(\xi_0^{n-1}) \to 0$.
:::

::: solution exr:kse-die
By @cor:kse-bernoulli the entropy is $\log 6 = 1.7918$, or $2.585$ bits. One toss of a fair coin carries $1$ bit. So $1000$ throws carry the information of about $2585$ tosses.
:::

::: solution exr:kse-largest
By part 1 of @thm:kse-entropy-rules these are the partitions with $k$ cells of the measure $\frac1k$, and the entropy is $\log k$. In the second case let the other cells have the measures $\frac s2$ and $\frac{1 - s}{2}$. Let $\eta$ be the partition into the cell of measure $\frac12$ and its complement. By the chain rule the entropy is $H(\eta) + H(\xi \mid \eta) = \log 2 + \frac12 H(s, 1 - s)$. This is largest for $s = \frac12$. So the measures are $\frac12, \frac14, \frac14$, and the entropy is $1.5$ bits.
:::

::: solution exr:kse-refines
All terms of @eq:kse-conditional-sum with their sign, $-\mu(A \cap B) \log \frac{\mu(A \cap B)}{\mu(B)}$, are at least $0$. The sum is $0$ exactly if each term is $0$. So for all $A$ and $B$ with $\mu(B) > 0$ either $\mu(A \cap B) = 0$ or $\mu(A \cap B) = \mu(B)$. The sum of $\mu(A \cap B)$ over $A$ is $\mu(B)$. So for each such $B$ there is exactly one $A$ with $B \subseteq A$ up to a null set. This says that each $A$ is a union of cells $B$ up to null sets.
:::

::: solution exr:kse-metric
The formula is symmetric. By @exr:kse-refines $d(\xi, \eta) = 0$ exactly if each partition refines the other, so exactly if they agree up to null sets. For the triangle inequality use @eq:kse-triangle with the σ-algebra $\sigma(\zeta)$: $H(\xi \mid \zeta) \le H(\eta \mid \zeta) + H(\xi \mid \eta)$. Exchange $\xi$ and $\zeta$: $H(\zeta \mid \xi) \le H(\eta \mid \xi) + H(\zeta \mid \eta)$. The sum is $d(\xi, \zeta) \le d(\xi, \eta) + d(\eta, \zeta)$.

Part 3 of @prop:kse-rate gives $h_\mu(T, \xi) - h_\mu(T, \eta) \le H(\xi \mid \eta) \le d(\xi, \eta)$, and the same with $\xi$ and $\eta$ exchanged.
:::

::: solution exr:kse-small-generator
By @thm:kse-kolmogorov-sinai and part 1 of @prop:kse-rate, $h_\mu(T) = h_\mu(T, \xi) \le H(\xi) \le \log k$.

Let $h_\mu(T) = \log k$. The number $h_\mu(T, \xi)$ is the infimum of the $\frac1n H(\xi_0^{n-1})$. So $H(\xi_0^{n-1}) \ge n \log k = \log k^n$ for each $n$. The partition $\xi_0^{n-1}$ has at most $k^n$ cells, so by part 1 of @thm:kse-entropy-rules it has $k^n$ cells of the measure $k^{-n}$. Conversely, if all cells have the measure $k^{-n}$, then $H(\xi_0^{n-1}) = n \log k$ and $h_\mu(T, \xi) = \log k$.
:::

::: solution exr:kse-diagonal
For an integer $k \ge 2$ let $S x = kx$ on the circle, and let $\xi$ be the partition into the $k$ intervals $[\frac ik, \frac{i+1}k)$. The cells of $\xi_0^{n-1}$ are the $k^n$ intervals of the length $k^{-n}$. So $\xi$ is a generator, and $h_m(S) = \lim \frac1n \log k^n = \log k$. The map $T$ is the product of the maps for $k = 2$ and $k = 3$, and $m$ on $\mathbb{T}^2$ is the product measure. By part 3 of @prop:kse-rules $h_m(T) = \log 2 + \log 3 = \log 6 = 1.7918$.
:::

::: solution exr:kse-markov-zero
The entropy is $\sum_i \pi_i H(P_{i1}, P_{i2})$ with $\pi_i > 0$. It is $0$ exactly if both rows have the entropy $0$, so if both rows are $(1, 0)$ or $(0, 1)$. The rows $(1, 0), (1, 0)$ have the stationary vector $(1, 0)$, which is not positive, and the same holds for $(0, 1), (0, 1)$. Two matrices remain. The rows $(0, 1), (1, 0)$ have $\pi = (\frac12, \frac12)$. The system has the two sequences $0101\dots$ and $1010\dots$, and the shift exchanges them. The rows $(1, 0), (0, 1)$ allow each positive $\pi$. The system has two constant sequences, and it is not ergodic.
:::

::: solution exr:kse-affine
Let $\zeta$ be a finite partition. Since $\phi$ is concave, $\phi(\lambda(C)) \ge a \, \phi(\mu(C)) + (1 - a) \, \phi(\nu(C))$ for each cell $C$. So $H_\lambda(\zeta) \ge a H_\mu(\zeta) + (1 - a) H_\nu(\zeta)$. On the other side $\lambda(C) \ge a\mu(C)$ and $\lambda(C) \ge (1 - a)\nu(C)$, and $-\log$ decreases. So
$$ \phi(\lambda(C)) \le -a \mu(C) \log\big( a \mu(C) \big) - (1 - a) \nu(C) \log\big( (1 - a) \nu(C) \big) . $$
Add over $C$: $H_\lambda(\zeta) \le a H_\mu(\zeta) + (1 - a) H_\nu(\zeta) + H(a, 1 - a)$, and the last term is at most $\log 2$. Use both inequalities for $\zeta = \xi_0^{n-1}$, divide by $n$ and let $n \to \infty$:
$$ h_\lambda(T, \xi) = a \, h_\mu(T, \xi) + (1 - a) \, h_\nu(T, \xi) . $$
So $h_\lambda(T) \le a \, h_\mu(T) + (1 - a) \, h_\nu(T)$. For the other inequality let $s < h_\mu(T)$ and $t < h_\nu(T)$. Choose finite partitions $\xi_1$ and $\xi_2$ with $h_\mu(T, \xi_1) > s$ and $h_\nu(T, \xi_2) > t$. The join $\xi = \xi_1 \vee \xi_2$ refines both, so $h_\lambda(T) \ge h_\lambda(T, \xi) \ge a s + (1 - a) t$. This holds for all such $s$ and $t$.
:::

::: solution exr:kse-zero
By part 2 of @prop:kse-rate $h_\mu(T, \xi) = H(\xi \mid \xi_1^\infty)$. By part 5 of @thm:kse-entropy-rules this is $0$ exactly if each cell of $\xi$ belongs to $\xi_1^\infty$ up to a null set.

Let $h_\mu(T) = 0$ and $B \in \mathcal{B}$. Take $\xi = \{ B, X \setminus B \}$. Then $B$ belongs to $\xi_1^\infty$ up to a null set. The σ-algebra $T^{-1}\mathcal{B}$ of the sets $T^{-1}C$ contains all sets $T^{-j}B$ with $j \ge 1$, so it contains $\xi_1^\infty$. Hence $B = T^{-1}C$ up to a null set. So a system that loses information at some step, such as the doubling map, has positive entropy.
:::

::: solution exr:kse-not-continuous
Let $\mu$ be the Bernoulli measure for $(\frac12, \frac12)$. By @thm:uqe-periodic-dense there are periodic points whose measures $\mu_j$ converge weakly to $\mu$. The system of $\mu_j$ is a cyclic permutation of a finite set, so $h_{\mu_j}(\sigma) = 0$ by @exr:kse-permutation. But $h_\mu(\sigma) = \log 2$.

For the inequality let $\mu_j \to \mu$ be any convergent sequence, and let $\xi$ be the partition by $x_0$. The cells of $\xi_0^{n-1}$ are cylinders, and their indicator functions are continuous. So $\mu_j(C) \to \mu(C)$ for each cell, and $H_{\mu_j}(\xi_0^{n-1}) \to H_\mu(\xi_0^{n-1})$ for fixed $n$. Since $\xi$ is a generator, $h_{\mu_j}(\sigma) \le \frac1n H_{\mu_j}(\xi_0^{n-1})$. So $\limsup_j h_{\mu_j}(\sigma) \le \frac1n H_\mu(\xi_0^{n-1})$ for each $n$, and the right side tends to $h_\mu(\sigma)$. The entropy can jump up in the limit, but not down.
:::

::: solution exr:kse-skew
By induction $T^j(x, y) = \big( x + j\alpha, \ y + jx + \tfrac{j(j-1)}{2}\alpha \big)$. Let $\xi$ be the partition of $\mathbb{T}^2$ into $N^2$ squares. The point $T^j(x, y)$ is on a side of a square exactly if $x + j\alpha$ or $y + jx + \frac{j(j-1)}{2}\alpha$ is a multiple of $\frac1N$. In the unit square the first condition gives at most $N$ segments. The second gives segments of lines with the slope $-j$. For $(x, y) \in [0, 1)^2$ the number $y + jx$ lies in $[0, j + 1)$, so there are at most $N(j + 1)$ such lines. For all $j < n$ together there are at most
$$ L \le \sum_{j=0}^{n-1} N (j + 2) \le 2 N n^2 $$
lines. Now $L$ lines cut the plane into at most $1 + L + \frac{L(L-1)}{2} \le 1 + L + L^2$ regions, since a new line adds at most one region more than the number of the lines before it. The unit square is convex, so its intersection with a region is connected. On it, no $T^j(x, y)$ with $j < n$ changes its square. So $\xi_0^{n-1}$ has at most $1 + L + L^2$ cells up to null sets, and
$$ \frac1n H(\xi_0^{n-1}) \le \frac1n \log(1 + 2Nn^2 + 4N^2n^4) \to 0 . $$
For $N = 1, 2, 4, 8, \dots$ these partitions refine each other and generate the Borel sets. By part 3 of @thm:kse-kolmogorov-sinai $h_m(T) = 0$.
:::

::: solution exr:kse-typical
*Part 1.* By @thm:kse-smb the functions $-\frac1n \log \mu(\xi_0^{n-1}(x))$ converge to $h$ almost everywhere, and so in measure. For large $n$ the set where they differ from $h$ by more than $\varepsilon$ has a measure below $\varepsilon$. The union of the typical cells is the complement. Let $M$ be the number of the typical cells. Each has at least the measure $e^{-n(h + \varepsilon)}$, and together they have at most $1$. So $M \le e^{n(h + \varepsilon)}$. Each has at most the measure $e^{-n(h - \varepsilon)}$, and together they have more than $1 - \varepsilon$. So $M \ge (1 - \varepsilon) \, e^{n(h - \varepsilon)}$.

*Part 2.* Take at most $e^{n(h - 2\varepsilon)}$ cells. The typical ones among them have together at most the measure $e^{n(h - 2\varepsilon)} e^{-n(h - \varepsilon)} = e^{-n\varepsilon}$. The others have together less than $\varepsilon$, by part 1. For large $n$ the sum is below $2\varepsilon$.
:::

::: solution exr:kse-abramov
Let $\tau$ be the return time to $A$, and $\tau_n(x) = \tau(x) + \tau(T_A x) + \dots + \tau(T_A^{n-1}x)$, the time of return number $n$. The system of $T_A$ and $\mu_A$ is ergodic (@exr:prc-induced-ergodic).

*A partition that knows the return time.* Let $\alpha$ be a finite partition of $A$, and let $\beta$ be the partition of $A$ into the sets $B \cap \{ \tau = k \}$ with $B \in \alpha$ and $k \ge 1$. We show that $H_{\mu_A}(\beta) < \infty$. Let $p_k = \mu_A \{ \tau = k \}$. Since $\log t \le t - 1$,
$$ -\sum_k p_k \log p_k = \sum_k p_k \log \frac{2^{-k}}{p_k} + \sum_k p_k \, k \log 2 \le \sum_k (2^{-k} - p_k) + \log 2 \int \tau \, d\mu_A \le \frac{\log 2}{\mu(A)} $$
by Kac's theorem, where the sums run over the $k$ with $p_k > 0$. The join with $\alpha$ adds at most $\log \lvert \alpha \rvert$. Let $\bar\beta$ be the partition of $X$ with the cells of $\beta$ and the cell $X \setminus A$. It has finite entropy too.

*The words agree.* Let $x \in A$. We claim that
$$ \bar\beta_0^{\tau_n(x) - 1}(x) \ \text{for } T \quad \text{is the same set as} \quad \beta_0^{n-1}(x) \ \text{for } T_A . $$
The $T$-word of $x$ of length $\tau_n(x)$ has cells of $\beta$ at the times $0, \tau_1(x), \dots, \tau_{n-1}(x)$ and the cell $X \setminus A$ at all other times. If $y$ has the same $T$-word, then $y$ visits $A$ at the same times, and at these times it is in the same cells of $\beta$. So $y$ has the same $T_A$-word of length $n$. Conversely let $y$ have the same $T_A$-word of length $n$. The cells of $\beta$ know the return time, so $y$ returns at the same times as $x$ up to the time $\tau_n(x)$. So both $T$-words agree.

*The formula for one partition.* Apply @thm:kse-smb to $T_A$ and $\beta$, and to $T$ and $\bar\beta$ along the lengths $\tau_n(x) \to \infty$. For almost every $x \in A$, with the common cell $C_n$ of the claim,
$$ -\frac1n \log \mu_A(C_n) \to h_{\mu_A}(T_A, \beta) , \qquad -\frac{1}{\tau_n(x)} \log \mu(C_n) \to h_\mu(T, \bar\beta) . $$
The measures $\mu$ and $\mu_A$ differ on $A$ by the factor $\mu(A)$. By @thm:bkh-birkhoff for $T_A$ and Kac's theorem $\frac{\tau_n(x)}{n} \to \frac{1}{\mu(A)}$. So $h_{\mu_A}(T_A, \beta) = \frac{h_\mu(T, \bar\beta)}{\mu(A)}$.

*All partitions.* The space is standard, so there are finite partitions $\alpha_1, \alpha_2, \dots$ of $A$ such that $\alpha_{k+1}$ refines $\alpha_k$, and that generate the Borel sets of $A$. Let $\beta_k$ and $\bar\beta_k$ belong to $\alpha_k$. By part 3 of @thm:kse-kolmogorov-sinai $h_{\mu_A}(T_A, \beta_k) \to h_{\mu_A}(T_A)$. We show that $h_\mu(T, \bar\beta_k) \to h_\mu(T)$. Let $\zeta_k$ be the join of the $T^j \bar\beta_k$ with $\lvert j \rvert \le k$. Then $\zeta_{k+1}$ refines $\zeta_k$. Together these partitions generate a σ-algebra with all sets $T^j E$, where $E \subseteq A$ is a Borel set and $j \in \mathbb{Z}$. Since the system is ergodic, the sets $T^j A$ with $j \ge 0$ cover $X$ up to a null set. So each Borel set $D$ is a countable union of sets $D \cap T^j A = T^j(T^{-j}D \cap A)$, and the $\zeta_k$ generate $\mathcal{B}$ up to null sets. As in part 2 of the proof of @thm:kse-kolmogorov-sinai, $h_\mu(T, \zeta_k) = h_\mu(T, \bar\beta_k)$. So the limit is $h_\mu(T)$, and the formula for $\beta_k$ gives @eq:kse-abramov in the limit.
:::

::: solution exr:kse-krieger
Write $h = h_\mu(T, \eta)$, and let $l$ be the number of the cells of $\eta$. Let the $k$ symbols be $0, 1, \dots, k - 1$. Here $k \ge 2$, since $\log k > h \ge 0$.

*The choices.* Choose $\delta < \frac14$ such that $H(2\delta, 1 - 2\delta) + 2\delta \log l < \varepsilon$. Choose $m \ge 2$ and $\varepsilon' > 0$ with $h + \varepsilon' < (1 - \frac1m) \log k$. The length $n$ comes last, and it is large.

*The code words.* A code word has the length $n$. It starts with the marker, which is $m$ zeros, and then has a $1$. After that come $n - m - 1$ places, numbered from $1$. At the places $m, 2m, 3m, \dots$ and at the last place there is a $1$. The other places are free. At least $(1 - \frac1m)(n - m - 1) - 1$ places are free. So there are at least $k^{(1 - \frac1m)(n - m - 1) - 1}$ code words. For large $n$ this is more than $e^{n(h + \varepsilon')}$, by the choice of $m$ and $\varepsilon'$: the free places pay for the marker.

Consider a sequence of symbols that consists of disjoint code words, with the symbol $1$ at all places outside them. Then $m$ successive zeros occur only at the start of a code word. Indeed, such a block contains no place outside the code words, and it does not reach from one code word into the next, since a code word ends with $1$. In the part after the marker each $m$ successive places contain a $1$. So the marker occurs only at the start of a code word.

*The names.* Take $n$ so large that by @cor:kse-typical, with $\min(\varepsilon', \delta^2)$ in place of $\varepsilon$, there are at most $e^{n(h + \varepsilon')}$ typical cells of $\eta_0^{n-1}$, and their union $G$ has $\mu(X \setminus G) < \delta^2$. Give each typical cell its own code word.

*The tower.* By @thm:prc-rokhlin there is a set $B$ such that $B, TB, \dots, T^{n-1}B$ are disjoint and cover a set of a measure above $1 - \delta$. The sets $T^iB \setminus G$ with $0 \le i < n$ are disjoint, so the sum of their measures is below $\delta^2$. Choose an $i$ with $\mu(T^iB \setminus G) \le \frac{\delta^2}{n}$, and let $F = T^iB$. The sets $F, TF, \dots, T^{n-1}F$ are the images of the first ones under $T^i$. So they are disjoint, and they cover a set of the same measure.

*The partition.* For $x \in F \cap G$ and $0 \le j < n$ give the point $T^jx$ the symbol $j$ of the code word for the cell $\eta_0^{n-1}(x)$, where the symbols are numbered from $0$. Give the symbol $1$ to all other points. Let $\xi$ be the partition by the symbol. It has $k$ cells, some of which may be empty.

*Reading $\eta$ from $\xi$.* The symbols of $\xi$ along an orbit form a sequence of disjoint code words with $1$ outside them. Let $y = T^jx$ with $x \in F \cap G$ and $0 \le j < n$. Look at the symbols of $y$ at the times from $-n$ to $n$. The last start of a marker at a time in $(-n, 0]$ is the time $-j$. From there we read the code word, find the cell $\eta_0^{n-1}(x)$, and so the cell of $T^jx = y$ in $\eta$. Let $\eta'$ be the partition that this rule gives, with the first cell of $\eta$ as the answer where the rule fails. It depends only on the symbols at the times from $-n$ to $n$. So the join of the $T^{-j}\xi$ with $\lvert j \rvert \le n$ refines $\eta'$. The answer is right on the $T^j(F \cap G)$ with $0 \le j < n$. So it is wrong at most on a set $E$ of the measure $\delta + n \cdot \frac{\delta^2}{n} \le 2\delta$.

*The conditional entropy.* Let $\gamma = \{ E, X \setminus E \}$. By @thm:kse-entropy-rules
$$ H(\eta \mid \eta') \le H(\gamma) + H(\eta \mid \gamma \vee \eta') \le H(2\delta, 1 - 2\delta) + 2\delta \log l < \varepsilon . $$
In the second step, $\eta$ is known from $\eta'$ outside $E$, and on $E$ part 1 of the rules gives at most $\log l$. The function $H(t, 1 - t)$ increases for $t \le \frac12$. With $N = n$ this is the first claim, because the finer partition gives a smaller conditional entropy.

*The conclusion.* Let $\xi'$ be the join of the $T^{-j}\xi$ with $\lvert j \rvert \le N$. By part 3 of @prop:kse-rate and @eq:kse-same-rate
$$ h_\mu(T, \eta) \le h_\mu(T, \xi') + H(\eta \mid \xi') < h_\mu(T, \xi) + \varepsilon . $$
Krieger's theorem says more: with a sequence of such steps and corrections that become smaller, one gets a partition with $k$ cells that is a two-sided generator [@krieger1970].
:::

::: solution exr:kse-text
We take the first three chapters of *Alice's Adventures in Wonderland*, which have $N = 29718$ symbols from the $26$ letters and the space. The functions `BlockEntropy` and `ReturnRate` in `examples/N16/entropy/entropy.go` give these values in bits. The return times use the first $14859$ places as starts, and the last column is the share of these starts without a return.

| $n$ | $\frac1n \widehat{H}_n$ | $\widehat{H}_n - \widehat{H}_{n-1}$ | mean of $\frac1n \log_2 R_n$ | no return |
| --- | --- | --- | --- | --- |
| $1$ | $4.0459$ | $4.0459$ | $3.5472$ | $0$ |
| $2$ | $3.6273$ | $3.2087$ | $3.2391$ | $0.002$ |
| $3$ | $3.2137$ | $2.3865$ | $2.8561$ | $0.026$ |
| $4$ | $2.8286$ | $1.6734$ | $2.4617$ | $0.113$ |
| $6$ | $2.2115$ | $0.7984$ | $1.8448$ | $0.415$ |
| $8$ | $1.7705$ | $0.3472$ | $1.4417$ | $0.681$ |

*Why the two differ.* By Kac's theorem and Jensen's inequality the mean of $\log R_n$ on a cylinder $C$ is at most $-\log \mu(C)$. So the return times aim at a number below $\frac1n H(\xi_0^{n-1})$, and the starts without a return are left out. These are the starts with rare words and long return times, so the mean becomes smaller still.

*The case $n = 8$.* We trust neither number. In all cases $\widehat{H}_8 \le \log_2 29718 = 14.86$ bits, and $\widehat{H}_8 = 14.16$ bits is close to this. So $\frac18 \widehat{H}_8$ measures the length of the text. The return times lose two thirds of the starts. With this text only the values for $n \le 3$ have a meaning. They are values for $\frac1n H(\xi_0^{n-1})$, so they are above the entropy: letters depend on more than two letters before them.
:::

::: solution exr:kse-lean
```lean
import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
import Mathlib.Analysis.Convex.Jensen

theorem entropy_le_log {k : ℕ} (hk : 0 < k) (p : Fin k → ℝ)
    (h0 : ∀ i, 0 ≤ p i) (h1 : ∑ i, p i = 1) :
    ∑ i, Real.negMulLog (p i) ≤ Real.log k := by
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  have h := Real.concaveOn_negMulLog.le_map_sum (t := Finset.univ)
    (w := fun _ => (1 : ℝ) / k) (p := p) (fun _ _ => by positivity)
    (by simp [hk'.ne']) (fun i _ => h0 i)
  simp only [smul_eq_mul, ← Finset.mul_sum, h1, mul_one] at h
  have e : Real.negMulLog (1 / (k : ℝ)) = 1 / k * Real.log k := by
    simp [Real.negMulLog, Real.log_inv]
  rw [e] at h
  exact le_of_mul_le_mul_left h (by positivity)
```

The proof is Jensen's inequality for the concave function `Real.negMulLog` with the weights $\frac1k$, as in part 1 of @thm:kse-entropy-rules. The code was checked with Lean 4.36.0 and Mathlib.
:::
