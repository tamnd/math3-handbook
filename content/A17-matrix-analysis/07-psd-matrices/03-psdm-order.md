---
title: Rules for the order
---

The opening showed that squaring can break the order, while the square root kept it in one case. This section proves the rules that always hold. Congruence keeps the order, the inverse reverses it, and the powers $t \mapsto t^r$ with $0 \le r \le 1$ keep it.

## Congruence and the inverse

::: proposition prop:psdm-order-rules (Congruence, inverse and monotone numbers) {lean="none: Mathlib has the congruence rule for positive semidefinite matrices, but not the rule for the inverse in the Loewner order"}
Let $A, B \in H_n$ with $A \preceq B$.

1. $X^*AX \preceq X^*BX$ for every $X \in M_{n, k}$.
2. If $A \succ 0$, then $B \succ 0$ and $B^{-1} \preceq A^{-1}$.
3. $\lambda_k(A) \le \lambda_k(B)$ for each $k$, and $\operatorname{tr} A \le \operatorname{tr} B$. If also $A \succeq 0$, then $\lVert A \rVert \le \lVert B \rVert$ and $\det A \le \det B$.
:::

::: proof
Part 1. $X^*BX - X^*AX = X^*(B - A)X \succeq 0$ by @lem:psdm-basics.

Part 2. By @prop:psdm-cone, $B \succeq A \succeq \lambda_n(A)I$, and $\lambda_n(A) > 0$. So $x^*Bx \ge \lambda_n(A)\lvert x \rvert^2 > 0$ for $x \neq 0$, and $B \succ 0$. By part 1 of @thm:psdm-block the matrix
$$ \begin{pmatrix} A & I \\ I & A^{-1} \end{pmatrix} $$
is positive semidefinite, since the Schur complement of $A$ is $A^{-1} - A^{-1} = 0$. Add the positive semidefinite matrix $(B - A) \oplus 0$. So $\begin{pmatrix} B & I \\ I & A^{-1} \end{pmatrix} \succeq 0$. Its corner $B$ is positive definite, and part 1 of @thm:psdm-block gives $A^{-1} \succeq B^{-1}$.

Part 3. The inequality for the eigenvalues is @prop:wmin-monotone, and the trace is the sum of the eigenvalues. For $A \succeq 0$ all eigenvalues of $A$ and $B$ are at least $0$. By part 6 of @lem:psdm-basics, the norm of a positive semidefinite matrix is its largest eigenvalue. So $\lVert A \rVert = \lambda_1(A) \le \lambda_1(B) = \lVert B \rVert$, and $\det A = \prod_k \lambda_k(A) \le \prod_k \lambda_k(B) = \det B$.
:::

::: example ex:psdm-t-over-1-plus-t (The function $t/(1 + t)$)
Let $0 \preceq A \preceq B$. Then $I \preceq I + A \preceq I + B$, and part 2 gives $(I + B)^{-1} \preceq (I + A)^{-1}$. Now $A(I + A)^{-1} = I - (I + A)^{-1}$, as both sides have the eigenvectors of $A$ and the eigenvalues $\lambda_i/(1 + \lambda_i) = 1 - 1/(1 + \lambda_i)$. So
$$ A(I + A)^{-1} = I - (I + A)^{-1} \preceq I - (I + B)^{-1} = B(I + B)^{-1} . $$
The function $t \mapsto t/(1 + t)$ keeps the order, although $t \mapsto t^2$ does not. Chapter 8 starts from this example.
:::

## The square root

The proof for the square root uses only one eigenvector.

::: proposition prop:psdm-root-monotone (The square root keeps the order) {lean="none: Mathlib has the monotonicity of the square root in a C*-algebra, but not this proof"}
If $0 \preceq A \preceq B$, then $A^{1/2} \preceq B^{1/2}$.
:::

::: proof
First let $B \succ 0$. Put $S = B^{1/2}$, $T = A^{1/2}$ and $H = S - T$. Then $S \succ 0$, $T \succeq 0$, and $H$ is Hermitian. Multiply out to check
$$ B - A = S^2 - T^2 = \tfrac12\bigl((S + T)H + H(S + T)\bigr) . $$
Let $\lambda$ be the smallest eigenvalue of $H$, and let $x$ be a unit vector with $Hx = \lambda x$. Then also $x^*H = \lambda x^*$, since $H$ is Hermitian and $\lambda$ is real. So
$$ 0 \le x^*(B - A)x = \tfrac12\bigl(\lambda\, x^*(S + T)x + \lambda\, x^*(S + T)x\bigr) = \lambda\, x^*(S + T)x . $$
Here $x^*(S + T)x \ge x^*Sx > 0$. So $\lambda \ge 0$, and $H \succeq 0$.

