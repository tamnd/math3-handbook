---
title: Integral formulas, concavity and means
---

Loewner's theorem says that every positive operator monotone function is an average of the simple functions $g_\lambda$, or of the functions $t/(t + s)$. Many proofs about matrix functions use this in the same way. They prove a property for $t/(t + s)$, where it is a fact about inverses, and then integrate. This section gives three such uses: an explicit formula for the powers $t^r$, the concavity theorem of Ando and Lieb, and the operator means of Kubo and Ando.

## The powers

For $0 < r < 1$ put
$$ I_r = \int_0^\infty \frac{u^{r - 1}}{1 + u} \, du . $$ {#eq:mmon-beta}
The integral converges. Near $0$ the integrand is at most $u^{r - 1}$, and $\int_0^1 u^{r - 1} \, du = 1/r$. Near $\infty$ it is at most $u^{r - 2}$, and $\int_1^\infty u^{r - 2} \, du = 1/(1 - r)$. So @prop:improper-comparison applies on $(0, 1]$ and on $[1, \infty)$. For $r = \tfrac12$ the substitution $u = v^2$ gives
$$ I_{1/2} = \int_0^\infty \frac{2v \, dv}{v(1 + v^2)} = 2\int_0^\infty \frac{dv}{1 + v^2} = \pi . $$
In general $I_r = \pi/\sin(\pi r)$. We do not prove this value, and no proof below uses it.

::: proposition prop:mmon-powers (Integral formula for the powers) {lean="none: Mathlib proves an integral representation of the powers with an unnamed constant, in the file on the integral representation of rpow"}
Let $0 < r < 1$ and $c_r = 1/I_r$. Then for all $t > 0$
$$ t^r = c_r\int_0^\infty s^{r - 1}\,\frac{t}{t + s} \, ds . $$ {#eq:mmon-powers}
:::

::: proof
Fix $t > 0$ and substitute $s = tu$, with $ds = t \, du$, on each interval $[\varepsilon, R]$, by @thm:substitution. Then let $\varepsilon \to 0$ and $R \to \infty$:
$$ \int_0^\infty s^{r - 1}\frac{t}{t + s} \, ds = \int_0^\infty (tu)^{r - 1}\frac{t}{t + tu}\,t \, du = t^r\int_0^\infty \frac{u^{r - 1}}{1 + u} \, du = t^rI_r . $$
:::

@eq:mmon-powers gives a second proof that $t^r$ is operator monotone and operator concave on $(0, \infty)$. For each $s > 0$, the function $s^{r - 1}t/(t + s)$ is operator monotone by part 2 of @prop:mmon-examples and part 1 of @lem:mmon-rules. It is continuous in $s$, and @lem:mmon-integral applies. Concavity follows in the same way, since $t/(t + s) = 1 - s/(t + s)$ and $s/(t + s)$ is operator convex.

@eq:mmon-powers is also an instance of Loewner's theorem. With $t/(t + s) = (1 + s)^{-1}g_\lambda(t)$ and $\lambda = s/(1 + s)$, as in @sec:mmon-loewner, it writes $t^r$ as an average of the functions $g_\lambda$ with a density. For $r = \tfrac12$ the substitution $s = \lambda/(1 - \lambda)$ turns it into the integrator of @ex:mmon-root-measure. The logarithm has the similar formula @eq:mmon-log-integral, with the weight $1$ in place of $s^{r - 1}$.

## The concavity theorem of Ando and Lieb

We now use the formula for two commuting variables. For numbers $x, y > 0$ and $0 < r < 1$, @eq:mmon-powers with $t = y/x$, multiplied by $x$, gives
$$ x^{1 - r}y^r = c_r\int_0^\infty s^{r - 1}\frac{xy}{y + sx} \, ds = c_r\int_0^\infty s^{r - 2}\,\frac{(sx)y}{sx + y} \, ds . $$ {#eq:mmon-two-variables}
The last fraction is the parallel sum $(sx) : y$ of @def:psdm-parallel-sum for $1 \times 1$ matrices. For matrices, the parallel sum is jointly concave by part 4 of @prop:psdm-parallel-sum. The Kronecker product of @def:tp-kronecker lets us use this for two matrices that need not commute.

::: theorem thm:mmon-tensor-concave (Joint concavity of $A^{1 - r} \otimes B^r$) {lean="none: Mathlib has the Kronecker product of positive semidefinite matrices, but not this concavity"}
Let $0 \le r \le 1$. For positive definite $A \in M_n$ and $B \in M_m$ put $T(A, B) = A^{1 - r} \otimes B^r$. Let $A_1, A_2 \in M_n$ and $B_1, B_2 \in M_m$ be positive definite, and let $0 \le t \le 1$. Then
$$ T\bigl(tA_1 + (1 - t)A_2, \; tB_1 + (1 - t)B_2\bigr) \succeq tT(A_1, B_1) + (1 - t)T(A_2, B_2) . $$
:::

::: proof
For $r = 0$ the map is $T(A, B) = A \otimes I$, and for $r = 1$ it is $I \otimes B$. Both are linear in $(A, B)$, and equality holds. Let $0 < r < 1$.

Step 1: a formula for one pair. Let $A = \sum_i a_iu_iu_i^*$ and $B = \sum_k b_kv_kv_k^*$ with orthonormal eigenbases. Put $P = A \otimes I_m$, $Q = I_n \otimes B$ and $w_{ik} = u_i \otimes v_k$. By part 1 of @prop:tp-kronecker-rules, with vectors as matrices of one column, $w_{ik}^*w_{jl} = (u_i^*u_j)(v_k^*v_l)$. So the $nm$ vectors $w_{ik}$ form an orthonormal basis of $\mathbb{C}^{nm}$. By the same rule,
$$ Pw_{ik} = a_iw_{ik} , \qquad Qw_{ik} = b_kw_{ik} , \qquad (A^{1 - r} \otimes B^r)w_{ik} = a_i^{1 - r}b_k^r\,w_{ik} . $$
For $s > 0$ the matrices $sP$ and $Q$ are positive definite, and $(sP)^{-1} + Q^{-1}$ has the eigenvalue $1/(sa_i) + 1/b_k$ on $w_{ik}$. So $(sP) : Q$ has the eigenvalue $sa_ib_k/(sa_i + b_k)$ on $w_{ik}$. Let $x \in \mathbb{C}^{nm}$ and $x_{ik} = w_{ik}^*x$. Then
$$ x^*T(A, B)x = \sum_{i, k}\lvert x_{ik} \rvert^2a_i^{1 - r}b_k^r , \qquad x^*\bigl((sP) : Q\bigr)x = \sum_{i, k}\lvert x_{ik} \rvert^2\frac{sa_ib_k}{sa_i + b_k} . $$
We multiply the second formula by $c_rs^{r - 2}$ and integrate over $s \in (0, \infty)$. The sum is finite, and @eq:mmon-two-variables for each pair $(a_i, b_k)$ gives
$$ x^*T(A, B)x = c_r\int_0^\infty s^{r - 2}\,x^*\bigl((sP) : Q\bigr)x \, ds . $$ {#eq:mmon-tensor-integral}

Step 2: concavity. Put $P_j = A_j \otimes I$ and $Q_j = I \otimes B_j$ for $j = 1, 2$. The Kronecker product is linear in each factor, so $tP_1 + (1 - t)P_2 = A \otimes I$ and $tQ_1 + (1 - t)Q_2 = I \otimes B$, with $A = tA_1 + (1 - t)A_2$ and $B = tB_1 + (1 - t)B_2$. Let $s > 0$. Part 4 of @prop:psdm-parallel-sum, applied to $sP_1$, $Q_1$, $sP_2$ and $Q_2$, gives
$$ \bigl(s(A \otimes I)\bigr) : (I \otimes B) \succeq t\,(sP_1) : Q_1 + (1 - t)\,(sP_2) : Q_2 . $$
Take the quadratic form with a vector $x$, multiply by $c_rs^{r - 2} > 0$ and integrate over $(0, \infty)$. All three integrals converge by Step 1, and integrals keep inequalities. By @eq:mmon-tensor-integral for the three pairs, $x^*T(A, B)x \ge t\,x^*T(A_1, B_1)x + (1 - t)\,x^*T(A_2, B_2)x$. This holds for every $x$.
:::

This theorem is due to T. Ando. For $m = n$ it gives E. H. Lieb's concavity theorem. For this we write a trace as a quadratic form. In A2, $\operatorname{vec}X$ is the vector of the columns of $X$, one under the other, and @prop:tp-vec says that $\operatorname{vec}(AXB) = (B^{\mathsf T} \otimes A)\operatorname{vec}X$. For all $Y, Z \in M_n$ we also have
$$ \operatorname{tr}(Y^*Z) = (\operatorname{vec}Y)^*\operatorname{vec}Z , $$ {#eq:mmon-trace-vec}
since both sides equal $\sum_{i, j}\overline{y_{ij}}z_{ij}$.

::: corollary cor:mmon-lieb (Lieb's concavity theorem) {lean="none: Mathlib does not have this theorem"}
Let $K \in M_n$ and $0 \le r \le 1$. The function
$$ (A, B) \mapsto \operatorname{tr}\bigl(K^*A^{1 - r}KB^r\bigr) $$
is jointly concave on the pairs of positive definite matrices in $M_n$.
:::

::: proof
By @eq:mmon-trace-vec with $Y = K$ and $Z = A^{1 - r}KB^r$, and by @prop:tp-vec,
$$ \operatorname{tr}\bigl(K^*A^{1 - r}KB^r\bigr) = (\operatorname{vec}K)^*\bigl((B^r)^{\mathsf T} \otimes A^{1 - r}\bigr)\operatorname{vec}K . $$
The matrix $B^{\mathsf T} = \bar B$ is positive definite, with the eigenvectors $\bar v_k$ and the same eigenvalues $b_k$. So $(B^r)^{\mathsf T} = \overline{B^r} = (B^{\mathsf T})^r$. So the trace is $x^*T'(B^{\mathsf T}, A)x$ with $x = \operatorname{vec}K$, where $T'(C, D) = C^{1 - r'} \otimes D^{r'}$ and $r' = 1 - r$. The map $(A, B) \mapsto (B^{\mathsf T}, A)$ is linear, and it keeps positive definiteness. By @thm:mmon-tensor-concave with $r'$ in place of $r$, the quadratic form is jointly concave.
:::

With $r = \tfrac12$ and $K = I$ the corollary says that $(A, B) \mapsto \operatorname{tr}(A^{1/2}B^{1/2})$ is jointly concave. Lieb's theorem is a main tool in the theory of quantum entropy. The relative entropy $\operatorname{tr}A(\log A - \log B)$ is jointly convex, and one proof takes the derivative of the corollary at $r = 0$. Lieb also proved that for a fixed $H \in H_n$ the function $A \mapsto \operatorname{tr} e^{H + \log A}$ is concave on the positive definite matrices. This second statement has the same name in many books, and the volume P8 proves it.

## Operator means

Chapter 7 defined the geometric mean $A \mathbin{\#} B$ and the parallel sum $A : B$ of positive definite matrices. Each member of $\mathcal{K}$ defines a mean in the same way.

::: definition def:mmon-mean (The mean of a function in $\mathcal{K}$) {lean="none: Mathlib has no operator means"}
Let $f \in \mathcal{K}$, and let $A, B \in M_n$ be positive definite. The operator mean of $A$ and $B$ with the function $f$ is
$$ A \mathbin{\sigma_f} B = A^{1/2}f\bigl(A^{-1/2}BA^{-1/2}\bigr)A^{1/2} . $$ {#eq:mmon-mean}
:::

For $f = \sqrt t$ this is the geometric mean of @def:psdm-geometric-mean. For $f = \tfrac12(1 + t)$ it is $\tfrac12(A + B)$. If $A$ and $B$ commute, then $A \mathbin{\sigma_f} B = Af(A^{-1}B)$. For $f = 1$ we get $A$, and for $f = t$ we get $B$.

::: proposition prop:mmon-means (Properties of the operator means) {lean="none: Mathlib has no operator means"}
Let $f \in \mathcal{K}$, with the integrator $\alpha$ of @thm:mmon-loewner, and let $A, B \in M_n$ be positive definite.

1. For $0 \le \lambda \le 1$, $A \mathbin{\sigma_{g_\lambda}} B = \bigl((1 - \lambda)A^{-1} + \lambda B^{-1}\bigr)^{-1}$.
2. $A \mathbin{\sigma_f} B = \int_0^1 \bigl((1 - \lambda)A^{-1} + \lambda B^{-1}\bigr)^{-1} d\alpha(\lambda)$, where we integrate entry by entry.
3. If $A \preceq A'$ and $B \preceq B'$, then $A \mathbin{\sigma_f} B \preceq A' \mathbin{\sigma_f} B'$.
4. The map $(A, B) \mapsto A \mathbin{\sigma_f} B$ is jointly concave.
5. If $f, h \in \mathcal{K}$ and $f(t) \le h(t)$ for all $t > 0$, then $A \mathbin{\sigma_f} B \preceq A \mathbin{\sigma_h} B$.
:::

::: proof
Part 1. Put $X = A^{-1/2}BA^{-1/2}$, which is positive definite. Then $g_\lambda(X) = X(\lambda I + (1 - \lambda)X)^{-1} = (\lambda X^{-1} + (1 - \lambda)I)^{-1}$, since the eigenvalues satisfy $x/(\lambda + (1 - \lambda)x) = 1/(\lambda x^{-1} + 1 - \lambda)$. For an invertible $M$ we have $A^{1/2}M^{-1}A^{1/2} = (A^{-1/2}MA^{-1/2})^{-1}$. With $M = \lambda X^{-1} + (1 - \lambda)I$ and $X^{-1} = A^{1/2}B^{-1}A^{1/2}$,
$$ A^{-1/2}MA^{-1/2} = \lambda B^{-1} + (1 - \lambda)A^{-1} . $$
This gives part 1.

Part 2. Let $X = \sum_i x_iP_i$ with the orthogonal projections $P_i = z_iz_i^*$ onto an orthonormal eigenbasis. Then
$$ f(X) = \sum_i f(x_i)P_i = \sum_i\Bigl(\int_0^1 g_\lambda(x_i) \, d\alpha(\lambda)\Bigr)P_i = \int_0^1 g_\lambda(X) \, d\alpha(\lambda) , $$
entry by entry, since the Riemann-Stieltjes integral is linear in the integrand. The map $Y \mapsto A^{1/2}YA^{1/2}$ is linear, so it also passes through the integral. Part 1 finishes the proof. The integrand is continuous in $\lambda$ on $[0, 1]$, since the inverse of a matrix is a continuous function of its entries.

Part 3. Part 2 of @prop:psdm-order-rules gives $A'^{-1} \preceq A^{-1}$ and $B'^{-1} \preceq B^{-1}$. So for each $\lambda$, $(1 - \lambda)A'^{-1} + \lambda B'^{-1} \preceq (1 - \lambda)A^{-1} + \lambda B^{-1}$, and by the same rule the inverses satisfy the opposite inequality. Let $x \in \mathbb{C}^n$. The quadratic forms $x^*(\cdot)x$ of the integrands of part 2 satisfy the inequality for each $\lambda$. By part 2 of @prop:bv-rs-bound, the integrals do too.

Part 4. For $0 < \lambda < 1$,
$$ \bigl((1 - \lambda)A^{-1} + \lambda B^{-1}\bigr)^{-1} = \frac{A}{1 - \lambda} : \frac{B}{\lambda} , $$
and this is jointly concave in $(A, B)$ by part 4 of @prop:psdm-parallel-sum. For $\lambda = 0$ and $\lambda = 1$ the integrand is $A$ or $B$, which is linear. We integrate the quadratic forms as in part 3.

Part 5. The matrix $h(X) - f(X)$ has the eigenvalues $h(x_i) - f(x_i) \ge 0$, so $f(X) \preceq h(X)$. Part 1 of @prop:psdm-order-rules with the factor $A^{1/2}$ gives the claim.
:::

For $f = g_{1/2}(t) = 2t/(1 + t)$, part 1 gives $2(A^{-1} + B^{-1})^{-1} = 2(A : B)$, the harmonic mean. The scalar inequalities $2t/(1 + t) \le \sqrt t \le \tfrac12(1 + t)$ and part 5 give again @eq:psdm-means:
$$ 2(A : B) \preceq A \mathbin{\#} B \preceq \tfrac12(A + B) . $$
By part 2 and @ex:mmon-root-measure, the geometric mean is an average of weighted harmonic means,
$$ A \mathbin{\#} B = \frac{2}{\pi}\int_0^{\pi/2}\bigl(\cos^2\theta\,A^{-1} + \sin^2\theta\,B^{-1}\bigr)^{-1} d\theta . $$
Part 3 is stronger than the monotonicity of $f$: it gives monotonicity in both variables at once. F. Kubo and T. Ando introduced means of this kind by a list of axioms and proved that each such mean comes from a unique $f \in \mathcal{K}$, by @eq:mmon-mean. The notes name their paper.

::: check chk:mmon-uses
1. Use @eq:mmon-powers with $r = \tfrac12$ and $I_{1/2} = \pi$ to write $\sqrt t$ as an integral.
2. Compute $A \mathbin{\sigma_f} B$ for $f(t) = t^r$ when $A$ and $B$ commute.
3. Show that $\operatorname{tr}(A^{1/2}B^{1/2}) \le \tfrac12\operatorname{tr}(A + B)$ for positive definite $A$ and $B$. Hint: expand $\operatorname{tr}\bigl((A^{1/2} - B^{1/2})^2\bigr) \ge 0$.
:::
