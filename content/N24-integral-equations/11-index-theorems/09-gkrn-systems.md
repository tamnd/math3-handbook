---
title: Systems and jumps
---

This section extends the index theorem in two directions. The symbol can have matrices as its values, and it can have jumps. For matrices the determinant takes the place of the symbol, but Coburn's lemma is lost. For jumps the curve must be closed by segments.

## Matrix symbols

::: definition def:gkrn-matrix-symbol (Matrix symbol) {lean="none: the library has no Hardy space of the circle"}
Let $H^2_N$ be the space of columns $f = (f_1, \dots, f_N)$ with $f_j \in H^2$ and $\lVert f \rVert^2 = \sum_j \lVert f_j \rVert_2^2$. A **matrix symbol** is a continuous function $a$ on $\mathbb{T}$ whose values are complex $N \times N$ matrices. The operator
$$ T(a) : H^2_N \to H^2_N , \qquad T(a) f = P(af) , $$ {#eq:gkrn-matrix-toeplitz}
applies $P$ to each entry of the column $af$.
:::

So $T(a)$ is an $N \times N$ matrix of operators with the entries $T(a_{ij})$. The equation $T(a) f = g$ is a system of $N$ equations. If $\sup_z \lVert a(z) \rVert$ is small, so is $\lVert T(a) \rVert$, because $\lVert T(a) f \rVert \le \lVert af \rVert \le \sup_z \lVert a(z) \rVert \, \lVert f \rVert$. For a constant invertible matrix $c$ the operator $T(c)$ multiplies by $c$. It is invertible, and $T(cb) = T(c) T(b)$ for each matrix symbol $b$.

::: theorem thm:gkrn-matrix (Index for matrix symbols) {lean="none: rests on thm:gkrn-gohberg-krein"}
Let $a$ be a matrix symbol of size $N$, and let $K$ be a compact operator on $H^2_N$. Then $T(a) + K$ is a Fredholm operator if and only if $\det a(z) \ne 0$ for all $z \in \mathbb{T}$. In this case
$$ \operatorname{ind}(T(a) + K) = -\operatorname{wind} \det a . $$ {#eq:gkrn-matrix-index}
:::

The proof of the first statement is the one for $N = 1$ with small changes. The formula for the index needs a new idea, because a matrix is not a power of $z$ times an exponential. The plan has four lines.

- A path of invertible matrix symbols changes neither the index nor the winding number of the determinant.
- The first column of $a$ is a closed curve in $\mathbb{C}^N$ that does not meet 0. For $N \ge 2$ there is room to turn it into a constant direction (@fig:gkrn-column). The other columns turn with it.
- Then the symbol has block form with a number and a block $a''$ of size $N - 1$, and the rest of the first row is removed by a path.
- Induction on $N$ ends at size 1, where the theorem is known.

::: figure fig:gkrn-column {fig=n24-gkrn-column width=0.62}
The directions of the first column of a symbol of size 2. The columns are $(\varrho z, \varepsilon)$ with $\varrho^2 + \varepsilon^2 = 1$, and $\varepsilon$ is real. So the directions lie on a sphere in the space of $(x, y, \varepsilon)$ with $z = x + iy$. The first curve is close to the equator. The curves move over the sphere to the pole, and the last one is a point. In the plane the curve $z$ cannot shrink to a point without crossing 0.
:::

::: proof (Proof of @thm:gkrn-matrix)
By @thm:fred-index-stable we may assume $K = 0$.

*Step 1. The determinant has no zero: Fredholm operator.* Let $c(z) = a(z)^{-1}$. By Cramer's rule it is continuous. The operator $T(c) T(a) - I$ has the entries
$$ \sum_{k=1}^N \big( T(c_{ik}) T(a_{kj}) - T(c_{ik} a_{kj}) \big) , $$
because $\sum_k c_{ik} a_{kj}$ is the constant 1 or 0. Each term is compact by @prop:gkrn-semicommutator. A matrix of compact operators is compact. The same holds for $T(a) T(c) - I$. So $T(a)$ is a Fredholm operator by @thm:gkrn-atkinson.

*Step 2. Fredholm operator: the determinant has no zero.* Let $B T(a) = I + L$ with a compact operator $L$. Let $v \in \mathbb{C}^N$, and let $q$ be a trigonometric polynomial with values in $\mathbb{C}$. Let $q_n = z^n q \, v$, a column of functions. As in @lem:gkrn-translates, $q_n$ tends weakly to 0, and $\lVert T(a) q_n \rVert \to \lVert q \, av \rVert$, since the proof applies to each entry. So $\lVert q \rVert_2 \, |v| \le \lVert B \rVert \, \lVert q \, av \rVert$. The number $\lVert q \, av \rVert$ is the $L^2$ norm of the function $q \cdot |av|$ with the continuous factor $|a(z)v|$. By part 2 of @lem:tplz-multiplication $|a(z) v| \ge \lVert B \rVert^{-1} |v|$ for all $z$ and all $v$. So $a(z)$ is injective, and $\det a(z) \ne 0$.

*Step 3. Paths.* Let $a_s(z)$ be a continuous function of $(s, z) \in [0, 1] \times \mathbb{T}$, whose values are invertible matrices. Then $s \mapsto T(a_s)$ is continuous in norm, since $a_s$ is uniformly continuous. By Step 1 and part 3 of @cor:gkrn-calkin the index of $T(a_s)$ does not depend on $s$. The number $\operatorname{wind} \det a_s$ does not depend on $s$ either (@prop:rhpr-index, part 3). So if @eq:gkrn-matrix-index holds for one symbol of a path, it holds for all of them. If $c$ is a constant invertible matrix, it holds for $a$ exactly when it holds for $ca$: the index is the same because $T(c)$ is invertible, and $\det(ca)$ is a constant times $\det a$.

*Step 4. Start of the induction.* For $N = 1$ the formula is @thm:gkrn-gohberg-krein. Let $N \ge 2$, and let the formula hold for size $N - 1$. Let $a$ be a matrix symbol of size $N$ with $\det a \ne 0$ on $\mathbb{T}$. The numbers $\lVert a(z)^{-1} \rVert$ are bounded, say by $M$. By @thm:fejr-fejer there is a matrix $p$ of trigonometric polynomials with $\lVert p(z) - a(z) \rVert < \frac1M$ for all $z$. The matrices $a + s(p - a) = a \, \big( I + s a^{-1}(p - a) \big)$ are invertible for $0 \le s \le 1$ by the Neumann series (@prop:cmap-neumann). So we may replace $a$ by $p$, and we assume that the entries of $a$ are smooth functions of $\theta$.

*Step 5. A missed direction.* Let $u(z)$ be the first column of $a(z)$. It is never 0, and $\hat u = \frac{u}{|u|}$ is a smooth closed curve on the unit sphere of $\mathbb{C}^N = \mathbb{R}^{2N}$. We show that $\hat u$ does not meet each point of the sphere. If it did, the map $(r, \theta) \mapsto r \, \hat u(e^{i\theta})$ would send the rectangle $[0, 1] \times [0, 2\pi]$ onto the closed unit ball of $\mathbb{R}^{2N}$. This map satisfies a Lipschitz condition with some constant $\Lambda$. Divide the rectangle into $m^2$ equal parts of a diameter at most $\frac{7}{m}$. The image of each part lies in a ball of the radius $\frac{7\Lambda}{m}$. The volumes of these balls have the sum $m^2 \cdot C \big( \frac{7\Lambda}{m} \big)^{2N}$, which tends to 0 for $m \to \infty$ because $2N \ge 4$. But the unit ball has a positive volume. So there is a unit vector $w$ such that $\hat u(z) \ne -w$ for all $z$.

*Step 6. Turning the column.* For $0 \le s \le 1$ let
$$ \hat u_s(z) = \frac{(1 - s) \, \hat u(z) + s w}{\big| (1 - s) \, \hat u(z) + s w \big|} . $$ {#eq:gkrn-turn}
The denominator is not 0. Otherwise $(1 - s) \hat u(z) = -sw$, the norms give $1 - s = s$, and $\hat u(z) = -w$. So $\hat u_s(z)$ is continuous in $(s, z)$ and has the norm 1, with $\hat u_0 = \hat u$ and $\hat u_1 = w$. By uniform continuity there is a partition $0 = s_0 < s_1 < \dots < s_l = 1$ such that $|\hat u_s(z) - \hat u_{s_j}(z)| < 1$ for all $z$ and all $s \in [s_j, s_{j+1}]$. We start with $g_0(z) = I$ and define matrices for $s \in [s_j, s_{j+1}]$ one interval after the other by
$$ g_s(z) = \Big( I + \big( \hat u_s(z) - \hat u_{s_j}(z) \big) \, \hat u_{s_j}(z)^* \Big) \, g_{s_j}(z) . $$ {#eq:gkrn-turning-matrix}
Here $x y^*$ is the matrix of $v \mapsto x \, (y^* v)$, with the norm $|x| \, |y|$. So the matrix in the large parentheses is invertible by the Neumann series. It sends $\hat u_{s_j}$ to $\hat u_s$, because $\hat u_{s_j}^* \hat u_{s_j} = 1$. So $g_s(z)$ is continuous in $(s, z)$ and invertible, and $g_s(z) \, \hat u(z) = \hat u_s(z)$. The symbols $g_s a$ are a path as in Step 3. At its end the first column of $g_1 a$ is $|u(z)| \, w$.

*Step 7. One size less.* Choose a constant invertible matrix $c$ with $cw = e_1 = (1, 0, \dots, 0)$. Then
$$ c \, g_1 \, a = \begin{pmatrix} |u| & r \\ 0 & a'' \end{pmatrix} $$ {#eq:gkrn-block}
with a row $r$ and a matrix symbol $a''$ of size $N - 1$. The determinant is $|u| \det a''$, so $\det a'' \ne 0$ on $\mathbb{T}$. Replace $|u|$ by $|u|^{1-s}$ and $r$ by $(1 - s) r$ for $0 \le s \le 1$. The determinant $|u|^{1-s} \det a''$ is never 0. This path ends at the symbol with the blocks 1 and $a''$ on the diagonal. For this symbol the operator is the identity on the first entry and $T(a'')$ on the others. So its index is $\operatorname{ind} T(a'') = -\operatorname{wind} \det a''$, by the assumption of the induction. The determinant of the whole symbol is $\det a''$. So the formula holds at the end of the path, and by Step 3 it holds for $a$.
:::

The proof works because $2N \ge 4$. In $\mathbb{C} = \mathbb{R}^2$ a closed curve around 0 cannot be moved to a point without crossing 0, and the winding number measures this. In $\mathbb{C}^N$ with $N \ge 2$ there is enough space. All the information about the turns is then in the determinant.

::: example ex:gkrn-matrix-null (Index 0 with a null vector)
Let $\varepsilon \in \mathbb{C}$ and
$$ a(z) = \begin{pmatrix} z^{-1} & 0 \\ \varepsilon & z \end{pmatrix} . $$ {#eq:gkrn-matrix-example}
Then $\det a = 1$, and the index is 0 for each $\varepsilon$. The equation $T(a) f = 0$ says $T(z^{-1}) f_1 = 0$ and $\varepsilon f_1 + z f_2 = 0$. The first part gives a constant $f_1$. The second part at the point 0 gives $\varepsilon f_1 = 0$.

*For $\varepsilon = 0$* the column $(1, 0)$ is a null vector. The range consists of all $(g_1, g_2)$ with $g_2(0) = 0$, so there is one condition.

*For $\varepsilon \ne 0$* we get $f_1 = 0$ and $f_2 = 0$. Then $T(a)$ is injective with the index 0, so it is invertible.

The function `BlockNullity` of `examples/N24/index` finds the same dimensions: 1 null vector for $T(a)$ and 1 for its adjoint operator for $\varepsilon = 0$, and 0 and 0 for $\varepsilon = 0.1$ and $\varepsilon = 1$.
:::

So Coburn's lemma is false for matrices, and the index does not decide if $T(a)$ is invertible. The inverse of the matrix in @eq:gkrn-matrix-example is the coefficient $G$ of @ex:rhpr-partial-indices with $-\varepsilon$ in place of $\varepsilon$. The null vectors $f$ of $T(a)$ are the inside parts of the solutions of $\Phi^+ = G \Phi^-$ with $\Phi(\infty) = 0$, because $af$ has only negative powers. The index is the sum of the two partial indices, and it is stable. The partial indices give the dimensions, and they jump at $\varepsilon = 0$. The matrix symbols of systems of singular equations and of Wiener-Hopf equations on the half-line have the same properties, by the steps of @thm:gkrn-noether and @thm:gkrn-half-line.

::: pitfall pit:gkrn-determinant (Test the determinant and not the entries)
The condition is about $\det a$. Consider the two constant symbols
$$ \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} . $$
The first one has two entries that are 0, and $T(a)$ is invertible. The second one has no entry 0, but the determinant is 0, and the null space of $T(a)$ has infinite dimension.
:::

## Symbols with jumps

Let $a$ be continuous except at finitely many points, with limits from both sides at these points. The curve $a(\mathbb{T})$ is then broken. We close it with segments. At each jump $\tau$ add the segment from the limit $a(\tau - 0)$ before the jump to the limit $a(\tau + 0)$ after it. This gives a closed curve $a^{\#}$. The next theorem goes back to Harold Widom in 1960 and to Israel Gohberg and Nahum Krupnik in 1968 [@widom1960; @gohbergkrupnik2010]. We state it without a proof. The survey [@karlovychshargorodsky2026] sketches one, for all spaces $H^p$ with $1 < p < \infty$.

::: theorem thm:gkrn-jumps (Widom, Gohberg and Krupnik) {lean="none: the library has no Toeplitz operators on the Hardy space, and this handbook states the theorem without a proof"}
Let $a$ be continuous on $\mathbb{T}$ except at finitely many points, with finite limits from both sides at each of them. Then $T(a)$ is a Fredholm operator on $H^2$ if and only if the closed curve $a^{\#}$ does not contain 0. In this case $\operatorname{ind} T(a)$ is minus the winding number of $a^{\#}$ around 0.
:::

For the family with one jump in the next example we can prove everything with the tools of this volume.

::: example ex:gkrn-jump (One jump)
For $0 \le \beta < \frac32$ let $a_\beta(e^{i\theta}) = e^{i\beta\theta}$ for $0 < \theta < 2\pi$. At $z = 1$ the symbol jumps from $e^{2\pi i \beta}$ to 1.

*Small $\beta$.* For $0 \le \beta < \frac12$ the values lie on an arc of the unit circle that is shorter than a half circle. So 0 is not in the convex hull of the arc, and $T(a_\beta)$ is invertible by @thm:tplz-hartman-wintner. The index is 0.

*Large $\beta$.* For $\frac12 < \beta < \frac32$ we write $a_\beta = a_{\beta - 1} \cdot z$. The values of $a_{\beta-1}$ again lie on an arc shorter than a half circle, and $T(a_{\beta - 1})$ is invertible by the same argument. By @prop:tplz-product $T(a_\beta) = T(a_{\beta-1}) \, T(z)$, because $z \in H^\infty$. So the index is $-1$.

*The case $\beta = \frac12$.* The symbol $e^{i\theta/2}$ runs over the upper half circle from 1 to $-1$, and then it jumps back to 1. We have $\lVert T(a_\beta) - T(a_{1/2}) \rVert \le \sup_\theta |e^{i\beta\theta} - e^{i\theta/2}| \le 2\pi |\beta - \frac12|$. So near $T(a_{1/2})$ there are Fredholm operators of index 0 and of index $-1$, as near as we like. By @prop:fred-open $T(a_{1/2})$ is not a Fredholm operator, although the symbol has no zero and $|a_{1/2}| = 1$.

The theorem says the same. The segment from $e^{2\pi i\beta}$ to 1 closes the arc (@fig:gkrn-jump). For $\beta < \frac12$ the closed curve does not go around 0. For $\beta = \frac12$ the segment from $-1$ to 1 contains 0, and for $\beta > \frac12$ the curve goes around 0 once. The function `Jump` of `examples/N24/index` finds the winding numbers 0 for $\beta = 0.35$ and $0.45$, and 1 for $\beta = 0.55$, $0.65$ and $1.4$.
:::

::: figure fig:gkrn-jump {fig=n24-gkrn-jump width=0.95}
The curves of $a_\beta(e^{i\theta}) = e^{i\beta\theta}$ with the segment that closes them, for $\beta = 0.35$, $0.5$ and $0.65$. On the left 0 is outside the closed curve, and the index is 0. In the middle 0 is on the segment, and $T(a)$ is not a Fredholm operator. On the right the curve goes around 0, and the index is $-1$.
:::

The segment is a fact about the space $H^2$. On the sequence spaces $\ell^p$ with $p \ne 2$ circular arcs take the place of the segments, and their shape depends on $p$ [@rochsilbermann2012]. So for symbols with jumps the index can depend on $p$. For a symbol with an absolutely convergent Fourier series this does not happen. Its operator is bounded on each $\ell^p$, and its curve has no gap to close.

::: check chk:gkrn-systems
1. Find the index of $T(a)$ for the matrix symbol $a$ with the diagonal entries $z^2$ and $z^{-1}$ and the entry 1 in the first row and second column.
2. Let $a = 1$ on the upper half circle and $a = i$ on the lower half circle. Is $T(a)$ a Fredholm operator? What is its index?
3. Where does Step 5 of the proof fail for $N = 1$?
:::
