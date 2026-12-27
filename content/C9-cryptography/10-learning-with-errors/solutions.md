---
title: Solutions
---

## Check yourself

::: answer chk:latw-opening
1. Yes, since $3 \cdot 5 = 15 \equiv 4 \pmod{11}$. The equations $a + 3b = 5$ and $3a - 2b = 4$ give $(5, 4) = 2(1, 3) + (3, -2)$.
2. Yes. Their determinant is $4 \cdot 3 - 1 \cdot 1 = 11 = \det L$, so by @pit:latw-not-basis they form a basis.
3. $\mathbb{Z}^n$ is its own dual, since $D = I$. The dual of $2\mathbb{Z}^n$ is $\frac12 \mathbb{Z}^n$.
:::

::: answer chk:latw-minkowski
1. The point $(2, 0)$ has length $2$. A point $a(2, 0) + b(1, 3)$ with $b \ne 0$ has its second entry $3b$, so its length is at least $3$, and the points $(1, 3)$ and $(-1, 3)$ have length $\sqrt{10}$. Every point with $\lvert b \rvert \ge 2$ has length at least $6$. So $\lambda_1 = 2$ and $\lambda_2 = \sqrt{10}$.
2. No. That lattice has $\det L = \frac{\sqrt 3}{2}$ and $\lambda_1 = 1$, and the bound is $2\sqrt{\det L/\pi} = 1.0501$, so the ratio is $0.9523$. In general, take a basis with $\lvert b_1 \rvert = \lambda_1$, $\lvert b_1 \rvert \le \lvert b_2 \rvert$ and $\lvert \mu_{21} \rvert \le \frac12$, as the method of Lagrange and Gauss gives. Then $\lvert b_2^* \rvert^2 = \lvert b_2 \rvert^2 - \mu_{21}^2 \lvert b_1 \rvert^2 \ge \frac34 \lambda_1^2$, so $\det L \ge \frac{\sqrt 3}{2} \lambda_1^2$. This gives $\lambda_1^2 \le \frac{2}{\sqrt 3} \det L$, and $\frac{2}{\sqrt 3} = 1.155 < \frac4\pi = 1.273$.
3. So that the closest point is unique. Two points of $L$ within $d$ of $t$ are at most $2d < \lambda_1(L)$ apart, so they agree.
:::

::: answer chk:latw-lll
1. $b_1^* = (2, 0)$, $\mu_{21} = \frac24 = \frac12$ and $b_2^* = (1, 3) - \frac12 (2, 0) = (0, 3)$. The product of the lengths is $2 \cdot 3 = 6 = \lvert 2 \cdot 3 - 0 \cdot 1 \rvert$.
2. The first basis is LLL-reduced: $\mu_{21} = 0$ and $1 \ge \frac34 \cdot 1$. The second is not, because $\mu_{21} = 1 > \frac12$ breaks the size condition.
3. Here $b_i^* = b_i$. The step $i = 2$ rounds $-0.7$ to $c_2 = -1$, and the step $i = 1$ rounds $2.4$ to $c_1 = 2$. The output is $(2, -1)$.
:::

::: answer chk:latw-sis
1. $z = (1, 0, 1)$, since $2 + 5 = 7 \equiv 0$. Another one is $(1, 1, -1)$, since $2 + 3 - 5 = 0$.
2. For $\beta \ge q$ the vector $(q, 0, \ldots, 0)$ is a solution for every $A$, and it says nothing about $A$.
3. $\Lambda_q^{\perp}(I) = \{ z : z \equiv 0 \pmod q \} = q\mathbb{Z}^n$, with the determinant $q^n$.
:::

::: answer chk:latw-lwe
1. $\langle (4, 9), (3, 3) \rangle = 39 \equiv 6$, so $b = 6 + 1 = 7$.
2. The advantage $\varepsilon$ of $\mathcal{D}$ is an average over a uniform secret. With the shift, the batches for the right guess have the uniform secret $s + t$, so $\mathcal{D}$ shows its advantage on them. Without it, $\mathcal{D}$ would see the one fixed secret $s$, which may be a secret on which $\mathcal{D}$ fails.
3. Write $y = sA + qk$ with integer vectors $s$ and $k$. Then $\langle y, z \rangle = s A z^{T} + q \langle k, z \rangle \equiv 0 \pmod q$, since $Az^{T} \equiv 0$.
:::

::: answer chk:latw-regev
1. $u = (20, 7)$ and $v = 2 + 14 = 16$. Then $\langle s, u \rangle = 100 + 77 = 177 \equiv 3$, and $c = 13$. Since $13 \ge \frac{29}{4}$, the output is $1$.
2. Then $u = Ax^{T}$ takes at most $2^m < q^n$ values, so it is far from uniform, and the leftover bound is larger than $\frac12$. The hop from $H_\mu^1$ to $H^2$ fails. In fact the scheme is then insecure in principle: $u$ usually determines $x$, and a search over the $2^m$ vectors $x$ finds $x$ and then $\mu$ from $v - \langle b, x \rangle$.
3. The value $\frac{q-1}{2}$ is as far as possible from $0$ modulo $q$, so both answers have the margin of about $\frac q4$ for the noise. With the bit encoded as $1$, the noise would have to be $0$, and then $b$ gives $s$ by Gaussian elimination.
:::

::: answer chk:latw-gaussian
1. By @eq:latw-poisson with $L = L^* = \mathbb{Z}$ and $s = 1$, both sides are the same sum, so $\rho_1(\mathbb{Z}) = 1 + \rho_1(\mathbb{Z} \setminus \{0\}) = 1 + 0.0864348 = 1.0864348$. So $D_{\mathbb{Z}, 1}(0) = 1/1.0864348 = 0.920442$.
2. $(2\mathbb{Z})^* = \frac12 \mathbb{Z}$, and $\rho_{1/s}(\frac k2) = e^{-\pi s^2 k^2/4} = \rho_{2/s}(k)$. So $\rho_{1/s}((2\mathbb{Z})^* \setminus \{0\}) \le \varepsilon$ holds exactly when $\rho_{1/(s/2)}(\mathbb{Z} \setminus \{0\}) \le \varepsilon$, that is, when $s/2 \ge \eta_\varepsilon(\mathbb{Z})$.
3. Take $L' = \mathbb{Z}$ and $L = 2\mathbb{Z}$. The bound $\varepsilon/(1 - \varepsilon) \le 0.01$ means $\varepsilon \le \frac{1}{101}$. Numerically $\eta_{1/101}(\mathbb{Z}) = 1.29987$, so every $s \ge 2 \cdot 1.29987 = 2.59975$ works.
:::

