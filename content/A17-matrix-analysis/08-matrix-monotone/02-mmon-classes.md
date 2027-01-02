---
title: Matrix monotone and matrix convex functions
---

This section defines the classes of functions of the chapter and proves the rules that produce new members from old ones. Then it collects the first examples. Throughout, $J$ is an interval of real numbers with more than one point. We write $H_n(J)$ for the set of the matrices in $H_n$ with all eigenvalues in $J$. In @sec:shor-trace-functions this set is $H_n(I)$, but here $I$ is the identity matrix.

## The definitions

For a function $f : J \to \mathbb{R}$ and $A \in H_n(J)$, the matrix $f(A)$ is Hermitian with the eigenvalues $f(\lambda_i(A))$, in some order, and it commutes with $A$. If $A$ is diagonal, then $f(A)$ is diagonal with the entries $f(a_{ii})$. If $U$ is unitary, then $f(UAU^*) = Uf(A)U^*$.

The set $H_n(J)$ is convex, as in part 2 of @thm:shor-trace-convex. Here is a direct proof, since we use this fact often. Let $C = (1 - s)A + sB$ with $A, B \in H_n(J)$ and $0 \le s \le 1$, and let $x$ be a unit eigenvector of $C$ for an eigenvalue $\mu$. Then $\mu = x^*Cx = (1 - s)x^*Ax + s\,x^*Bx$. By @lem:wmin-rayleigh the number $x^*Ax$ lies between $\lambda_n(A)$ and $\lambda_1(A)$, so it lies in $J$, and so does $x^*Bx$. Then $\mu$ lies in $J$, since $J$ is an interval. The same argument shows that the diagonal entries of a matrix in $H_n(J)$ lie in $J$.

::: definition def:mmon-classes (Monotone and convex functions of matrices) {lean="none: Mathlib states the monotonicity and the concavity of particular functions through the continuous functional calculus, but it has no name for these classes"}
Let $f : J \to \mathbb{R}$ and $n \ge 1$.

1. The function $f$ is monotone of order $n$ on $J$ if $f(A) \preceq f(B)$ for all $A, B \in H_n(J)$ with $A \preceq B$.
2. The function $f$ is convex of order $n$ on $J$ if
$$ f\bigl((1 - s)A + sB\bigr) \preceq (1 - s)f(A) + sf(B) $$ {#eq:mmon-convex}
for all $A, B \in H_n(J)$ and all $s \in [0, 1]$. It is concave of order $n$ if $-f$ is convex of order $n$.
3. The function $f$ is operator monotone on $J$ if it is monotone of order $n$ for every $n \ge 1$. It is an **operator convex function** on $J$ if it is convex of order $n$ for every $n \ge 1$, and it is operator concave if $-f$ is operator convex.
:::

Monotone of order $1$ means nondecreasing, and convex of order $1$ means convex. Operator monotone functions on $(0, \infty)$ are also called matrix monotone, and the literature writes $n$-monotone for monotone of order $n$. If $-f$ is operator monotone, we say that $f$ reverses the order.

## Rules

::: lemma lem:mmon-rules (Rules for the classes) {lean="none: Mathlib has no name for these classes of functions"}
Let $n \ge 1$. Each statement holds for the functions monotone of order $n$, and also for the functions convex of order $n$.

1. If $f$ and $g$ lie in the class on $J$ and $a, b \ge 0$, then $af + bg$ lies in it. Every constant function lies in it.
2. If $f_k$ lie in the class on $J$ and $f_k(t) \to f(t)$ for each $t \in J$, then $f$ lies in it.
3. If $f$ lies in the class of order $n$ on $J$, then it lies in the class of order $m$ for each $m \le n$.
4. Let $\varphi(t) = at + b$ with $a \ne 0$, and let $J'$ be the interval with $\varphi(J') = J$. If $f$ is convex of order $n$ on $J$, then so is $f \circ \varphi$ on $J'$. If $f$ is monotone of order $n$ on $J$ and $a > 0$, then so is $f \circ \varphi$, and if $a < 0$, then $-f \circ \varphi$ is monotone of order $n$.
5. Let $f : J \to J'$ be monotone of order $n$ on $J$, and let $g$ be monotone of order $n$ on the interval $J'$. Then $g \circ f$ is monotone of order $n$ on $J$.

Every function $a + bt$ with $b \ge 0$ is operator monotone on $\mathbb{R}$, and every function $a + bt$ is operator convex on $\mathbb{R}$.
:::

::: proof
Part 1. If $A \preceq B$, then $f(A) \preceq f(B)$ and $g(A) \preceq g(B)$, and the cone rules of @prop:psdm-cone give $af(A) + bg(A) \preceq af(B) + bg(B)$. The matrix of $af + bg$ at $A$ is $af(A) + bg(A)$, since both have the eigenvectors $u_i$ of $A$ and the eigenvalues $af(\lambda_i) + bg(\lambda_i)$. The proof for convexity is the same. A constant $c$ gives $f(A) = cI$, and $cI \preceq cI$.

