---
title: Solutions
---

## Check yourself

::: answer chk:uqe-opening
1. Take $F(x, y) = (x + \alpha, y + x + \alpha)$ and the point $(0, 0)$. If $F^n(0, 0) = (n\alpha, \frac{n(n+1)}{2}\alpha)$, then the next second coordinate is $\frac{n(n+1)}{2}\alpha + (n + 1)\alpha = \frac{(n+1)(n+2)}{2} \alpha$.
2. The number $\alpha = \log_{10} 2$ is irrational, but $\log_{10} 10 = 1$. For $\alpha = 1$ the orbit of $(0, 0)$ is one point, and $F$ keeps many measures.
3. For example $\frac12(\delta_0 + \delta_{1/2})$ and $m$.
:::

::: answer chk:uqe-measures
1. For $Tx = \frac x2$ we have $T^n x \to 0$ for each $x$, so $\int f \, d\mu = \int f \circ T^n \, d\mu \to f(0)$. So $M(X, T) = \{\delta_0\}$. The identity keeps each measure, so $M(X, T)$ consists of all weights $(p_1, p_2, p_3)$ with $p_i \ge 0$ and the sum $1$, a triangle.
2. No, it is not an extreme point. Let $E$ be the set of @thm:uqe-extreme, the points at which the averages of $1_B$ tend to $\mu(B)$. It is invariant, $T^{-1}E = E$, and it has the measure $\frac12$.
3. The set of the numbers that are normal in base $2$, or $\mathbb{T} \setminus \{0\}$.
:::

::: answer chk:uqe-generic
1. The share of the symbol $0$ tends to $0$, since there are at most $1 + \log_2 N$ of the places $1, 2, 4, \dots$ up to $N$. A word of length $l$ that contains a $0$ also has the share $0$. So $x$ is generic for $\delta_{111\ldots}$. No shifted sequence $\sigma^n x$ is $111\ldots$, so the orbit is in $U$ all the time, and $\delta_{111\ldots}(U) = 0$. The boundary of $U$ is the point $111\ldots$, and it has the measure $1$. So the hypothesis of the lemma fails.
2. For @cor:sw-separable: the space $C(X)$ has a countable dense set. The uniform bound of the functions uses it too.
3. Take the period $0^n 1^n$, with $n$ zeros and then $n$ ones. For a word $w$ of length $l$ that is $0^l$ or $1^l$ the measure of $[w]$ is $\frac{n - l + 1}{2n}$ for $l \le n$, which tends to $\frac12$. Each other word of length $l$ occurs at most $2(l - 1)$ times in a period, and its measure tends to $0$.
:::

::: answer chk:uqe-groups
1. The group is not abelian. By @thm:uqe-group-rotation an ergodic rotation makes the group abelian. Or directly: the powers of an element are at most three.
2. $\tau(2201\ldots) = 0011\ldots$, since the two digits $2$ become $0$ and carry into the third digit. The point $222\ldots$ is sent to $000\ldots$
3. No. For $k = (-2, 2)$ we get $k \cdot \alpha = 1$. The function $e_k(x) = e^{2\pi i(2x_2 - 2x_1)}$ is continuous, invariant and not constant.
:::

::: answer chk:uqe-skew
1. Then $c$ is a constant vector, and $F$ is the rotation of $\mathbb{T}^d$ by it. The theorem says that a rotation of the torus that is ergodic for $m$ is uniquely ergodic. This is part of @thm:uqe-group-rotation.
2. In the second step: the image $\pi_*\rho$ lies in $M(X, T)$, and this set has the one element $\nu$.
3. Yes, with $T = R_{\sqrt2}$ and the constant $c = \sqrt3$. It is uniquely ergodic by @ex:uqe-torus.
:::

::: answer chk:uqe-weyl
1. $\alpha = 3! \cdot \frac{\sqrt2}{6} = \sqrt2$.
2. Yes, the coefficient $\sqrt5$ of $n$ is irrational. The proof takes $j = 1$ and $s = 3$.
3. The numbers $n! \, e$ are no values of a polynomial in $n$.
:::