::: answer chk:latw-worst-case
1. $\alpha q = 65537/1024 = 64.001 > 32 = 2\sqrt{256}$. Each step divides the width by $\alpha q/\sqrt n = 4.0001$.
2. It is within $d/q^i$ of $x_{i+1}$, and $d/q^i \le d < \lambda_1(L^*)/2$. So it is the unique point within that distance, as in the answer to the third question of @chk:latw-minkowski.
3. Step 6, by @prop:latw-quantum-step. It runs the BDD algorithm on a superposition of inputs and then applies the quantum Fourier transform, which a classical computer cannot do efficiently by any known method.
:::

::: answer chk:latw-link-n8
1. $(2\mathbb{Z})^* = \frac12 \mathbb{Z}$ and $\det 2\mathbb{Z} = 2$, so $\rho_1(2\mathbb{Z}) = \frac12 \sum_{w \in \frac12 \mathbb{Z}} \rho_1(w) = \frac12 \sum_{k} e^{-\pi k^2/4}$. Both sides are $1.0000070$.
2. The proof bounds $\lvert \sum_w \hat f(w) e^{2\pi i \langle w, x \rangle} \rvert$ by $\sum_w \hat f(w)$, which needs $\hat f(w) \ge 0$ for every $w$. The Fourier transform of the Gaussian is a positive Gaussian. For a general $f$ it can be negative, and then a coset can carry more mass than $L$.
3. By @eq:latw-poisson, $\sum_{w \in L^*} \rho_{1/3}(w) = \frac{\det L}{s^2} \rho_3(L) = \frac{11}{9} \cdot 1.087733 = 1.329451$.
:::

::: answer chk:latw-link-t2
1. $\operatorname{covol}(\Lambda) = \lvert \det B \rvert = 11$. The determinant of a matrix equals that of its transpose, and the columns of $B^{\mathsf T}$ are the rows of $B$.
2. The point $(2, -3)$ lies in $L_{13}$, since $5 \cdot 2 = 10 \equiv -3 \pmod{13}$. Its squared length is $13 = \det L_{13}$, and by the argument of the section no nonzero point is shorter, since a squared length is a positive multiple of $13$. So $13 = 2^2 + 3^2$. The point $(3, 2)$ is the same vector turned by a right angle.
3. With $\delta = \frac34$ we know only $\lvert b_1 \rvert^2 \le 2\lambda_1(L_p)^2 = 2p$. The squared length is a multiple of $p$, so it can be $p$ or $2p$, and the value $2p$ is not excluded.
:::

## Exercises

::: solution exr:latw-two-bases
Both pairs lie in $L$: $14 \equiv 69 = 3 \cdot 23$, $23 \equiv 111 = 3 \cdot 37$, $1 \equiv 12 = 3 \cdot 4$ and $3 = 3 \cdot 1$, all modulo $11$. The determinants are $23 \cdot 23 - 14 \cdot 37 = 11$ and $4 \cdot 3 - 1 \cdot 1 = 11$. By @pit:latw-not-basis two independent vectors of $L$ with determinant $\pm \det L = \pm 11$ form a basis. So both pairs are bases.

Write $(23, 14) = a(4, 1) + b(1, 3)$. Then $4a + b = 23$ and $a + 3b = 14$, so $a = 5$ and $b = 3$. In the same way $(37, 23) = 8(4, 1) + 5(1, 3)$. So
$$ U = \begin{pmatrix} 5 & 3 \\ 8 & 5 \end{pmatrix}, \qquad \det U = 25 - 24 = 1 . $$
:::

::: solution exr:latw-dual
1. $\det B = -11$ and
$$ D = (B^{-1})^{\mathsf T} = \frac{1}{11} \begin{pmatrix} 2 & 3 \\ 3 & -1 \end{pmatrix} . $$
The rows $(2, 3)$ and $(3, -1)$ satisfy $2 + 9 = 11 \equiv 0$ and $3 - 3 = 0$.

2. Let $J(x, y) = (-y, x)$ be the turn by a right angle. Then $J(1, 3) = (-3, 1)$ and $J(3, -2) = (2, 3)$. Divided by $11$ they are $-d_2$ and $d_1$, where $d_1$ and $d_2$ are the rows of $D$. Signs do not change a basis, so they form a basis of $L^*$.

3. Let $b_1 = (x_1, y_1)$ and $b_2 = (x_2, y_2)$ be a basis of $L$, and $\Delta = x_1 y_2 - y_1 x_2 = \det B$. Then $\langle J b_1, b_1 \rangle = \langle J b_2, b_2 \rangle = 0$, $\langle J b_1, b_2 \rangle = -y_1 x_2 + x_1 y_2 = \Delta$ and $\langle J b_2, b_1 \rangle = -\Delta$. So the vectors $-J b_2/\Delta$ and $J b_1/\Delta$ satisfy $\langle d_i, b_j \rangle = 1$ for $i = j$ and $0$ otherwise. They are the rows of $D$, so they form a basis of $L^*$. The lattice $J L/\Delta$ has the basis $J b_1/\Delta$, $J b_2/\Delta$, the same vectors up to order and sign. Since $L = -L$, division by $\Delta$ or by $\lvert \Delta \rvert = \det L$ gives the same lattice.
:::

::: solution exr:latw-regev-decrypt
The columns of $A$ are $a_1 = (3, 14)$, $a_2 = (20, 7)$, $a_3 = (9, 25)$, $a_4 = (16, 2)$, and $b = (25, 2, 1, 16)$.

For $((23, 21), 12)$: $\langle s, u \rangle = 115 + 231 = 346 \equiv 27$, so $c = 12 - 27 = -15 \equiv 14$. Since $14 \ge \frac{29}{4}$, the bit is $1$. Here $u = a_1 + a_2$, so $x = (1, 1, 0, 0)$, and $v = b_1 + b_2 + 14 = 41 \equiv 12$ agrees. The noise is $E = e_1 + e_2 = 1 - 1 = 0$, and indeed $c = 14 = 0 + \frac{29-1}{2}$.

For $((25, 27), 17)$: $\langle s, u \rangle = 125 + 297 = 422 \equiv 16$, so $c = 1$ and the bit is $0$. Here $u = a_3 + a_4$, so $x = (0, 0, 1, 1)$, and $v = b_3 + b_4 = 17$ agrees. The noise is $E = e_3 + e_4 = 0 + 1 = 1 = c$.
:::

