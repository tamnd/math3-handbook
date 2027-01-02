---
title: Jensen's inequality for operators
---

For a convex function of a real variable, Jensen's inequality $f(\sum_i s_ix_i) \le \sum_i s_if(x_i)$ holds with weights $s_i \ge 0$ of sum $1$ (@prop:jensen-finite). For operator convex functions the weights can be matrices $A_i$ with $\sum_i A_i^*A_i = I$. This section proves that inequality and uses it to tie monotonicity to concavity. On $(0, \infty)$, a positive function is operator monotone if and only if it is operator concave.

## The operator Jensen inequality

::: theorem thm:mmon-jensen (Operator Jensen inequality) {lean="none: Mathlib has Jensen's inequality for real convex functions, but not its operator form"}
Let $J$ be an interval and $f : J \to \mathbb{R}$. The following are equivalent.

1. The function $f$ is operator convex on $J$.
2. For every $n$ and all $A, B \in H_n(J)$, $f\bigl(\tfrac12(A + B)\bigr) \preceq \tfrac12\bigl(f(A) + f(B)\bigr)$.
3. For all $n$ and $m$, all $X_1, \dots, X_m \in H_n(J)$ and all $A_1, \dots, A_m \in M_n$ with $\sum_{i = 1}^m A_i^*A_i = I$,
$$ f\Bigl(\sum_{i = 1}^m A_i^*X_iA_i\Bigr) \preceq \sum_{i = 1}^m A_i^*f(X_i)A_i . $$ {#eq:mmon-jensen}
:::

::: proof
Part 1 gives part 2 with $s = \tfrac12$.

Let part 2 hold, and let $X_i$ and $A_i$ be as in part 3. By @prop:usim-complete-isometry there is a unitary $U \in M_{mn}$ whose first block column is $(A_1, \dots, A_m)$. Put $X = \operatorname{diag}(X_1, \dots, X_m)$, a matrix in $H_{mn}(J)$, and $W = U^*XU$. Then $W \in H_{mn}(J)$, and its upper left block of size $n$ is
$$ W_{11} = \sum_{i = 1}^m A_i^*X_iA_i . $$
Let $D = I_n \oplus (-I_{(m - 1)n})$. It is unitary and Hermitian, so $DWD \in H_{mn}(J)$. Write $W$ in blocks with the first block of size $n$. Then $DWD$ has the same diagonal blocks as $W$, and the off-diagonal blocks change sign. So $\tfrac12(W + DWD) = W_{11} \oplus W_{22}$. This matrix lies in $H_{mn}(J)$ by convexity, so both $W_{11}$ and $W_{22}$ have all eigenvalues in $J$. Part 2 in size $mn$ gives
$$ f(W_{11}) \oplus f(W_{22}) \preceq \tfrac12\bigl(f(W) + f(DWD)\bigr) = \tfrac12\bigl(f(W) + Df(W)D\bigr) . $$
The upper left block of $Df(W)D$ equals that of $f(W)$. Also $f(W) = U^*f(X)U$, and $f(X) = \operatorname{diag}(f(X_1), \dots, f(X_m))$. So the upper left block of the right side is $\sum_i A_i^*f(X_i)A_i$. We cut out the upper left blocks with part 1 of @prop:psdm-order-rules and obtain @eq:mmon-jensen.

Let part 3 hold, and let $A, B \in H_n(J)$ and $0 \le s \le 1$. Take $m = 2$, $X_1 = A$, $X_2 = B$, $A_1 = \sqrt{1 - s}\,I$ and $A_2 = \sqrt s\,I$. Then $\sum_i A_i^*A_i = I$, and @eq:mmon-jensen is @eq:mmon-convex.
:::

We call @eq:mmon-jensen the **operator Jensen inequality**. So the weight $\tfrac12$ in all sizes is enough, with no hypothesis of continuity. The proof needs the sizes $mn$ for the sizes $n$. For a fixed size, convexity with the weight $\tfrac12$ and continuity give convexity with all weights, as for functions of a real variable.

The case $m = 2$ with $X_2 = 0$ gives an inequality of F. Hansen and G. K. Pedersen for contractions.

::: corollary cor:mmon-contraction (Hansen and Pedersen) {lean="none: Mathlib has no operator Jensen inequality"}
Let $J$ be an interval with $0 \in J$, and let $f$ be operator convex on $J$ with $f(0) \le 0$. Then $f(K^*XK) \preceq K^*f(X)K$ for every $X \in H_n(J)$ and every $K \in M_n$ with $\lVert K \rVert \le 1$.
:::

::: proof
By part 6 of @lem:psdm-basics, $K^*K \preceq I$. Put $L = (I - K^*K)^{1/2}$. Part 3 of @thm:mmon-jensen with $A_1 = K$, $A_2 = L$, $X_1 = X$ and $X_2 = 0$ gives
$$ f(K^*XK) = f(K^*XK + L0L) \preceq K^*f(X)K + f(0)L^2 \preceq K^*f(X)K . $$
:::

## Monotone functions are concave

On $(0, \infty)$ the two classes meet. The first part of the next theorem is due to Hansen [@hansen2013, Theorem 2.1 and Corollary 2.2], and the second part follows the proof of his Theorem 2.3.

::: theorem thm:mmon-concave (Monotone and concave functions on the half line) {lean="none: Mathlib proves both properties for the powers and the logarithm, but not this equivalence"}
Let $f : (0, \infty) \to \mathbb{R}$.

1. If $f$ is operator monotone on $(0, \infty)$, then $f$ is continuous and operator concave on $(0, \infty)$.
2. If $f$ is operator concave on $(0, \infty)$ and $f(t) \ge 0$ for all $t$, then $f$ is operator monotone on $(0, \infty)$.

So a function $f : (0, \infty) \to [0, \infty)$ is operator monotone if and only if it is operator concave.
:::

::: proof
Part 1. Step 1: a block inequality. Let $A, B \in M_n$ be positive definite, and put $m = \tfrac12(A + B)$ and $D = \tfrac12(A - B)$. By @prop:usim-complete-isometry the unitary $Q = \tfrac{1}{\sqrt 2}\begin{pmatrix} I & I \\ I & -I \end{pmatrix}$ gives
$$ T = Q^*\begin{pmatrix} A & 0 \\ 0 & B \end{pmatrix}Q = \begin{pmatrix} m & D \\ D & m \end{pmatrix} . $$
Let $\varepsilon > 0$ and choose $c \ge \lambda_1(m) + \lVert D \rVert^2/\varepsilon$. Then
$$ \begin{pmatrix} m + \varepsilon I & 0 \\ 0 & cI \end{pmatrix} - T = \begin{pmatrix} \varepsilon I & -D \\ -D & cI - m \end{pmatrix} . $$
The Schur complement of the corner $\varepsilon I$ is $cI - m - D^2/\varepsilon$, and it is positive semidefinite, since $D^2 \preceq \lVert D \rVert^2I$ and $m \preceq \lambda_1(m)I$ (@prop:psdm-cone). By part 1 of @thm:psdm-block, $T \preceq (m + \varepsilon I) \oplus cI$. All these matrices are positive definite, and $f$ is monotone of order $2n$. So
$$ Q^*\begin{pmatrix} f(A) & 0 \\ 0 & f(B) \end{pmatrix}Q = f(T) \preceq f(m + \varepsilon I) \oplus f(c)I . $$
The upper left block of the left side is $\tfrac12(f(A) + f(B))$. Cutting out the upper left blocks gives
$$ \tfrac12\bigl(f(A) + f(B)\bigr) \preceq f\bigl(\tfrac12(A + B) + \varepsilon I\bigr) \qquad (\varepsilon > 0) . $$ {#eq:mmon-almost-concave}

Step 2: continuity. The function $f$ is nondecreasing, so it has one-sided limits $f(x-) \le f(x) \le f(x+)$ at each $x > 0$. Let $0 < \delta < x/2$ and apply @eq:mmon-almost-concave with $n = 1$ to $a = x - 2\delta$, $b = x + \delta$ and $\varepsilon = \delta/4$. Then $\tfrac12(a + b) + \varepsilon = x - \delta/4$, so
$$ \tfrac12\bigl(f(x - 2\delta) + f(x + \delta)\bigr) \le f(x - \delta/4) \le f(x-) . $$
As $\delta \to 0$ the left side tends to $\tfrac12(f(x-) + f(x+))$. So $f(x+) \le f(x-)$, and $f$ is continuous at $x$.

Step 3: concavity. Let $\varepsilon \to 0$ in @eq:mmon-almost-concave. The eigenvalues of $f(m + \varepsilon I)$ are $f(\lambda_i(m) + \varepsilon)$, with fixed eigenvectors, so $f(m + \varepsilon I) \to f(m)$ by Step 2. Limits keep the order, so $\tfrac12(f(A) + f(B)) \preceq f(\tfrac12(A + B))$ for all $n$ and all positive definite $A$ and $B$. This is part 2 of @thm:mmon-jensen for $-f$. So $-f$ is operator convex.

Part 2. Let $0 \prec A \preceq B$ and $0 < s < 1$. Put $C = (B - sA)/(1 - s)$. It is positive definite, since $B - sA = (B - A) + (1 - s)A$ and $A \succ 0$. Also $B = sA + (1 - s)C$. Concavity with the weight $s$ and $f(C) \succeq 0$ give
$$ f(B) \succeq sf(A) + (1 - s)f(C) \succeq sf(A) . $$
Let $s \to 1$. Limits keep the order, so $f(B) \succeq f(A)$. This part uses no continuity of $f$.
:::

Part 2 needs $f \ge 0$: the function $-t$ is operator concave but not monotone. Part 1 needs the interval $(0, \infty)$, or at least an interval that is unbounded on the right. The tangent of @ex:mmon-loewner-examples is operator monotone on $(-\pi/2, \pi/2)$ but convex on $(0, \pi/2)$. The proof breaks at the choice of $c$, which must be large.

## A quotient that reverses the order

::: proposition prop:mmon-transpose (The functions $f(t)/t$ and $t/f(t)$) {lean="none: Mathlib has no operator monotone functions as a class"}
Let $f : (0, \infty) \to (0, \infty)$ be operator monotone, and put $g(t) = f(t)/t$.

1. If $0 \prec A \preceq B$, then $g(B) \preceq g(A)$.
2. The function $t/f(t)$ is operator monotone on $(0, \infty)$.
:::

::: proof
Part 1. Let $0 \prec A \preceq B$ and put $K = B^{-1/2}A^{1/2}$. Then $K^*BK = A$, and
$$ K^*K = A^{1/2}B^{-1}A^{1/2} \preceq A^{1/2}A^{-1}A^{1/2} = I $$
by @prop:psdm-order-rules. Put $L = (I - K^*K)^{1/2}$ and let $\delta > 0$. By @thm:mmon-concave, $-f$ is operator convex on $(0, \infty)$. Part 3 of @thm:mmon-jensen for $-f$, with $A_1 = K$, $A_2 = L$, $X_1 = B$ and $X_2 = \delta I$, gives
$$ f(A + \delta L^2) = f(K^*BK + L(\delta I)L) \succeq K^*f(B)K + f(\delta)L^2 \succeq K^*f(B)K . $$
Since $L^2 \preceq I$, monotonicity gives $f(A + \delta L^2) \preceq f(A + \delta I)$. So $f(A + \delta I) \succeq K^*f(B)K$ for every $\delta > 0$. As $\delta \to 0$, $f(A + \delta I) \to f(A)$, since $f$ is continuous by @thm:mmon-concave. So
$$ f(A) \succeq A^{1/2}B^{-1/2}f(B)B^{-1/2}A^{1/2} . $$
Multiply by $A^{-1/2}$ on both sides (part 1 of @prop:psdm-order-rules). The matrix $f(A)$ commutes with $A^{-1/2}$, so $A^{-1/2}f(A)A^{-1/2} = g(A)$, and in the same way for $B$. Thus $g(A) \succeq g(B)$.

Part 2. The matrices $g(A)$ and $g(B)$ are positive definite, since $f > 0$. By part 1 and part 2 of @prop:psdm-order-rules, $g(A)^{-1} \preceq g(B)^{-1}$. The function $1/g(t) = t/f(t)$ is thus operator monotone.
:::

::: example ex:mmon-transpose-examples (Pairs of functions)
The function $f(t) = 1 + t$ gives $t/(1 + t)$, which is @ex:psdm-t-over-1-plus-t again. The function $f(t) = t^r$ with $0 \le r \le 1$ gives $t^{1 - r}$. The function $f(t) = 2t/(1 + t)$ gives $(1 + t)/2$, which is affine. Part 1 says that $f(t)/t$ reverses the order. For $f(t) = \sqrt t$ this is the function $t^{-1/2}$.
:::

## The function $t \log t$

::: example ex:mmon-tlogt (The functions $\log t$ and $t\log t$)
For $t > 0$ and $R > 0$,
$$ \int_0^R \Bigl(\frac{1}{1 + s} - \frac{1}{t + s}\Bigr) ds = \log(1 + R) - \log(t + R) + \log t , $$
and $\log(1 + R) - \log(t + R) = \log\frac{1 + R}{t + R} \to 0$ as $R \to \infty$. So
$$ \log t = \int_0^\infty \Bigl(\frac{1}{1 + s} - \frac{1}{t + s}\Bigr) ds , \qquad t\log t = \int_0^\infty \Bigl(\frac{t}{1 + s} - 1 + \frac{s}{t + s}\Bigr) ds , $$ {#eq:mmon-log-integral}
where the second formula follows from the first with $t/(t + s) = 1 - s/(t + s)$. For fixed $s \ge 0$ the function $t/(1 + s) - 1$ is affine, and $s/(t + s)$ is operator convex on $(0, \infty)$ by part 5 of @prop:mmon-examples and part 4 of @lem:mmon-rules. Each integrand is continuous in $s$. By @lem:mmon-integral, the function $t\log t$ is operator convex on $(0, \infty)$. @exr:mmon-log-integral uses the first formula in the same way for $\log t$.
:::

The function $t \log t$ enters the entropy $S(A) = -\operatorname{tr} A\log A$ of @sec:shor-trace-functions. Its operator convexity is a stronger fact than the convexity of $\operatorname{tr} A\log A$.

::: check chk:mmon-jensen
1. Write @eq:mmon-jensen for $f(t) = t^2$, $m = 2$, $A_1 = (\cos\theta)I$ and $A_2 = (\sin\theta)I$.
2. Show that $f(t) = -t$ is operator concave on $(0, \infty)$, but not operator monotone. Which hypothesis of part 2 of @thm:mmon-concave fails?
3. Apply part 2 of @prop:mmon-transpose to $f(t) = t/(1 + t)$. Which function do you get?
:::