Part 2. Write $A = \sum_i \lambda_iu_iu_i^*$. Then $f_k(A) = \sum_i f_k(\lambda_i)u_iu_i^*$ tends to $f(A)$, since the sum is finite. Limits keep the order by part 2 of @prop:psdm-cone. So $f_k(A) \preceq f_k(B)$ for all $k$ gives $f(A) \preceq f(B)$, and the same holds for @eq:mmon-convex.

Part 3. Let $m < n$, fix $c \in J$, and put $A' = A \oplus cI_{n - m}$ for $A \in H_m(J)$. Then $A' \in H_n(J)$ and $f(A') = f(A) \oplus f(c)I_{n - m}$. If $A \preceq B$ in $H_m(J)$, then $A' \preceq B'$, so $f(A) \oplus f(c)I \preceq f(B) \oplus f(c)I$. Part 1 of @prop:psdm-order-rules with $X = \begin{pmatrix} I_m \\ 0 \end{pmatrix}$ cuts out the upper left blocks: $f(A) \preceq f(B)$. For convexity we use $((1 - s)A + sB)' = (1 - s)A' + sB'$ in the same way.

Part 4. For $A \in H_n(J')$ the matrix $\varphi(A) = aA + bI$ has the eigenvectors of $A$ and the eigenvalues $a\lambda_i + b \in J$. So $(f \circ \varphi)(A) = f(aA + bI)$. If $a > 0$ and $A \preceq B$, then $aA + bI \preceq aB + bI$, and so $f(aA + bI) \preceq f(aB + bI)$. If $a < 0$, then $aB + bI \preceq aA + bI$, and so $f(aB + bI) \preceq f(aA + bI)$, which says that $-f \circ \varphi$ is monotone. For convexity, $(1 - s)\varphi(A) + s\varphi(B) = \varphi((1 - s)A + sB)$, and @eq:mmon-convex for $f$ at $\varphi(A)$ and $\varphi(B)$ gives it for $f \circ \varphi$.

Part 5. For $A \in H_n(J)$ the matrix $f(A) = \sum_i f(\lambda_i)u_iu_i^*$ lies in $H_n(J')$, and $g(f(A)) = \sum_i g(f(\lambda_i))u_iu_i^* = (g \circ f)(A)$. If $A \preceq B$, then $f(A) \preceq f(B)$, and then $g(f(A)) \preceq g(f(B))$.

For the last claim, the matrix of $a + bt$ at $A$ is $aI + bA$. If $b \ge 0$ and $A \preceq B$, then $aI + bA \preceq aI + bB$. Both sides of @eq:mmon-convex are equal to $aI + b((1 - s)A + sB)$, for every real $b$.
:::

The next rule lets us integrate over a parameter. We use it for $t\log t$ in Section 8.4 and for the powers $t^r$ in Section 8.9. Improper integrals over an open interval $(a, b)$, with $a = -\infty$ or $b = \infty$ allowed, are limits of integrals over closed intervals $[c, d] \subseteq (a, b)$ as $c \to a$ and $d \to b$.

::: lemma lem:mmon-integral (Integrals of monotone and convex functions) {lean="none: Mathlib proves the monotonicity of particular integrals of this kind for the powers, but it has no general rule for these classes"}
Let $n \ge 1$, and let $h_s : J \to \mathbb{R}$ for $s \in (a, b)$. Suppose that for each $t \in J$ the function $s \mapsto h_s(t)$ is continuous on $(a, b)$ and that the improper integral $h(t) = \int_a^b h_s(t) \, ds$ converges. If each $h_s$ is monotone of order $n$ on $J$, then so is $h$. If each $h_s$ is convex of order $n$ on $J$, then so is $h$.
:::

::: proof
Let $A = \sum_i \lambda_iu_iu_i^* \in H_n(J)$ and $x \in \mathbb{C}^n$. Then $x^*h_s(A)x = \sum_i h_s(\lambda_i)\lvert u_i^*x \rvert^2$ is a finite sum of continuous functions of $s$ with convergent integrals. So
$$ \int_a^b x^*h_s(A)x \, ds = \sum_i h(\lambda_i)\lvert u_i^*x \rvert^2 = x^*h(A)x . $$
Let $A \preceq B$ in $H_n(J)$. The function $s \mapsto x^*(h_s(B) - h_s(A))x$ is at least $0$, so its integral over each $[c, d]$ is at least $0$, and so is the limit. This limit is $x^*(h(B) - h(A))x$. So $h(A) \preceq h(B)$. For convexity, the same argument applies to $x^*\bigl((1 - r)h_s(A) + rh_s(B) - h_s((1 - r)A + rB)\bigr)x$ with $0 \le r \le 1$.
:::

Part 3 shows that the classes shrink as $n$ grows. The operator monotone functions are the functions that lie in all of them. The classes of order $n$ and $n + 1$ differ for every $n$, but we prove this only for $n = 1$ here and for $n = 2$ in @exr:mmon-gap.

## First examples

::: proposition prop:mmon-examples (First operator monotone and operator convex functions) {lean="none: Mathlib has the monotonicity of the inverse and of the powers through the continuous functional calculus, but not in this form"}
1. The function $-1/t$ is operator monotone on $(0, \infty)$ and on $(-\infty, 0)$.
2. For $s > 0$ the function $t/(t + s)$ is operator monotone on $(-s, \infty)$.
3. For $0 \le r \le 1$ the function $t^r$ is operator monotone on $[0, \infty)$.
4. The function $t^2$ is operator convex on $\mathbb{R}$.
5. The function $1/t$ is operator convex on $(0, \infty)$.
:::

::: proof
Part 1. On $(0, \infty)$ this is part 2 of @prop:psdm-order-rules: $0 \prec A \preceq B$ gives $B^{-1} \preceq A^{-1}$, that is, $-A^{-1} \preceq -B^{-1}$. On $(-\infty, 0)$, let $A \preceq B \prec 0$. Then $0 \prec -B \preceq -A$, so $(-A)^{-1} \preceq (-B)^{-1}$, that is, $-A^{-1} \preceq -B^{-1}$.

Part 2. We have $t/(t + s) = 1 + s\bigl(-1/(t + s)\bigr)$. The function $-1/(t + s)$ is operator monotone on $(-s, \infty)$ by part 1 and part 4 of @lem:mmon-rules with $\varphi(t) = t + s$. Part 1 of @lem:mmon-rules finishes the proof.

Part 3 is @thm:psdm-loewner-heinz.

Part 4. Let $A, B \in H_n$ and $0 \le s \le 1$. Multiply out:
$$ (1 - s)A^2 + sB^2 - \bigl((1 - s)A + sB\bigr)^2 = s(1 - s)(A^2 - AB - BA + B^2) = s(1 - s)(A - B)^2 . $$
The matrix $(A - B)^2 = (A - B)^*(A - B)$ is positive semidefinite, and $s(1 - s) \ge 0$.

Part 5. Let $A, B \succ 0$ and $0 \le s \le 1$. Put $X = A^{-1/2}BA^{-1/2}$, which is positive definite. Then
$$ \begin{aligned} (1 - s)A + sB &= A^{1/2}\bigl((1 - s)I + sX\bigr)A^{1/2} , \\ (1 - s)A^{-1} + sB^{-1} &= A^{-1/2}\bigl((1 - s)I + sX^{-1}\bigr)A^{-1/2} . \end{aligned} $$
The inverse of the first matrix is $A^{-1/2}((1 - s)I + sX)^{-1}A^{-1/2}$. By part 1 of @prop:psdm-order-rules with the factor $A^{-1/2}$, it is enough to prove
$$ \bigl((1 - s)I + sX\bigr)^{-1} \preceq (1 - s)I + sX^{-1} . $$
Both sides are functions of $X$, with the same eigenvectors. For an eigenvalue $x > 0$ of $X$ the two eigenvalues are $1/((1 - s) + sx)$ and $(1 - s) + s/x$. The function $1/x$ is convex on $(0, \infty)$, so $1/((1 - s)\cdot 1 + s x) \le (1 - s)/1 + s/x$. So the difference of the two sides has eigenvalues at least $0$.
:::

::: example ex:mmon-square-order-two (A function of order 1 and not of order 2)
The function $t^2$ is nondecreasing on $[0, \infty)$, so it is monotone of order $1$ there. It is not monotone of order $2$ on $[0, \infty)$, by the pair of @sec:mmon-opening. It is not monotone of order $2$ on $(0, \infty)$ either. The pair $A + I \preceq B + I$ is positive definite, and
$$ (B + I)^2 - (A + I)^2 = (B^2 - A^2) + 2(B - A) = \begin{pmatrix} 5 & 1 \\ 1 & 0 \end{pmatrix} $$
has the determinant $-1$. The same works on every interval $(c, \infty)$. The pair $A + (c + 1)I \preceq B + (c + 1)I$ lies in $H_2((c, \infty))$, since its eigenvalues are at least $c + 1$. The difference of the squares is $(B^2 - A^2) + 2(c + 1)(B - A)$. Since $B - A = \operatorname{diag}(1, 0)$ changes only the entry $(1, 1)$ and the entry $(2, 2)$ stays $0$, the determinant is $-1$ again.
:::

So operator convexity and operator monotonicity are different properties: $t^2$ is operator convex, but it is not monotone of order $2$ on $(0, \infty)$. @sec:mmon-jensen ties the two classes together. On $(0, \infty)$, a positive function is operator monotone if and only if it is operator concave.

::: check chk:mmon-classes
1. Show that $f(t) = -t$ is operator convex and operator concave on $\mathbb{R}$, but not operator monotone.
2. Use part 1 of @prop:mmon-examples and part 4 of @lem:mmon-rules to show that $1/(1 - t)$ is operator monotone on $(-\infty, 1)$.
3. Explain why $t/(t + s)$ with $s > 0$ is operator concave on $(-s, \infty)$.
:::
