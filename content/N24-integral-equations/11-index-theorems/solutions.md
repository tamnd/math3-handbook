---
title: Solutions
---

## Check yourself

::: answer chk:gkrn-opening
1. The curve goes twice around $-\frac34$. The zeros of $z^2 + \frac12 z + \frac34$ are $-0.25 \pm 0.8292i$. Their product is $\frac34$, so $|w|^2 = \frac34 < 1$, and both are in the disc.
2. The sum of the squares of its entries is infinite, so it is not in $\ell^2$. The number $-1$ is a zero of $a - \frac12$ on the circle, and $|w| = 1$ is not enough.
3. The operator $T(a^*)$ is the adjoint operator of $T(a)$. By the first row of the table it has two independent null vectors and no condition.
:::

::: answer chk:gkrn-atkinson
1. The null space of $P$ is $M^\perp$, and the codimension of the range is $\dim M^\perp$. So $P$ is a Fredholm operator exactly when $M^\perp$ has finite dimension, and then the index is 0. In this case $I - P$ has finite rank, and $[P] = [I]$.
2. Yes. Let $I - BA^2$ and $I - A^2 B$ be compact. Then $(BA) A$ and $A (AB)$ are equal to $I$ up to compact operators. This is condition 3 of the theorem with $B_1 = BA$ and $B_2 = AB$.
3. By the Neumann series (@prop:cmap-neumann) $A + K$ is invertible, so it is a Fredholm operator with the index 0. The operator $A = (A + K) - K$ differs from it by a compact operator.
:::

::: answer chk:gkrn-commute
1. $T(z^{-1}) T(z) = I$ and $T(z) T(z^{-1}) = I - E_0$. The difference is $-E_0$. It has rank 1, so it is compact.
2. The function $z^2 \cdot z^{-1} = z$. The term $3E_{00}$ is compact and does not matter.
3. It is negative. By @prop:tplz-product $T(a)^2 - T(a^2) = -H(a) H(\tilde a)$. For real $a$ the matrix of $H(\tilde a)$ has the entries $a_{-(j+k+1)} = \overline{a_{j+k+1}}$, so $H(\tilde a) = H(a)^*$. Thus $\langle f, (T(a)^2 - T(a^2)) f \rangle = -\lVert H(a)^* f \rVert^2 \le 0$.
:::

::: answer chk:gkrn-gohberg-krein
1. $3z + z^{-1} = 3z \big( 1 + \frac{1}{3z^2} \big)$ has the winding number 1, so the index is $-1$. In the same way $z + 3z^{-1} = 3z^{-1} \big( 1 + \frac{z^2}{3} \big)$ has the winding number $-1$, and the index is 1.
2. The symbol is $2\cos\theta$, and its curve is the segment $[-2, 2]$. So $T(z + z^{-1}) - \lambda$ is a Fredholm operator exactly for $\lambda \notin [-2, 2]$. A curve on a segment does not go around a point outside the segment. The index is 0.
3. Exactly those with a symbol without zeros. Step 2 shows that $a$ has no zero, and then Step 1 gives $B = T(\frac1a)$. So for a Toeplitz operator with a continuous symbol an inverse on one side up to compact operators is enough.
:::

::: answer chk:gkrn-spectrum
1. The spectrum of $T(z + z^{-1})$ is the segment $[-2, 2]$. The spectrum of $T(2z)$ is the closed disc of radius 2.
2. The spectrum is the curve with both loops filled. In the loop with the negative direction the winding number is $-1$, and each point there is an eigenvalue. In the other loop $T(a) - \lambda$ is injective, and there is no eigenvalue. Outside the curve $T(a) - \lambda$ is invertible. The theorem says nothing about eigenvalues *on* the curve. Such eigenvalues are possible: for $a(z) = z^{-1} - z^{-2}$ the point $0 = a(1)$ is on the curve, and $T(a)1 = 0$.
3. The operator is a Fredholm operator, and its null space is not 0. By Coburn's lemma $\ker T(a)^* = \{0\}$, so the range is the whole space.
:::

::: answer chk:gkrn-trace
1. $T(z^{-3}) T(z^3) = I$, so the first trace is 0. The operator $I - T(z^3) T(z^{-3})$ is the projection onto the span of $1, z, z^2$, and its trace is 3. The index is $0 - 3 = -3$.
2. In @eq:gkrn-cycle. The rule $\operatorname{tr} XY = \operatorname{tr} YX$ of @prop:fdet-trace is for two Hilbert-Schmidt operators. We apply it to the pairs $X, YA$ and $Y, AX$. For this both $X$ and $Y$ must be Hilbert-Schmidt operators.
3. Both traces are 0. The functions $a$ and $\frac1a = \frac{1}{1 - z/2}$ are both in $H^\infty$. So $T(\frac1a)$ is the exact inverse of $T(a)$ by @prop:tplz-product, and both errors are 0.
:::