::: solution exr:latw-no-errors
1. The equations are $5 s_1 + s_2 \equiv 7$ and $2 s_1 + 8 s_2 \equiv 3$. The first gives $s_2 \equiv 7 - 5 s_1$. Then $2 s_1 + 56 - 40 s_1 \equiv 3$, that is $6 s_1 + 1 \equiv 3$, so $6 s_1 \equiv 2$. As $6 \cdot 2 = 12 \equiv 1$, $s_1 \equiv 4$ and $s_2 \equiv 7 - 20 \equiv 9$. So $s = (4, 9)$.

2. The same steps give $6 s_1 + 48 \equiv 4$, so $6 s_1 \equiv 0$, $s_1 = 0$ and $s_2 = 6$. The answer $(0, 6)$ is off by $(0, 6) - (4, 9) \equiv (7, 8)$.

The reason is the inverse matrix. With $A_0$ the matrix of the two columns, elimination computes $b A_0^{-1}$, and
$$ A_0 = \begin{pmatrix} 5 & 2 \\ 1 & 8 \end{pmatrix}, \qquad A_0^{-1} \equiv \begin{pmatrix} 6 & 4 \\ 2 & 1 \end{pmatrix} \pmod{11} . $$
The errors $e = (-1, 1)$ add $e A_0^{-1} \equiv (-4, -3) \equiv (7, 8)$ to $s$. The entries of $A_0^{-1}$ are arbitrary residues, so an error of size $1$ moves the answer by arbitrary residues too.
:::

::: solution exr:latw-shortest
Let $t = (\det L)^{1/n}$ and, for $\varepsilon > 0$, let $C_\varepsilon$ be the cube $\lvert x_i \rvert \le (1 + \varepsilon) t$. It is convex and symmetric, and its volume is $(1 + \varepsilon)^n 2^n \det L > 2^n \det L$. By Minkowski's theorem $C_\varepsilon$ holds a nonzero point $v_\varepsilon$ of $L$.

The strict inequality in the theorem is the reason for $\varepsilon$. All the points $v_\varepsilon$ with $\varepsilon \le 1$ lie in $C_1$, which holds only finitely many points of $L$ (@sec:latw-minkowski). So one nonzero point $v$ equals $v_\varepsilon$ for arbitrarily small $\varepsilon$. Then $\lvert v_i \rvert \le (1 + \varepsilon) t$ for all these $\varepsilon$, so $\lvert v_i \rvert \le t$ for every $i$. Hence $\lvert v \rvert \le \sqrt n\, t = \sqrt n\, (\det L)^{1/n}$.
:::

::: solution exr:latw-regev-correct
By @eq:latw-regev-dec, $c \equiv E + \mu \frac{q-1}{2} \pmod q$. Note that $\lvert E \rvert < \frac q4 - \frac12 < \frac{q-1}{2}$.

Case $\mu = 0$. Then $c \equiv E$, and $E$ lies in the range of $c$, so $c = E$ and $\lvert c \rvert < \frac q4$. The output is $0$.

Case $\mu = 1$ and $E < 0$. Then $E + \frac{q-1}{2}$ lies in the range, so $c = \frac{q-1}{2} - \lvert E \rvert > \frac{q-1}{2} - \frac q4 + \frac12 = \frac q4$. The output is $1$.

Case $\mu = 1$ and $E \ge 0$. For $E = 0$, $c = \frac{q-1}{2} \ge \frac q4$, since $q \ge 2$. For $E \ge 1$, the number $E + \frac{q-1}{2}$ is above the range, so $c = E + \frac{q-1}{2} - q = E - \frac{q+1}{2}$, and $\lvert c \rvert = \frac{q+1}{2} - E > \frac{q+1}{2} - \frac q4 = \frac q4 + \frac12$. The output is $1$.

If every error lies in $\{-1, 0, 1\}$, then $\lvert E \rvert \le m$, and $m < \frac q4 - \frac12$ gives the condition.

For $q = 521$ and $E = -130$, the case $E < 0$ gives $c = 260 - 130 = 130$, and $130 < 130.25 = \frac q4$, so the output is $0$. The proof fails because $\lvert E \rvert = 130 > 129.75 = \frac q4 - \frac12$. The negative case is the tight one: there the margin is $\frac{q-1}{2} - \frac q4 = \frac q4 - \frac12$.
:::

::: solution exr:latw-ajtai-hash
(a) $m > n \log_2 q$ means $2^m > q^n$. A map from a set of $2^m$ elements to a set of $q^n$ elements is then not injective.

(b) Let $z = x - x'$. Its entries lie in $\{-1, 0, 1\}$, it is nonzero, and $Az = Ax - Ax' \equiv 0$. Its length is at most $\sqrt m$, so it solves $\mathrm{SIS}_{n, q, \sqrt m, m}$.

(c) Let $x_i = 1$ where $z_i = 1$ and $x'_i = 1$ where $z_i = -1$, with all other entries $0$. Then $x, x' \in \{0, 1\}^m$, $x - x' = z \ne 0$, and $f_A(x) - f_A(x') = Az \equiv 0$.

For $A = (1, 2, 4, 7)$ and $q = 11$ the sixteen subset sums modulo $11$ are $0, 1, 2, 4, 7, 3, 5, 8, 6, 9, 0, 7, 10, 1, 2, 3$, for the subsets $\emptyset$, $\{1\}$, $\{2\}$, $\{4\}$, $\{7\}$, $\{1, 2\}$, $\{1, 4\}$, $\{1, 7\}$, $\{2, 4\}$, $\{2, 7\}$, $\{4, 7\}$, $\{1, 2, 4\}$, $\{1, 2, 7\}$, $\{1, 4, 7\}$, $\{2, 4, 7\}$, $\{1, 2, 4, 7\}$. Besides the two pairs of @ex:latw-sis, three more pairs collide: $\{1\}$ and $\{1, 4, 7\}$ at $1$, $\{2\}$ and $\{2, 4, 7\}$ at $2$, and $\{1, 2\}$ and $\{1, 2, 4, 7\}$ at $3$. For example $x = (1, 0, 0, 0)$ and $x' = (1, 0, 1, 1)$. Each of the three gives the difference $\pm(0, 0, 1, 1)$ again.
:::

::: solution exr:latw-transference
By @cor:latw-shortest, $\lambda_1(L) \le \sqrt n\, (\det L)^{1/n}$. The dual $L^*$ is a lattice of full rank with $\det L^* = 1/\det L$ (@sec:latw-opening), so also $\lambda_1(L^*) \le \sqrt n\, (\det L)^{-1/n}$. Multiply the two bounds.

For the running lattice, $\lambda_1(L) = \sqrt{10}$ and $\lambda_1(L^*) = \sqrt{10}/11$ (@ex:latw-dual), so the product is $\frac{10}{11} = 0.909$, against the bound $n = 2$.
:::