::: answer chk:uqe-substitutions
1. No. The letter $0$ does not occur in $\zeta^n(1) = 1$. The language consists of the words $1^l$ and $01^l$. In a two-sided sequence a $0$ would have a letter before it, and no word of the language has a $0$ at a place after the first. So only the constant sequence $\dots 111 \dots$ has all its finite words in the language.
2. Each $b$ is followed by $a$, so $\mu([ba]) = \mu([b]) = 1 - \frac1r = \frac{1}{r^2}$, and in the same way $\mu([ab]) = \frac{1}{r^2}$. The rest is $\mu([aa]) = \mu([a]) - \mu([ab]) = \frac1r - \frac{1}{r^2} = \frac{1}{r^3} = 0.2360\ldots$
3. The word $0111$ does not occur, so each $011$ is followed by $0$. Hence $\mu([0110]) = \frac16$.
:::

::: answer chk:uqe-not-unique
1. The set $T^{-1}K$ is closed, and $\mu(T^{-1}K) = \mu(K) = 1$, so $K \subseteq T^{-1}K$ and $T(K) \subseteq K$. A minimal set $Y$ carries an invariant measure by @prop:uqe-set, and this is $\mu$. So $\mu(Y) = 1$ and $K \subseteq Y$. As $Y$ is minimal and $K$ is nonempty, closed and invariant, $K = Y$.
2. $A_1 = 0001$ has the share $\frac14$ and $B_1 = 0111$ has $\frac34$. The share in $A_2$ is $\frac14(3 \cdot \frac14 + \frac34) = \frac38$, and in $B_2$ it is $\frac14(\frac14 + 3 \cdot \frac34) = \frac58$.
3. The graph of $g$ is a closed set with $F(x, g(x)) = (x + \alpha, g(x + \alpha))$. So it is invariant, nonempty and not the whole torus.
:::

::: answer chk:uqe-computing
1. From $ab$ we get $\zeta(ab) = aba$ with the words $ab, ba$ at the first two places, so the first table has $ab$ and $ba$ once. From $ba$ we get $\zeta(ba) = aab$ with the word $aa$ at the first place. So the second table has $ab$, $ba$ and $aa$ once each. These are all words of length $2$.
2. There are $6$ words, each with a row of $2$ words, and $10$ repetitions. These are at most $120$ words, against $1024$ symbols of $\zeta^{10}(0)$.
3. The orbit is the exact orbit of $F$ for a rational number $\alpha'$ with $\lvert \alpha' - \alpha \rvert < 2^{-64}$. Its points number $n \le 10^6$ have a distance of less than $10^{-7}$ from the true ones. The period shows only at much larger times.
:::

## Solutions

::: solution exr:uqe-permutation
A measure is given by weights $p_x \ge 0$ with the sum $1$. It is invariant exactly if $p_{Tx} = p_x$ for each $x$, that is, if $p$ is constant on each cycle of $T$. Let $C_1, \dots, C_r$ be the cycles and $\nu_i$ the measure with the mass $\frac{1}{\lvert C_i \rvert}$ at each point of $C_i$. Then $M(X, T)$ is the set of the $\sum s_i \nu_i$ with $s_i \ge 0$ and $\sum s_i = 1$. The numbers $s_i = \mu(C_i)$ are determined by $\mu$, so this is a simplex with the $r$ corners $\nu_i$. These are the ergodic measures. $T$ is uniquely ergodic exactly if it has one cycle.
:::

::: solution exr:uqe-three-ergodic
For example $\delta_0$, $\frac12(\delta_{1/3} + \delta_{2/3})$ and $m$. The first two sit on one cycle each, so an invariant set contains the cycle or misses it, and they are ergodic. For $m$ see @prop:mps-doubling. Any two of them are mutually singular, by @thm:uqe-extreme. Directly: the sets $\{0\}$, $\{\frac13, \frac23\}$ and the rest of the circle are disjoint, and each measure has the mass $1$ on one of them.
:::

