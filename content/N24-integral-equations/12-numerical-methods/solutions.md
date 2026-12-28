---
title: Solutions
---

## Check yourself

::: answer chk:nyst-opening
1. The node is $\frac12$ with the weight 1. The equation is $z \big( 1 - \frac12 e^{1/4} \big) = g(\frac12) = .488158$, so $z = 1.363619$. The exact value is $e^{1/2} = 1.648721$, and the error is $.285$.
2. The entry with the numbers $i$ and $j$ contains the weight $w_j$, and the one with $j$ and $i$ contains $w_i$. If we multiply the row $i$ by $\sqrt{w_i}$ and divide the column $j$ by $\sqrt{w_j}$, then the entries are $\delta_{ij} - \frac12 \sqrt{w_i w_j} \, e^{x_i x_j}$, and this matrix is symmetric.
3. The error of the trapezoid rule falls like $n^{-2}$. With 64 steps it is $3.1 \cdot 10^{-4}$. For $3.4 \cdot 10^{-7}$ we need $64 \sqrt{3.1 \cdot 10^{-4} / (3.4 \cdot 10^{-7})} \approx 1900$ steps.
:::

::: answer chk:nyst-method
1. The equations are $z_i - c \sum_j w_j z_j = 1$. All $z_i$ are equal, and $z = \frac{1}{1 - c(b - a)}$. There is no solution for $c(b - a) = 1$. This is the same number as for the integral equation.
2. For two equal nodes $x_i = x_j$ there is no function $g$ with $g(x_i) = b_i$ and $g(x_j) = b_j$ if $b_i \ne b_j$. We write the node once and give it the sum of the two weights. This does not change $K_n$.
3. The splines know only the numbers $z_i$. The formula also uses the values of $g$ and of $k(\cdot, x_j)$ between the nodes. By @thm:nyst-anselone its error is of the size of the error of the rule, everywhere. The splines add their own error, which can be much larger.
:::

::: answer chk:nyst-convergence
1. In the proof the operators $K_n - K$ act on a set with a compact closure. For $\lVert K_n - K \rVert$ this set would have to be the unit ball of $X$, and it is not compact if the dimension of $X$ is infinite.
2. The images of the unit ball under all $K_n$ lie in a bounded set, and in finite dimension its closure is compact. The unit ball itself is compact too. So the argument of the lemma with the unit ball in place of $\mathcal{S}$ gives $\lVert K_n - K \rVert \to 0$.
3. In Step 3 the alternative is used to show that $I - K_n$ is onto. Without compactness we get only that it is one to one with a closed range.
:::

::: answer chk:nyst-rates
1. The error is about $1.266 \, n^{-2}$. So $n = \sqrt{1.266 \cdot 10^6} \approx 1125$ steps.
2. The pole of $k(\cdot, y)$ is $-1 - y$. For $y \in [0, 1]$ the nearest one is $-1$, for $y = 0$. The linear map from $[0, 1]$ to $[-1, 1]$ sends $-1$ to $-3$. So $E_\rho$ must not contain $-3$, and the largest value is $\rho = 3 + \sqrt8 = 5.83$. For $\rho = 5.83$ itself the kernel is not bounded, so the theorem holds for each smaller $\rho$.
3. The node is $\frac12$ with the weight 1. So $D_1(1) = 1 - 1 \cdot k(\frac12, \frac12) = 1 - 1 = 0$.
:::

::: answer chk:nyst-periodic
1. By @eq:nyst-aliasing for all $m$ that are not a multiple of 8, and for $m = 0$.
2. The error is $\frac{\pi}{3^N - 1}$. It is below $10^{-12}$ for $3^N > \pi \cdot 10^{12}$, that is for $N > 26.2$. So $N = 27$.
3. $a = \log \frac{11}{9} = .2007$, and each new node divides the error by $\frac{11}{9} = 1.22$.
:::

::: answer chk:nyst-logarithm
1. For $m \le 8$, because $\cos 8s$ is in the space $\mathcal{T}_8$. All values of $\sin 8s$ at the nodes are 0, so the rule gives 0. The exact value is $-\frac{2\pi}{8} \sin 8t$, and this is 0 at a node too. Between the nodes the rule is wrong for this function.
2. For the capacity 1 the equation $S_0 \psi = 0$ has a solution $\psi \ne 0$. Then $I - H$ in the proof of @thm:nyst-log-convergence is not one to one. The matrices are singular or have inverses with large norms.
3. The first step is $10^{-4}$, and the last one is $1 - .9^4 = .344$.
:::

::: answer chk:nyst-close
1. With $d = .01$ the proposition gives $N \ge 100 \log(1 + 10^{10})$, so $N = 2303$. At $|z| = .999$ it is $N = 23026$. The number of nodes is in proportion to $\frac1d$.
2. $S_{100}(.999) = \frac{1}{1 - .999^{100}} = 10.5$. For the other point $z^{100} = -.999^{100}$, so the value is $\frac{1}{1 + .999^{100}} = .525$. The exact value of the integral is 1 at both points.
3. The bound is $M \cdot 2^{-p}$. It is below $10^{-6} M$ for $p \ge 20$, and this means 21 terms.
:::

::: answer chk:nyst-multipole
1. $Q = 0$, $a_1 = -\big( \frac12 + \frac12 \big) = -1$, $a_2 = -\frac12 \big( \frac14 - \frac14 \big) = 0$ and $a_3 = -\frac13 \big( \frac18 + \frac18 \big) = -\frac{1}{12}$.
2. It is 12 for both. On the level 2 there are 16 squares, all their parents are near each other, and 4 squares are near the corner. On the level 3 the parent in the corner has 4 near squares with 16 children, and 4 of these are near.
3. On these levels all squares are near each other. There is no pair of far squares.
4. The first bound of @eq:nyst-fast-error is below $10^{-6} A$ from $p = 20$ on. The simple bound $A c^{-p}$ asks for $p = 23$.
:::

::: answer chk:nyst-projection
1. The series of @ex:nyst-strip gives the kernel $-\frac{1}{4\pi} \sum_m 3^{-|m|} e^{im(t + \tau)}$. For $m \ge 1$ this gives $2K \cos mt = -3^{-m} \cos mt$ and $2K \sin mt = 3^{-m} \sin mt$, since $\int_0^{2\pi} e^{im\tau} \sin m\tau \, d\tau = i\pi$ and $\int_0^{2\pi} e^{im\tau} \cos m\tau \, d\tau = \pi$. Also $2K 1 = -1$.
2. For $Kv = \ell(v) w$ we have $K^2 = \ell(w) K$. The polynomial $p(z) = \frac{z (z - \mu)}{1 - \mu}$ with $\mu = \ell(w) \ne 1$ has $p(1) = 1$ and $p(K) = 0$. So two steps are enough.
3. The operator $\frac12 I$ is not compact. The equation @eq:nyst-projection is $u_n - \frac12 P_n u_n = P_n g$, so $u_n = 2P_n g \to 2g = u$. The method converges. The hypothesis is sufficient and not necessary.
:::

