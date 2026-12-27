---
title: Solutions
---

## Check yourself

::: answer chk:tplz-opening
1. Here $a_1 = 1$, $a_{-2} = 3$, and all other coefficients are 0. So
$$ T_3(a) = \begin{pmatrix} 0 & 0 & 3 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} . $$
2. The logarithm is $b = \log c$, so $G = c$, and $b_k = 0$ for $k \ne 0$. The limit is $e^0 = 1$. Since $T_n(a) = cI$, we have $D_n = c^n = G^n$, and the result is right for each $n$.
3. $D_1 = 2$, $D_2 = 3$, $D_3 = 4$. The quotients $\frac32$ and $\frac43$ belong to the sequence $D_n = n + 1$. They tend to 1, but $D_n$ has no finite limit. The symbol $2 - 2\cos\theta$ is 0 at $\theta = 0$, and its logarithm is not bounded there.
:::

::: answer chk:tplz-hardy
1. $z^2$ and $\frac{1}{1 - z/2} = \sum_{k \ge 0} 2^{-k} z^k$. The other two functions have the coefficient 1 at $k = -1$.
2. The function is 0 on a set of positive measure. By @thm:tplz-log-integrable a function in $H^2$ with this property is 0. The second function exists: take $u = 0$ on one half and $u = -\log 2$ on the other half in @prop:tplz-outer.
3. Yes. By @ex:tplz-one-minus-z the mean of $\log |3(1 + \frac z3)|$ is $\log 3 = \log |f(0)|$. The function $z + \frac13$ is not outer. It has a zero in the disc, the mean of its logarithm is $\log \frac13 + \log 3 = 0$, and $\log \frac13 < 0$.
:::

::: answer chk:tplz-toeplitz
1. $T(z^{-1}) f = 2 + 3z$. In the second case $af = z^{-2} + 2z^{-1} + 3 + z + 2z^2 + 3z^3$, so $T(a) f = 3 + z + 2z^2 + 3z^3$.
2. $T(a)^* = T(\overline{a})$, and @prop:tplz-product with $b = a \in H^\infty$ gives $T(\overline{a}) T(a) = T(\overline{a} a)$.
3. The symbol is $2\cos\theta$. By @cor:tplz-real-symbol the spectrum is $[-2, 2]$. It contains 0, so $T(a)$ has no bounded inverse.
:::

::: answer chk:tplz-hankel
1. The entry is 1 for $j + k = 2$ and 0 elsewhere. So there are three entries 1, in different rows and columns. The rank is 3, and the Hilbert-Schmidt norm is $\sqrt3$.
2. $\sum_{k \ge 1} k \, 4^{-k} = \frac{1/4}{(3/4)^2} = \frac49$, so the norm is $\frac23$. A matrix of rank 1 has only one singular value that is not 0. So the two norms are equal, and $\lVert H(a) \rVert = \frac23$.
3. Yes. The function $a$ is continuous, and this is enough in part 1 of @cor:tplz-product-error.
:::

::: answer chk:tplz-first-szego
1. $a_0 = 5$ and $a_{\pm 1} = 2$. So $D_1 = 5$, $D_2 = 25 - 4 = 21$ and $\frac{D_2}{D_1} = 4.2$. The mean of $\log |2 + z|^2 = \log 4 + 2 \log |1 + \frac z2|$ is $\log 4$, so $G(a) = 4$.
2. The mean of $\log a$ is $\frac12 \log 2 - \frac12 \log 2 = 0$, so the limit is 1. The position does not matter, because only the integral of $\log a$ enters.
3. The polynomial $q = 1$ is allowed in @lem:tplz-least, and it gives $a_0$. By Jensen's inequality for the exponential function $G(a) = e^{\int \log a \, dm} \le \int a \, dm = a_0$.
:::

::: answer chk:tplz-eigenvalues
1. About 250. By @cor:tplz-count with $c = \frac12$ the part of the eigenvalues that are at most $\frac12$ tends to $m\{a = 0\} = \frac34$.
2. To $\int 4\cos^2\theta \, dm = 2$. The trace of $T_n(a)^2$ is the sum of the squares of all entries. There are $2(n-1)$ entries 1, so the mean is $2 - \frac2n$.
3. For a real $a$ the matrix $T_n(a)$ is self-adjoint. So its eigenvalues are real and lie in an interval $[\alpha, \beta]$ that does not depend on $n$. On an interval the theorem of Weierstrass applies, and polynomials approximate each continuous $F$.
:::

::: answer chk:tplz-exponentials
1. With $X$ and $Y$ exchanged the theorem gives $e^{\operatorname{tr}(XY - YX)}$. This is the reciprocal of the first determinant. To check it, let $A = e^{-X} e^{Y} e^{X} e^{-Y}$ and $C = e^{-Y} e^{X}$. Then $A^{-1} = e^{Y} e^{-X} C$, and the new operator is $C \, e^{Y} e^{-X} = C A^{-1} C^{-1}$. Write $A^{-1} = I + UV$ with Hilbert-Schmidt operators $U$ and $V$. By part 3 of @thm:fdet-trace-class-determinant, used twice, $\det(I + CU \cdot VC^{-1}) = \det(I + VU) = \det(I + UV)$. By part 2, $\det A \cdot \det A^{-1} = 1$.
2. $YX - XY = xy(S^* S - S S^*)$ has the trace $xy$, so the determinant is $e^{xy}$.
3. $XY$ and $YX$ are both trace class operators, and their traces are equal by @prop:fdet-trace. So $\operatorname{tr}(YX - XY) = 0$, and the determinant is $e^0 = 1$.
:::