::: solution exr:uqe-fibonacci-word
$\zeta^5(a) = abaababaabaab$, and the longer words begin with it. The first ten letters are $abaababaab$. Six of them are $a$, so the share is $0.6$. The limit is $\frac1r = 0.6180\ldots$
:::

::: solution exr:uqe-torus-rotation
No. For $k = (2, -1)$ we have $k \cdot \alpha = 2\sqrt2 - 2\sqrt2 = 0$. The function $e_k(x) = e^{2\pi i (2x_1 - x_2)}$ is continuous, invariant and not constant. By @ex:uqe-torus the rotation is not ergodic for $m$ and not uniquely ergodic. Each orbit stays on a closed curve $2x_1 - x_2 = \text{const}$.
:::

::: solution exr:uqe-constant-limit
Let $T$ be uniquely ergodic. By @thm:erg-unique-uniform the averages converge, even uniformly, to $c(f) = J(f)$.

Conversely, let $A_N f(x) \to c(f)$ for each $x$. Let $\mu \in M(X, T)$. Then $\int A_N f \, d\mu = \int f \, d\mu$ for each $N$, and $\lvert A_N f \rvert \le \lVert f \rVert_\infty$. By dominated convergence $\int f \, d\mu = c(f)$. So the integrals of all $f \in C(X)$ are determined, and $\mu$ is the only element of $M(X, T)$, which is nonempty by @prop:uqe-set. By the first part the convergence is uniform. So if the averages of all continuous functions converge at each point to constants, then they converge uniformly.
:::

::: solution exr:uqe-no-limit
Let $x_n = 1$ if $4^j \le n + 1 < 2 \cdot 4^j$ for some $j \ge 0$, and $x_n = 0$ if not. The function $f = 1_{[1]}$ is continuous on $\Sigma_2$. By @ex:bkh-blocks its averages at $x$ have the limit $\frac13$ along $N = 4^{j+1} - 1$ and the limit $\frac23$ along $N = 2 \cdot 4^j - 1$. So $x$ is generic for no measure.

The number of changes between $0$ and $1$ among the first $N$ symbols is at most $2 + 2\log_4 N$. So a word that is not constant has a share that tends to $0$, and the word $1^l$ has the same limit share as $1$ along each subsequence. Hence the two limits are $\frac23 \delta_{000\ldots} + \frac13 \delta_{111\ldots}$ and $\frac13 \delta_{000\ldots} + \frac23 \delta_{111\ldots}$.
:::

::: solution exr:uqe-odometer-mixing
The odometer is minimal by @prop:uqe-odometer. Let $f(x) = (-1)^{x_0}$. The map $\tau$ changes the first digit always, so $f \circ \tau = -f$. This $f$ is an eigenfunction for the eigenvalue $-1$, and it is not constant almost everywhere, since both cylinders $[0]$ and $[1]$ have the measure $\frac12$. By @thm:wmx-eigenfunctions $\tau$ is not weakly mixing.

For $e^{2\pi i/8}$ take $f(x) = e^{2\pi i r_3(x) / 8}$ with $r_3(x) = x_0 + 2x_1 + 4x_2$. It is well defined, since $r_3(x)$ is a number modulo $8$, and $r_3(\tau(x)) = r_3(x) + 1$ modulo $8$.
:::

::: solution exr:uqe-powers-of-three
The number $3$ is not a power of $10$. By @cor:uqe-leading-digits the limit share of the digit $1$ is $\log_{10} 2 = 0.3010\ldots$ For $1000$ numbers the law gives $301.0, 176.1, 124.9, 96.9, 79.2, 66.9, 58.0, 51.2, 45.8$. The differences are $8.0, -3.1, 7.1, -8.9, -8.2, 7.1, 6.0, -0.2, -7.8$ after rounding to one decimal. The largest one belongs to the digit $4$.
:::