## Exercises

::: solution exr:nyst-two-nodes
1. The entries of $A$ are $\frac12 \cdot \frac12 e^{x_i x_j}$, so they are $\frac14, \frac14, \frac14, \frac e4$. The right sides are $g(0) = 1 - \frac{e - 1}{2}$ and $g(1) = e - \frac{e^2 - 1}{4}$. The system is
$$ \begin{pmatrix} \frac34 & -\frac14 \\ -\frac14 & 1 - \frac e4 \end{pmatrix} \begin{pmatrix} z_0 \\ z_1 \end{pmatrix} = \begin{pmatrix} .140859 \\ 1.121018 \end{pmatrix} . $$
The determinant is $\frac34 - \frac{3e}{16} - \frac1{16} = .177822$. Cramer's rule gives $z_0 = 1.829861$ and $z_1 = 4.926147$.
2. The errors are $.83$ at 0 and $2.21$ at 1. The formula gives $u_1(\frac12) = g(\frac12) + \frac14 \big( z_0 + e^{1/2} z_1 \big) = 2.976$, and $e^{1/2} = 1.649$. One step is much too coarse. By @ex:nyst-bound the theorem says nothing for this rule, because $\delta_1 = 1.012$.
:::

::: solution exr:nyst-degenerate
1. $(K_n u)(x) = \sum_j w_j \sum_i a_i(x) b_i(x_j) u(x_j) = \sum_i Q_n(b_i u) \, a_i(x)$. Let $M = \big( Q_n(b_i a_j) \big)$. If $u - K_n u = g$, then the numbers $c_i = Q_n(b_i u)$ satisfy $c_i - \sum_j Q_n(b_i a_j) c_j = Q_n(b_i g)$, since $u = g + \sum_j c_j a_j$. Conversely, if $c$ solves this system, then $u = g + \sum_j c_j a_j$ has $Q_n(b_i u) = c_i$, and it solves the equation. So an invertible matrix $I - M$ makes $I - K_n$ a bijection.

   If $I - M$ is not invertible, let $c \ne 0$ satisfy $c = Mc$, and let $u = \sum_j c_j a_j$. Then $Q_n(b_i u) = c_i$. So $u \ne 0$ and $K_n u = \sum_i c_i a_i = u$, and $I - K_n$ is not one to one.
2. For $K$ the same calculation holds with the integral $Q$ in place of $Q_n$. By assumption both systems have the same matrix $M$ and the same right side. The matrix $I - M$ is invertible, because the proof of part 1 with $Q$ and the bijection $I - K$ gives this. So the numbers $c_i$ are equal, and $u_n = g + \sum_j c_j a_j = u$.
3. Put $u = \alpha + \beta x$. Then $Ku = \int_0^1 u \, dy + x \int_0^1 y u \, dy = \alpha + \frac\beta2 + x \big( \frac\alpha2 + \frac\beta3 \big)$. The equation $u - Ku = 1$ gives $-\frac\beta2 = 1$ and $\beta = \frac\alpha2 + \frac\beta3$. So $\beta = -2$, $\alpha = -\frac83$ and $u = -\frac83 - 2x$. The functions $b_i a_j$ are $1$, $y$ and $y^2$. The rule of Gauss with two nodes is exact for degrees up to 3, so it gives $u$ exactly. The trapezoid rule is not exact for $y^2$, and with $n$ steps it gives $-\frac83 + \frac{2}{3n^2} - 2x$.
:::

::: solution exr:nyst-three-charges
1. $Q = 4$. We have $a_1 = -\big( 1 - \frac i2 - \frac32 \big) = \frac{1 + i}{2}$, $a_2 = -\frac12 \big( \frac12 + \frac14 + \frac34 \big) = -\frac34$, and $a_3 = -\frac13 \big( \frac14 + \frac i8 - \frac38 \big) = \frac{1 - i}{24}$.
2. The direct sum is $2 \log 3.5 - \log |4 - \frac i2| + 3 \log 4.5 = 5.62371$. The expansion gives $\operatorname{Re} \big( 4 \log 4 + \frac{a_1}{4} + \frac{a_2}{16} + \frac{a_3}{64} \big) = 5.62395$. The difference is $2.4 \cdot 10^{-4}$. In the theorem $R = \frac12$, $c = 8$ and $A = 6$, and the bound is $\frac{6}{4 \cdot 7} \cdot 8^{-3} = 4.2 \cdot 10^{-4}$.
:::

::: solution exr:nyst-cosines
1. Let $\omega = e^{2\pi i k / N}$. For $0 < k < N$ we have $\omega \ne 1$ and $\omega^N = 1$. So $\sum_{j=0}^{N-1} e^{ik t_j} = \sum_j \omega^j = \frac{\omega^N - 1}{\omega - 1} = 0$. The real and the imaginary part give the rule for $\cos kt$ and $\sin kt$, and the integrals are 0 too. For $k = 0$ the rule and the integral of 1 are $2\pi$.
2. At all nodes $\cos Nt_j = 1$ and $\sin Nt_j = 0$. So the rule gives $2\pi$ for $\cos Nt$, and the integral is 0. For $\sin Nt$ it gives the exact value 0.
3. Let $s_1, \dots, s_N$ be the nodes. The function $f(t) = \prod_{j=1}^N \big( 1 - \cos(t - s_j) \big)$ is a trigonometric polynomial of degree $N$. It is 0 at all nodes, so each rule with these nodes gives 0. But $f \ge 0$ is continuous and is 0 only at the nodes, so its integral is positive.
:::

::: solution exr:nyst-positive
1. For $\lVert u \rVert \le 1$ we have $|(K_n u - Ku)(x)| \le (K_n 1)(x) + (K1)(x)$, since the kernel and the weights are not negative. This gives "$\le$". Let $x_0$ be a point where the right side has its maximum $m$. For $\delta > 0$ let $u$ be the continuous function that is 1 at the nodes, $-1$ outside intervals of total length $\delta$ around the nodes, and linear in between. Then $(K_n u)(x_0) = (K_n 1)(x_0)$ and $(Ku)(x_0) \le -(K1)(x_0) + 2 \delta \max k$. So $(K_n u - Ku)(x_0) \ge m - 2\delta \max k$, and $\delta$ is arbitrary.
2. Both functions $K_n 1$ and $K1$ are increasing in $x$, so the maximum is at $x = 1$. There $K1 = \frac{e - 1}{2} = .8591$ and $K_n 1 = \frac12 \big( \frac14 + \frac12 e^{1/2} + \frac14 e \big) = .8770$. The sum is $1.7361$, and the table has $1.74$.
3. $K_n 1 \to K1$ uniformly by @prop:nyst-collective. So $\lVert K_n - K \rVert \to 2 \max K1 = 2 \lVert K \rVert$. In part 2 this limit is $e - 1 = 1.7183$. So the distance is even twice as large as the bound of @prop:nyst-no-norm says.
:::