::: answer chk:gkrn-noether
1. For $S$ we have $a = 0$, $b = 1$, and the quotient is $-1$. The index is 0. For $tI$ the quotient is $\frac tt = 1$, and the index is 0. For $tP_+ + P_-$ we have $a + b = t$ and $a - b = 1$. The quotient is $t^{-1}$, and the index is $-1$.
2. The quotient $\frac{a-b}{a+b}$ is real, continuous and without zeros on the closed curve $\Gamma$. So it has one sign, its winding number is 0, and the index is 0.
3. The quotient is $\frac{-b}{b} = -1$, so the index is 0. Directly: $S^2 = I$, and multiplication by $b$ is invertible. So $bS$ is invertible with the inverse $\varphi \mapsto S(b^{-1} \varphi)$.
:::

::: answer chk:gkrn-half-line
1. With $\omega = i \, \frac{1+z}{1-z}$ we get $\omega^2 + 1 = \frac{-4z}{(1-z)^2}$ and
$$ a(z) = \frac{(1 + z)^2}{4z} = \frac{1 + \cos\theta}{2} . $$
This function is 0 at $z = -1$, which belongs to $\omega = 0$. So $W_\sigma$ is not a Fredholm operator.
2. The symbol belongs to $a(z) = z^{-2}$. The index is 2. The null vectors of $T(z^{-2})$ are the combinations of $1$ and $z$, so those of $W_\sigma$ are the combinations of $\Phi 1$ and $\Phi z$.
3. Let $u, v \in L^2(0, \infty)$. Since $P_{>} u = u$ and $\mathcal{F}$ is unitary,
$$ \langle u, W_\sigma v \rangle = \langle u, \mathcal{F}^{-1}(\sigma \mathcal{F} v) \rangle = \langle \mathcal{F}u, \sigma \mathcal{F}v \rangle = \langle \overline{\sigma} \mathcal{F}u, \mathcal{F}v \rangle = \langle W_{\overline{\sigma}} u, v \rangle . $$
:::