::: solution exr:uqe-thue-morse-matrix
1. Each letter occurs once in $\zeta(0) = 01$ and once in $\zeta(1) = 10$. So all four entries of $Q$ are $1$. The eigenvalues are $2$ and $0$, and the Perron vector with the sum $1$ is $(\frac12, \frac12)$. Both letters have the frequency $\frac12$.
2. We take the words at the places $0$ and $1$ of $\zeta(w)$:
$$ 001 \to 010, 101 \qquad 010 \to 011, 110 \qquad 011 \to 011, 110 $$
$$ 100 \to 100, 001 \qquad 101 \to 100, 001 \qquad 110 \to 101, 010 . $$
Each of the six words occurs exactly twice on the right. So each row of $Q_3$ has the sum $2$, and the vector with all entries $\frac16$ satisfies $Q_3 p = 2p$. It is positive with the sum $1$, so it is the Perron vector, and by the proof of @thm:uqe-substitution its entries are the frequencies.
:::

::: solution exr:uqe-uncountable
For $0 < p < 1$ let $\beta_p$ be the measure on $\Sigma_2$ that makes the digits independent with the probability $p$ for $1$. The shift is ergodic for $\beta_p$ (@prop:mps-bernoulli-ergodic). Let $\pi(x) = \sum_{i \ge 0} x_i 2^{-i-1} \bmod 1$. This map $\Sigma_2 \to \mathbb{T}$ is continuous, and $\pi \sigma = T \pi$ for the doubling map $T$. Let $\mu_p = \pi_* \beta_p$.

The map $T$ keeps $\mu_p$, since $\mu_p(T^{-1}A) = \beta_p(\sigma^{-1}\pi^{-1}A) = \beta_p(\pi^{-1}A) = \mu_p(A)$. If $T^{-1}A = A$, then $\sigma^{-1}(\pi^{-1}A) = \pi^{-1}A$, so $\mu_p(A) = \beta_p(\pi^{-1}A)$ is $0$ or $1$. So $\mu_p$ is ergodic. The set $\pi^{-1}[\frac12, 1)$ is $[1]$ up to two points, and points have the measure $0$ for $\beta_p$. So $\mu_p([\frac12, 1)) = p$, and different $p$ give different measures. There are uncountably many.
:::

::: solution exr:uqe-circle-homeo
1. Let $\mu(\{x\}) = s > 0$. Since $f$ is one-to-one and keeps $\mu$, each point $f^n(x)$ has the mass $s$. The total mass is $1$, so the orbit of $x$ is finite, and $f$ has a periodic point. Then its rotation number is rational by @thm:rotn-rational, a contradiction.
2. The function $x \mapsto \mu([0, x))$ is continuous on $[0, 1)$ because points have the measure $0$. It tends to $1$ for $x \to 1$, so $h$ is continuous on the circle. As $f$ keeps the orientation, it sends the arc $[0, x)$ to the arc $[f(0), f(x))$, which has the same measure. So $h(f(x)) - h(f(0)) = \mu([f(0), f(x))) = h(x)$ modulo $1$. Hence $h \circ f = R_\beta \circ h$ with $\beta = h(f(0))$. We show that $\beta = \rho$. Let $\tilde f$ be a lift of $f$ to $\mathbb{R}$ and $\tilde h$ the lift of $h$ with $\tilde h(0) = 0$. It is nondecreasing with $\tilde h(x + 1) = \tilde h(x) + 1$, so $\lvert \tilde h(x) - x \rvert \le 1$. There is a number $\tilde\beta$ with $\tilde h(\tilde f(x)) = \tilde h(x) + \tilde\beta$ for each $x$ and $\tilde\beta \equiv \beta$ modulo $1$. So $\tilde f^n(0) = n\tilde\beta$ up to an error of at most $1$, and $\frac1n \tilde f^n(0) \to \tilde\beta$. This limit modulo $1$ is the rotation number.
3. If $h$ is a homeomorphism, then $f = h^{-1} R_\rho h$. The orbits of $R_\rho$ are dense, so those of $f$ are dense too, and $f$ is minimal. If $h$ is no homeomorphism, then it is not one-to-one, since it is continuous and onto on a compact space. As $\tilde h$ is nondecreasing, it is constant on some open arc $I$, and $\mu(I) = 0$. Let $K$ be the smallest closed set with $\mu(K) = 1$. It does not meet $I$. As $\mu(f^{-1}K) = 1$, we have $K \subseteq f^{-1}K$, so $f(K) \subseteq K$. So $f$ is not minimal.
:::