::: solution exr:nyst-weights-four
1. For $n = 2$ the sum in @eq:nyst-log-weights has only the term $m = 1$, so $R_j(0) = -\pi \cos t_j - \frac\pi4 \cos 2t_j$ with $t_j = \frac{\pi j}{2}$. This gives $-\frac{5\pi}{4}$, $\frac\pi4$, $\frac{3\pi}{4}$ and $\frac\pi4$.
2. The values of $\cos s$ at the nodes are 1, 0, $-1$, 0. The rule gives $-\frac{5\pi}{4} - \frac{3\pi}{4} = -2\pi$. By @eq:nyst-log-modes with $m = \pm 1$ the integral is $-2\pi \cos 0 = -2\pi$. The rule is exact, as it must be, since $\cos s \in \mathcal{T}_2$.
3. The values of $\cos 2s$ are 1, $-1$, 1, $-1$, and the rule gives $-\frac{5\pi}{4} - \frac\pi4 + \frac{3\pi}{4} - \frac\pi4 = -\pi$. This is exact, because $\cos 2s$ also lies in $\mathcal{T}_2$. At the nodes $\cos 3s = \cos s$, so the rule gives $-2\pi$ again. The integral is $-\frac{2\pi}{3}$, and the rule is wrong.
:::

::: solution exr:nyst-simpson
1. The trapezoid rule with $2n$ steps of the length $\frac h2$ has the weights $\frac h2$ at the inner nodes and $\frac h4$ at the ends. The rule with $n$ steps has the weights $h$ and $\frac h2$ at every second node. So $\frac13 (4T_{2n} - T_n)$ has the weights $\frac{2h}{3}$ at the new nodes, $\frac{2h}{3} - \frac h3 = \frac h3$ at the old inner nodes, and $\frac h3 - \frac h6 = \frac h6$ at the ends. This is Simpson's rule with the step $\frac h2$, whose weights are $\frac{h/2}{3} (1, 4, 2, 4, \dots, 4, 1)$. The operators depend on the rule in a linear way.
2. For this kernel each $K_n u$ is a multiple of $x$. So the solution is $cx$ with $c - c \, q = 1$, where $q$ is the value of the rule for $y^2$. For one step of the trapezoid rule $q = \frac12$ and $c = 2$. For two steps $q = \frac12 \cdot \frac14 + \frac14 = \frac38$ and $c = \frac85$. So $\frac13 (4u_2 - u_1) = \frac{22}{15} x$. Simpson's rule has $q = \frac13$ and gives $c = \frac32$, the exact solution. The two functions are different.
3. The solution depends on the operator through the inverse of $I - K_n$, and this is not linear. By @exr:nyst-richardson and by part 2 of @thm:nyst-rates both functions differ from $u$ by $O(h^4)$. So they differ from each other by $O(h^4)$, but the difference need not be 0. In the equation of @sec:nyst-opening the errors for 4 and 8 steps are $5.6 \cdot 10^{-4}$ for $\frac13 (4u_8 - u_4)$ and $6.9 \cdot 10^{-5}$ for Simpson's rule with 8 steps.
:::

::: solution exr:nyst-abs-sine
1. Let $\omega = \frac{2\pi}{N}$. For even $N$ the sum over a period is two times the sum over the nodes in $[0, \pi)$. With $\sum_{j=0}^{M-1} \sin j\omega = \cot \frac\omega2$ for $M\omega = \pi$ we get $T_N |\sin t| = \frac{2\pi}{N} \cdot 2 \cot \frac\pi N$. (Multiply the sum by $2 \sin \frac\omega2$ to prove the formula: the terms are differences of cosines, and $2 \cos \frac\omega2$ remains.) For odd $N$ the function $|\sin t|$ has the period $\pi$. The numbers $2j$ run through all residues modulo $N$, so the values $|\sin \frac{2\pi j}{N}|$ are the values $\sin \frac{\pi j}{N}$ with $0 \le j < N$ in another order. Their sum is $\cot \frac{\pi}{2N}$.
2. From $x \cot x = 1 - \frac{x^2}{3} + O(x^4)$ we get for even $N$ the value $4 \cdot \frac\pi N \cot \frac\pi N = 4 - \frac{4\pi^2}{3N^2} + O(N^{-4})$, and for odd $N$ the value $4 \cdot \frac{\pi}{2N} \cot \frac{\pi}{2N} = 4 - \frac{\pi^2}{3N^2} + O(N^{-4})$. The Fourier series of $|\sin t|$ contains only even frequencies. In @eq:nyst-aliasing the term $c_{lN}$ with odd $N$ and odd $l$ is 0. The terms that remain are those of $2N$. For example the errors are $-.208$ for $N = 8$, $-.0515$ for $N = 16$ and $-.0407$ for $N = 9$.
3. The derivative of $|\sin t|$ jumps at 0 and at $\pi$. So the Fourier coefficients fall only like $m^{-2}$, and part 1 of @thm:nyst-periodic does not apply. On $[0, \pi]$ and on $[\pi, 2\pi]$ the function is equal to an entire function. So we use a rule of Gauss with $\frac N2$ nodes on each of the two intervals. Its error falls faster than each geometric sequence, by @eq:nyst-gauss-error.
:::

::: solution exr:nyst-shift
1. We have $z_j = z_0 + s_j$ with $s_j = z_j - z_0$. So $b_1 = -\sum_j q_j (z_0 + s_j) = -Qz_0 + a_1$, and
$$ b_2 = -\frac12 \sum_j q_j (z_0^2 + 2z_0 s_j + s_j^2) = -\frac{Q z_0^2}{2} + z_0 a_1 + a_2 . $$
These are the cases $l = 1$ and $l = 2$ of @eq:nyst-shift.
2. By part 1 the coefficient for the center $z_0$ is $a_1 = b_1 + Qz_0$. It is the same for all $z_0$ exactly when $Q = 0$. Then the dipole term is a property of the cloud.
3. $a_1 = b_1 + Qz_0 = 0$ for $z_0 = -\frac{b_1}{Q} = \frac1Q \sum_j q_j z_j$, the center of the charges. For the three charges it is $-\frac{1 + i}{8}$. At $z = 4$ this gives $4 \log |4 + \frac{1+i}{8}| = 5.6701$, and the direct sum is $5.6237$. With the center 0 the logarithm gives $5.5452$. At $z = 40$ the errors are $4.7 \cdot 10^{-4}$ and $1.2 \cdot 10^{-2}$. With the center of the charges the error is $O(|z|^{-2})$, and with another center it is only $O(|z|^{-1})$.
:::