::: answer chk:tplz-strong-szego
1. $D_n(a) \to e^{xy}$, because $b_1 = x$, $b_{-1} = y$ and $G = 1$. The limit is 1 exactly when $xy$ is an integer multiple of $2\pi i$, for example for $y = 0$.
2. The matrix of $T(a_+)$ is lower triangular. The two products of the corners are
$$ \begin{pmatrix} 1 & -\frac12 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ -\frac12 & 1 \end{pmatrix} = \begin{pmatrix} \frac54 & -\frac12 \\ -\frac12 & 1 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 0 \\ -\frac12 & 1 \end{pmatrix} \begin{pmatrix} 1 & -\frac12 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & -\frac12 \\ -\frac12 & \frac54 \end{pmatrix} . $$
The matrix $\frac12 T_2(a)$ has $\frac54$ in both places of the diagonal. So neither product is equal to it.
3. No. Here $b_k = - \frac{1}{|k|}$ for $k \ne 0$, and $\sum_k |k| \, |b_k|^2 = \infty$.
:::

::: answer chk:tplz-singular
1. In the first case $\alpha = 2$, and the power is $n^4$. In the second case $\alpha = - \frac14$, and the power is $n^{1/16}$.
2. $|1 - z^2|^2 = |1 - z|^2 \, |1 + z|^2$. The singular points are $1$ and $-1$, both with $\alpha_j = 1$ and $\beta_j = 0$. So $\delta = 2$, and the theorem gives the power $n^2$. This agrees with $\big( \frac n2 + 1 \big)^2$, which is close to $\frac{n^2}{4}$.
3. $z = e^{i\theta} = - e^{i(\theta - \pi)} = - \omega_{0, 1}(z)$. So $\alpha = 0$ and $\beta = 1$, and $\alpha - \beta = -1$ is a negative integer.
:::

## Exercises

::: solution exr:tplz-matrices
1. The entry of $T(z^2)$ is 1 for $j - k = 2$, and the entry of $T(z^{-1})$ is 1 for $k = j + 1$. The first four rows and columns are
$$ T(z^2): \begin{pmatrix} 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \end{pmatrix} , \qquad T(z^{-1}): \begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{pmatrix} . $$
The first operator gives $0, 0, f_0, f_1, \dots$. The second one gives $f_1, f_2, f_3, \dots$ and drops $f_0$.
2. $T(z^{-1}) T(z^2)$ moves the coefficients two steps to the right and then one step to the left. No coefficient is lost, so the product is $T(z)$. In the other order $f_0$ is lost, and $T(z^2) T(z^{-1}) f = z(f - f_0)$. The entry of this matrix in row 1 and column 0 is 0, but the entry in row 2 and column 1 is 1. So it is not a Toeplitz operator.
:::

::: solution exr:tplz-triangular
1. The matrix is lower triangular with 3 on the diagonal, so $D_n = 3^n$. For the theorem write $3 + z = 3(1 + \frac z3)$. Then $b = \log 3 + \log(1 + \frac z3)$ has $b_0 = \log 3$ and $b_{-k} = 0$ for $k \ge 1$. So $G = 3$, and the limit of $D_n / G^n$ is $e^0 = 1$.
2. The matrix is lower triangular with 1 on the diagonal, so $D_n = 1$. The strong limit theorem needs $a = e^b$ with a continuous $b$. Here $1 + 3z = 3z \, (1 + \frac{1}{3z})$. The second factor has a continuous logarithm, but $z$ does not have one (@pit:tplz-no-log). So the theorem does not apply. The first limit theorem needs $a \ge 0$, and this is not true either.
:::

::: solution exr:tplz-self-adjoint
1. Exactly when $a$ is real almost everywhere. By @eq:tplz-adjoint $T(a)^* = T(\overline{a})$, and by @thm:tplz-brown-halmos the operator determines its symbol. So $T(a) = T(a)^*$ means $a = \overline{a}$.
2. For $f \in H^2$ we have $\langle f, T(a) f \rangle = \langle f, af \rangle = \int a |f|^2 \, dm$. So the condition holds if $a \ge 0$. Conversely, let $\langle f, T(a) f \rangle \ge 0$ for all $f$. Then this number is real for all $f$ in a complex Hilbert space, so $T(a)$ is self-adjoint, and its spectrum is real. For $\lambda < 0$ we have $\langle f, (T(a) - \lambda) f \rangle \ge |\lambda| \, \lVert f \rVert^2$, so the self-adjoint operator $T(a) - \lambda$ is invertible. Hence the spectrum is contained in $[0, \infty)$. By @thm:tplz-hartman-wintner the essential range of $a$ is contained in the spectrum. So $a \ge 0$ almost everywhere.
:::

::: solution exr:tplz-hankel-polynomial
1. The matrix of $H(a)$ contains only the coefficients $a_1, a_2, \dots$. For a polynomial in $z^{-1}$ they are all 0.
2. Exactly when $a_k = 0$ for all $k \ge 1$, that is, when $\overline{a} \in H^\infty$.
3. The rank is $d$. The entry $a_{j+k+1}$ is 0 for $j + k \ge d$, so only the corner of size $d$ is not zero. In this corner the entries with $j + k = d - 1$ are $a_d$, and the entries with $j + k \ge d$ are 0. If we take its rows in the opposite order, we get a triangular matrix with $a_d \ne 0$ on the diagonal. So the corner is invertible.
:::

::: solution exr:tplz-zero
1. The entries of $T(a)$ are the numbers $a_{j-k}$ with $j, k \ge 0$. Each integer is a difference $j - k$, so all coefficients of $a$ are 0. By Parseval's identity $a = 0$.
2. Here $S = T(z)$, and $z \in H^\infty$. So @prop:tplz-product gives $T(a) S = T(az)$ and
$$ S \, T(a) = T(z) \, T(a) = T(za) - H(z) H(\tilde a) . $$
The two are equal exactly when $H(z) H(\tilde a) = 0$. The matrix of $H(z)$ has a 1 in row 0 and column 0, and all other entries are 0. So the product has the first row of $H(\tilde a)$ in row 0, and 0 in all other rows. This row is $a_{-1}, a_{-2}, a_{-3}, \dots$. It is zero exactly when $a \in H^\infty$.
:::