::: solution exr:uqe-linear-term
If $\alpha$ is rational, then $n^2\alpha$ takes finitely many values modulo $1$ and is not equidistributed. So $\alpha$ is irrational. By @ex:uqe-squares-again the map $F(x, y) = (x + \alpha, y + 2x + \alpha)$ is uniquely ergodic. By induction $F^n(x, y) = (x + n\alpha, y + 2nx + n^2\alpha)$. We start at $(\frac\beta2, 0)$ and get the second coordinate $n^2\alpha + n\beta$. Let $f(x, y) = e^{2\pi i l y}$ with $l \ne 0$. Then
$$ \frac1N \sum_{n < N} e^{2\pi i l(n^2\alpha + n\beta)} = A_N f(\tfrac\beta2, 0) . $$
By @thm:erg-unique-uniform $A_N f \to \int f \, dm = 0$ uniformly on the torus. So the supremum over $\beta$ tends to $0$. By Weyl's criterion (@thm:erg-weyl) $n^2\alpha + n\beta$ is equidistributed modulo $1$ for each $\beta$.
:::

::: solution exr:uqe-word-count
Each word of the language with length $l$ occurs in $\zeta^i(a)$ for all large $i$ and both letters $a$, by the first step of the proof of @thm:uqe-substitution.

1. Choose $n \ge 0$ with $2^n \ge l$ and $2^n < 2l$. A word $u$ of length $l$ occurs in $\zeta^i(a) = \zeta^n(\zeta^{i-n}(a))$, which is a row of blocks of length $2^n$. Each word of the language can be continued to the right in the language, so we may assume that $u$ does not start in the last block. So $u$ lies in $\zeta^n(bc)$ for a word $bc$ of the language and starts in the first block. There are at most $4$ words $bc$ and $2^n$ places. Hence $P(l) \le 4 \cdot 2^n < 8l$.
2. Let $l \ge 4$. A word $u$ of length $l$ occurs in some $\zeta(z)$ with $z$ in the language, and it starts at an even or at an odd place. Suppose that it can do both. If it starts at an even place, then $u_0 \ne u_1$ and $u_2 \ne u_3$. If it starts at an odd place, then $u_1 \ne u_2$. So $u$ begins with $0101$ or $1010$. From an odd place these come from $\zeta(111)$ or $\zeta(000)$, but $111$ and $000$ are not in the language. So each $u$ has one parity.
Let $l = 2j$. The words with even start are the $\zeta(z)$ with $\lvert z \rvert = j$, and there are $P(j)$ of them. Those with odd start are the words $\zeta(z)$ with $\lvert z \rvert = j + 1$ without the first and the last symbol. The word $u$ determines $z$, since one symbol of a block determines the block. So there are $P(j + 1)$ of them. Let $l = 2j + 1$. The words with even start are the $\zeta(z)$ with $\lvert z \rvert = j + 1$ without the last symbol, and those with odd start are the $\zeta(z)$ without the first symbol. Both are $P(j + 1)$ words.
3. $P(1) = 2$, and all four words of length $2$ occur in $01101001$, so $P(2) = 4$. The words $000$ and $111$ do not occur and the other six do, so $P(3) = 6$. By part 2, $P(4) = 4 + 6 = 10$, $P(5) = 2 \cdot 6 = 12$, $P(6) = 6 + 10 = 16$, $P(7) = 2 \cdot 10 = 20$ and $P(8) = 10 + 12 = 22$.
:::