::: solution exr:nyst-far-lists
1. The far list has the children of the near squares of the parent without the near squares of the square itself. A square in the corner, on an edge or in the interior of its level has 4, 6 or 9 near squares. So a parent in the corner has $4 \cdot 4 = 16$ children of near squares, a parent on an edge has 24, and a parent in the interior has 36.

   - Parent in the corner: one child is in the corner, two are on the edge, and one is in the interior. The numbers are $16 - 4 = 12$, $16 - 6 = 10$ (twice) and $16 - 9 = 7$.
   - Parent on an edge: two children are on the edge and have $24 - 6 = 18$, and two have $24 - 9 = 15$.
   - Parent in the interior: all four children have $36 - 9 = 27$.

   So the number is 27 exactly when the parent has all eight neighbors.
2. There are 4 parents in corners with $12 + 10 + 10 + 7 = 39$ entries each, $4(m - 2)$ parents on edges with $2 \cdot 18 + 2 \cdot 15 = 66$, and $(m - 2)^2$ in the interior with 108. The sum is
$$ 156 + 264 (m - 2) + 108 (m - 2)^2 = 108 m^2 - 168 m + 60 = 12 (m - 1)(9m - 5) . $$
3. For $l = 2, 3, 4, 5$ the numbers are 156, 1116, 5628 and 25 020. The sums up to $L$ are 156, 1272, 6900 and 31 920. These are the translations in the table.
:::

::: solution exr:nyst-step-collocation
1. Let $y_i = \hat u_m(ih) = 1 + h \sum_{j \le i} c_j$, so $y_0 = 1$. At the midpoint of the interval $i$ the equation is $c_i = 1 + h \sum_{j < i} c_j + \frac h2 c_i = y_{i-1} + \frac h2 c_i$. So $c_i = \frac{y_{i-1}}{1 - h/2}$ and $y_i = y_{i-1} + hc_i = \rho \, y_{i-1}$. By induction $y_i = \rho^i$.
2. The series of the logarithm gives $\log \rho = 2 \sum_{k \ge 0} \frac{(h/2)^{2k+1}}{2k + 1}$. The first term is $h$. For $h \le 1$ the others are positive and at most $\frac23 \big( \frac h2 \big)^3 \frac{1}{1 - h^2/4} \le \frac{h^3}{12} \cdot \frac43 = \frac{h^3}{9}$. With $t = ih \le 1$ we get $1 \le \rho^i e^{-t} \le e^{h^2 t / 9}$. So the error at the ends is at most $e \, (e^{h^2/9} - 1) = O(h^2)$.

   Let $t = (i - \frac12)h$ be a midpoint. Then $\log(c_i e^{-t}) = (i - 1)(\log \rho - h) - \frac h2 - \log \big( 1 - \frac h2 \big)$. The first term is between 0 and $\frac{h^2}{9}$. The rest is $\sum_{k \ge 2} \frac1k \big( \frac h2 \big)^k$, which is between 0 and $\frac{h^2}{8} \cdot \frac{1}{1 - h/2} \le \frac{h^2}{4}$. So $0 \le c_i - e^t \le e \, (e^{13 h^2 / 36} - 1) = O(h^2)$.
3. The next terms of the series are $\log \rho - h = \frac{h^3}{12} + O(h^5)$ and $-\frac h2 - \log(1 - \frac h2) = \frac{h^2}{8} + O(h^3)$. So near $t = 1$ the error is $\frac{e}{12} h^2 = .2265 \, h^2$ for $\hat u_m$ at the ends and $e \big( \frac1{12} + \frac18 \big) h^2 = \frac{5e}{24} h^2 = .566 \, h^2$ for $u_m$ at the midpoints, up to $O(h^3)$. For $m = 64$ these are $5.53 \cdot 10^{-5}$ and $1.38 \cdot 10^{-4}$, and the program has $5.53 \cdot 10^{-5}$ and $1.37 \cdot 10^{-4}$.
:::

::: solution exr:nyst-subtract
1. Let $D_N \varphi$ be the plain sum at $x$. It is linear in $\varphi$, and $D_N 1 = -1 + e_N$. So $\hat u_N = -\varphi(\zeta_0) + D_N \varphi - \varphi(\zeta_0) D_N 1 = u_N - \varphi(\zeta_0) \, e_N$.
2. By @eq:nyst-double-cauchy and @eq:nyst-close-sum $D_N 1 = -\operatorname{Re} \frac{1}{1 - z^N}$. We add 1 and get $e_N = \operatorname{Re} \big( 1 - \frac{1}{1 - z^N} \big) = -\operatorname{Re} \frac{z^N}{1 - z^N}$.
3. On the circle $\cos t = \frac12 (\zeta + \zeta^{-1})$. As in the proof of @prop:nyst-close-example the geometric series gives for $|z| < 1$
$$ \frac1N \sum_j \frac{\zeta_j}{\zeta_j - z} \, \zeta_j = \frac{z}{1 - z^N} , \qquad \frac1N \sum_j \frac{\zeta_j}{\zeta_j - z} \, \zeta_j^{-1} = \frac{z^{N-1}}{1 - z^N} . $$
The exact Cauchy integral of $\varphi$ is $\frac z2$. So the errors at $z = x$ are
$$ u_N - u = -\frac{x^{N+1} + x^{N-1}}{2 (1 - x^N)} , \qquad \hat u_N - u = u_N - u + \frac{x^N}{1 - x^N} = -\frac{x^{N-1} (1 - x)^2}{2 (1 - x^N)} . $$
The subtraction multiplies the error by $\frac{(1 - x)^2}{1 + x^2}$. This does not depend on $N$. For $x = .9$ the factor is $.0055$. With $N = 32$ the errors are $-.0358$ and $-.000198$. The rate $x^N$ stays the same.
:::

::: solution exr:nyst-richardson
1. By @eq:nyst-expansion $u_n = u + h^2 v + O(h^4)$ and $u_{2n} = u + \frac{h^2}{4} v + O(h^4)$ in the maximum norm. In $\frac13 (4u_{2n} - u_n)$ the terms with $h^2$ cancel.
2. $u_{2n} - u_n = -\frac34 h^2 v + O(h^4)$, so $\frac13 (u_{2n} - u_n) = -\frac{h^2}{4} v + O(h^4) = u - u_{2n} + O(h^4)$.
3. As in the proof of @thm:nyst-rates $u$ has six continuous derivatives. The formula of Euler and Maclaurin for the functions $y \mapsto k(x, y) u(y)$ gives
$$ K_n u - Ku = h^2 w_1 + h^4 w_2 + O(h^6) , \qquad w_i(x) = \beta_i \Big[ \frac{\partial^{2i-1}}{\partial y^{2i-1}} \big( k(x, y) u(y) \big) \Big]_{y=a}^{y=b} , $$
with $\beta_1 = \frac1{12}$ and $\beta_2 = -\frac{1}{720}$. If $k$ has continuous partial derivatives of total order up to 6, then $w_1$ has five continuous derivatives, and $w_2$ has three. By @eq:nyst-error-equation $u_n - u = (I - K_n)^{-1} (h^2 w_1 + h^4 w_2) + O(h^6)$.

   Let $v_1 = (I - K)^{-1} w_1$. It has five continuous derivatives. Again by @eq:nyst-error-equation