::: solution exr:tplz-geometric
1. On the circle $\overline{z} = z^{-1}$, so
$$ a = \frac{1}{(1 - cz)(1 - \overline{c} z^{-1})} = \sum_{i, l \ge 0} c^i \, \overline{c}^{\,l} z^{i - l} , \qquad a_k = \sum_{l \ge 0} c^{k + l} \, \overline{c}^{\,l} = \frac{c^k}{1 - |c|^2} \quad (k \ge 0) , $$
and $a_{-k} = \overline{a_k}$.
2. We change the rows from the last one to row 1. For $j \ge 1$ the new entry is $a_{j-k} - c \, a_{j-1-k}$. For $k \le j - 1$ this is 0. For $k \ge j$ it is
$$ \frac{\overline{c}^{\,k-j} - c \, \overline{c}^{\,k-j+1}}{1 - |c|^2} = \overline{c}^{\,k-j} . $$
So the new matrix is upper triangular with the diagonal $\frac{1}{1 - |c|^2}, 1, \dots, 1$, and $D_n(a) = \frac{1}{1 - |c|^2}$ for each $n \ge 1$.
3. *First theorem.* The mean of $\log a = - 2 \log |1 - cz|$ is 0, so $G(a) = 1$, and the quotients $\frac{D_{n+1}}{D_n}$ decrease to 1. For $n \ge 1$ the polynomial $q = 1 - cz$ is allowed in @lem:tplz-least, with $\int |q|^2 a \, dm = 1$. So each quotient with $n \ge 1$ is 1, and $D_n = D_1 = a_0$. *Strong theorem.* From $b = - \log(1 - cz) - \log(1 - \overline{c} z^{-1})$ we get $b_k = \frac{c^k}{k}$ and $b_{-k} = \frac{\overline{c}^{\,k}}{k}$. The limit is $\exp \sum_{k \ge 1} \frac{|c|^{2k}}{k} = e^{- \log(1 - |c|^2)} = \frac{1}{1 - |c|^2}$.
:::

::: solution exr:tplz-mean-polynomial
1. For $w \ne 0$ we have $|z - w| = |w| \, |1 - \frac zw|$, and @ex:tplz-one-minus-z gives
$$ \int \log |z - w| \, dm = \log |w| + \log \max \Big( 1, \frac{1}{|w|} \Big) = \log \max(1, |w|) . $$
For $w = 0$ both sides are 0. We add these numbers for all factors of $p$, and take the exponential of $2 \int \log |p| \, dm$.
2. $2z^2 - 5z + 2 = 2(z - 2)(z - \frac12)$. So the limit is $G(a) = 4 \cdot 2^2 \cdot 1 = 16$.
3. Exactly when $p$ has no zero in the open disc. A zero at 0 is excluded, because an outer function has $p(0) \ne 0$. If $p(0) \ne 0$, then $\log |p(0)| = \log |c_d| + \sum_j \log |w_j|$, and the mean of $\log |p|$ is $\log |c_d| + \sum_j \log \max(1, |w_j|)$. The two are equal exactly when $|w_j| \ge 1$ for all $j$. A zero on the circle is allowed.
4. The number $|c_d|$ is a positive integer, so $|c_d| \ge 1$, and the other factors in part 1 are at least 1.
:::

::: solution exr:tplz-weight-one
1. For $p = z^n + \sum_{k < n} c_k z^k$ we have $\int |p|^2 \, dm = 1 + \sum_{k < n} |c_k|^2$. The least value is 1, and only $p = z^n$ attains it. This agrees with $D_{n+1} = D_n = 1$.
2. Let $q = \sum_{k=0}^{n} q_k z^k$, and let $N_n = \sum_{k=0}^{n} |w|^{2k}$, where $|w|^0 = 1$. By the inequality of Cauchy and Schwarz
$$ 1 = \Big| \sum_{k=0}^{n} q_k w^k \Big|^2 \le \int |q|^2 \, dm \cdot N_n . $$
Equality holds for $q_k = \frac{\overline{w}^{\,k}}{N_n}$. So the least value is $\frac{1}{N_n}$. For $|w| < 1$ it tends to $1 - |w|^2$. For $|w| \ge 1$ it tends to 0.
:::

::: solution exr:tplz-shifted-norm
The function $g = af$ is in $L^2(\mathbb{T})$. The function $z^n g$ has the coefficient $g_{k-n}$ at $k$, and $P$ keeps the coefficients with $k \ge 0$. So
$$ \lVert T(a) z^n f \rVert_2^2 = \sum_{k \ge 0} |g_{k-n}|^2 = \sum_{l \ge -n} |g_l|^2 \longrightarrow \sum_{l \in \mathbb{Z}} |g_l|^2 = \lVert af \rVert_2^2 . $$
For $f = 1$ the limit is $\lVert a \rVert_2$. The number $\lVert T(a) z^n \rVert_2$ is the norm of column $n$ of the matrix. For large $n$ this column contains almost all of the coefficients of $a$.
:::

::: solution exr:tplz-two-factors
1. The coefficients are $a_0 = 1 + \frac16 = \frac76$, $a_1 = - \frac12$ and $a_{-1} = - \frac13$. The expansion along the first row gives
$$ D_n = \tfrac76 D_{n-1} - \tfrac16 D_{n-2} , \qquad D_0 = 1 , \quad D_1 = \tfrac76 . $$
The equation $x^2 - \frac76 x + \frac16 = 0$ has the solutions 1 and $\frac16$. So $D_n = \frac{6 - 6^{-n}}{5}$, and the limit is $\frac65$. The first values are $\frac76$, $\frac{43}{36}$ and $\frac{259}{216}$, that is 1.16667, 1.19444 and 1.19907.
2. The logarithm $b = \log(1 - \frac z2) + \log(1 - \frac{1}{3z})$ has $b_0 = 0$, $b_k = - \frac{2^{-k}}{k}$ and $b_{-k} = - \frac{3^{-k}}{k}$ for $k \ge 1$. So the limit is $\exp \sum_{k \ge 1} \frac{6^{-k}}{k} = e^{- \log(1 - 1/6)} = \frac65$.
3. Now $a_0 = 1 + cd$, $a_1 = -c$ and $a_{-1} = -d$. So $D_n = (1 + cd) D_{n-1} - cd \, D_{n-2}$ with $D_0 = 1$ and $D_1 = 1 + cd$. The sequence $\frac{1 - (cd)^{n+1}}{1 - cd}$ has the same first two values. It satisfies the recursion, because 1 and $cd$ are the solutions of $x^2 - (1 + cd)x + cd = 0$. For $c = 2$ and $d = \frac13$ the determinants for $n = 1, 2, 3, 4$ are 1.6667, 2.1111, 2.4074 and 2.6049, and the limit is 3. Here $1 - 2z = - 2z(1 - \frac{1}{2z})$ runs once around 0, so $a$ has no continuous logarithm, and the hypothesis of the theorem is false. The number $\exp \int \log |a| \, dm = 2$ does not describe the growth of $D_n$.
:::