::: solution exr:uqe-skew-k
Let $f \in L^2(m)$ with $f \circ F = f$ and the Fourier coefficients $c_{(a, b)}$. Since $e_{(a, b)} \circ F = e^{2\pi i a \alpha} e_{(a + kb, \, b)}$, we get $c_{(a + kb, b)} = e^{2\pi i a \alpha} c_{(a, b)}$. If $b \ne 0$, then the vectors $(a + jkb, b)$ with $j \ge 0$ are all different, and their coefficients have the same modulus. The sum of the squares is finite, so $c_{(a, b)} = 0$. If $b = 0$ and $a \ne 0$, then $c_{(a, 0)} = e^{2\pi i a \alpha} c_{(a, 0)}$ gives $c_{(a, 0)} = 0$, since $\alpha$ is irrational. So $f$ is constant, and $m$ is ergodic. The rotation $R_\alpha$ is uniquely ergodic, so $F$ is uniquely ergodic by @thm:uqe-furstenberg, and $m$ is its only invariant measure.
:::

::: solution exr:uqe-minimal-torus
Let $\delta_i = 100^{-i}$. The tent $g_i$ has the slopes $\pm s_i$ with $s_i = \frac{2q_i}{\delta_i}$, and $g_i \ne 0$ on a set of measure at most $\delta_i$. Since $q_i$ divides $q_{i+1}$, the number $q_i \sum_{j \le i} \frac{1}{q_j}$ is an integer. The rest $\alpha_i = \sum_{j > i} \frac{1}{q_j}$ satisfies $0 < \alpha_i < \frac{2}{q_{i+1}}$. The number $\alpha$ is irrational: if $b\alpha$ is an integer with $b \ge 1$, then $b q_i \alpha_i$ is an integer for each $i$, but it lies strictly between $0$ and $2b \cdot 1000^{-i-1}$.

1. We have $\sum_i \delta_i < \infty$, so almost every $x$ has $g_i(x) \ne 0$ for finitely many $i$ only (@prop:mct-borel-cantelli). So $G$ is finite almost everywhere. The function $g_i$ has the period $\frac{1}{q_i}$, so $g_i(x + \alpha) = g_i(x + \alpha_i)$, and
$$ \lVert g_i \circ R_\alpha - g_i \rVert_\infty \le s_i \alpha_i \le \frac{2 q_i}{\delta_i} \cdot \frac{2}{q_{i+1}} = \frac{4 \cdot 100^i}{1000^{i+1}} \le 10^{-i} . $$
So the series converges uniformly to a continuous $c$, and $c(x) = G(x + \alpha) - G(x)$ almost everywhere. We use $c$ modulo $1$.
2. The function $y - G(x) \bmod 1$ is defined almost everywhere on the torus, and it is invariant under $F$ almost everywhere. The set where it lies in $[0, \frac12)$ has the measure $\frac12$, by integration over $y$ first. So $F$ is not ergodic for $m$ (@thm:mps-ergodic-forms). If $F$ were uniquely ergodic, its only measure would be $m$, and it would be ergodic by @thm:uqe-extreme. So $F$ is not uniquely ergodic.
3. Let $Y \ne \mathbb{T}^2$ be a minimal set of $F$, which exists by @prop:erg-minimal-exists. Its projection to the first coordinate is closed and invariant under $R_\alpha$, so it is $\mathbb{T}$. Let $V_t(x, y) = (x, y + t)$ and $H = \{ t : V_t Y = Y \}$. This is a closed subgroup of $\mathbb{T}$. Since $V_t$ commutes with $F$, the set $V_t Y$ is minimal too, so it is equal to $Y$ or disjoint from $Y$. If $(x, y), (x, y') \in Y$, then $V_{y' - y}Y$ meets $Y$, so $y' - y \in H$. Thus $Y \cap (\{x\} \times \mathbb{T}) = \{x\} \times (y + H)$. If $H = \mathbb{T}$, then $Y = \mathbb{T}^2$, which we excluded. So $H$ is a finite group with some number $l$ of elements, $H = \{0, \frac1l, \dots, \frac{l-1}{l}\}$. Then $h(x) = l y$ for $(x, y) \in Y$ is well defined. Its graph is the image of the compact set $Y$ under $(x, y) \mapsto (x, ly)$, so it is closed, and $h$ is continuous. As $F(Y) \subseteq Y$, we have $h(x + \alpha) = h(x) + l \, c(x)$. So $h - lG \bmod 1$ is invariant under $R_\alpha$ almost everywhere, and by @thm:mps-rotation it is a constant almost everywhere. We subtract the constant from $h$.
4. Let $\lVert t \rVert_{\mathbb{Z}}$ be the distance of $t$ to the nearest integer. Fix $i$, and write $G = G_1 + g_i + G_2$ with $G_1 = \sum_{j < i} g_j$ and $G_2 = \sum_{j > i} g_j$. The set $E$ where $G_2 \ne 0$ has a measure of at most $\sum_{j > i} \delta_j = \frac{\delta_i}{99}$. The circle is the union of $q_i$ arcs of length $\frac{1}{q_i}$, the periods of $g_i$. So there is one, say $J$, with $m(E \cap J) \le \frac{\delta_i}{99 q_i}$.
In $J$ let $P$ be the set where $\lVert l g_i(x) - \frac12 \rVert_{\mathbb{Z}} \le \frac18$. On each side of the tent $l g_i$ runs linearly from $0$ to $l$ or back, so $P$ is a quarter of the tent and $m(P) = \frac{\delta_i}{4q_i}$. Let $Z$ be the set where $g_i = 0$, so $m(Z) = \frac{1 - \delta_i}{q_i}$. Both are larger than $m(E \cap J)$. So there are $x \in P \setminus E$ and $x' \in Z \setminus E$ with $h(x) = l G(x)$ and $h(x') = l G(x')$ modulo $1$. Then
$$ \lVert h(x) - h(x') \rVert_{\mathbb{Z}} \ge \lVert l g_i(x) \rVert_{\mathbb{Z}} - l \, \lvert G_1(x) - G_1(x') \rvert \ge \frac38 - \frac{l}{q_i} \sum_{j < i} s_j . $$
For $j < i$ we have $s_j \le s_{i-1} = 2q_{i-1} 100^{i-1}$, so the last sum divided by $q_i$ is at most $(i - 1) \cdot 2 \cdot 100^{i-1} \cdot 1000^{-i}$, and this tends to $0$. So for large $i$ there are points $x, x'$ at a distance of at most $\frac{1}{q_i}$ with $\lVert h(x) - h(x') \rVert_{\mathbb{Z}} \ge \frac14$. But $h$ is uniformly continuous, a contradiction. So $F$ is minimal.
:::