$$ (I - K_n)^{-1} w_1 = v_1 + (I - K_n)^{-1} (K_n v_1 - Kv_1) , \qquad K_n v_1 - Kv_1 = h^2 w' + O(h^4) , $$
where $w'$ is the function that belongs to $k(x, y) v_1(y)$ in the same way as $w_1$ belongs to $k(x, y) u(y)$. The functions $w'$ and $w_2$ have two continuous derivatives. So part 1 of @thm:nyst-rates gives $(I - K_n)^{-1} (w' + w_2) = v_2 + O(h^2)$ with $v_2 = (I - K)^{-1} (w' + w_2)$. Together $u_n = u + h^2 v_1 + h^4 v_2 + O(h^6)$.

   From this $r_n = u + \frac13 \big( \frac{4}{16} - 1 \big) h^4 v_2 + O(h^6) = u - \frac{h^4}{4} v_2 + O(h^6)$. So $\frac{1}{15} (16 r_{2n} - r_n) = u + O(h^6)$.
4. The table has the largest errors at 201 points of $[0, 1]$. The second column is the estimate $\max \frac13 |u_{2n} - u_n|$ for the error in the third column.

| $n$ | estimate | error of $u_{2n}$ | error of $r_n$ | error of $\frac{1}{15}(16 r_{2n} - r_n)$ |
| --- | --- | --- | --- | --- |
| 2 | $.0913$ | $.0814$ | $9.9 \cdot 10^{-3}$ | $6.3 \cdot 10^{-5}$ |
| 4 | $.0205$ | $.0199$ | $5.6 \cdot 10^{-4}$ | $8.8 \cdot 10^{-7}$ |
| 8 | $.00499$ | $.00495$ | $3.4 \cdot 10^{-5}$ | $1.3 \cdot 10^{-8}$ |
| 16 | $.00124$ | $.00124$ | $2.1 \cdot 10^{-6}$ | $2.1 \cdot 10^{-10}$ |

For the last line the errors of the two last columns fall by the factors $16.1$ and $64.4$, as $2^4$ and $2^6$ say.
:::

::: solution exr:nyst-graded
1. On $[0, t_1]$ all values of $\Pi_m u$ lie between $u(0)$ and $u(t_1)$. So $|\Pi_m u - u| \le |u(t_1) - u(0)| + |u(t) - u(0)| \le 2C t_1^\beta = 2C m^{-r\beta}$. (For complex $u$ the values lie on a segment, and the same bound holds.)
2. On $[t_{i-1}, t_i]$ the error of the linear interpolation is at most $\frac{h_i^2}{8} \max |u''|$ with $h_i = t_i - t_{i-1}$. By the mean value theorem $h_i \le \frac rm \big( \frac im \big)^{r-1}$. For $i \ge 2$ we have $\frac{i-1}{i} \ge \frac12$, so $t_{i-1} \ge 2^{-r} t_i$ and $|u''| \le C t_{i-1}^{\beta - 2} \le C \, 2^{r(2 - \beta)} \big( \frac im \big)^{r(\beta - 2)}$. The product of the three bounds is $C' m^{-2} \big( \frac im \big)^{2(r-1) + r(\beta - 2)}$, and the exponent is $r\beta - 2$.
3. If $r\beta \ge 2$, then $\big( \frac im \big)^{r\beta - 2} \le 1$ and $m^{-r\beta} \le m^{-2}$. If $r\beta < 2$, then $m^{-2} \big( \frac im \big)^{r\beta - 2} = i^{r\beta - 2} m^{-r\beta} \le m^{-r\beta}$.
4. We have $u' = u - \frac{1}{\sqrt{\pi t}}$ and so $u'' = u' + \frac{1}{2\sqrt\pi} t^{-3/2} = u - \frac{1}{\sqrt{\pi t}} + \frac{1}{2\sqrt\pi} t^{-3/2}$. For $0 < t \le 1$ the function $u$ lies in $(0, 1]$: it is positive, $u(0) = 1$, and $u'< 0$ by the bound $\operatorname{erfc} x < \frac{e^{-x^2}}{x \sqrt\pi}$. So $|u''| \le \big( 1 + \frac{1}{\sqrt\pi} + \frac{1}{2\sqrt\pi} \big) t^{-3/2} \le 2 t^{-3/2}$, and $|u(t) - 1| \le \int_0^t \frac{ds}{\sqrt{\pi s}} = 2 \sqrt{t / \pi}$. The hypotheses hold with $\beta = \frac12$ and $C = 2$.

   In @ex:nyst-graded $h(t, s)$ is constant. So @prop:nyst-product-integration bounds the error of $u_m$ by a constant times $\lVert \Pi_m u - u \rVert$. This is $O(m^{-2})$ for $r = 4$, $O(m^{-1})$ for $r = 2$ and $O(m^{-1/2})$ for $r = 1$. A program finds these interpolation errors:

| $m$ | 10 | 20 | 40 | 80 |
| --- | --- | --- | --- | --- |
| $r = 1$ | $.087$ | $.062$ | $.044$ | $.031$ |
| $r = 2$ | $.028$ | $.014$ | $.0071$ | $.0035$ |
| $r = 4$ | $5.4 \cdot 10^{-3}$ | $1.4 \cdot 10^{-3}$ | $3.5 \cdot 10^{-4}$ | $8.8 \cdot 10^{-5}$ |

The rates agree with part 3. The values of $u_m$ at the points of the mesh in @ex:nyst-graded are better than this bound for $r = 1$ and $r = 2$.
:::

::: solution exr:nyst-bounded-inverses
1. For these $n$ and each $v$ we have $\lVert v \rVert \le C \lVert v - K_n v \rVert$. As $n$ tends to infinity, the right side tends to $C \lVert v - Kv \rVert$. So $\lVert v \rVert \le C \lVert v - Kv \rVert$ for all $v$, and $I - K$ is one to one. By @lem:nyst-product $K$ is compact. By @thm:fred-alternative $I - K$ is a bijection.
2. If the norms do not tend to infinity, then there are a number $C$ and infinitely many $n$ with $\lVert (I - K_n)^{-1} \rVert \le C$. By part 1 $I - K$ is a bijection, and 1 is no eigenvalue.
3. Let $s(x) = \sin \frac{\pi x}{2}$. The function $v(x) = \int_0^1 \min(x, y) s(y) \, dy$ has $v'' = -s$, $v(0) = 0$ and $v'(1) = 0$. The function $\frac{4}{\pi^2} s$ has the same three properties, so $v = \frac{4}{\pi^2} s$ and $Ks = s$.

   For the rule let $s_i = s(ih)$ and $v_i = \sum_j w_j \min(ih, jh) s_j$. Then $v_0 = 0$. For $0 < i < n$ the second difference of $\min(ih, jh)$ in $i$ is $-h$ for $i = j$ and 0 otherwise. So $v_{i+1} - 2v_i + v_{i-1} = -h w_i s_i = -h^2 s_i$. In the same way $v_n - v_{n-1} = h w_n s_n = \frac{h^2}{2}$. The numbers $\lambda s_i$ with $\lambda = \frac{h^2}{4 \sin^2 y}$ satisfy the same equations, because $s_{i+1} - 2s_i + s_{i-1} = -4 \sin^2 y \, s_i$ and $s_n - s_{n-1} = 1 - \cos 2y = 2 \sin^2 y$. So $v_i = \lambda s_i$. The matrix $A$ has the factor $\frac{\pi^2}{4}$, and its eigenvalue is $\mu_n = \frac{\pi^2 h^2}{16 \sin^2 y} = \big( \frac{y}{\sin y} \big)^2$.

   This is larger than 1. So $\lVert (I - A)^{-1} \rVert \ge \frac{1}{\mu_n - 1}$. Since $\big( \frac{y}{\sin y} \big)^2 = 1 + \frac{y^2}{3} + O(y^4)$, the bound grows like $\frac{3}{y^2} = \frac{48 n^2}{\pi^2}$. A program finds:

| $n$ | 4 | 8 | 16 | 32 |
| --- | --- | --- | --- | --- |
| $\frac{1}{\mu_n - 1}$ | 77.2 | 310.7 | 1244 | 4980 |
| $\lVert (I - A)^{-1} \rVert$ in the maximum norm | 97.4 | 394.6 | 1584 | 6339 |
:::

::: solution exr:nyst-eigenvalue
1. Let $\mathcal{A}(v, s) = 0$. Then $su = -(\mu - K)v$. Since $u$ is not in the range of $\mu - K$, $s = 0$. So $v = cu$, and $\ell(v) = c = 0$. Thus $\mathcal{A}$ is one to one. We have $\mathcal{A} = \mu (I - \mathcal{K})$ with $\mathcal{K}(v, s) = \big( \mu^{-1} (Kv - su) , \; s - \mu^{-1} \ell(v) \big)$. This operator is compact, because $K$ is compact and the other terms have finite rank. By @thm:fred-alternative $\mathcal{A}$ is a bijection.
2. In the same way $\mathcal{A}_n(\mu) = \mu (I - \mathcal{K}_n)$, where $K_n$ takes the place of $K$. The operators $\mathcal{K}_n$ are collectively compact and converge to $\mathcal{K}$ at each point. By @thm:nyst-anselone there are $n_0$ and $C_0$ such that $\mathcal{A}_n(\mu)$ is a bijection for $n \ge n_0$ and its inverse has a norm of at most $C_0$. The norm of $\mathcal{A}_n(z) - \mathcal{A}_n(\mu)$ is at most $|z - \mu|$. With $r = \frac{1}{2C_0}$ the Neumann series (@prop:cmap-neumann) gives the claim with $C = 2C_0$.
3. If $s_n = 0$, then $(z - K_n)v_n = 0$ and $\ell(v_n) = 1$. So $v_n \ne 0$, and $z$ is an eigenvalue. Conversely let $(z - K_n)v = 0$ with $v \ne 0$. If $\ell(v) = 0$, then $\mathcal{A}_n(z)(v, 0) = 0$, which is impossible. So we can suppose that $\ell(v) = 1$. Then $\mathcal{A}_n(z)(v, 0) = (0, 1)$, and $s_n = 0$. (So the eigenspace has the dimension 1.)

   For the second claim we compute $\mathcal{A}_n(z)(u, \mu - z) = (zu - K_n u + (\mu - z)u , \, 1) = (Ku - K_n u , \, 1)$. We subtract this from $\mathcal{A}_n(z)(v_n, s_n) = (0, 1)$:
$$ \mathcal{A}_n(z) \big( v_n - u , \; s_n - (\mu - z) \big) = (K_n u - Ku , \; 0) . $$
So $|s_n(z) - (\mu - z)|$ and $\lVert v_n - u \rVert$ are at most $C \varepsilon_n$ with $\varepsilon_n = \lVert K_n u - Ku \rVert$.
4. The function $s_n$ is holomorphic for $|z - \mu| < r$, because the inverse of $\mathcal{A}_n(z)$ is locally a power series in $z$. Let $n$ be so large that $C\varepsilon_n < r$, and let $C\varepsilon_n < \rho < r$. On the circle $|z - \mu| = \rho$ we have $|s_n(z) - (\mu - z)| < |\mu - z|$. By Rouché's theorem (@thm:argp-rouche) $s_n$ has as many zeros in the disc as $\mu - z$, and this is one. This holds for each such $\rho$. So $K_n$ has exactly one eigenvalue $\mu_n$ with $|\mu_n - \mu| < r$, and $|\mu_n - \mu| \le C\varepsilon_n$. The eigenvector $v_n$ with $\ell(v_n) = 1$ satisfies $\lVert v_n - u \rVert \le C\varepsilon_n$.
5. The kernel is symmetric, so $u = \sin \frac{\pi x}{2}$ is not in the range of $\mu - K$, since this range is orthogonal to $u$. By part 3 of @exr:nyst-bounded-inverses the eigenvalue of $K_n$ is $\mu_n = \frac{h^2}{4 \sin^2 (\pi h / 4)}$. So $\mu_n - \mu = \frac{h^2}{12} + O(h^4)$. For $n = 4$, 8, 16 and 32 the program has $.410533$, $.406589$, $.405610$ and $.405366$, and $\mu = .405285$. The function $y \mapsto \min(x, y) u(y)$ has a bend at $y = x$, but each of its pieces is smooth. At a node $x$ the bend is a node too. So the error of the rule is $O(h^2)$, and the theorem gives the right power of $h$.
:::

::: solution exr:nyst-two-discs
In this solution $C$ is a number that does not depend on $\delta$, $N$, $f$ and $\varepsilon$. It can be a different number at each place.