::: solution exr:latw-primal
(a) The map $s \mapsto sA \bmod q$ from $\mathbb{Z}_q^n$ to $\mathbb{Z}_q^m$ is linear, and it is injective because $A$ has rank $n$ over the field $\mathbb{Z}_q$. So $\Lambda_q(A)/q\mathbb{Z}^m$, which is its image, has $q^n$ elements. The group $\mathbb{Z}^m/q\mathbb{Z}^m$ has $q^m$ elements, so $\Lambda_q(A)$ has the index $q^{m-n}$ in $\mathbb{Z}^m$. By @prop:fab-index-det this index is $\det \Lambda_q(A)$.

(b) Let $z \in \Lambda_q^{\perp}(A)$ and $y = sA + qk \in \Lambda_q(A)$. Then $\langle y, z \rangle = s A z^{T} + q\langle k, z \rangle \equiv 0 \pmod q$, so $\langle y, z/q \rangle$ is an integer, and $\frac1q \Lambda_q^{\perp}(A) \subseteq \Lambda_q(A)^*$. Conversely, let $w \in \Lambda_q(A)^*$. Since $q e_i \in \Lambda_q(A)$, each $q w_i$ is an integer, so $z = qw \in \mathbb{Z}^m$. For each row $a$ of $A$, $\langle a, z \rangle = q \langle a, w \rangle \equiv 0 \pmod q$, so $Az^{T} \equiv 0$ and $z \in \Lambda_q^{\perp}(A)$.

(c) $b - e \equiv sA \pmod q$, so $y = b - e$ lies in $\Lambda_q(A)$, and $\operatorname{dist}(b, \Lambda_q(A)) \le \lvert b - y \rvert = \lvert e \rvert$. If $\lvert e \rvert < \lambda_1/2$, then $b$ satisfies the promise of $\mathrm{BDD}$ with $d = \lvert e \rvert$, and the closest point is unique (@sec:latw-minkowski), so it is $y$. Choose $n$ columns of $A$ that are independent modulo $q$. The matching entries of $y \equiv sA$ form a system with an invertible matrix, and Gaussian elimination modulo the prime $q$ gives $s$.
:::

::: solution exr:latw-regev-numbers
1. The noise satisfies $\lvert E \rvert \le m = 20 < \frac{97}{4} - \frac12 = 23.75$, so by @prop:latw-regev-correct every decryption is right. The bound is $\delta = \frac12 \sqrt{97^5/2^{20}} = 45.25$. Every total variation is at most $1$, so it says nothing.

2. We need $\frac12 \sqrt{97^5/2^m} \le 2^{-20}$, that is $m \ge 38 + 5 \log_2 97 = 38 + 32.9996 = 70.9996$. So $m = 71$, with $\delta = 9.5353 \cdot 10^{-7} < 2^{-20} = 9.5367 \cdot 10^{-7}$. The guarantee needs $m \le 23$. Already $\delta < 1$ needs $m > 5 \log_2 97 - 2 = 31.0$. So no $m$ gives both.

3. $\log_2 n = 8$, so $\alpha = 1/(16 \cdot 64) = 1/1024$ and $\alpha q = 64.001$, above $2\sqrt n = 32$. Next, $(n + 1) \log_2 q = 257 \cdot 16.00002 = 4112.006$, so the least $m$ for $c$ close to $0$ is $4113$. The width bound is $\alpha q \sqrt m = 64.001 \cdot 64.13 = 4104.6$, a quarter of $\frac q4 = 16384.25$. The true noise is smaller. A ciphertext adds about $m/2 = 2056$ errors, each of standard deviation $\alpha q/\sqrt{2\pi} = 25.53$, so $E$ has the standard deviation about $25.53 \sqrt{2056} = 1158$, and $\frac q4$ is about $14$ standard deviations. The factor of the theorem is $\tilde O(n/\alpha)$ with $n/\alpha = 2^{18}$.
:::

::: solution exr:latw-quadratic-form
1. A point of the lattice has $y = 3x + 11k$, so $2x^2 + y^2 \equiv 2x^2 + 9x^2 = 11x^2 \equiv 0 \pmod{11}$.

2. The ellipse $2x^2 + y^2 < 22$ has the half axes $\sqrt{11}$ and $\sqrt{22}$, so its area is $\pi \sqrt{242} = 48.87 > 44 = 4 \det L$. It is convex and symmetric. By Minkowski's theorem it holds a nonzero point $(x, y)$ of $L$. Then $0 < 2x^2 + y^2 < 22$, and by part 1 the value is a multiple of $11$, so it is $11$. For example $(1, 3)$.

3. Let $r^2 \equiv -2 \pmod p$ and $L_p = \{ (x, y) \in \mathbb{Z}^2 : y \equiv r x \pmod p \}$, with the basis $(1, r)$, $(0, p)$ and $\det L_p = p$. On $L_p$, $2x^2 + y^2 \equiv x^2 (2 + r^2) \equiv 0 \pmod p$. The ellipse $2x^2 + y^2 < 2p$ has the area $\pi \sqrt{p \cdot 2p} = \sqrt 2\, \pi p = 4.443 p > 4p$, so it holds a nonzero point of $L_p$, and as in part 2, $2x^2 + y^2 = p$.
:::

::: solution exr:latw-babai
Write $\beta_i = \lvert b_i^* \rvert^2$. The hypothesis gives $\beta_j \le 2^{i - j} \beta_i$ for $j \le i$. Let $v$ be a closest point of $L$ to $t$, so $\lvert t - v \rvert = \operatorname{dist}(t, L)$. If $w = v$ there is nothing to prove. Otherwise write $w = \sum_i c_i b_i$ and $v = \sum_i a_i b_i$, and let $k$ be the largest index with $c_k \ne a_k$.

First, $\lvert t - v \rvert \ge \frac12 \sqrt{\beta_k}$. Let $u$ be the value of $u$ in @alg:latw-babai when the step for $k$ begins, so $u = t - \sum_{i > k} c_i b_i$, and let $\tau = \langle u, b_k^* \rangle/\beta_k$. The step picks $c_k$ as the nearest integer to $\tau$. Since $c_i = a_i$ for $i > k$ and $b_i \perp b_k^*$ for $i < k$, we get $\langle t - v, b_k^* \rangle = (\tau - a_k) \beta_k$. As $a_k \ne c_k$ is another integer, $\lvert \tau - a_k \rvert \ge \frac12$. By the Cauchy-Schwarz inequality, $\lvert t - v \rvert \ge \lvert \langle t - v, b_k^* \rangle \rvert/\sqrt{\beta_k} \ge \frac12 \sqrt{\beta_k}$.