::: answer chk:gkrn-systems
1. The matrix is triangular, and its determinant is $z^2 \cdot z^{-1} = z$. The index is $-1$.
2. The closed curve $a^{\#}$ runs on the segment from 1 to $i$ and back. The segment does not contain 0, and the curve does not go around 0. So $T(a)$ is a Fredholm operator with the index 0. By @thm:tplz-hartman-wintner it is even invertible, because 0 is not in the convex hull of 1 and $i$.
3. For $N = 1$ we have $2N = 2$, and the sum of the areas $m^2 \cdot C \big( \frac{7\Lambda}{m} \big)^2$ does not tend to 0. The claim is false too: for $a(z) = z$ the curve $\hat u$ meets each point of the unit circle.
:::

## Exercises

::: solution exr:gkrn-cubic
We have $a(z) = z(z^2 - 8)$. The zeros are 0 and $\pm 2\sqrt2$. On the circle $|a(z)| = |z^2 - 8| \ge 7$, so $a$ has no zero there, and $T(a)$ is a Fredholm operator by @thm:gkrn-gohberg-krein. By the argument principle the winding number of a polynomial is the number of its zeros in the disc. This number is 1, so the index is $-1$.
:::

::: solution exr:gkrn-null-vector
1. The coefficient of $T(a) f$ at $z^j$ is $f_{j+1} - \frac12 f_j$. So $f_{j+1} = \frac12 f_j$ for all $j \ge 0$, and $f_j = 2^{-j} f_0$. The null vectors are $f = \frac{c}{1 - z/2}$ with $c \in \mathbb{C}$. They are in $H^2$, and the null space has the dimension 1.
2. Yes. The curve is the unit circle around $-\frac12$, run once in the negative direction. It does not meet 0, and 0 is inside. So the index is 1. By @eq:gkrn-both-dimensions the codimension of the range is 0.
:::

::: solution exr:gkrn-shift-spectrum
1. The curve of $z$ is the unit circle. It goes once around each $\lambda$ with $|\lambda| < 1$. By @thm:gkrn-spectrum the spectrum is the closed unit disc. If $(z - \lambda) f = 0$, then $f = 0$ almost everywhere. So $T(z)$ has no eigenvalue. The adjoint operator is $T(z^{-1})$, and $T(z^{-1}) g = \mu g$ means $g_{j+1} = \mu g_j$. The solution $g_j = \mu^j g_0$ is in $\ell^2$ for $g_0 \ne 0$ exactly when $|\mu| < 1$. So the eigenvalues of the adjoint operator are the points of the open unit disc.
2. The symbol $z - \lambda$ has a zero on the circle exactly when $|\lambda| = 1$. So $T(z) - \lambda$ is a Fredholm operator for $|\lambda| \ne 1$. The index is $-1$ for $|\lambda| < 1$ and 0 for $|\lambda| > 1$.
:::

::: solution exr:gkrn-real-symbol
An invertible operator is a Fredholm operator. If $T(a)$ is a Fredholm operator, then $a$ has no zero by @thm:gkrn-gohberg-krein. If the real continuous function $a$ has no zero, it has one sign, because the circle is connected. Then the curve lies on one half of the real axis, and $\operatorname{wind} a = 0$. So $T(a)$ is invertible by @thm:gkrn-spectrum. Thus the three statements are equivalent.
:::

::: solution exr:gkrn-two-inverses
Let $K_1 = I - B_1 A$ and $K_2 = I - A B_2$.

1. We compute $B_1 A B_2$ in two ways: $B_1 (I - K_2) = B_1 A B_2 = (I - K_1) B_2$. So $B_1 - B_2 = B_1 K_2 - K_1 B_2$, and this is compact by @prop:fred-ideal.
2. $I - A B_1 = (I - A B_2) - A(B_1 - B_2)$ and $I - B_2 A = (I - B_1 A) + (B_1 - B_2) A$. All terms on the right are compact.
3. Now $K_1 = K_2 = 0$, and part 1 gives $B_1 = B_2$. A left inverse and a right inverse of the same operator are equal, so $A$ is invertible.
:::

::: solution exr:gkrn-polynomial
Write $p = p_+ \cdot (z - w_1) \cdots (z - w_m)$, where $p_+$ has all its zeros outside the closed disc.

1. All factors are in $H^\infty$. So by @prop:tplz-product
$$ T(p) = T(p_+) \, T(z - w_1) \cdots T(z - w_m) . $$
The function $\frac{1}{p_+}$ is in $H^\infty$ too, and $T(p_+)$ is invertible with the inverse $T(\frac{1}{p_+})$. Let $|w| < 1$. The operator $T(z - w)$ is injective, because $(z - w) f = 0$ only for $f = 0$. We show that its range is $\{ g \in H^2 : g(w) = 0 \}$. Each $(z - w) f$ is 0 at $w$. Conversely let $g(w) = 0$, and let
$$ h_j = \sum_{l \ge 0} w^l \, g_{j + 1 + l} . $$
Then $\lVert h \rVert_2 \le \sum_l |w|^l \, \lVert g \rVert_2 < \infty$. For $j \ge 1$ the coefficient of $(z - w) h$ is $h_{j-1} - w h_j = g_j$. For $j = 0$ it is $-w h_0 = -(g(w) - g_0) = g_0$. So $(z - w) h = g$. The range is the null space of the functional $g \mapsto g(w)$, which is bounded on $H^2$ and not 0. Its codimension is 1, and the index of $T(z - w)$ is $-1$. By @prop:fred-index-product the index of $T(p)$ is $0 - m = -m$.
2. Exactly those $g$ for which $\frac gp$ is analytic in the disc: at each zero of $p$ in the disc $g$ has a zero with at least the same multiplicity. If $g = pf$ with $f \in H^2$, then $\frac gp = f$ is analytic in the disc. If $g$ has these zeros, divide by $z - w_1, \dots, z - w_m$ one after the other. By part 1 each quotient is in $H^2$ and still has the other zeros. At the end divide by $p_+$. So there are $m$ conditions, in agreement with the index.
:::

::: solution exr:gkrn-winding
1. $a(e^{it}) = 2e^{-it} \big( 1 + \frac12 e^{2it} \big)$. The second factor lies in the disc around 1 with the radius $\frac12$ and has the winding number 0. The first one has the winding number $-1$. So $\operatorname{wind} a = -1$.
2. The index is 1, and by @eq:gkrn-both-dimensions the null space has the dimension 1. The equation $T(a) f = 0$ says $2f_1 = 0$ and $f_{j-1} + 2f_{j+1} = 0$ for $j \ge 1$. So the odd coefficients are 0, and $f = \frac{c}{1 + z^2/2}$.
3. Now $a = 2z \big( 1 + \frac{1}{2z^2} \big)$, the winding number is 1, and the index is $-1$. There is no null vector and one condition. The adjoint operator has the symbol $z + 2z^{-1}$ of part 2. So $T(a) f = g$ has a solution exactly when $\sum_{j \ge 0} \big( -\frac12 \big)^j g_{2j} = 0$.
:::

::: solution exr:gkrn-compact-change
1. $K = -E_0$, the negative of the projection onto the constants. Then $(I - E_0) 1 = 0$, and the index of $I - E_0$ is that of $I$, namely 0.
2. $K = -T(a) E_0$. It has rank 1, and $(T(a) + K) 1 = T(a)1 - T(a)1 = 0$.
3. Let $(T(a) + K) f = 0$. Then $P(af) = -Kf$, and this is in general not 0. So $af$ has also coefficients with indices $n \ge 0$, and $\overline{af}$ is not of the form $zu$ with $u \in H^2$. The first step of the proof fails, and in the same way the step for $g$.
:::

::: solution exr:gkrn-essential
1. By @thm:gkrn-gohberg-krein $T(a) + K - \lambda = T(a - \lambda) + K$ is a Fredholm operator exactly when $\lambda \notin a(\mathbb{T})$. So the essential spectrum is the curve $a(\mathbb{T})$ for each compact $K$.
2. None. A point of the curve is in the essential spectrum of $T(a) + K$, and so in its spectrum. Any other point $\lambda$ of $\sigma(T(a))$ has $\operatorname{wind}(a - \lambda) \ne 0$. Then $T(a) + K - \lambda$ has an index different from 0 for each $K$, and it is not invertible. For $\operatorname{wind}(a - \lambda) = 1$ the index is $-1$. The operator $T(a) - \lambda$ has no null vector, but its range has the codimension 1. A compact operator $K$ can create null vectors, but the range of $T(a) + K - \lambda$ is never the whole space.
:::

::: solution exr:gkrn-direct-sum
We have $\ker A = \ker A_1 \oplus \ker A_2$ and $\operatorname{ran} A = \operatorname{ran} A_1 \oplus \operatorname{ran} A_2$. So the quotient of $H_1 \oplus H_2$ by $\operatorname{ran} A$ is the direct sum of the quotients $H_1 / \operatorname{ran} A_1$ and $H_2 / \operatorname{ran} A_2$. Thus the dimensions of the null spaces add, and the codimensions of the ranges add. A sum of two dimensions is finite exactly when both are finite. If all four numbers are finite, their difference gives $\operatorname{ind} A = \operatorname{ind} A_1 + \operatorname{ind} A_2$.
:::

::: solution exr:gkrn-trace-shift
1. $BA = I$ and $AB = I - E_{00}$. The traces are 0 and 1. The difference is $-1$, the index of the right shift.
2. $E_{01} A$ sends 1 to $z$ and then to 1, and all other powers to 0. So $E_{01} A = E_{00}$, and $I - (B + E_{01}) A = -E_{00}$ with the trace $-1$. The operator $A E_{01}$ sends $z$ to 1 and then to $z$, so $A E_{01} = E_{11}$. Thus $I - A(B + E_{01}) = E_{00} - E_{11}$ with the trace 0. The difference is again $-1$.
3. The first trace changes by $-\operatorname{tr} FA$ and the second one by $-\operatorname{tr} AF$. An operator of finite rank is a product of two Hilbert-Schmidt operators, for example $F = F \cdot P_F$ with the orthogonal projection $P_F$ onto the orthogonal complement of $\ker F$. So @eq:gkrn-cycle gives $\operatorname{tr} FA = \operatorname{tr} AF$. Both traces change by the same number.
:::

::: solution exr:gkrn-rational
1. Since $\sigma(\infty)$ is finite and not 0, the numerator and the denominator have the same degree $n$. So
$$ \sigma(\omega) = \sigma(\infty) \, \prod_{j=1}^n \frac{\omega - w_j}{\omega + i} \, \prod_{j=1}^n \frac{\omega + i}{\omega - p_j} $$
with the zeros $w_j$ and the poles $p_j$. We find the winding number of one factor $\frac{\omega - w}{\omega + i}$ with $w \notin \mathbb{R}$. With $\omega = i \, \frac{1+z}{1-z}$ it is
$$ \frac{\omega - w}{\omega + i} = \frac{(i + w) z + (i - w)}{2i} . $$
This polynomial has the zero $\frac{w - i}{w + i}$ if $w \ne -i$, and it is the constant 1 for $w = -i$. The zero is in the unit disc exactly when $\operatorname{Im} w > 0$. So the winding number is 1 for $\operatorname{Im} w > 0$ and 0 for $\operatorname{Im} w < 0$. The winding numbers of a product add. So $\operatorname{wind} \sigma$ is the number of zeros minus the number of poles in the upper half-plane. By @thm:gkrn-half-line the index is the negative of it.
2. The first symbol has the zeros $2i$ and $3i$ in the upper half-plane and no pole there. The index is $-2$. The second one has the zero $2i$ and the pole $i$ there, and the index is $1 - 1 = 0$.
:::

::: solution exr:gkrn-scalar-plus-compact
1. We have $T(a - \lambda) - K = 0$. By @lem:gkrn-translates with $q = 1$ the norm $\lVert a - \lambda \rVert_2$ is the limit of zeros. So $a = \lambda$ almost everywhere, and $K = T(a - \lambda) = 0$.
2. By @exr:gkrn-essential the spectrum of $T(a) + K$ contains the curve $a(\mathbb{T})$. The curve is a connected set with more than one point. So its projection to one of the two axes is an interval of positive length, and the curve is uncountable. The spectrum of a compact operator consists of 0 and of at most countably many eigenvalues (@thm:fred-spectrum). So $T(a) + K$ is never compact. It is also not a number $\lambda$ plus a compact operator $L$, because $\sigma(\lambda + L) = \lambda + \sigma(L)$ is countable.
:::

::: solution exr:gkrn-only-b
1. The quotient $\frac{a - b}{a + b}$ is $-1$, so the index is 0. We have $S^2 = I$. So $A\varphi = tS\varphi = f$ has the solution $\varphi = S(t^{-1} f)$, and $A^{-1} f = S(t^{-1} f)$.
2. $S t^k = t^k$ for $k \ge 0$ and $S t^k = -t^k$ for $k < 0$. For $k \ge 0$ both $A$ and $A'$ give $t^{k+1}$. For $k \le -2$ both give $-t^{k+1}$. For $k = -1$ we get $A t^{-1} = t \cdot (-t^{-1}) = -1$ and $A' t^{-1} = S1 = 1$. So $A - A'$ sends $t^{-1}$ to the constant function $-2$ and all other powers to 0. The rank is 1. This is part 2 of @prop:gkrn-semicommutator for $a(t) = t$.
:::

::: solution exr:gkrn-touching
1. Let $z = \tau e^{is}$ with $|s| \le \pi$. Then $|g_n(z)| = \big| \frac{1 + e^{is}}{2} \big|^n = \cos^n \frac s2$. This decreases in $|s|$. For $|s| \ge \delta'$ it is at most $\cos^n \frac{\delta'}{2}$, and for $|s| \le \frac{\delta'}{2}$ it is at least $\cos^n \frac{\delta'}{4}$. So
$$ \int_{|s| \ge \delta'} |f_n|^2 \, dm \le \frac{\cos^{2n}(\delta'/2)}{\frac{\delta'}{2\pi} \cos^{2n}(\delta'/4)} \longrightarrow 0 , $$
because $\cos \frac{\delta'}{2} < \cos \frac{\delta'}{4}$. The set $|z - \tau| \ge \delta$ is the set $|s| \ge \delta'$ for some $\delta' > 0$ (or it is empty). Let $g \in L^2(\mathbb{T})$. By the Cauchy-Schwarz inequality on the two parts of the circle, and with $\lVert f_n \rVert_2 = 1$,
$$ |\langle g, f_n \rangle| \le \Big( \int_{|z - \tau| < \delta} |g|^2 \, dm \Big)^{1/2} + \lVert g \rVert_2 \, \Big( \int_{|z - \tau| \ge \delta} |f_n|^2 \, dm \Big)^{1/2} . $$
The first term is small for small $\delta$. For fixed $\delta$ the second one tends to 0. So $f_n$ tends weakly to 0.
2. The function $f_n$ is a polynomial, so $S f_n = f_n$ and $A f_n = (a + b) f_n$. Let $\varepsilon > 0$, and choose $\delta$ with $|a + b| < \varepsilon$ for $|z - \tau| < \delta$. Then
$$ \lVert A f_n \rVert_2^2 \le \varepsilon^2 + \lVert a + b \rVert_\infty^2 \int_{|z - \tau| \ge \delta} |f_n|^2 \, dm , $$
and the limit superior is at most $\varepsilon^2$. So $A f_n \to 0$. Suppose that $A$ is a Fredholm operator. By @thm:gkrn-atkinson there is a bounded $B$ with $BA = I + L$ and $L$ compact. Then $f_n = B A f_n - L f_n \to 0$ in norm, since $f_n$ tends weakly to 0. But $\lVert f_n \rVert_2 = 1$.
3. The coefficients of $\overline{f_n}$ have indices at most 0, so $h_n$ has only negative powers. Thus $S h_n = -h_n$ and $A h_n = (a - b) h_n$. Moreover $|h_n| = |f_n|$ on the circle. So parts 1 and 2 hold for $h_n$ with $a - b$ in place of $a + b$. In both cases $A$ is not a Fredholm operator. If $a(\tau)^2 = b(\tau)^2$, one of the two cases occurs.
:::