1. *The equation.* The logarithm $\lambda(x) = \log \frac{|x - c_1|}{|x - c_2|}$ is harmonic in $\Omega'$ and tends to 0 at infinity. The potential $D\varphi$ is the sum of the potentials $D_1 \varphi$ and $D_2 \varphi$ of the two circles. On $\Gamma_1$ only the first one jumps. So the values from $\Omega'$ are $(K + \frac12)\varphi$ on both circles, and the equation is
$$ \big( K + \tfrac12 \big) \varphi + \int_\Gamma \varphi \, ds + m(\varphi) \lambda = f , \qquad m(\varphi) = \int_{\Gamma_1} \varphi \, ds - \int_{\Gamma_2} \varphi \, ds . $$
It has the form $\varphi - K'\varphi = 2f$ with a compact operator $K'$. By @thm:fred-alternative we have to show that $f = 0$ implies $\varphi = 0$.

   Let $f = 0$. Then $u$ is bounded and harmonic in $\Omega'$ with the boundary values 0. By the proof of the uniqueness in @thm:layr-exterior $u = 0$. The flux of $u$ through a curve around the first disc is 0. The flux of a double layer potential through a closed curve that does not meet $\Gamma$ is 0: for a curve around the circle this follows from @eq:layr-double-decay on large circles. The flux of $\lambda$ is $2\pi$. So $m(\varphi) = 0$. The limit of $u$ at infinity gives $\int_\Gamma \varphi \, ds = 0$. So both integrals $\int_{\Gamma_i} \varphi \, ds$ are 0, and $D_1 \varphi + D_2 \varphi = 0$ in $\Omega'$.

   Let $w = D_1 \varphi$ outside the first closed disc and $w = -D_2 \varphi$ outside the second one. On the common part $\Omega'$ the two definitions agree. Since the closed discs have no common point, $w$ is harmonic in the whole plane. It tends to 0 at infinity, so $w = 0$ by the maximum principle (@thm:harm-maximum) on large discs. Thus $D_1 \varphi = 0$ outside the first disc. By @sec:layr-double the values of $D_1 \varphi$ on the circle from outside are $\frac12 (\varphi - \overline{\varphi}_1)$, where $\overline{\varphi}_1$ is the mean of $\varphi$ on $\Gamma_1$. This mean is 0, so $\varphi = 0$ on $\Gamma_1$, and in the same way on $\Gamma_2$.
2. *The kernels.* On one circle the kernel of $K$ is the constant $-\frac{1}{4\pi}$. Let $x = c_1 + e^{it}$ and $y = c_2 + e^{i\tau}$ as complex numbers, and let $\xi(t) = x - c_2 = -(2 + \delta) + e^{it}$. The normal at $y$ is $e^{i\tau}$, so the kernel between the circles is
$$ \frac{1}{2\pi} \operatorname{Re} \frac{e^{i\tau}}{\xi(t) - e^{i\tau}} = \frac{1}{4\pi} \Big( \frac{e^{i\tau}}{\xi(t) - e^{i\tau}} + \frac{e^{-i\tau}}{\xi(-t) - e^{-i\tau}} \Big) . $$
For real $t$ we have $|\xi(\pm t)| \ge 1 + \delta$. The right side is holomorphic in $\tau$ for $|\operatorname{Im} \tau| < \log(1 + \delta)$, and at $t = 0$ there is a pole at this distance. We take half of this width, to have a bound:
$$ a = \tfrac12 \log(1 + \delta) \ge \tfrac\delta3 , \qquad q = e^a = \sqrt{1 + \delta} . $$
For real $t$ and $|\operatorname{Im} \tau| < a$ the denominators are at least $1 + \delta - q = q(q - 1)$, and the numerators are at most $q$. For real $\tau$ and $|\operatorname{Im} t| < a$ we have $|\xi(\pm t)| \ge 2 + \delta - q$, and the denominators are again at least $1 + \delta - q$. So the kernel is at most $\frac{1}{2\pi (q - 1)} \le \frac C\delta$, because $q - 1 = \frac{\delta}{q + 1} \ge .4 \delta$. The function $\lambda$ on $\Gamma_1$ is $-\frac12 \big( \operatorname{Log}(-\xi(t)) + \operatorname{Log}(-\xi(-t)) \big)$. In the strip $-\xi(\pm t)$ has a real part of at least $2 + \delta - q \ge 1$, so $\lambda$ is holomorphic there with a bound $C$. The circle $\Gamma_2$ is the same by symmetry. So the whole kernel $\kappa$ of $K'$ is holomorphic in each variable in the strip of the half width $a$, with $|\kappa| \le \frac C\delta$ when the other variable is real.
3. *The number of nodes.* We follow @cor:nyst-closed-curve and keep track of $\delta$. First $\lVert \varphi \rVert \le 2 \Lambda F$. The equation $\varphi = 2f + K'\varphi$ extends $\varphi$ to the strip, with $|\varphi| \le 2F + \frac{C}{\delta} \cdot 2 \Lambda F \le \frac{C \Lambda F}{\delta}$. Let $\eta = \frac{1}{e^{aN} - 1}$. By @eq:nyst-periodic-bound on each circle
$$ \lVert K'_N \varphi - K'\varphi \rVert \le \frac{C \Lambda F}{\delta^2} \, \eta , \qquad \lVert (K'_N - K') K'_N \rVert \le \frac{C}{\delta^2} \, \eta . $$
For the second bound we use @eq:nyst-defect, where the rule is applied to $\tau \mapsto \kappa(t, \tau) \kappa(\tau, s)$. Also $\lVert K'_N \rVert \le \frac C\delta$. If $\frac{C\Lambda}{\delta^2} \eta \le \frac12$, then @eq:nyst-anselone-inverse gives $\lVert (I - K'_N)^{-1} \rVert \le 2 \big( 1 + \frac{C\Lambda}{\delta} \big) \le \frac{C\Lambda}{\delta}$, and
$$ \lVert \varphi_N - \varphi \rVert \le \frac{C \Lambda^2 F}{\delta^3} \, \eta . $$
For $0 < \varepsilon \le 1$ this is at most $\varepsilon F$, and the condition holds, if $e^{aN} - 1 \ge \frac{C \Lambda^2}{\delta^3 \varepsilon}$. So it is enough that
$$ N \ge \frac3\delta \log \Big( 1 + \frac{C \Lambda^2}{\delta^3 \varepsilon} \Big) . $$
If $\Lambda$ grows at most like a power of $\frac1\delta$, then $N$ is in proportion to $\frac1\delta \log \frac{1}{\delta \varepsilon}$. We have not proved a bound for $\Lambda$. The program finds the norms 4.7, 5.8, 10.6 and 23.5 of the inverse matrices for $\delta = 1$, $.3$, $.1$ and $.03$.
4. *The program.* For a test we take the known function $u = 2 + \frac{x_1 - c_1}{|x - c_1|^2} - \frac{3 x_2}{|x - c_2|^2} + \lambda(x)$, where $x_1 - c_1$ in the numerator means the first coordinate of $x - c_1$. It gives $f$, and $\max |\varphi|$ is about 6. The first table has the largest error of $\varphi$ at the nodes for $\delta = .1$. The solution with 1024 nodes on each circle stands for $\varphi$.

| $N$ on each circle | 16 | 32 | 64 | 128 | 256 |
| --- | --- | --- | --- | --- | --- |
| error of $\varphi$, $\delta = .1$ | $2.2$ | $.54$ | $.016$ | $3.1 \cdot 10^{-5}$ | $1.4 \cdot 10^{-10}$ |

From 128 to 256 nodes the error falls like $e^{-.0963 N}$. The full width of the strip is $\log 1.1 = .0953$. For $\delta = .01$ the errors are larger than 2 up to $N = 256$, and $.16$ for $N = 512$. This is the effect of the factor $\frac1\delta$ in the number of nodes of part 3. The second table has the error of $u$ at $(0, 2)$.