Second, split $t - w$ along the orthogonal basis $b_1^*, \ldots, b_n^*$. The vector $w - v$ lies in the span of $b_1, \ldots, b_k$, so for $i > k$ the components of $t - w$ and $t - v$ along $b_i^*$ agree. For $i \le k$, @prop:latw-babai (a) bounds the component by $\frac14 \beta_i$. So
$$ \lvert t - w \rvert^2 \le \frac14 \sum_{i \le k} \beta_i + \lvert t - v \rvert^2 \le \frac14 \sum_{i \le k} 2^{k - i} \beta_k + \lvert t - v \rvert^2 = \frac{2^k - 1}{4} \beta_k + \lvert t - v \rvert^2 . $$
By the first step $\beta_k \le 4 \lvert t - v \rvert^2$, so $\lvert t - w \rvert^2 \le 2^k \lvert t - v \rvert^2 \le 2^n \lvert t - v \rvert^2$. Take square roots.
:::

::: solution exr:latw-normal-form
From $b_1 = s A_1 + e_1$ we get $s = (b_1 - e_1) A_1^{-1}$. Then
$$ b_2 = s A_2 + e_2 = (b_1 - e_1) A_1^{-1} A_2 + e_2 = -(b_1 - e_1) A' + e_2 , $$
so $b' = b_1 A' + b_2 = e_1 A' + e_2$, all modulo $q$.

The law of $A'$. Condition on $A_1$. The matrix $A_2$ is uniform and independent of $A_1$ and of $e$, and $A_2 \mapsto -A_1^{-1} A_2$ is a bijection of $\mathbb{Z}_q^{n \times m}$. So $A'$ is uniform and independent of $e$. Hence $(A', b')$ is an instance of LWE with the secret $e_1$, whose entries have the law $\chi$, and with the errors $e_2$. If $b$ is uniform, then $b_2$ is uniform and independent of $A$ and $b_1$, so $b' = b_1 A' + b_2$ is uniform.

A solver that finds the short secret $e_1$ of $(A', b')$ gives $s = (b_1 - e_1) A_1^{-1}$. The change costs the $n$ samples of $(A_1, b_1)$. If $A_1$ is not invertible, which happens with probability less than $1/(q - 1)$, draw $n$ more samples and try again. For $q \ge 3$ each try succeeds with probability more than $(q-2)/(q-1)$, so on average fewer than $n(q-1)/(q-2)$ samples are used up. For $q = 2$ a try succeeds with probability $\prod_{i \ge 1} (1 - 2^{-i}) > 0.288$, so fewer than $3.5n$ samples are used up on average. A decision algorithm for the new instance also decides the old one, by the last sentence of the proposition.
:::

::: solution exr:latw-subset-sum
1. Since $b = \langle s, a \rangle \bmod q$, there is an integer $k$ with $\langle s, a \rangle - b = kq$. Then
$$ \sum_i s_i (e_i, 0, K a_i) - (0, 1, K b) - k (0, 0, K q) = (s, -1, K(\langle s, a \rangle - b - kq)) = (s, -1, 0) . $$
Its squared length is $\lvert s \rvert^2 + 1 \le n + 1$.

2. Some entry $y_j$ is nonzero with $\lvert y_j \rvert < q$, so $y_j \not\equiv 0$ and, $q$ being prime, $y_j$ is invertible modulo $q$. Given the other entries of $a$, the term $y_j a_j$ is uniform on $\mathbb{Z}_q$, so $\langle y, a \rangle$ is uniform and is $0$ with probability $1/q$.

3. A vector of $L$ has the form $(y, -t, K(\langle y, a \rangle - t b - k q))$ with $y \in \mathbb{Z}^n$ and $t, k \in \mathbb{Z}$. Its last entry is $0$ exactly when $\langle y, a \rangle \equiv t b \equiv t \langle s, a \rangle$, that is, when $\langle y - ts, a \rangle \equiv 0 \pmod q$. Let the vector have length at most $R$, so $\lvert y_i \rvert \le R$ and $\lvert t \rvert \le R$. If $y = ts$, the vector is $t(s, -1, 0)$. Otherwise $y' = y - ts$ is nonzero with $\lvert y'_i \rvert \le 2R < q$, and by part 2 the bad event $\langle y', a \rangle \equiv 0$ has probability $1/q$. There are at most $(2R + 1)^{n+1}$ pairs $(y, t)$, and by @thm:union-bound some bad event happens with probability at most $(2R + 1)^{n+1}/q$.

4. The lattice has full rank $n + 2$, since its basis matrix is triangular with the diagonal $1, \ldots, 1, Kq$. By part 1, $\lambda_1(L) \le \sqrt{n + 1}$, so by @thm:latw-lll the first output vector $b_1$ has $\lvert b_1 \rvert \le 2^{(n+1)/2} \sqrt{n+1} = R$. Its last entry is a multiple of $K$, and $K > R$, so the last entry is $0$. By part 3, except with probability at most $(2R+1)^{n+1}/q$, $b_1 = t(s, -1, 0)$ for an integer $t \ne 0$. A vector of a basis is not a multiple $t \cdot y$ of a lattice vector $y$ with $\lvert t \rvert \ge 2$, so $t = \pm 1$, and $s$ is the first $n$ entries of $\mp b_1$.

The failure probability tends to $0$. Its base-$2$ logarithm is at most $(n+1) \log_2(2R + 1) - n^2 = \frac{(n+1)^2}{2} + O(n \log n) - n^2$, which is $-9.4$ for $n = 10$ and $-312$ for $n = 30$.
:::

::: solution exr:latw-many-bits
1. Compute $c = v - S u \bmod q$, entry by entry in the range $[-\frac{q-1}{2}, \frac{q-1}{2}]$, and decode each entry as in @def:latw-regev. Since
$$ c = B x^{T} + \mu^{T} \tfrac{q-1}{2} - S A x^{T} = E x^{T} + \mu^{T} \tfrac{q-1}{2} , $$
the entry $i$ is $\langle E_i, x \rangle + \mu_i \frac{q-1}{2}$, where $E_i$ is the row $i$ of $E$. This is @eq:latw-regev-dec for the key $(A, B_i)$, so by @prop:latw-regev-correct the bit $\mu_i$ comes out right when $\lvert \langle E_i, x \rangle \rvert < \frac q4 - \frac12$.