::: solution exr:tplz-second-difference
1. The matrix $T_n(a - \lambda)$ has $2\cos\varphi$ on the diagonal and $-1$ on the two neighboring diagonals. So $D_n = 2\cos\varphi \, D_{n-1} - D_{n-2}$, with $D_0 = 1$ and $D_1 = 2\cos\varphi = \frac{\sin 2\varphi}{\sin\varphi}$. The formula has these first values. It satisfies the recursion, because $\sin(n+1)\varphi + \sin(n-1)\varphi = 2 \cos\varphi \sin n\varphi$. The determinant is 0 exactly for $\varphi = \frac{j\pi}{n+1}$ with $j = 1, \dots, n$. This gives $n$ different numbers $\lambda$ between 0 and 4. A matrix of size $n$ has at most $n$ eigenvalues, so these are all of them, in agreement with @eq:tplz-second-difference.
2. The product of the eigenvalues $4 \sin^2 \frac{j\pi}{2(n+1)}$ is $D_n(a) = n + 1$, by @prop:tplz-singular-example.
3. The coefficients of $c$ are $c_l = 4^l a_l$. Let $R$ be the diagonal matrix with the entries $1, 4, \dots, 4^{n-1}$. The entry of $R \, T_n(a) R^{-1}$ is $4^{j-k} a_{j-k} = c_{j-k}$. So $T_n(c) = R \, T_n(a) R^{-1}$ has the same eigenvalues as $T_n(a)$. For $n = 5$ they are 0.26795, 1, 2, 3 and 3.73205. They are not near the curve
$$ c(e^{i\theta}) = 2 - \tfrac{17}{4} \cos\theta - \tfrac{15}{4} \, i \sin\theta . $$
This is an ellipse with the center 2, the half axes $\frac{17}{4}$ and $\frac{15}{4}$, and the foci 0 and 4, since $\big( \frac{17}{4} \big)^2 - \big( \frac{15}{4} \big)^2 = 4$. The distances of a point $w$ of the curve to the two foci have the sum $\frac{17}{2}$. An eigenvalue $\lambda$ lies between the foci. The triangle inequality for both foci gives $2|w - \lambda| \ge \frac{17}{2} - 4$. So each eigenvalue has a distance of at least $\frac94$ to the curve.
:::

::: solution exr:tplz-no-compact
We prove part 2. Part 1 follows with $K = -T(a)$, because then $\lVert a \rVert_\infty \le 0$.

Let $q$ be a trigonometric polynomial, and let $m$ be so large that $f = z^m q \in H^2$. For $g \in H^2$ the numbers $\langle g, z^n f \rangle$ tend to 0. This is true for a polynomial $g$, because the product is 0 for large $n$. It follows for each $g$, since the polynomials are dense and $\lVert z^n f \rVert_2 = \lVert f \rVert_2$. So $z^n f$ converges weakly to 0, and $\lVert K z^n f \rVert_2 \to 0$ by @prop:fred-weak-to-norm. With @exr:tplz-shifted-norm
$$ \lVert af \rVert_2 = \lim_{n \to \infty} \lVert (T(a) + K) z^n f \rVert_2 \le \lVert T(a) + K \rVert \, \lVert f \rVert_2 . $$
Since $|z^m| = 1$, this says $\lVert aq \rVert_2 \le \lVert T(a) + K \rVert \, \lVert q \rVert_2$ for all $q$. By @lem:tplz-multiplication, $|a| \le \lVert T(a) + K \rVert$ almost everywhere.
:::

::: solution exr:tplz-analytic-inverse
1. Let $\frac1a \in H^\infty$. Then @prop:tplz-product gives $T(a) T(\frac1a) = T(1) = I$ and $T(\frac1a) T(a) = I$. Conversely, let $T(a)$ be invertible. Then 0 is not in the spectrum, and by @thm:tplz-hartman-wintner it is not in the essential range. So $\frac1a$ is bounded. Let $f \in H^2$ be the solution of $T(a) f = 1$. Since $a \in H^\infty$, this means $af = 1$. So $\frac1a = f \in H^2 \cap L^\infty(\mathbb{T}) = H^\infty$.

2. Let $\lambda$ be outside the closure of $a(\mathbb{D})$. Then $|a(w) - \lambda| \ge \delta$ for all $w \in \mathbb{D}$, with some $\delta > 0$. The function $\frac{1}{a - \lambda}$ is holomorphic on $\mathbb{D}$ with the bound $\frac1\delta$. By @prop:tplz-boundary it belongs to a function $g \in H^2$. The functions $g_r$ converge to $g$ in $L^2(\mathbb{T})$, and a sequence of them converges almost everywhere. So $|g| \le \frac1\delta$, and $g \in H^\infty$. The product $g(a - \lambda)$ is in $H^2$, and its function in the disc is 1. So $g(a - \lambda) = 1$ on the circle, and $\frac{1}{a - \lambda} \in H^\infty$. By part 1, $T(a) - \lambda = T(a - \lambda)$ is invertible.