For a general $B$ and $\varepsilon > 0$, the matrix $B + \varepsilon I$ is positive definite and $A \preceq B + \varepsilon I$. So $A^{1/2} \preceq (B + \varepsilon I)^{1/2}$. As $\varepsilon \to 0$, $(B + \varepsilon I)^{1/2} \to B^{1/2}$, as in the proof of @thm:psdm-block. Limits keep the order by @prop:psdm-cone.
:::

## The powers between 0 and 1

::: theorem thm:psdm-loewner-heinz (Loewner-Heinz inequality) {lean="none: Mathlib has this monotonicity for rpow in a C*-algebra, but we did not tie the statement to it"}
If $0 \preceq A \preceq B$ and $0 \le r \le 1$, then $A^r \preceq B^r$.
:::

::: proof
Step 1: positive definite matrices. Let $R$ be the set of the numbers $r \in [0, 1]$ such that $A^r \preceq B^r$ for all $n$ and all positive definite $A \preceq B$ in $M_n$. The numbers $0$ and $1$ lie in $R$. We show that $s, t \in R$ gives $u = (s + t)/2 \in R$.

Fix positive definite $A \preceq B$. For $r \in R$ put $X_r = A^{r/2}B^{-r/2}$. Part 1 of @prop:psdm-order-rules with $X = B^{-r/2}$ turns $A^r \preceq B^r$ into
$$ X_r^*X_r = B^{-r/2}A^rB^{-r/2} \preceq B^{-r/2}B^rB^{-r/2} = I . $$
So $\lVert X_r \rVert \le 1$ by part 6 of @lem:psdm-basics. Now let $s, t \in R$ and $a = (t - s)/4$. The rules for powers give
$$ X_s^*X_t = B^{-s/2}A^{u}B^{-t/2} = B^{a}\bigl(B^{-u/2}A^uB^{-u/2}\bigr)B^{-a} . $$
So $Y = B^{-u/2}A^uB^{-u/2}$ is similar to $X_s^*X_t$. The matrix $Y$ is positive semidefinite, so its largest eigenvalue is its spectral radius. By @prop:man-rho-norm and $\lVert X_s^* \rVert = \lVert X_s \rVert$,
$$ \lambda_1(Y) = \rho(X_s^*X_t) \le \lVert X_s^*X_t \rVert \le \lVert X_s \rVert \, \lVert X_t \rVert \le 1 . $$
Thus $Y \preceq I$ by @prop:psdm-cone, and part 1 of @prop:psdm-order-rules with $X = B^{u/2}$ gives $A^u \preceq B^u$. So $u \in R$.

So $R$ contains $0$ and $1$, and with two numbers it contains their midpoint. It remains to reach the other numbers by limits. By induction on $m$, every number $k/2^m$ in $[0, 1]$ lies in $R$. Let $r \in [0, 1]$ and choose such numbers $r_j \to r$. For $\lambda > 0$ the map $t \mapsto \lambda^t$ is continuous, so @eq:psdm-power gives $A^{r_j} \to A^r$ and $B^{r_j} \to B^r$. Limits keep the order, so $r \in R$. Thus $R = [0, 1]$.

Step 2: the general case. For $r = 0$ both sides are $I$. Let $0 < r \le 1$ and $\varepsilon > 0$. Then $A + \varepsilon I \preceq B + \varepsilon I$ are positive definite, so $(A + \varepsilon I)^r \preceq (B + \varepsilon I)^r$ by step 1. For $\lambda \ge 0$ we have $(\lambda + \varepsilon)^r \to \lambda^r$ as $\varepsilon \to 0$, since $r > 0$. So the two sides tend to $A^r$ and $B^r$, and the order holds in the limit.
:::

The midpoint step with $s = 0$ and $t = 1$ proves @prop:psdm-root-monotone for positive definite matrices a second time. The exponent $1$ is the largest possible, as the next corollary shows.

::: corollary cor:psdm-power-fails (No power above 1 keeps the order) {lean="none: Mathlib does not state this"}
For each $r > 1$ there are positive semidefinite $A \preceq B$ in $M_2$ with $A^r \not\preceq B^r$.
:::

::: proof
Suppose that $r > 1$ and that $A^r \preceq B^r$ for all positive semidefinite $A \preceq B$ in $M_2$. Then $A^r \preceq B^r$ are such a pair again, so $A^{r^2} = (A^r)^r \preceq (B^r)^r = B^{r^2}$, and by induction $A^{r^k} \preceq B^{r^k}$ for each $k$. Choose $k$ with $r^k \ge 2$. Then @thm:psdm-loewner-heinz with the exponent $2/r^k \le 1$ gives $A^2 \preceq B^2$ for all positive semidefinite $A \preceq B$ in $M_2$. The pair @eq:psdm-pair shows that this is false.
:::