2. Fix $\mu \in \{\mu_0, \mu_1\}$. For $j = 0, \ldots, \ell$ let $H_\mu^j$ be the world in which the first $j$ rows of $B$ are uniform and the others are $S_i A + E_i$, and the ciphertext encrypts $\mu$. The algorithm $\mathcal{B}_{\mu, j}$ for $j = 1, \ldots, \ell$ gets an instance $(A, b)$ of decision LWE. It makes rows $1, \ldots, j - 1$ uniform, puts $b$ in row $j$, makes rows $j + 1, \ldots, \ell$ as $S_i A + E_i$ with its own secrets and errors, encrypts $\mu$ and runs $\mathcal{A}$. With an LWE instance $\mathcal{A}$ sees $H_\mu^{j-1}$, and with a uniform one $H_\mu^j$. In $H_\mu^\ell$ the matrix $A'$ of the rows of $A$ and $B$ is uniform of size $(n + \ell) \times m$, and the family $x \mapsto A' x^{T}$ is universal as in @sec:latw-regev. So $H_\mu^\ell$ is within $\delta' = \frac12 \sqrt{q^{n + \ell}/2^m}$ of the world with all parts uniform, which does not depend on $\mu$. As in the proof of @thm:latw-regev-secure,
$$ \operatorname{Adv}(\mathcal{A}) \le \sum_{\mu \in \{\mu_0, \mu_1\}} \sum_{j=1}^{\ell} \operatorname{Adv}(\mathcal{B}_{\mu, j}) + 2\delta' . $$

3. $\delta' \le 2^{-20}$ means $m \ge 38 + 8 \log_2 521 = 110.2$, so $m = 111$, with $\delta' = 7.23 \cdot 10^{-7}$. The noise of each entry is at most $111 < 129.75$, so the decryption is always right.

4. The key has $(n + \ell) m$ numbers modulo $q$ and a ciphertext has $n + \ell$. With $\ell$ copies of the one-bit scheme the key has $\ell (n + 1) m$ numbers and the ciphertexts $\ell(n + 1)$. With $n = \ell = 4$ and $q = 521$, one copy needs $m \ge 38 + 5 \log_2 521 = 83.1$, so $m = 84$. Then the key has $8 \cdot 111 = 888$ numbers against $4 \cdot 5 \cdot 84 = 1680$, and a ciphertext $8$ numbers against $20$. For large $\ell$ the gain is a factor near $n + 1$ in the ciphertext.
:::

::: solution exr:latw-search-decision
1. $nq + 1 = 389$ and $\ln(2 \cdot 389/0.01) = \ln 77800 = 11.262$. So $N = \lceil 32 \cdot 11.262/0.01 \rceil = 36039$. The algorithm runs $\mathcal{D}$ $389 N = 14\,019\,171$ times and uses $nqNm = 388 \cdot 36039 \cdot 20 = 279\,662\,640$ samples.

2. Let $q$ be a small prime, let $m$ be large, and let $\mathcal{D}$ answer $1$ when some $s'$ with $s'_1 = 0$ makes every entry of $b - s'A$ lie in $\{-1, 0, 1\}$. On LWE samples with a uniform secret it answers $1$ at least when $s_1 = 0$, with probability $1/q$. On uniform samples it answers $1$ with probability at most $q^{n-1} (3/q)^m$, which is tiny. So its advantage is about $1/q$. Without $t$, a secret with $s_1 \ne 0$ makes $\mathcal{D}$ answer like on uniform samples for every guess, also for the right one, and no guess passes. With $t$, the right guess gives batches with the uniform secret $s + t$, on which $\mathcal{D}$ has its advantage.

3. The step for $g \ne s_1$ fails. It needs $r(g - s_1)$ uniform on $\mathbb{Z}_{16}$, which holds only when $g - s_1$ is odd. For $g - s_1$ even and nonzero, $r(g - s_1)$ is uniform on the subgroup generated by $g - s_1$, which has $2$, $4$ or $8$ elements, and the batches are not uniform. So the seven wrong guesses $g = s_1 + 2, s_1 + 4, \ldots, s_1 + 14$ can pass the test. For $g - s_1 = 8$, for example, $b'$ is an LWE value plus $0$ or $8$, and $\mathcal{D}$ may see that $b' \bmod 8$ comes from LWE.
:::

::: solution exr:latw-ajtai
1. $Az \equiv 0$ says $\sum_i z_i (v_i B^{-1}) \in q\mathbb{Z}^n$, since $v_i B^{-1}$ is an integer vector with the class $a_i$. So $\sum_i z_i v_i = cB$ with $c \in q\mathbb{Z}^n$, which lies in $qL$, and $w = \frac1q \sum_i z_i v_i$ lies in $L$. By the Cauchy-Schwarz inequality,
$$ \lvert w \rvert \le \frac1q \sum_i \lvert z_i \rvert \lvert v_i \rvert \le \frac1q \lvert z \rvert \sqrt m \max_i \lvert v_i \rvert \le \frac{\beta \sqrt m}{q} \max_i \lvert v_i \rvert . $$

2. The map $v \mapsto v B^{-1} \bmod q$ identifies $L/qL$ with $\mathbb{Z}_q^n$. By @lem:latw-smoothing (c) with the lattices $qL \subseteq L$ and $s \ge \eta_\varepsilon(qL) = q\, \eta_\varepsilon(L)$, each column $a_i$ is within $\varepsilon/(1 - \varepsilon)$ of uniform. The $m$ columns are independent, and the total variation of two product laws is at most the sum of the distances of the factors, by a hybrid argument as in @thm:secd-hybrid. So $A$ is within $m \varepsilon/(1 - \varepsilon)$ of uniform, and the SIS algorithm still succeeds with non-negligible probability.

3. Take $s = \ell \sqrt{\ln n}$, the smallest width that $S$ allows. Then $\max_i \lvert v_i \rvert \le s \sqrt n = \ell \sqrt{n \ln n}$, and part 1 gives $\lvert w \rvert \le \beta \sqrt m\, \ell \sqrt{n \ln n}/q$. This is at most $\ell/2$ when $q \ge 2 \beta \sqrt{m n \ln n}$, which is the polynomial $p(n)$ of the theorem.

4. The width must satisfy both $s \ge \ell \sqrt{\ln n}$ and $s \ge q\, \eta_\varepsilon(L)$. While $\ell \sqrt{\ln n} \ge q\, \eta_\varepsilon(L)$, the choice of part 3 works, and each round halves $\ell$. The rounds stop only when $\ell < q\, \eta_\varepsilon(L)/\sqrt{\ln n}$. By @eq:latw-smoothing-upper, $\eta_\varepsilon(L) \le \sqrt{\ln(2n(1 + 1/\varepsilon))/\pi}\, \lambda_n(L)$, which is $\sqrt n$ times a constant times $\lambda_n(L)$ for $\varepsilon = 2^{-n}$. With $q = 2\beta \sqrt{mn \ln n}$, the final $\ell$ is at most $\beta \cdot \mathrm{poly}(n) \cdot \lambda_n(L)$. This gives $\mathrm{SIVP}_\gamma$ with $\gamma = \beta \cdot p'(n)$.