::: solution exr:uqe-minimal-subshift
Let $\ell_i$ be the common length of $A_i$ and $B_i$, so $\ell_{i+1} = (n_i + 1)\ell_i$. For $j \ge i$ the words $A_j$ and $B_j$ are rows of blocks, each equal to $A_i$ or $B_i$. The language is the set of the words that occur in some $A_i$ or $B_i$.

*The set $X$.* It is closed and $\sigma(X) = X$. Each of the words $A_i, B_i$ occurs in $A_{i+2}$ in an inner place. For $A_{i+2}$ begins with $A_{i+1}A_{i+1}$, since $n_{i+1} \ge 2$, and $A_{i+1}$ contains $A_i$ and $B_i$. The first $A_{i+1}$ ends with $B_i$ and the second begins with $A_i$, so both occur with letters on both sides. By repetition and compactness each word of the language occurs in a point of $X$, and we may put it at the place $0$.

*Minimal.* A word $u$ of the language occurs in $A_i$ or $B_i$ for some $i$, so it occurs in both $A_{i+1}$ and $B_{i+1}$. A word $z$ of the language with $\lvert z \rvert \ge 2\ell_{i+1}$ lies in a word $A_j$ or $B_j$ with $j \ge i + 1$, since the lengths grow and each $A_{j'}$ and $B_{j'}$ occurs in later words. This is a row of blocks $A_{i+1}, B_{i+1}$. So $z$ contains a whole block and thus $u$. As in the proof of @thm:uqe-substitution, each nonempty closed $Y \subseteq X$ with $\sigma(Y) \subseteq Y$ is $X$.