## The ellipses of the opening

The pictures of @fig:psdm-opening rest on the next fact. For $M \succeq 0$ in $M_n$ put $E(M) = \{M^{1/2}u : u \in \mathbb{C}^n, \lvert u \rvert \le 1\}$. For a real symmetric $M$ we also write $E(M)$ for the real set with $u \in \mathbb{R}^n$, and in $\mathbb{R}^2$ this is an ellipse, a segment or a point.

::: proposition prop:psdm-ellipsoids (The order as inclusion of ellipsoids) {lean="none: Mathlib has no images of the unit ball in this form"}
Let $A, B \succeq 0$ in $M_n$. Then $E(A) \subseteq E(B)$ if and only if $A \preceq B$. The same holds for real symmetric $A$ and $B$ and the real sets.
:::

::: proof
For $z \in \mathbb{C}^n$ the inequality of Cauchy and Schwarz gives
$$ \max_{w \in E(A)} \operatorname{Re} z^*w = \max_{\lvert u \rvert \le 1} \operatorname{Re} (A^{1/2}z)^*u = \lvert A^{1/2}z \rvert = (z^*Az)^{1/2} , $$
with the maximum at $u = A^{1/2}z/\lvert A^{1/2}z \rvert$ when $A^{1/2}z \neq 0$. If $E(A) \subseteq E(B)$, the maximum over $E(A)$ is at most the maximum over $E(B)$. So $z^*Az \le z^*Bz$ for all $z$, and $A \preceq B$.

Conversely let $A \preceq B$. The matrix $\begin{pmatrix} B & A^{1/2} \\ A^{1/2} & I \end{pmatrix}$ is positive semidefinite by part 1 of @thm:psdm-block, since $B \succeq A^{1/2}IA^{1/2} = A$. Part 2 of the same theorem gives $A^{1/2} = B^{1/2}K$ with $\lVert K \rVert \le 1$. So $A^{1/2}u = B^{1/2}(Ku)$ with $\lvert Ku \rvert \le 1$, and $E(A) \subseteq E(B)$. Now let $A$ and $B$ be real symmetric. By @thm:spectral-real they have real orthonormal bases of eigenvectors, so the roots $A^{1/2}$ and $B^{1/2}$ are real. The first half of the proof with real $z$ and $u$ gives $x^{\mathsf T}Ax \le x^{\mathsf T}Bx$ for all $x \in \mathbb{R}^n$. This is enough: for a real symmetric $M$ and $z = x + iy$ with real $x$ and $y$, $z^*Mz = x^{\mathsf T}Mx + y^{\mathsf T}My$. So $A \preceq B$. In the second half, the matrix $K$ of the proof of @thm:psdm-block is a limit of real matrices, so it is real. Thus $Ku$ is real for real $u$.
:::

In the opening, $E(A)$ is the segment from $-(1, 1)$ to $(1, 1)$, since $A^{1/2}u = (u_1 + u_2)(1, 1)/\sqrt 2$. The proof shows more: for $w$ in $E(B)$ the largest value of $\operatorname{Re}(z^*w)/\lvert z \rvert$ is $(z^*Bz)^{1/2}/\lvert z \rvert$. This is how far $E(B)$ reaches in the direction $z$, measured on the line through $z$. For real matrices, call the orthogonal projection of $E(M)$ to a line its shadow on this line. Then $A \preceq B$ says that no shadow of $E(A)$ is longer than the shadow of $E(B)$ on the same line, as in @fig:psdm-shadow. For $z = (1, -3)$ and the squares of the opening, $z^*A^2z = 8$ and $z^*B^2z = 5$, so $E(A^2)$ reaches farther than $E(B^2)$ in this direction.

::: figure fig:psdm-shadow {fig=a17-psdm-shadow width=0.62}
The ellipses $E(A)$ and $E(B)$ for $A = \begin{pmatrix} 1 & 1/2 \\ 1/2 & 1/2 \end{pmatrix}$ and $B = \begin{pmatrix} 9/4 & 1/2 \\ 1/2 & 1 \end{pmatrix}$, and their shadows on a horizontal line, for the unit vector $z = (1, 0)$. The shadows have the lengths $2$ and $3$. Since $B - A = \operatorname{diag}(\tfrac54, \tfrac12) \succeq 0$, the shadow of $E(A)$ is at most as long as the shadow of $E(B)$ in every direction.
:::

::: check chk:psdm-order
1. Show with @prop:psdm-order-rules that $I \preceq B$ gives $B^{-1} \preceq I$.
2. Why does part 2 of @prop:psdm-order-rules not apply to the pair @eq:psdm-pair?
3. Which exponent does the midpoint step in the proof of @thm:psdm-loewner-heinz give from $s = 1/2$ and $t = 1$?
:::
