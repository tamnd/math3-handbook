---
title: Splitting algorithms
---

You want a zero of $A + B$, where you can compute $J_{\lambda A}$ and $J_{\lambda B}$ but not $J_{\lambda (A + B)}$. For example, $A = N_D$ for a disk $D$ and $B$ is the gradient of a quadratic. This section proves convergence of three methods: the proximal point algorithm, the forward-backward method and the Douglas-Rachford method. Each proof is an instance of @lem:mxmn-opial.

## The proximal point algorithm

::: theorem thm:mxmn-proximal-point (Proximal point algorithm) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ be maximally monotone with $\operatorname{zer} A \ne \emptyset$, let $x_0 \in H$, and let $\lambda_k > 0$. The **proximal point algorithm** is $x_k = J_{\lambda_k A} x_{k - 1}$ for $k \ge 1$.

1. If $\sum_k \lambda_k^2 = \infty$, then $(x_k)$ converges weakly to a point of $\operatorname{zer} A$.
2. Let $A = \partial f$ with $f \in \Gamma_0(H)$, and let $z$ minimize $f$. Put $\sigma_k = \lambda_1 + \dots + \lambda_k$. Then $f(x_k)$ does not increase for $k \ge 1$, and for these $k$
$$ f(x_k) - f(z) \le \frac{\lVert x_0 - z \rVert^2}{2 \sigma_k} . $$ {#eq:mxmn-ppa-rate}
If $\sum_k \lambda_k = \infty$, then $(x_k)$ converges weakly to a minimizer of $f$.
:::

::: proof
Put $u_k = (x_{k - 1} - x_k)/\lambda_k$, so that $u_k \in A x_k$. Let $z \in \operatorname{zer} A$. Then $J_{\lambda_k A} z = z$, and @eq:mxmn-firm for the firmly nonexpansive $J_{\lambda_k A}$ gives
$$ \lVert x_k - z \rVert^2 + \lambda_k^2 \lVert u_k \rVert^2 \le \lVert x_{k - 1} - z \rVert^2 . $$ {#eq:mxmn-ppa-fejer}
So $(x_k)$ is Fejér monotone with respect to $\operatorname{zer} A$, and $\sum_k \lambda_k^2 \lVert u_k \rVert^2 \le \lVert x_0 - z \rVert^2$.

(1) Monotonicity on $(x_k, u_k)$ and $(x_{k + 1}, u_{k + 1})$, with $x_k - x_{k + 1} = \lambda_{k + 1} u_{k + 1}$, gives $\langle u_{k + 1}, u_k - u_{k + 1} \rangle \ge 0$. So $\lVert u_{k + 1} \rVert^2 \le \lVert u_{k + 1} \rVert \lVert u_k \rVert$, and $\lVert u_k \rVert$ does not increase. Hence $\lVert u_k \rVert^2 \sum_{j \le k} \lambda_j^2 \le \lVert x_0 - z \rVert^2$, and $u_k \to 0$. Let $x_{k_j} \rightharpoonup x$. Then $(x_{k_j}, u_{k_j}) \in \operatorname{gra} A$ with $u_{k_j} \to 0$ in norm, and @prop:mxmn-closed-graph gives $0 \in A x$. @lem:mxmn-opial finishes the proof.

(2) The subgradient inequality at $x_k$ gives $f(x_{k - 1}) \ge f(x_k) + \lambda_k \lVert u_k \rVert^2$, so $f(x_k)$ does not increase for $k \ge 1$. It also gives $f(z) \ge f(x_k) + \langle u_k, z - x_k \rangle$. With $2 \langle a - b, b - z \rangle = \lVert a - z \rVert^2 - \lVert b - z \rVert^2 - \lVert a - b \rVert^2$ for $a = x_{k - 1}$ and $b = x_k$,
$$ \lambda_k \bigl( f(x_k) - f(z) \bigr) \le \langle x_{k - 1} - x_k, x_k - z \rangle \le \tfrac12 \bigl( \lVert x_{k - 1} - z \rVert^2 - \lVert x_k - z \rVert^2 \bigr) . $$
Add over $1, \dots, k$, and use $f(x_j) \ge f(x_k)$ for $j \le k$. This gives @eq:mxmn-ppa-rate. If $\sigma_k \to \infty$, let $x$ be a weak cluster point. By @prop:lcvf-weak-lsc, $f(x) \le \liminf f(x_k) = f(z)$, so $x$ is a minimizer. The sequence is Fejér monotone with respect to the set of minimizers, and @lem:mxmn-opial applies.
:::

```go file=examples/C17/splitting/splitting.go region=proximal-point
x := x0
for _, lam := range lambdas {
    x = j(x, lam) // x_k solves x_{k-1} in x_k + lambda_k A x_k
    xs = append(xs, x)
}
```

The condition on the steps is needed in (1). For the rotation of @sec:mxmn-opening with $\lambda_k = 1/k$, each step multiplies the norm by $(1 + 1/k^2)^{-1/2}$. So $\lVert x_k \rVert$ tends to $(\pi / \sinh \pi)^{1/2} \lVert x_0 \rVert = 0.5216 \lVert x_0 \rVert$, and the points keep turning, since $\sum_k \arctan(1/k) = \infty$. Here $\sum \lambda_k = \infty$ and $\sum \lambda_k^2 < \infty$. The rotation is not a subdifferential, so (2) does not apply.

Weak convergence in (2) cannot be improved to norm convergence in general.

::: theorem thm:mxmn-guler (Güler's example, stated) {lean="none: stated without proof"}
There are a Hilbert space $H$, a function $f \in \Gamma_0(H)$ with a minimizer, a point $x_0$ and steps $\lambda_k > 0$ with two properties. The sum $\sum_k \lambda_k$ is infinite, and the proximal point sequence of @thm:mxmn-proximal-point does not converge in norm.

This is stated from Bačák [@bacak2013, Section 1.1], who attributes it to Güler [@guler1991, Corollary 5.1]. It is not proved here.
:::

## The forward-backward method

A map $B \colon H \to H$ is *$\beta$-co-coercive*, for $\beta > 0$, when $\langle B x - B y, x - y \rangle \ge \beta \lVert B x - B y \rVert^2$. Then $\beta B$ is firmly nonexpansive, so $B$ is monotone and $(1/\beta)$-Lipschitz. If $B = \nabla g$ for a convex $g$ with $L$-Lipschitz gradient, then $B$ is $(1/L)$-co-coercive by @thm:lcvf-baillon-haddad.

::: theorem thm:mxmn-forward-backward (Forward-backward method) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ be maximally monotone, let $B$ be $\beta$-co-coercive, and let $\operatorname{zer}(A + B) \ne \emptyset$. Let $0 < \varepsilon \le \beta$ and $\gamma_k \in [\varepsilon, 2 \beta - \varepsilon]$. Then the sequence
$$ x_{k + 1} = J_{\gamma_k A} (x_k - \gamma_k B x_k) $$
converges weakly to a point of $\operatorname{zer}(A + B)$.
:::

::: proof
*Averaged steps.* Since $\beta B$ is firmly nonexpansive, $I - 2 \beta B$ is nonexpansive by @eq:mxmn-firm. For $0 < \gamma < 2\beta$ write $a = \gamma/(2 \beta)$. Then $I - \gamma B = (1 - a) I + a (I - 2 \beta B)$ is $a$-averaged. By @prop:mxmn-composition with $\alpha_1 = \frac12$, the map $T_\gamma = J_{\gamma A}(I - \gamma B)$ is $\alpha$-averaged with
$$ \alpha = \frac{1/2}{1 - a/2} = \frac{2 \beta}{4 \beta - \gamma} , \qquad \frac{1 - \alpha}{\alpha} = \frac{2 \beta - \gamma}{2 \beta} \ge \frac{\varepsilon}{2 \beta} . $$

*Fixed points.* $x = T_\gamma x$ means $x - \gamma B x \in x + \gamma A x$, that is $-B x \in A x$. So $\operatorname{Fix} T_\gamma = \operatorname{zer}(A + B)$ for every $\gamma$.

*Fejér.* Let $z \in \operatorname{zer}(A + B)$. @eq:mxmn-averaged for $T_{\gamma_k}$ gives $\lVert x_{k + 1} - z \rVert^2 + \frac{\varepsilon}{2 \beta} \lVert x_k - x_{k + 1} \rVert^2 \le \lVert x_k - z \rVert^2$. So $(x_k)$ is Fejér monotone with respect to $\operatorname{zer}(A + B)$, and $x_k - x_{k + 1} \to 0$.

*Cluster points.* Put $u_{k + 1} = (x_k - x_{k + 1})/\gamma_k - B x_k$. The step says $u_{k + 1} \in A x_{k + 1}$. Then $u_{k + 1} + B x_{k + 1} \in (A + B) x_{k + 1}$, and
$$ \lVert u_{k + 1} + B x_{k + 1} \rVert \le \frac{\lVert x_k - x_{k + 1} \rVert}{\gamma_k} + \lVert B x_{k + 1} - B x_k \rVert \le \Bigl( \frac{1}{\varepsilon} + \frac{1}{\beta} \Bigr) \lVert x_k - x_{k + 1} \rVert \to 0 . $$
$A + B$ is maximally monotone by @lem:mxmn-lipschitz-sum. Let $x_{k_j + 1} \rightharpoonup x$. @prop:mxmn-closed-graph gives $0 \in (A + B) x$. @lem:mxmn-opial finishes the proof.
:::

```go file=examples/C17/splitting/splitting.go region=forward-backward
x := x0
for k := 0; k < n; k++ {
    x = j(Axpy(x, -gamma, b(x)), gamma) // a forward step on B, then a backward step on A
    xs = append(xs, x)
}
```

For $A = \partial f$ and $B = \nabla g$ this is the [[proximal-gradient-method|proximal gradient method]] of @def:prox-gradient-method, with steps below $2/L$.

::: example ex:mxmn-forward-backward (Five steps on a disk)
Minimize $g(x) = \frac12 (x_1 - 2)^2 + 2 (x_2 - 1)^2$ over the closed unit disk $D$. Here $\nabla g(x) = (x_1 - 2, 4(x_2 - 1))$ is $4$-Lipschitz, so $\beta = \frac14$. Take $A = N_D$, $J_{\gamma A} = P_D$, and $\gamma = 0.25 \in [\varepsilon, 2\beta - \varepsilon]$ with $\varepsilon = 0.25$. The solution lies on the circle, where $-\nabla g(x) = \mu x$ with $\mu \ge 0$. This gives $x = (2/(1 + \mu), 4/(4 + \mu))$ with $\lVert x \rVert = 1$, so $\mu = 1.7735$ and $x^\star = (0.7211, 0.6928)$. From $x_0 = 0$, the first step is $P_D(0.5, 1) = (0.4472, 0.8944)$. The program gives these iterates.

| $k$ | $x_k$ | $\lVert x_k - x^\star \rVert$ |
| --- | --- | --- |
| $0$ | $(0, 0)$ | $1.00$ |
| $1$ | $(0.4472, 0.8944)$ | $3.40 \times 10^{-1}$ |
| $2$ | $(0.6411, 0.7674)$ | $1.09 \times 10^{-1}$ |
| $3$ | $(0.7002, 0.7139)$ | $2.97 \times 10^{-2}$ |
| $4$ | $(0.7158, 0.6983)$ | $7.57 \times 10^{-3}$ |
| $5$ | $(0.7198, 0.6942)$ | $1.90 \times 10^{-3}$ |

In the last steps of this run, each step divides the error by a number close to $4$.
:::

## The Douglas-Rachford method

Let $A$ and $B$ be maximally monotone with $\operatorname{zer}(A + B) \ne \emptyset$. For a step $\gamma > 0$, replace $A$ and $B$ by $\gamma A$ and $\gamma B$, which have the same zeros of the sum. So we take $\gamma = 1$. The **Douglas-Rachford splitting** starts at $z_0 \in H$ and repeats
$$ x_k = J_B z_k , \qquad y_{k + 1} = J_A (2 x_k - z_k) , \qquad z_{k + 1} = z_k + y_{k + 1} - x_k . $$ {#eq:mxmn-dr}
Then $z_{k + 1} = T z_k$ with $T = \frac12 (I + R_A R_B)$, since $R_A R_B z_k = 2 y_{k + 1} - 2 x_k + z_k$.

```go file=examples/C17/splitting/splitting.go region=douglas-rachford
z := z0
for k := 0; k <= n; k++ {
    x := jb(z) // the shadow x_k
    zs, xs = append(zs, z), append(xs, x)
    y := ja(Sub(Axpy(x, 1, x), z)) // y_{k+1} = J_A(2 x_k - z_k)
    z = Axpy(z, 1, Sub(y, x))      // z_{k+1} = z_k + y_{k+1} - x_k
}
```

::: lemma lem:mxmn-weak-pairs (Weak limits of two graphs) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ and $B$ be maximally monotone. Let $(x_n, b_n) \in \operatorname{gra} B$ and $(y_n, a_n) \in \operatorname{gra} A$ with $x_n \rightharpoonup x$, $y_n \rightharpoonup x$, $b_n \rightharpoonup b$ and $a_n \rightharpoonup -b$. If $y_n - x_n \to 0$ and $a_n + b_n \to 0$ in norm, then $b \in B x$ and $-b \in A x$.
:::

::: proof
Let $(c, d) \in \operatorname{gra} B$ and $(e, f) \in \operatorname{gra} A$. Monotonicity gives
$$ \langle x_n - c, b_n - d \rangle + \langle y_n - e, a_n - f \rangle \ge 0 . $$
The only terms with two moving factors are $\langle x_n, b_n \rangle + \langle y_n, a_n \rangle = \langle x_n, a_n + b_n \rangle + \langle y_n - x_n, a_n \rangle$, which tends to $0$ because weakly convergent sequences are bounded. The other terms converge. In the limit,
$$ \varphi_B(c, d) + \varphi_A(e, f) \ge 0 , \qquad \varphi_B(c, d) = \langle x - c, b - d \rangle , \quad \varphi_A(e, f) = \langle x - e, -b - f \rangle , $$
since $-\langle x, b \rangle + \langle x, b \rangle = 0$. So $\inf_{\operatorname{gra} B} \varphi_B + \inf_{\operatorname{gra} A} \varphi_A \ge 0$. By @thm:mxmn-minty there is $(c, d) \in \operatorname{gra} B$ with $c + d = x + b$. Then $\varphi_B(c, d) = -\lVert x - c \rVert^2 \le 0$. In the same way $\inf \varphi_A \le 0$. So both infima are $0$, that is $\varphi_B \ge 0$ on $\operatorname{gra} B$ and $\varphi_A \ge 0$ on $\operatorname{gra} A$. Maximality gives $b \in B x$ and $-b \in A x$.
:::

::: theorem thm:mxmn-douglas-rachford (Douglas-Rachford method) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ and $B$ be maximally monotone with $\operatorname{zer}(A + B) \ne \emptyset$, and run @eq:mxmn-dr. Then $z_k \rightharpoonup \bar z$ for some $\bar z$ with $J_B \bar z \in \operatorname{zer}(A + B)$. The shadow sequence $x_k = J_B z_k$ converges weakly to $J_B \bar z$.
:::

::: proof
*The map.* $R_A$ and $R_B$ are nonexpansive by @eq:mxmn-firm, so $T = \frac12 (I + R_A R_B)$ is $\frac12$-averaged.

*Fixed points.* Let $z \in H$, $x = J_B z$, $b = z - x \in B x$ and $y = J_A(2x - z)$. Then $T z = z$ means $y = x$, that is $2 x - z \in x + A x$, that is $-b \in A x$. So
$$ \operatorname{Fix} T = \{ x + b : b \in B x, \ -b \in A x \} , $$
and $J_B$ maps $\operatorname{Fix} T$ onto $\operatorname{zer}(A + B)$. In particular $\operatorname{Fix} T \ne \emptyset$.

*The governing sequence.* @thm:mxmn-krasnoselskii-mann gives $z_k \rightharpoonup \bar z \in \operatorname{Fix} T$ and $z_k - z_{k + 1} = x_k - y_{k + 1} \to 0$. So $J_B \bar z \in \operatorname{zer}(A + B)$.

*The shadow.* The sequence $x_k = J_B z_k$ is bounded, because $J_B$ is nonexpansive. Put $b_k = z_k - x_k \in B x_k$ and $a_{k + 1} = 2 x_k - z_k - y_{k + 1} = x_k - b_k - y_{k + 1} \in A y_{k + 1}$. Then $a_{k + 1} + b_k = x_k - y_{k + 1} \to 0$. Let $x_{k_j} \rightharpoonup x$. Then $y_{k_j + 1} \rightharpoonup x$, $b_{k_j} \rightharpoonup \bar z - x =: b$ and $a_{k_j + 1} \rightharpoonup -b$. @lem:mxmn-weak-pairs gives $b \in B x$, so $\bar z = x + b \in x + B x$ and $x = J_B \bar z$. So the bounded sequence $(x_k)$ has the single weak cluster point $J_B \bar z$. As at the end of the proof of @lem:mxmn-opial, $x_k \rightharpoonup J_B \bar z$.
:::

The proof never uses weak continuity of $J_B$. Lions and Mercier [@lionsmercier1979] proved the weak convergence of $(z_k)$, and the weak convergence of the shadow sequence $(x_k)$ was proved by Svaiter [@svaiter2011]. A shorter proof is in [@svaiter2018]. We took from it @lem:mxmn-weak-pairs, which Svaiter credits to Bauschke. Where Svaiter shows a Fejér property of the pairs $(x_k, b_k)$, we use @thm:mxmn-krasnoselskii-mann for $z_k$.

::: example ex:mxmn-two-lines (Two lines)
In $\mathbb{R}^2$ let $L_0$ be the $x_1$-axis and $L_\theta$ the line through $0$ at the angle $\theta \in (0, \pi/2)$. Take $B = N_{L_0}$ and $A = N_{L_\theta}$, so that $J_B = P_{L_0}$, $J_A = P_{L_\theta}$ and $\operatorname{zer}(A + B) = L_0 \cap L_\theta = \{ 0 \}$. The reflections are $R_B = \operatorname{diag}(1, -1)$ and the reflection $R_A$ in $L_\theta$. Their product $R_A R_B$ is the rotation by $2 \theta$. Hence $T = \frac12 (I + R_A R_B)$ acts on $\mathbb{C} = \mathbb{R}^2$ as multiplication by $\frac12 (1 + e^{2 i \theta}) = \cos \theta \, e^{i \theta}$. So $T$ is $\cos \theta$ times the rotation by $\theta$, and $\lVert z_k \rVert = \cos^k \theta \, \lVert z_0 \rVert$. For $\theta = \pi/6$ and $z_0 = (1, 1)$ the program gives:

| $k$ | $z_k$ | $\lVert z_k \rVert$ |
| --- | --- | --- |
| $0$ | $(1, 1)$ | $1.4142$ |
| $1$ | $(0.3170, 1.1830)$ | $1.2247$ |
| $2$ | $(-0.2745, 1.0245)$ | $1.0607$ |
| $3$ | $(-0.6495, 0.6495)$ | $0.9186$ |
| $4$ | $(-0.7684, 0.2059)$ | $0.7955$ |

Each norm is $\cos(\pi/6) = 0.8660$ times the one before. The shadow points $x_k = P_{L_0} z_k = (z_{k, 1}, 0)$ tend to $0$ at the same rate. @fig:mxmn-two-lines shows the points $z_k$ and their shadows.
:::

::: figure fig:mxmn-two-lines {fig=c17-mxmn-two-lines width=0.7}
Douglas-Rachford for the lines $L_0$ and $L_{\pi/6}$ from $z_0 = (1, 1)$. The points $z_k$ turn by $30°$ at each step and shrink by the factor $\cos 30° = 0.866$. Their shadows $x_k = P_{L_0} z_k$ lie on $L_0$.
:::

::: check chk:mxmn-splitting
1. Run two steps of the proximal point algorithm for $A x = \{ x \}$ on $\mathbb{R}$ with $\lambda_k = 1$ and $x_0 = 4$.
2. In @thm:mxmn-forward-backward with $\beta = 1$, which constant steps $\gamma$ are allowed? What is $\alpha$ for $\gamma = 1$?
3. In @ex:mxmn-two-lines, what happens for $\theta = \pi/2$? For $\theta$ close to $0$?
:::