*Two shares.* Let $a_i$ and $b_i$ be the shares of the symbol $1$ in $A_i$ and $B_i$. Then $a_0 = 0$, $b_0 = 1$ and
$$ a_{i+1} = \frac{n_i a_i + b_i}{n_i + 1} , \qquad b_{i+1} = \frac{a_i + n_i b_i}{n_i + 1} , \qquad b_{i+1} - a_{i+1} = \Big( 1 - \frac{2}{n_i + 1} \Big) (b_i - a_i) . $$
For numbers $t_i \in [0, 1]$ we have $\prod (1 - t_i) \ge 1 - \sum t_i$ by induction. So $b_i - a_i \ge 1 - \sum_j \frac{2}{n_j + 1} \ge 1 - \sum_{j \ge 0} 2^{-j-2} = \frac12$ for each $i$.

*Not uniquely ergodic.* Let $x, x' \in X$ have the words $A_i$ and $B_i$ at the places $0, \dots, \ell_i - 1$. The averages of the continuous function $1_{[1]}$ with $N = \ell_i$ are $a_i$ at $x$ and $b_i$ at $x'$. They differ by at least $\frac12$ for each $i$. So the averages do not converge uniformly to a constant. By @thm:erg-unique-uniform $\sigma$ on $X$ is not uniquely ergodic, and by @cor:uqe-one-ergodic it has at least two ergodic measures.
:::

::: solution exr:uqe-discrepancies
For $n^2\alpha$ the orbit of the skew product in 64-bit integers is enough. For $n^3$ with $n \le 10^6$ an error of $2^{-64}$ in $\alpha$ would become $10^{18} \cdot 2^{-64} \approx 0.05$. So we store $\alpha \bmod 1$ as an integer multiple of $2^{-128}$ and multiply it by the integer $n^3 < 2^{63}$ modulo $2^{128}$. The error is then less than $10^{-20}$.

| $N$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | slope |
| --- | --- | --- | --- | --- | --- | --- |
| $n^2\sqrt2$ | $0.0748$ | $0.0195$ | $0.0064$ | $0.0029$ | $0.0006$ | $-0.50$ |
| $n^2\pi$ | $0.0848$ | $0.0570$ | $0.0100$ | $0.0024$ | $0.0006$ | $-0.57$ |
| $n^3\sqrt2$ | $0.0770$ | $0.0383$ | $0.0076$ | $0.0053$ | $0.0025$ | $-0.38$ |

The slopes are those of the line of least squares through the five points. Random points have slopes near $-\frac12$. With five values of $N$ the slope is uncertain, so the table does not show that the three sequences behave in different ways.
:::

::: solution exr:uqe-lean
```lean
import Mathlib.Dynamics.Ergodic.MeasurePreserving
import Mathlib.MeasureTheory.Measure.Typeclasses.Probability

open MeasureTheory
open scoped ENNReal

variable {X : Type*} [MeasurableSpace X]

theorem mix_invariant {T : X → X} {μ ν : Measure X}
    (hμ : MeasurePreserving T μ μ) (hν : MeasurePreserving T ν ν)
    (a b : ℝ≥0∞) :
    MeasurePreserving T (a • μ + b • ν) (a • μ + b • ν) := by
  refine ⟨hμ.measurable, ?_⟩
  rw [Measure.map_add _ _ hμ.measurable, Measure.map_smul,
    Measure.map_smul, hμ.map_eq, hν.map_eq]
  all_goals exact hμ.measurable.aemeasurable

theorem mix_probability {μ ν : Measure X} [IsProbabilityMeasure μ]
    [IsProbabilityMeasure ν] {a b : ℝ≥0∞} (h : a + b = 1) :
    IsProbabilityMeasure (a • μ + b • ν) :=
  ⟨by simp [h]⟩
```

The first theorem needs no condition on $a$ and $b$, and the second one needs only $a + b = 1$. In Mathlib `MeasurePreserving T μ μ` says that $T$ is measurable and that the image measure of $\mu$ is $\mu$. The code was checked with Lean 4.36.0 and Mathlib.
:::