It remains to show that the new vectors $w$ are not $0$ and that $n$ of them are linearly independent, so that they replace $S$. The idea is that the SIS algorithm sees only $A$. Given the class $a_i$, the vector $v_i$ has the law $D_{qL + c_i, s}$, a discrete Gaussian on a coset, and $s \ge q\, \eta_\varepsilon(L)$ is above the smoothing parameter of $qL$. Such a law is spread in every direction, so for each hyperplane $H$, $w$ avoids $H$ with probability bounded away from $0$. Repeating the round polynomially many times then gives $n$ independent vectors with high probability. This is the part of the proof that we do not carry out.
:::

::: solution exr:latw-peikert
1. Write $x = \sum_i t_i b_i$, so $x \bmod P = \sum_i (t_i - \lfloor t_i \rfloor) b_i$ and $u_0 = x - x \bmod P \in M$. If $\operatorname{dist}(x, M) \le d$, then $\operatorname{dist}(x \bmod P, M) \le d$ as well, since $M - u_0 = M$. So $\mathcal{O}$ returns the closest point $v$ of $M$ to $x \bmod P$, and $v + u_0$ is the closest point to $x$. Hence $\mathcal{O}'$ solves $\mathrm{BDD}_d$. For $u \in M$ the points $x$ and $x + u$ have the same representative in $P$, because $P$ holds exactly one point of each coset of $M$. So $\mathcal{O}'(x + u) = \mathcal{O}(x \bmod P) + x + u - x \bmod P = \mathcal{O}'(x) + u$. If $\mathcal{O}$ uses coins, fix them; the argument holds for each choice.

2. The point $z$ is within $d$ of $0 \in M$, and $d < \lambda_1(M)/2$. So the promise of $\mathrm{BDD}_d$ holds, the closest point is $0$, and $\mathcal{O}'(z) = 0$.

3. Let $V$ be the volume of the ball of radius $d$. Two uniform laws on sets of the same volume $V$ have the total variation $1 - \mathrm{vol}(\text{overlap})/V$. A point within $d - \lvert u \rvert/2$ of $-u/2$ is within $d$ of $0$ and of $-u$, by the triangle inequality. So the overlap holds a ball of radius $d - \lvert u \rvert/2$, and the distance is at most $1 - (1 - \lvert u \rvert/(2d))^n \le n \lvert u \rvert/(2d)$, by Bernoulli's inequality $(1 - h)^n \ge 1 - nh$ for $0 \le h \le 1$. (For $\lvert u \rvert > 2d$ the bound exceeds $1$, so it holds for every law.)