Now let $\lambda = a(w)$ with $w \in \mathbb{D}$, and suppose that $T(a - \lambda)$ is invertible. By part 1 there is $g \in H^\infty$ with $g(a - \lambda) = 1$. The same equation holds in the disc, but at $w$ the left side is 0. So $a(\mathbb{D})$ is contained in the spectrum. The spectrum is closed, so it contains the closure.

3. For a polynomial the closure of $a(\mathbb{D})$ is $a(\overline{\mathbb{D}})$. Suppose that $z + \frac14 z^4 = -1$ with $|z| \le 1$. Then $|z + 1| = \frac14 |z|^4 \le \frac14$. Put $z = -1 + h$ with $|h| \le \frac14$. The equation $z^4 + 4z + 4 = 0$ becomes
$$ 1 + 6h^2 - 4h^3 + h^4 = 0 . $$
But $|6h^2 - 4h^3 + h^4| \le \frac{6}{16} + \frac{4}{64} + \frac{1}{256} < 0.45$. This is a contradiction, so $-1$ is not in the spectrum.

On the other hand, $a(-1) = - \frac34$. Let $z = e^{4\pi i/5}$. Then $z^4 = e^{6\pi i/5}$, and both have the real part $\cos \frac{4\pi}{5} = -0.80902$. So $\operatorname{Re} a(z) = \frac54 \cos \frac{4\pi}{5} = -1.01127$. This is the middle point of $a(z)$ and $a(\overline{z})$, so it is in the convex hull. The number $-1$ lies between $-1.01127$ and $- \frac34$, so it is in the convex hull too.
:::

::: solution exr:tplz-hilbert-norm
1. The function $\frac{1}{\sqrt x (j + x)}$ decreases for $x > 0$, so the sum is at least its integral from 1 to $n + 1$. With $x = jt^2$ the integral is
$$ \int_1^{n+1} \frac{dx}{\sqrt x \, (j + x)} = \frac{2}{\sqrt j} \Big( \arctan \sqrt{\tfrac{n+1}{j}} - \arctan \sqrt{\tfrac1j} \, \Big) = \frac{2}{\sqrt j} \Big( \frac\pi2 - \arctan \sqrt{\tfrac{j}{n+1}} - \arctan \sqrt{\tfrac1j} \, \Big) . $$
Since $\arctan t \le t$ for $t \ge 0$, this is at least the right side of the claim.

2. We count rows and columns from 1. The entries of $H$ are then $\frac{1}{j + k - 1} \ge \frac{1}{j + k}$. By part 1
$$ \langle f_n, H f_n \rangle \ge \sum_{j=1}^{n} \frac{1}{\sqrt j} \sum_{k=1}^{n} \frac{1}{\sqrt k \, (j + k)} \ge \pi h_n - \frac{2}{\sqrt{n+1}} \sum_{j=1}^{n} \frac{1}{\sqrt j} - 2 \sum_{j=1}^{n} \frac{1}{j^{3/2}} . $$
A comparison with integrals gives $\sum_{j \le n} j^{-1/2} \le 2\sqrt n$ and $\sum_{j \le n} j^{-3/2} \le 3$. So the right side is at least $\pi h_n - 4 - 6$. Since $\lVert f_n \rVert_2^2 = h_n$, we get $\lVert H \rVert \ge \pi - \frac{10}{h_n}$ for each $n$, and $h_n \to \infty$. The other bound $\lVert H \rVert \le \pi$ is in @ex:tplz-hilbert. The convergence is slow. The quotients $\frac{\langle f_n, H f_n \rangle}{h_n}$ for $n = 10$, $100$ and $1000$ are 1.7038, 2.1292 and 2.3897.

3. The operator $H(b)$ contains only the coefficients $b_k$ with $k \ge 1$. So $H(b) = H$, and $\pi = \lVert H(b) \rVert \le \lVert b \rVert_\infty$.
:::

::: solution exr:tplz-winding-one
1. The coefficients are $a_k = c_{k-1}$. So the entry of $T_n(a)$ in row $j$ and column $k$ is $c_{j - (k+1)}$. This is the entry of $T_{n+1}(c)$ in row $j$ and column $k + 1$, and here $0 \le j \le n - 1$ and $1 \le k + 1 \le n$. So column 0 and row $n$ of $T_{n+1}(c)$ are missing. By the formula for the inverse with cofactors, the entry of $T_{n+1}(c)^{-1}$ in row 0 and column $n$ is $(-1)^n$ times the determinant without row $n$ and column 0, divided by $D_{n+1}(c)$. So it is $\frac{(-1)^n D_n(a)}{D_{n+1}(c)}$.

2. For $c = \frac52 - z - \frac1z$ the entries of $T_n(a)$ are $c_{j-k-1}$. On the diagonal we have $c_{-1} = -1$, and above it $c_{-2} = c_{-3} = \dots = 0$. The matrix is lower triangular, and $D_n(a) = (-1)^n$.

3. Let $N = n + 1$. We write the entry of $T_N(c)^{-1}$ as the inner product of a vector that converges and the vector $z^n$, which converges weakly to 0.

Let $L = T(c_+^{-1})$ and $U = T(c_-^{-1})$ as in the proof of @thm:tplz-strong-szego, with $c$ in the place of $a$. Let $L_N$, $U_N$ and $A_N$ be the corners of size $N$ of $L$, $U$ and $A$. Step 2 of that proof says $A_N = \frac1G L_N T_N(c) U_N$. The operator $A - I$ is a product $VW$ of two Hilbert-Schmidt operators. Let $B_N = I + \Pi_N V W \Pi_N$. This operator is $A_N$ on the polynomials of degree less than $N$, and $I$ on the orthogonal complement. Since $\Pi_N V \to V$ and $W \Pi_N \to W$ in the Hilbert-Schmidt norm, $B_N \to A$ in the operator norm. The operator $A$ is a product of exponentials, so it is invertible. Hence $B_N$ is invertible for large $N$, and $B_N^{-1} \to A^{-1}$ in norm. For these $N$
$$ T_N(c)^{-1} = \frac1G \, U_N A_N^{-1} L_N . $$
The matrix $L_N$ is lower triangular with 1 on the diagonal, so $L_N z^n = z^n$, where $n = N - 1$ is the last index. Let $u = U^* 1$. Then
$$ \big( T_N(c)^{-1} \big)_{0, n} = \frac1G \langle 1, U_N A_N^{-1} z^n \rangle = \frac1G \langle \Pi_N u, B_N^{-1} z^n \rangle = \frac1G \langle v_N, z^n \rangle , \qquad v_N = (B_N^{-1})^* \, \Pi_N u . $$
The vectors $v_N$ converge in $H^2$ to $v = (A^{-1})^* u$. So $|\langle v_N, z^n \rangle| \le \lVert v_N - v \rVert_2 + |\langle v, z^n \rangle| \to 0$. Part 1 gives
$$ \frac{D_n(a)}{G^n} = (-1)^n \, \frac{D_{n+1}(c)}{G^{n+1}} \, \langle v_N, z^n \rangle . $$
The quotient on the right converges by @thm:tplz-strong-szego, so the product tends to 0.