::: solution exr:gkrn-triangular
For $0 \le s \le 1$ let $a_s$ have the diagonal entries of $a$ and $s$ times the entries above the diagonal. Then $\det a_s = a_{11} \cdots a_{NN}$ has no zero. By Cramer's rule $c_s = a_s^{-1}$ is a continuous matrix symbol. The entries of $T(c_s) T(a_s) - I$ and of $T(a_s) T(c_s) - I$ are finite sums of operators $T(f) T(g) - T(fg)$ with continuous $f$ and $g$. They are compact by @prop:gkrn-semicommutator. So $T(a_s)$ is a Fredholm operator by @thm:gkrn-atkinson.

The path is continuous in norm, because $T(a_s) - T(a_{s'})$ is $s - s'$ times a fixed bounded operator. By part 3 of @cor:gkrn-calkin the index of $T(a) = T(a_1)$ is that of $T(a_0)$. The symbol $a_0$ is diagonal, and $T(a_0)$ is the direct sum of the operators $T(a_{jj})$. By @exr:gkrn-direct-sum and @thm:gkrn-gohberg-krein its index is $-\sum_j \operatorname{wind} a_{jj}$.
:::

::: solution exr:gkrn-finite-section
Let $R = T(c)$ with $c = \frac1a$ and $B = R^{-1}$.

1. The function $c$ is continuous without zeros, and $\operatorname{wind} c = -\operatorname{wind} a = 0$. So $R$ is invertible by @thm:gkrn-spectrum. By @eq:gkrn-two-errors $R \, T(a) = I - H(c) H(\tilde a)$. Multiply by $B$ from the left: $T(a) = B + K$ with $K = -B H(c) H(\tilde a)$, and $K$ is compact.
2. We have $Q_n = T(z)^n T(z^{-1})^n$. By @prop:tplz-product $T(z^{-1})^n \, T(c) \, T(z)^n = T(z^{-n} c z^n) = R$. So
$$ Q_n R Q_n = T(z)^n \big( T(z^{-1})^n R \, T(z)^n \big) T(z^{-1})^n = T(z)^n \, R \, T(z^{-1})^n . $$
Since $T(z^{-1})^n T(z)^n = I$, the product of this operator with $T(z)^n B \, T(z^{-1})^n$ in both orders is $T(z)^n T(z^{-1})^n = Q_n$. So $T(z)^n B \, T(z^{-1})^n$ is the inverse on the range of $Q_n$. The shifts have the norm 1, so its norm is at most $\lVert B \rVert$.
3. Let $w = -(Q_n R Q_n)^{-1} Q_n R y$, with the inverse on the range of $Q_n$, and let $x = R(y + w)$. Then $Q_n x = Q_n R y + Q_n R Q_n w = 0$, so $x$ is in the range of $P_n$. Moreover $Bx = y + w$, and $P_n B P_n x = P_n (y + w) = y$. So $P_n B P_n$ maps the range of $P_n$ onto itself. This space has finite dimension, so the operator is invertible there, and $D_n y = x$. By part 2 $\lVert w \rVert \le \lVert B \rVert \, \lVert R \rVert \, \lVert y \rVert$. So
$$ \lVert D_n y \rVert = \lVert x \rVert \le \lVert R \rVert \, \big( 1 + \lVert B \rVert \, \lVert R \rVert \big) \, \lVert y \rVert = M_1 \lVert y \rVert , \qquad M_1 = \lVert R \rVert + \lVert R \rVert^2 \lVert B \rVert . $$
4. Let $f \in H^2$ and $g = Rf$, so $f = Bg$. Since $D_n P_n B P_n g = P_n g$,
$$ \lVert D_n P_n f - P_n g \rVert = \lVert D_n P_n B (g - P_n g) \rVert \le M_1 \lVert B \rVert \, \lVert g - P_n g \rVert \longrightarrow 0 , $$
and $P_n g \to g$. So $D_n P_n f \to Rf$. The operators $D_n P_n - R$ have norms at most $M_1 + \lVert R \rVert$, and they tend to 0 at each point. So they tend to 0 uniformly on each compact set. The image of the unit ball under $K$ lies in a compact set. This gives $\lVert (D_n P_n - R) K \rVert \to 0$.
5. The operator $I + RK = R(B + K) = R \, T(a)$ is invertible, because $T(a)$ is invertible by @thm:gkrn-spectrum. Let $E$ be its inverse, and let $G_n = I + D_n P_n K$. By part 4 there is an $n_0$ with $\lVert G_n - (I + RK) \rVert \le \frac{1}{2 \lVert E \rVert}$ for $n \ge n_0$. The Neumann series shows that $G_n$ is invertible with $\lVert G_n^{-1} \rVert \le 2 \lVert E \rVert$. Let $n \ge n_0$, let $x$ be in the range of $P_n$, and let $y = T_n(a) x = P_n B P_n x + P_n K x$. Then $D_n y = x + D_n P_n K x = G_n x$. So
$$ \lVert x \rVert \le 2 \lVert E \rVert \, \lVert D_n y \rVert \le 2 \lVert E \rVert \, M_1 \, \lVert T_n(a) x \rVert . $$
Thus $T_n(a)$ is injective. A square matrix that is injective is invertible, and $\lVert T_n(a)^{-1} \rVert \le M = 2 \lVert E \rVert M_1$.
6. Let $f = T(a)^{-1} g$. For $n \ge n_0$
$$ T_n(a)^{-1} P_n g - P_n f = T_n(a)^{-1} P_n \big( T(a) f - T(a) P_n f \big) , $$
and the norm is at most $M \, \lVert T(a) \rVert \, \lVert f - P_n f \rVert \to 0$. Since $P_n f \to f$, the claim follows.
:::

::: solution exr:gkrn-counts
We take $a(z) = z^2 + \frac{3}{2z}$. The zeros of $a - \lambda$ are those of the polynomial $z^3 - \lambda z + \frac32$.

1. The curve has a middle part around 0, which is run in the negative direction, and three loops that are run in the positive direction. With $n = 120$ columns and $\varepsilon = 10^{-3}$ the program finds:

| $\lambda$ | turns of the curve | null vectors of $T(a) - \lambda$ | null vectors of the adjoint | absolute values of the zeros |
| --- | --- | --- | --- | --- |
| $0$ | $-1$ | 1 | 0 | $1.145$ three times |
| $2$ | $1$ | 0 | 1 | $0.940$ twice and $1.698$ |
| $1 + i$ | $0$ | 0 | 0 | $0.768$, $1.329$ and $1.469$ |

2. The function $a - \lambda$ has one power of $z$ in the denominator. So the winding number is the number of zeros in the disc minus 1. This gives $0 - 1$, $2 - 1$ and $1 - 1$, as in the table. For $\lambda = 0$ the null vector is $\frac{1}{1 + 2z^3/3}$.
3. It can change. With $n = 60$ columns the count for the adjoint operator at $\lambda = 2$ is 0. The null vector there decreases like $0.940^j$. After a cut at 60 the error is of the order $0.940^{60} \approx 0.024$, and this is more than $\varepsilon$. For $n = 120$ we have $0.940^{120} \approx 6 \cdot 10^{-4}$, and the count is right. So zeros close to the circle need many columns.
4. The point $\lambda = \frac52 = a(1)$ is on the curve. The program gives these numbers for `Nullity` of $T(a) - \frac52$:

| | $n = 60$ | $n = 120$ | $n = 240$ |
| --- | --- | --- | --- |
| $\varepsilon = 0.1$ | 2 | 5 | 11 |
| $\varepsilon = 0.03$ | 1 | 2 | 4 |
| $\varepsilon = 0.01$ | 0 | 0 | 1 |

The count grows with $n$, and it gets smaller with $\varepsilon$. It never settles. The reason is that $a - \lambda$ is small near $z = 1$. So functions that are concentrated near this point have a small image, and there is more and more room for them as $n$ grows. The range is not closed. The numbers say nothing about the null space.
:::

::: solution exr:gkrn-lean-shift
The type `H` is the space $\ell^2(\mathbb{N})$ of Mathlib. The error $I - VW$ sends $f$ to $f_0 e_0$. The theorem `error_rank` says that its range has the dimension 1. The relation `≈` means that the difference of two linear maps has a range of finite dimension. So `left_error` and `right_error` say that $W$ is an inverse of $V$ up to finite rank, and this gives the Fredholm property. For the index we do not compute the range of $V$. The map $W$ is onto, and its null space has the dimension 1, so its index is 1. The index of $WV = I$ is 0, and the indices of a product add.

```lean
import Mathlib.Analysis.Normed.Lp.lpSpace
import Mathlib.Analysis.Normed.Operator.Fredholm.Basic

noncomputable section

open scoped LinearMap.FiniteRangeSetoid

/-- The space of square summable sequences. -/
abbrev H := lp (fun _ : ℕ => ℂ) 2

/-- The exponent of the norm is positive. -/
theorem exponent_pos : 0 < (2 : ENNReal).toReal := by norm_num

/-- The right shift of a sequence. -/
def up (f : ℕ → ℂ) : ℕ → ℂ
  | 0 => 0
  | n + 1 => f n

/-- The right shift does not change the sum of the squares. -/
theorem sum_up (f : H) :
    HasSum (fun n => ‖up f n‖ ^ (2 : ENNReal).toReal) (‖f‖ ^ (2 : ENNReal).toReal) := by
  rw [← hasSum_nat_add_iff' 1]
  simpa [up] using lp.hasSum_norm exponent_pos f

/-- The squares of the left shift have a finite sum. -/
theorem sum_down (f : H) : Summable fun n => ‖f (n + 1)‖ ^ (2 : ENNReal).toReal :=
  (summable_nat_add_iff 1).2 (lp.hasSum_norm exponent_pos f).summable

/-- The right shift. -/
def V : H →L[ℂ] H :=
  LinearMap.mkContinuous
    { toFun := fun f => ⟨up f, memℓp_gen (sum_up f).summable⟩
      map_add' := fun f g => by ext n; cases n; exacts [(add_zero _).symm, rfl]
      map_smul' := fun c f => by ext n; cases n <;> simp [up] } 1 fun f => by
    refine lp.norm_le_of_tsum_le exponent_pos (by positivity) ?_
    rw [one_mul]
    exact (sum_up f).tsum_eq.le

/-- The left shift. -/
def W : H →L[ℂ] H :=
  LinearMap.mkContinuous
    { toFun := fun f => ⟨fun n => f (n + 1), memℓp_gen (sum_down f)⟩
      map_add' := fun f g => by ext n; rfl
      map_smul' := fun c f => by ext n; simp } 1 fun f => by
    refine lp.norm_le_of_tsum_le exponent_pos (by positivity) ?_
    rw [one_mul, lp.norm_rpow_eq_tsum exponent_pos f,
      (lp.hasSum_norm exponent_pos f).summable.tsum_eq_zero_add]
    exact le_add_of_nonneg_left (by positivity)

@[simp] theorem V_zero (f : H) : V f 0 = 0 := rfl
@[simp] theorem V_succ (f : H) (n : ℕ) : V f (n + 1) = f n := rfl
@[simp] theorem W_apply (f : H) (n : ℕ) : W f n = f (n + 1) := rfl

/-- The left shift is a left inverse of the right shift. -/
theorem W_comp_V : W ∘L V = .id ℂ H := by
  ext f n; simp

/-- The first unit vector. -/
def e : H := lp.single 2 0 1

/-- The error `I - V W` keeps only the first entry. -/
theorem error_apply (f : H) : (.id ℂ H - V ∘L W) f = f 0 • e := by
  ext n; cases n <;> simp [e, lp.single_apply]

/-- The range of the error is spanned by the first unit vector. -/
theorem error_range : (ContinuousLinearMap.id ℂ H - V ∘L W).range = Submodule.span ℂ {e} := by
  ext g
  rw [Submodule.mem_span_singleton]
  constructor
  · rintro ⟨f, rfl⟩
    exact ⟨f 0, (error_apply f).symm⟩
  · rintro ⟨c, rfl⟩
    exact ⟨c • e, by
      have := error_apply (c • e)
      simpa [e, lp.single_apply] using this⟩

/-- The error has rank 1. -/
theorem error_rank : Module.finrank ℂ (ContinuousLinearMap.id ℂ H - V ∘L W).range = 1 := by
  rw [error_range]
  refine finrank_span_singleton fun h => ?_
  have := congrArg (fun f : H => f 0) h
  simp [e] at this

/-- The first error has finite rank. -/
theorem left_error : (W : H →ₗ[ℂ] H) ∘ₗ (V : H →ₗ[ℂ] H) ≈ .id := by
  have h : (W : H →ₗ[ℂ] H) ∘ₗ (V : H →ₗ[ℂ] H) = .id :=
    congrArg ContinuousLinearMap.toLinearMap W_comp_V
  rw [h]

/-- The second error has finite rank. -/
theorem right_error : (V : H →ₗ[ℂ] H) ∘ₗ (W : H →ₗ[ℂ] H) ≈ .id := by
  refine Setoid.symm ?_
  rw [LinearMap.FiniteRangeSetoid.equiv_iff_hasFiniteRange]
  have h : (ContinuousLinearMap.id ℂ H - V ∘L W).range.FG := by
    rw [error_range]
    exact Submodule.fg_span_singleton e
  exact h

/-- The right shift is a Fredholm operator. -/
theorem V_isFredholm : V.IsFredholm :=
  ContinuousLinearMap.isFredholm_iff_exists_isQuasiInverse.2 ⟨W, left_error, right_error⟩

/-- The left shift is a Fredholm operator. -/
theorem W_isFredholm : W.IsFredholm :=
  .of_isQuasiInverse ⟨right_error, left_error⟩

/-- The null space of the left shift is the range of the error. -/
theorem W_ker : W.ker = Submodule.span ℂ {e} := by
  rw [← error_range]
  ext f
  constructor
  · intro h
    refine ⟨f, ?_⟩
    have h : W f = 0 := h
    simp [h]
  · rintro ⟨g, rfl⟩
    show W (g - V (W g)) = 0
    ext n; simp

/-- The left shift is onto. -/
theorem W_surjective : Function.Surjective W := fun f =>
  ⟨V f, congrArg (fun A : H →L[ℂ] H => A f) W_comp_V⟩

/-- The left shift has the index 1. -/
theorem W_index : W.index = 1 := by
  have h : W.index = Module.finrank ℂ W.ker :=
    LinearMap.index_of_surjective (f := (W : H →ₗ[ℂ] H)) W_surjective
  rw [h, W_ker, ← error_range, error_rank]
  rfl

/-- The right shift has the index -1. -/
theorem V_index : V.index = -1 := by
  have h := W_isFredholm.index_comp V_isFredholm
  have h0 : (ContinuousLinearMap.id ℂ H).index = 0 :=
    LinearMap.index_of_bijective (f := (.id : H →ₗ[ℂ] H)) Function.bijective_id
  rw [W_comp_V, W_index, h0] at h
  linarith
```
:::