| $N$ | $\delta = 1$ | $\delta = .3$ | $\delta = .1$ | $\delta = .03$ | $\delta = .01$ |
| --- | --- | --- | --- | --- | --- |
| 16 | $3.3 \cdot 10^{-6}$ | $1.2 \cdot 10^{-4}$ | $2.0 \cdot 10^{-4}$ | $9.8 \cdot 10^{-6}$ | $1.2 \cdot 10^{-4}$ |
| 32 | $4.9 \cdot 10^{-13}$ | $1.7 \cdot 10^{-7}$ | $3.5 \cdot 10^{-6}$ | $1.2 \cdot 10^{-5}$ | $1.7 \cdot 10^{-5}$ |
| 64 | $< 10^{-13}$ | $1.0 \cdot 10^{-11}$ | $2.2 \cdot 10^{-8}$ | $1.2 \cdot 10^{-7}$ | $2.0 \cdot 10^{-7}$ |
| 128 | $< 10^{-13}$ | $< 10^{-13}$ | $8.4 \cdot 10^{-12}$ | $6.2 \cdot 10^{-10}$ | $1.5 \cdot 10^{-9}$ |

For $\delta = .01$ and $N = 128$ the density is completely wrong near the gap, and $u(0, 2)$ has nine right digits. The large errors of $\varphi$ sit near the gap, and there they cancel in the integral for a far point. Our proof does not explain this. The example shows that the error of the density is not always the right measure for the answer.

   For a small $\delta$ equal steps waste most nodes. The density changes quickly only near the gap, on a length that becomes small with $\delta$. One takes panels that become shorter towards the gap, each with a rule of Gauss, as in @sec:nyst-logarithm. If each new panel is half as long as the one before it, then the number of panels grows only like $\log \frac1\delta$. One can also change the unknown: a sum with charges at the mirror points of the two circles contains the difficult part of the solution.
:::

::: solution exr:nyst-fast-ellipse
1. We look at one charge $q$ at $z_0 + s$ with $|s| \le R$ as in the proof of the lemma. The terms of the multipole expansion with $k > p$ have the derivative $q \sum_{k > p} s^k (z - z_0)^{-k-1}$. Since $|z - z_0| \ge cR$, this is at most
$$ |q| \sum_{k > p} \frac{R^k}{(cR)^{k+1}} = \frac{|q| \, c^{-p-1}}{(c - 1) R} . $$
The Taylor coefficients of $m(z)$ are at most $\frac{|q|}{l (cR)^l}$. So the derivative of the terms with $l > p$ is at most
$$ \sum_{l > p} \frac{|q| \, R^{l-1}}{(cR)^l} = \frac{|q| \, c^{-p}}{(c - 1)R} . $$
The sum of the two bounds is at most $\frac{2|q| c^{-p}}{(c-1)R}$. We add this over the charges. In the method each charge acts through at most one translation from multipole to local, in a square whose radius is at least the radius of the smallest squares. The translations of the third kind are equations for polynomials, so they keep the derivatives. As in the proof of @thm:nyst-cost the sum of the errors is at most $\frac{2A c^{-p}}{(c - 1) R}$. There is no logarithm with many values here, so the charges may be complex.
2. The function `apply` of @sec:nyst-multipole gives the products. A run on our test machine with $N = 10000$, $p = 30$, the tolerance $10^{-12}$ and the square with the corner $(-2.1, -2.1)$ and the side $4.2$ needs 7 steps of GMRES for each $L$. With $L = 8$ it has $582\,568$ direct pairs and 6100 translations from multipole to local for each product, and the whole solution takes $.57$ seconds. With $L = 4$ it takes $3.8$ seconds. The error is $6 \cdot 10^{-15}$ at $(.5, .3)$ and $4 \cdot 10^{-14}$ at $(1.9, 0)$.
3. With $p = 20$ the errors are between $1 \cdot 10^{-12}$ and $6 \cdot 10^{-12}$ at $(.5, .3)$, and between $2 \cdot 10^{-11}$ and $5 \cdot 10^{-11}$ at $(1.9, 0)$ for the values of $L$ that we tried. In the bound $c^{-20} = 5.7 \cdot 10^{-6}$ and $c^{-30} = 1.4 \cdot 10^{-8}$. So the bound is too large by many powers of ten. It supposes that all charges lie in the worst corners of their squares and that all errors have the same sign. For 14 right digits $p = 30$ was enough in this example.
:::

::: solution exr:nyst-lean-unit
Put $x = 1 - ab$. Then $\lVert x \rVert < 1$, and $1 - x = ab$ is invertible by the Neumann series. In the same way $ba$ is invertible. From the first fact $a \, (b (ab)^{-1}) = 1$, and from the second one $((ba)^{-1} b) \, a = 1$. An element with a left inverse and a right inverse is invertible.

```lean
import Mathlib.Analysis.Normed.Ring.Units

theorem isUnit_of_two_products {R : Type*} [NormedRing R] [CompleteSpace R]
    {a b : R} (h1 : ‖a * b - 1‖ < 1) (h2 : ‖b * a - 1‖ < 1) : IsUnit a := by
  have hab : IsUnit (a * b) := by
    have h := isUnit_one_sub_of_norm_lt_one (x := 1 - a * b)
      (by rwa [norm_sub_rev])
    rwa [sub_sub_cancel] at h
  have hba : IsUnit (b * a) := by
    have h := isUnit_one_sub_of_norm_lt_one (x := 1 - b * a)
      (by rwa [norm_sub_rev])
    rwa [sub_sub_cancel] at h
  obtain ⟨u, hu⟩ := hab
  obtain ⟨v, hv⟩ := hba
  have hr : a * (b * ↑u⁻¹) = 1 := by
    rw [← mul_assoc, ← hu, Units.mul_inv]
  have hl : (↑v⁻¹ * b) * a = 1 := by
    rw [mul_assoc, ← hv, Units.inv_mul]
  have hc : (↑v⁻¹ * b : R) = b * ↑u⁻¹ := left_inv_eq_right_inv hl hr
  exact ⟨⟨a, b * ↑u⁻¹, hr, hc ▸ hl⟩, rfl⟩
```

Now take $a = I - K_n$ and $b = I + LK_n$. By @eq:nyst-left-inverse $ba - I = -L(K_n - K)K_n$. For the other product we use $L = I + KL$, so $LK_n = K_n + KLK_n$ and
$$ ab - I = LK_n - K_n - K_n L K_n = -(K_n - K) L K_n = -(K_n - K) K_n - (K_n - K) K L K_n . $$
By @lem:nyst-product the norms of $(K_n - K)K_n$ and $(K_n - K)K$ tend to 0, and $\lVert K_n \rVert$ is bounded. So both products are near $I$ for large $n$, and the statement of this exercise proves that $I - K_n$ is invertible. The proof of @thm:nyst-anselone uses Fredholm's alternative in the place of the second product. Then the single condition $\delta_n < 1$ is enough, and we need no bound for $(K_n - K)K$.
:::