4. Let $p = \Pr[\mathcal{O}'(z) = 0]$, and let $z' = z - u$, uniform on the ball about $-u$. By part 1, $\mathcal{O}'(z') = 0$ exactly when $\mathcal{O}'(z) = u$. The events $\mathcal{O}'(z) = 0$ and $\mathcal{O}'(z) = u$ are disjoint, so $p + \Pr[\mathcal{O}'(z') = 0] \le 1$. By @prop:secd-tv-optimal and part 3, $\lvert p - \Pr[\mathcal{O}'(z') = 0] \rvert \le n \lvert u \rvert/(2d)$. Adding, $2p \le 1 + n \lvert u \rvert/(2d)$, which is the claim. If $\lambda_1(M) \le d/n$, take $u$ shortest: then $p \le \frac12 + \frac14 = \frac34$. If $\lambda_1(M) > 2d$, then $p = 1$ by part 2. Run the test $O(\log(1/\delta))$ times and compare the rate of acceptance with $\frac78$; by @thm:hoeffding the answer is right except with probability $\delta$. This decides $\mathrm{GapSVP}$ on $M$ with the factor $2n$. Outside the promise $\mathcal{O}$ may answer anything, but part 1 used only the definition of $\mathcal{O}'$, so the bound holds for every answer.

5. The test needs a BDD algorithm on $M = L^*$ at a distance $d$ that is comparable with $\lambda_1(M)$, so $d$ must be about $1/\eta_\varepsilon(L)$ up to polynomial factors. @prop:latw-bdd-lwe gives one at the distance $\alpha q/(\sqrt 2\, r)$, from samples of $D_{L, r}$. Without the quantum step, the known way to make those samples starts from an LLL basis of $L$. It works for widths $r$ about $2^{n/2}$ times $\eta_\varepsilon(L)$, because the LLL basis can be longer than the shortest one by that factor. So $\alpha q/r$ is of the order $1/\eta_\varepsilon(L)$ only when $q$ is about $2^{n/2}/\alpha$.
:::

::: solution exr:latw-nonce-compute
We ran the Go package on server2: `NonceRate(1021, m, runs, K)` on the curve of @ex:latw-nonce.

1. For $K = 256$ the rates with 1000 trials are the table of @ex:latw-nonce: $340, 698, 909, 973, 991, 999, 1000$ for $m = 4, \ldots, 10$. The rate passes $95$ percent at $m = 7$.

2. With 100 trials for each $m$ (seed 1021):

| $K$ | $m$ | 3 | 4 | 5 | | | |
|---|---|---|---|---|---|---|---|
| 128 | keys found | 51 | 95 | 99 | | | |

| $m$ | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 |
|---|---|---|---|---|---|---|---|---|---|
| keys found, $K = 512$ | 31 | 52 | 73 | 76 | 80 | 85 | 79 | 79 | 84 |

So $K = 128$ needs $4$ signatures and $K = 256$ needs $7$. For $K = 512$ the rate climbs to about $80$ percent by $m = 16$ and then stays there; up to $m = 24$ it never reaches $95$ percent.

3. The count $1020 (K/1021)^m$ of wrong keys that fit is $2.0$, $0.25$, $0.03$ for $K = 128$ and $m = 3, 4, 5$, and for $K = 512$ it is $1.0$ at $m = 10$, $0.26$ at $m = 12$ and $0.06$ at $m = 14$. For $K = 256$ the count is $1.01$, $0.25$ and $0.06$ at $m = 5, 6, 7$. It drops below $1$ at $m = 6$, where the rate is $909$ of $1000$, and $95$ percent first comes at $m = 7$, with $973$ of $1000$. For $K = 128$ the count drops below $1$ at $m = 4$, where the rate is $95$ of $100$, at the edge of the target. So in both cases $95$ percent comes at the first $m$ with a count below $1$ or one signature later, as the information count predicts.

For $K = 512$ the count is not the obstacle after $m = 14$. The obstacle is the gap between the hidden vector and the other short vectors. Its first $m$ entries are $W(k_i - \frac K2)$, uniform in $[-M, M]$, so $\lvert z \rvert \approx M \sqrt{m/3}$. The volume of a ball predicts the shortest vector of a lattice of dimension $m + 2$ and determinant $(WN)^m M$ near $\sqrt{(m+2)/(2\pi e)}\, (WN)^{m/(m+2)} M^{1/(m+2)}$. The ratio of the two is about $WN\sqrt 3/(M \sqrt{2\pi e})$ for large $m$, which is $6.7$ for $K = 128$, $3.3$ for $K = 256$ and only $1.7$ for $K = 512$, and it does not grow with $m$. A gap of $1.7$ is too small for LLL to find $z$ reliably, whatever the number of signatures. Attacks on one leaked bit per signature use stronger reduction or other methods.
:::

::: solution exr:latw-lean
Map the running lattice onto $\mathbb{Z}^2$ by $\varphi(x, y) = (x, (y - 3x)/11)$, the linear map with the matrix $M = \begin{pmatrix} 1 & 0 \\ -3/11 & 1/11 \end{pmatrix}$ and $\det M = \frac1{11}$. The image $\varphi(C)$ is convex and symmetric with the volume $\frac{1}{11} \mathrm{vol}(C) > 4$. Minkowski's theorem for $\mathbb{Z}^2$, as in T2, gives a nonzero integer point $a = \varphi(x)$ with $x \in C$. Then $x = (a_0, 3a_0 + 11 a_1)$, a nonzero point of the running lattice.

```lean
import Mathlib.MeasureTheory.Group.GeometryOfNumbers
import Mathlib.MeasureTheory.Measure.Lebesgue.EqHaar
import Mathlib.Algebra.Module.ZLattice.Basic

open MeasureTheory

theorem minkowski_Z2 (C : Set (Fin 2 → ℝ))
    (hsym : ∀ x ∈ C, -x ∈ C) (hconv : Convex ℝ C)
    (hvol : 4 < volume C) :
    ∃ a : Fin 2 → ℤ, a ≠ 0 ∧ (fun i => (a i : ℝ)) ∈ C := by
  let b := Pi.basisFun ℝ (Fin 2)
  have hfund := ZSpan.isAddFundamentalDomain b volume
  have hcell : volume (ZSpan.fundamentalDomain b) = 1 := by
    rw [ZSpan.fundamentalDomain_pi_basisFun, volume_pi_pi]
    simp
  have hC : volume (ZSpan.fundamentalDomain b) *
      2 ^ Module.finrank ℝ (Fin 2 → ℝ) < volume C := by
    rw [hcell]
    norm_num
    exact hvol
  have : Countable (Submodule.span ℤ (Set.range b)).toAddSubgroup :=
    inferInstanceAs (Countable (Submodule.span ℤ (Set.range b)))
  obtain ⟨x, hx0, hxC⟩ :=
    exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure
      (L := (Submodule.span ℤ (Set.range b)).toAddSubgroup) hfund hsym hconv hC
  have hx := (b.mem_span_iff_repr_mem ℤ (x : Fin 2 → ℝ)).mp x.2
  choose a ha using hx
  have hax : (fun i => (a i : ℝ)) = (x : Fin 2 → ℝ) := by
    ext i
    simpa [b] using ha i
  refine ⟨a, ?_, hax ▸ hxC⟩
  rintro rfl
  apply hx0
  ext i
  simpa using (congrFun hax i).symm

example (C : Set (Fin 2 → ℝ))
    (hsym : ∀ x ∈ C, -x ∈ C) (hconv : Convex ℝ C)
    (hvol : 44 < volume C) :
    ∃ p : Fin 2 → ℤ, p ≠ 0 ∧ (11 : ℤ) ∣ p 1 - 3 * p 0 ∧
      (fun i => (p i : ℝ)) ∈ C := by
  let M : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; -3/11, 1/11]
  let φ := Matrix.toLin' M
  have hdet : LinearMap.det φ = 1 / 11 := by
    simp [φ, M, LinearMap.det_toLin', Matrix.det_fin_two_of]
  have hφ0 : ∀ x : Fin 2 → ℝ, φ x 0 = x 0 := by
    intro x
    simp [φ, M, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  have hφ1 : ∀ x : Fin 2 → ℝ, φ x 1 = (x 1 - 3 * x 0) / 11 := by
    intro x
    simp [φ, M, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
    ring
  have hDsym : ∀ y ∈ φ '' C, -y ∈ φ '' C := by
    rintro _ ⟨x, hx, rfl⟩
    exact ⟨-x, hsym x hx, by simp⟩
  have hDconv : Convex ℝ (φ '' C) := hconv.linear_image φ
  have hDvol : 4 < volume (φ '' C) := by
    rw [MeasureTheory.Measure.addHaar_image_linearMap, hdet]
    have h4 : (4 : ENNReal) = ENNReal.ofReal |1 / 11| * ENNReal.ofReal 44 := by
      rw [← ENNReal.ofReal_mul (abs_nonneg _)]
      norm_num
    rw [h4]
    have h44 : ENNReal.ofReal 44 < volume C := by simpa using hvol
    exact ENNReal.mul_lt_mul_right (by simp) ENNReal.ofReal_ne_top h44
  obtain ⟨a, ha0, x, hxC, hx⟩ := minkowski_Z2 (φ '' C) hDsym hDconv hDvol
  have h0 : x 0 = a 0 := by
    have := congrFun hx 0
    rw [hφ0] at this
    exact this
  have h1 : x 1 = 3 * a 0 + 11 * a 1 := by
    have := congrFun hx 1
    rw [hφ1, h0] at this
    linarith
  refine ⟨![a 0, 3 * a 0 + 11 * a 1], ?_, ?_, ?_⟩
  · intro h
    apply ha0
    have e0 : a 0 = 0 := by simpa using congrFun h 0
    have e1 : a 1 = 0 := by
      have := congrFun h 1
      simp [e0] at this
      exact this
    ext i
    fin_cases i
    · exact e0
    · exact e1
  · simp
  · convert hxC using 1
    ext i
    fin_cases i
    · simp [h0]
    · simp [h1]
```

The theorem `minkowski_Z2` is the solution of the Lean exercise of T2 Chapter 5. The main proof needs only the change of volume under a linear map, `addHaar_image_linearMap`, and the arithmetic of `ENNReal`.
:::