An example is $c = e^{z + 1/z}$ with $G = 1$. The program gives for $n = 1, \dots, 7$ the determinants 1.59064, 0.95961, 0.35051, 0.09241, 0.01914, 0.00327 and 0.000476 of $a = zc$.
:::

::: solution exr:tplz-arc
1. By part 2 of @prop:fejr-fejer-formula $F_N = 1 + 2 \sum_{k=1}^{N} \big( 1 - \frac{k}{N+1} \big) \cos k\theta = 1 + \operatorname{Re} h$. By part 3 of the same proposition $F_N(\theta) \le \frac{1}{(N+1) \sin^2(\delta/2)}$ for $\delta \le |\theta| \le \pi$. For large $N$ this is at most $\frac12$, and then $\operatorname{Re} h \le - \frac12$ outside the arc.

2. The function $e^h$ is holomorphic on $\mathbb{C}$, with the value $e^{h(0)} = 1$ at 0. Outside the arc $|e^h| = e^{\operatorname{Re} h} \le e^{-1/2}$. Let $\rho$ be a number with $e^{-1/2} < \rho < 1$. The partial sums of the power series of $e^h$ converge uniformly on the circle, and each of them has the value 1 at 0. So we may take a partial sum $q$ of a degree $d \ge 1$ that is large enough.

3. Let $m$ be the largest integer with $md \le n$. Then $q^m$ is a polynomial of degree at most $n$ with $q^m(0) = 1$, and $a = 0$ on the arc. By @lem:tplz-least
$$ \frac{D_{n+1}(a)}{D_n(a)} \le \int |q|^{2m} a \, dm \le \rho^{2m} a_0 . $$
Since $m \ge \frac nd - 1$, this is at most $C \kappa^n$ with $\kappa = \rho^{2/d}$ and $C = \rho^{-2} a_0$. The product of the first $n$ quotients is $D_n(a) \le C^n \kappa^{n(n-1)/2}$. Since $\kappa < 1$, $D_n$ tends to 0 faster than each $r^n$ with $r > 0$. For $\delta = \frac\pi2$ and $a = 1$ outside the arc, the program gives the quotients 0.5, 0.2974, 0.1593, 0.0822, 0.0418, 0.0211 and 0.0106 for $n = 0, \dots, 6$. Each is about one half of the one before.
:::

::: solution exr:tplz-largest-eigenvalue
Let $g = M - a \ge 0$ and $\mu_n = M - \lambda_n$. This is the least eigenvalue of $T_n(g) = M I - T_n(a)$. We may take $\theta_0 = 0$. Indeed, the function $a(\theta + \theta_0)$ has the coefficients $a_k e^{ik\theta_0}$, and its matrix is $R^{-1} T_n(a) R$ with the unitary diagonal matrix $R$ with the entries $e^{-ik\theta_0}$. So the eigenvalues are the same. Let $\kappa = \frac12 |a''(0)|$.

1. The quotient $r = \frac gs$ is continuous and positive for $\theta \ne 0$. By Taylor's formula $g(\theta) = \kappa \theta^2 + o(\theta^2)$ and $s(\theta) = \theta^2 + o(\theta^2)$. So $r$ becomes continuous on the whole circle with $r(0) = \kappa > 0$. Its least and its largest value are the constants $c_1$ and $c_2$.

2. For a unit vector $x \in \mathbb{C}^n$ and $p = \sum_k x_k z^k$ the number $\int g |p|^2 \, dm$ is $\langle x, T_n(g) x \rangle$, by @eq:tplz-quadratic-form. So part 1 gives
$$ c_1 \langle x, T_n(s) x \rangle \le \langle x, T_n(g) x \rangle \le c_2 \langle x, T_n(s) x \rangle . $$
The minimum over all unit vectors is the least eigenvalue. For $T_n(s)$ it is $4 \sin^2 \frac{\pi}{2(n+1)}$, by @eq:tplz-second-difference.

3. Let $\varepsilon > 0$. Near 0 we have $r \le \kappa + \varepsilon$. On the rest of the circle $s$ has a positive lower bound. So there is a constant $C_\varepsilon$ with $r \le \kappa + \varepsilon + C_\varepsilon s$ everywhere, that is, $g \le (\kappa + \varepsilon) s + C_\varepsilon s^2$. Let $x_k = \sqrt{\frac{2}{n+1}} \sin \frac{k\pi}{n+1}$ for $0 \le k \le n + 1$. The vector $(x_1, \dots, x_n)$ is the unit eigenvector of $T_n(s)$ for the least eigenvalue $\nu = 4 \sin^2 \frac{\pi}{2(n+1)}$. Let $p$ be its polynomial. Then $\int s |p|^2 \, dm = \nu$. The function $sp$ has the coefficients $\nu x_k$ for $1 \le k \le n$, and two more at the ends, which are $-x_1$ and $-x_n$. Since $x_n = x_1 \le \sqrt{\frac{2}{n+1}} \cdot \frac{\pi}{n+1}$,
$$ \int s^2 |p|^2 \, dm = \nu^2 + 2x_1^2 \le \nu^2 + \frac{4\pi^2}{(n+1)^3} . $$
So $n^2 \mu_n \le n^2 \int g |p|^2 \, dm \le (\kappa + \varepsilon) n^2 \nu + C_\varepsilon n^2 \big( \nu^2 + \frac{4\pi^2}{(n+1)^3} \big)$. The right side tends to $(\kappa + \varepsilon) \pi^2$. This holds for each $\varepsilon > 0$.

4. We show $\liminf_n n^2 \mu_n \ge \kappa \pi^2$. The idea is to look at the unit eigenvectors at the scale $\frac1n$. A subsequence converges to a function on $[0, 1]$, and the problem becomes an inequality for this function.

*A limit function.* Let $y_0, \dots, y_{n-1}$ be the entries of a unit eigenvector of $T_n(g)$ for $\mu_n$, let $y_k = 0$ for all other $k \in \mathbb{Z}$, and let $p = \sum_k y_k z^k$. By parts 1 and 2
$$ \sum_{k \in \mathbb{Z}} |y_{k+1} - y_k|^2 = \int s |p|^2 \, dm \le \frac{\mu_n}{c_1} \le \frac{C}{n^2} $$
with a constant $C$. Let $v_n$ be the continuous function on $\mathbb{R}$ with $v_n(\frac kn) = \sqrt n \, y_k$ that is linear between these points. Its derivative on such an interval is $n^{3/2} (y_{k+1} - y_k)$, so $\int |v_n'|^2 \, dx \le C$. By the inequality of Cauchy and Schwarz $|v_n(x) - v_n(x')| \le \sqrt{C |x - x'|}$. Also $v_n = 0$ outside $[-\frac1n, 1]$. By @thm:asc-arzela-ascoli a subsequence converges uniformly to a continuous function $u$, which is 0 outside $[0, 1]$. We choose it such that $n^2 \mu_n$ also tends to its lower limit. The step function $u_n(x) = \sqrt n \, y_k$ for $\frac kn \le x < \frac{k+1}{n}$ differs from $v_n$ by at most $\sqrt{C/n}$. So $u_n \to u$ uniformly too, and $\int |u|^2 \, dx = \lim \int |u_n|^2 \, dx = 1$.

*The Fourier transform.* For $\hat u_n(\xi) = \int u_n(x) e^{-2\pi i x\xi} \, dx$ we sum the integrals over the steps:
$$ \hat u_n(\xi) = \frac{1}{\sqrt n} \, p \big( e^{-2\pi i \xi/n} \big) \int_0^1 e^{-2\pi i t\xi/n} \, dt , \qquad |\hat u_n(\xi)|^2 \le \frac1n \big| p \big( e^{-2\pi i\xi/n} \big) \big|^2 . $$
We put $\theta = - \frac{2\pi\xi}{n}$ in the integral for $\mu_n$ and get
$$ n^2 \mu_n = n^2 \int g |p|^2 \, dm \ge \int_{-n/2}^{n/2} n^2 g \Big( - \frac{2\pi\xi}{n} \Big) \, |\hat u_n(\xi)|^2 \, d\xi . $$
For each fixed $\xi$ we have $n^2 g(- \frac{2\pi\xi}{n}) \to 4\pi^2 \kappa \, \xi^2$ and $\hat u_n(\xi) \to \hat u(\xi)$ along the subsequence. By Fatou's lemma (@thm:mct-fatou)
$$ \liminf_{n \to \infty} n^2 \mu_n \ge \kappa \int_{-\infty}^{\infty} 4\pi^2 \xi^2 \, |\hat u(\xi)|^2 \, d\xi . $$

*The inequality for $u$.* It remains to show that the integral on the right is at least $\pi^2$. Let $N \ge 1$ and $h = \frac1N$. Since $|2\pi\xi| \ge \frac1h |e^{2\pi i h\xi} - 1|$, and $u(x + h) - u(x)$ has the Fourier transform $(e^{2\pi i h\xi} - 1) \hat u(\xi)$, Plancherel's theorem (@thm:plch-plancherel) gives
$$ \int_{-\infty}^{\infty} 4\pi^2 \xi^2 \, |\hat u|^2 \, d\xi \ge \frac{1}{h^2} \int_{-\infty}^{\infty} |u(x + h) - u(x)|^2 \, dx = \frac{1}{h^2} \int_0^h \sum_{k \in \mathbb{Z}} \big| u(t + kh + h) - u(t + kh) \big|^2 \, dt . $$
For a fixed $t \in (0, h)$ only the $N$ numbers $u(t + kh)$ with $0 \le k < N$ can be different from 0. By the least eigenvalue of $T_N(s)$ the sum is at least $4 \sin^2 \frac{\pi}{2(N+1)} \sum_k |u(t + kh)|^2$. We integrate over $t$. The integral of the last sum is $\int |u|^2 \, dx = 1$, so the left side is at least $4N^2 \sin^2 \frac{\pi}{2(N+1)}$ for each $N$. For $N \to \infty$ this tends to $\pi^2$.

With part 3 the limit exists, and it is $\kappa \pi^2 = \frac{\pi^2}{2} |a''(\theta_0)|$. For $a = 2\cos\theta$ the limit is $\pi^2 = 9.8696$, and the program gives $n^2 \mu_n = 9.5466$, $9.7714$ and $9.8450$ for $n = 60$, $200$ and $800$. For $a = 2\cos\theta + \cos 2\theta$ we have $a''(0) = -6$. The limit is $3\pi^2 = 29.609$, and the numbers are 28.234, 29.190 and 29.504.
:::

::: solution exr:tplz-jump-power
1. For each integer $k$ we have $\beta - k \ne 0$, and
$$ a_k = \frac{e^{-i\pi\beta}}{2\pi} \int_0^{2\pi} e^{i(\beta - k)\theta} \, d\theta = \frac{e^{-i\pi\beta} \, (e^{2\pi i\beta} - 1)}{2\pi i (\beta - k)} = \frac{\sin \pi\beta}{\pi(\beta - k)} . $$

2. In the matrix of size $n + 1$ we subtract $\frac{x_n + y_n}{x_j + y_n}$ times the last row from row $j$, for each $j < n$. The new entry in column $k$ is
$$ \frac{1}{x_j + y_k} - \frac{x_n + y_n}{(x_j + y_n)(x_n + y_k)} = \frac{(x_n - x_j)(y_n - y_k)}{(x_j + y_k)(x_j + y_n)(x_n + y_k)} . $$
For $k = n$ it is 0. So the determinant is $\frac{1}{x_n + y_n}$ times the determinant of the first $n$ rows and columns. There the row $j$ has the common factor $\frac{x_n - x_j}{x_j + y_n}$, and the column $k$ has the common factor $\frac{y_n - y_k}{x_n + y_k}$. The rest is the matrix $\big( \frac{1}{x_j + y_k} \big)$ of size $n$.

3. By part 1 $a_{j-k} = \frac{\sin \pi\beta}{\pi} \cdot \frac{1}{(\beta - j) + k}$. We use part 2 with $x_j = \beta - j$ and $y_k = k$, and put $m = n - j$. Then $x_n - x_j = -m$, $y_n - y_j = m$, $x_n + y_j = \beta - m$, $x_j + y_n = \beta + m$ and $x_n + y_n = \beta$. So
$$ \frac{D_{n+1}(a)}{D_n(a)} = \frac{\sin \pi\beta}{\pi\beta} \prod_{m=1}^{n} \frac{-m^2}{\beta^2 - m^2} = \frac{\sin \pi\beta}{\pi\beta} \prod_{m=1}^{n} \Big( 1 - \frac{\beta^2}{m^2} \Big)^{-1} = \prod_{m=n+1}^{\infty} \Big( 1 - \frac{\beta^2}{m^2} \Big) . $$
The last step is the product for the sine (@thm:ent-sine-product). No factor is 0, because $\beta$ is not an integer. For large $n$ the logarithm of the quotient is
$$ - \beta^2 \sum_{m > n} \frac{1}{m^2} + O \Big( \sum_{m > n} \frac{1}{m^4} \Big) = - \frac{\beta^2}{n} + O \Big( \frac{1}{n^2} \Big) . $$
We add these numbers from a fixed index up to $n - 1$. The sum of the first terms is $- \beta^2 \log n$ plus a sequence that converges, and the sum of the errors converges. So $D_n(a) \, n^{\beta^2}$ is a constant $\ne 0$ times the exponential of a sequence that converges, and its limit is not 0.

4. The functions `Jump` and `Det` of the package give the first four numbers of each row. The last column is $n^{\beta^2} D_n$ for $n = 256$.

| $\beta$ | $D_4$ | $D_{16}$ | $D_{64}$ | $D_{256}$ | $256^{\beta^2} D_{256}$ |
| --- | --- | --- | --- | --- | --- |
| $\frac14$ | 0.82865 | 0.76009 | 0.69702 | 0.63917 | 0.90392 |
| $\frac12$ | 0.45565 | 0.32248 | 0.22804 | 0.16125 | 0.64500 |
| $\frac34$ | 0.13990 | 0.064222 | 0.029448 | 0.013502 | 0.30552 |
| $\frac i2$ | 2.03294 | 2.87073 | 4.05944 | 5.74088 | 1.43522 |

The slopes between $n = 64$ and $n = 128$ are $-0.062499$, $-0.249996$, $-0.562495$ and $0.249993$. The expected exponents $-\beta^2$ are $-0.0625$, $-0.25$, $-0.5625$ and $0.25$. For $\beta = \frac i2$ the function is $a = e^{-(\theta - \pi)/2}$. It is positive with a jump from $e^{-\pi/2}$ to $e^{\pi/2}$ at $\theta = 0$. So for a positive symbol with a jump the determinants grow when $G = 1$.
:::

::: solution exr:tplz-lean-tridiagonal
As in @prop:tplz-singular-example, the expansion along the first row and then along the first column gives $\det A_{n+2} = 2 \det A_{n+1} - \det A_n$. The induction runs over two consecutive values at the same time.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.Ring

open Matrix

/-- The matrix with 2 on the diagonal and -1 on the two neighboring diagonals. -/
def tri (n : ℕ) : Matrix (Fin n) (Fin n) ℤ := fun j k =>
  if j.val = k.val then 2 else if j.val = k.val + 1 ∨ k.val = j.val + 1 then -1 else 0

theorem tri_rec (n : ℕ) :
    (tri (n + 2)).det = 2 * (tri (n + 1)).det - (tri n).det := by
  rw [det_succ_row_zero, Fin.sum_univ_succ, Fin.sum_univ_succ, Finset.sum_eq_zero]
  · have h0 : (tri (n + 2)).submatrix Fin.succ (Fin.succAbove 0) = tri (n + 1) := by
      ext j k; simp [tri]
    have h1 : ((tri (n + 2)).submatrix Fin.succ (Fin.succAbove (Fin.succ 0))).det
        = -(tri n).det := by
      rw [det_succ_column_zero, Fin.sum_univ_succ, Finset.sum_eq_zero]
      · have h2 : ((tri (n + 2)).submatrix Fin.succ (Fin.succAbove (Fin.succ 0))).submatrix
            (Fin.succAbove 0) Fin.succ = tri n := by
          ext j k; simp [tri, Fin.succAbove]
        rw [h2]; simp [tri]
      · intro j _
        simp [tri]
    rw [h0, h1]
    simp [tri]
    ring
  · intro k _
    simp [tri]

theorem tri_det (n : ℕ) : (tri n).det = n + 1 ∧ (tri (n + 1)).det = n + 2 := by
  induction n with
  | zero => simp [tri]
  | succ n ih =>
    refine ⟨by rw [ih.2]; push_cast; ring, ?_⟩
    rw [tri_rec, ih.1, ih.2]; push_cast; ring

theorem det_tri (n : ℕ) : (tri n).det = n + 1 := (tri_det n).1
```
:::
