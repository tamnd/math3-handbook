---
title: Coderivatives and the Mordukhovich criterion
---

Look again at $F(x) = x^2$ on $\mathbb{R}$ and its graph $G$. At $(1, 1)$ the graph is a curve with the normals $\mathbb{R} (2, -1)$, and no normal has the form $(0, w)$ with $w \ne 0$. At $(0, 0)$ the normals are $\mathbb{R} (0, 1)$, all of the form $(0, w)$. By @sec:vrnl-regularity the map is metrically regular at $1$ for $1$ and not at $0$ for $0$. This section shows that this test by normals works for every set-valued map with a closed graph in finite dimensions.

We work in $\mathbb{R}^n \times \mathbb{R}^m$ with the Euclidean norm, as in @sec:vrnl-normals.

## The coderivative

::: definition def:vrnl-coderivative (Coderivative) {lean="none: Mathlib has no coderivative of a set-valued map"}
Let $F \colon \mathbb{R}^n \rightrightarrows \mathbb{R}^m$ have a graph $G$ that is locally closed at $(\bar x, \bar y) \in G$. The **coderivative** of $F$ at $\bar x$ for $\bar y$ is the set-valued map $D^* F(\bar x \mid \bar y) \colon \mathbb{R}^m \rightrightarrows \mathbb{R}^n$ with
$$ D^* F(\bar x \mid \bar y)(w) = \{ v \in \mathbb{R}^n : (v, -w) \in N_G(\bar x, \bar y) \} . $$
:::

For $F$ that is $C^1$ near $\bar x$ with $\bar y = F(\bar x)$, @exr:vrnl-smooth-coderivative shows that $D^* F(\bar x \mid \bar y)(w) = \{ F'(\bar x)^{\mathsf T} w \}$. So the coderivative is the adjoint of the derivative, and $0 \in D^* F(\bar x \mid \bar y)(w)$ with $w \ne 0$ means that $F'(\bar x)^{\mathsf T}$ has a kernel, that is, $F'(\bar x)$ is not onto.

## The criterion

::: theorem thm:vrnl-mordukhovich (Mordukhovich criterion) {lean="none: Mathlib has no coderivative of a set-valued map"}
Let $F \colon \mathbb{R}^n \rightrightarrows \mathbb{R}^m$ have a closed graph $G$, and let $(\bar x, \bar y) \in G$. Then $F$ is metrically regular at $\bar x$ for $\bar y$ if and only if
$$ 0 \in D^* F(\bar x \mid \bar y)(w) \implies w = 0 . $$ {#eq:vrnl-mordukhovich}
If $F$ is metrically regular with the constant $\kappa$, then $\lVert w \rVert \le \kappa \lVert v \rVert$ for all $v \in D^* F(\bar x \mid \bar y)(w)$.
:::

The plan of the proof has four steps. For necessity, we move $y$ along the direction of a normal and use regularity to find nearby points of the graph, which bounds the normal. For sufficiency, a compactness argument turns @eq:vrnl-mordukhovich into a bound $\lVert u \rVert \le \kappa \lVert v \rVert$ for the Fréchet normals $(v, u)$ near $(\bar x, \bar y)$. Then Ekeland's principle on the graph gives a point where the residual cannot decrease. The fuzzy sum rule there gives a normal that breaks the bound unless the point solves the equation.

::: proof
Necessity. Let @eq:vrnl-regular hold with $\kappa$ on the balls $B(\bar x, \rho)$ and $B(\bar y, \rho)$. Let $(x, y) \in G$ with $\lVert x - \bar x \rVert < \rho / 2$ and $\lVert y - \bar y \rVert < \rho / 2$, and let $(v, u) \in \hat N_G(x, y)$ with $u \ne 0$. Put $e = u / \lVert u \rVert$ and $y_t = y + t e$. For small $t > 0$, $y_t \in B(\bar y, \rho)$, and @eq:vrnl-regular with $y \in F(x)$ gives $\operatorname{dist}(x, F^{-1}(y_t)) \le \kappa t$. Choose $x_t$ with $y_t \in F(x_t)$ and $\lVert x_t - x \rVert \le \kappa t + t^2$. The points $(x_t, y_t)$ lie in $G$ at a distance at most $(\kappa + 1) t + t^2$ from $(x, y)$, so the definition of $\hat N_G$ gives
$$ t \lVert u \rVert = \langle u, y_t - y \rangle \le - \langle v, x_t - x \rangle + o(t) \le \lVert v \rVert (\kappa t + t^2) + o(t) . $$
Dividing by $t$ and letting $t \downarrow 0$ gives $\lVert u \rVert \le \kappa \lVert v \rVert$. This holds for $u = 0$ too. A limiting normal at $(\bar x, \bar y)$ is a limit of such $(v, u)$, so $\lVert u \rVert \le \kappa \lVert v \rVert$ for $(v, u) \in N_G(\bar x, \bar y)$. With $u = -w$ this is the bound of the theorem, and $v = 0$ forces $w = 0$.

Sufficiency, step 1. We claim that there are $r > 0$ and $\kappa > 0$ with $\lVert u \rVert \le \kappa \lVert v \rVert$ for all $(v, u) \in \hat N_G(x, y)$ with $(x, y) \in G \cap B((\bar x, \bar y), r)$. If not, there are $(x_k, y_k) \to (\bar x, \bar y)$ in $G$ and $(v_k, u_k) \in \hat N_G(x_k, y_k)$ with $\lVert u_k \rVert > k \lVert v_k \rVert$. The cone is invariant under scaling, so we take $\lVert u_k \rVert = 1$. Then $v_k \to 0$, and a subsequence has $u_k \to u$ with $\lVert u \rVert = 1$. So $(0, u) \in N_G(\bar x, \bar y)$, that is, $0 \in D^* F(\bar x \mid \bar y)(-u)$, against @eq:vrnl-mordukhovich.

Step 2. Put $\kappa' = \kappa + 2$ and $\gamma = r / (4 (2 \kappa' + 1))$. Let $(x, y_0) \in G$ and $y \in \mathbb{R}^m$ with $\lVert x - \bar x \rVert < \gamma$, $\lVert y_0 - \bar y \rVert < \gamma$ and $\lVert y - \bar y \rVert < \gamma$. We show that $\operatorname{dist}(x, F^{-1}(y)) \le \kappa' \varepsilon_0$, where $\varepsilon_0 = \lVert y - y_0 \rVert$. If $\varepsilon_0 = 0$ this holds, so let $\varepsilon_0 > 0$. The set $G$ is closed, so it is complete for the metric $d((x_1, y_1), (x_2, y_2)) = \lVert x_1 - x_2 \rVert + \lVert y_1 - y_2 \rVert$. The function $\varphi(x', y') = \lVert y' - y \rVert$ on $G$ is continuous and nonnegative, and $\varphi(x, y_0) = \varepsilon_0 \le \inf \varphi + \varepsilon_0$. By @thm:cvsd-ekeland with $\varepsilon = \varepsilon_0$ and $\lambda = \kappa' \varepsilon_0$ there is $z = (x_1, y_1) \in G$ with
$$ d(z, (x, y_0)) \le \kappa' \varepsilon_0 , \qquad \varphi(p) + \tfrac{1}{\kappa'} d(p, z) > \varphi(z) \quad \text{for } p \in G , \ p \ne z . $$
If $y_1 = y$, then $x_1 \in F^{-1}(y)$ and $\lVert x_1 - x \rVert \le \kappa' \varepsilon_0$, as claimed.

Suppose $y_1 \ne y$. Then $z$ minimizes $\iota_G + \psi$ on $\mathbb{R}^n \times \mathbb{R}^m$, where $\psi(x', y') = \lVert y' - y \rVert + \frac{1}{\kappa'} (\lVert x' - x_1 \rVert + \lVert y' - y_1 \rVert)$ is Lipschitz. So $0 \in \hat\partial (\iota_G + \psi)(z)$. Fix $\eta > 0$ below $1 / ((\kappa + 1)(\kappa + 2))$, $r / 2$ and $\lVert y_1 - y \rVert$. @lem:vrnl-fuzzy-sum gives $z' \in G$ and $p' = (x'', y'')$, both within $\eta$ of $z$, with $(v, u) \in \hat N_G(z')$ and $(a, b) \in \hat\partial \psi(p')$, and $\lVert (v + a, u + b) \rVert < \eta$. Here we used part 3 of @prop:vrnl-limiting-subgradients for $\iota_G$.

We bound $(a, b)$. The function $\psi$ is $\frac{1}{\kappa'}$-Lipschitz in $x'$, so the argument of part 6 of @prop:vrnl-limiting-subgradients gives $\lVert a \rVert \le 1/\kappa'$. As $\lVert y'' - y_1 \rVert < \lVert y_1 - y \rVert$, we have $y'' \ne y$. Put $e = (y'' - y)/\lVert y'' - y \rVert$. For small $t > 0$, $\psi(x'', y'' - t e) - \psi(p') \le -t + t / \kappa'$, while the definition of $\hat\partial \psi(p')$ gives a lower bound $-t \langle b, e \rangle - o(t)$. So $\lVert b \rVert \ge \langle b, e \rangle \ge 1 - 1/\kappa'$. Then
$$ \lVert v \rVert < \frac{1}{\kappa'} + \eta , \qquad \lVert u \rVert > 1 - \frac{1}{\kappa'} - \eta . $$
The point $z'$ is near $(\bar x, \bar y)$. Indeed $\varepsilon_0 < 2 \gamma$, so $\lVert z - (\bar x, \bar y) \rVert \le 2 \gamma + d(z, (x, y_0)) < 2 \gamma (1 + \kappa') < r / 2$, and $\lVert z' - z \rVert < r / 2$. Step 1 gives $\lVert u \rVert \le \kappa \lVert v \rVert$, so $1 - \frac{1}{\kappa + 2} - \eta < \frac{\kappa}{\kappa + 2} + \kappa \eta$. This says $\frac{1}{\kappa + 2} < (\kappa + 1) \eta$, against the choice of $\eta$. So $y_1 = y$.

Step 3. Let $\tau = \gamma / 3$, $x \in B(\bar x, \tau)$ and $y \in B(\bar y, \tau)$. If $\operatorname{dist}(y, F(x)) < \gamma / 2$, each $y_0 \in F(x)$ with $\lVert y - y_0 \rVert < \gamma / 2$ has $\lVert y_0 - \bar y \rVert < \gamma$, and step 2 gives $\operatorname{dist}(x, F^{-1}(y)) \le \kappa' \lVert y - y_0 \rVert$. The infimum over these $y_0$ gives $\operatorname{dist}(x, F^{-1}(y)) \le \kappa' \operatorname{dist}(y, F(x))$. If $\operatorname{dist}(y, F(x)) \ge \gamma / 2$, step 2 at $(\bar x, \bar y)$ gives $\operatorname{dist}(\bar x, F^{-1}(y)) \le \kappa' \tau$. Then
$$ \operatorname{dist}(x, F^{-1}(y)) < (1 + \kappa') \tau \le \kappa' \frac{\gamma}{2} \le \kappa' \operatorname{dist}(y, F(x)) , $$
since $\kappa' \ge 2$. So $F$ is metrically regular at $\bar x$ for $\bar y$ with the constant $\kappa + 2$.
:::

The theorem replaces the scan over a neighborhood in @def:vrnl-metric-regularity by one test at the point. The proof needs finite dimensions in step 1, where bounded sequences of normals have convergent subsequences. In infinite dimensions the limiting normal cone can be too small. A. D. Ioffe notes that the limiting Fréchet subdifferential of $-\lVert \cdot \rVert$ on $C[0, 1]$ is empty at every point [@ioffe2016]. Ioffe reports that Mordukhovich announced a form of this theorem in a book of 1988, and he points also to a paper of 1993 [@ioffe2016; @mordukhovich1993]. He adds that the main step, the lower estimate, is immediate from his own earlier work.

## Constraint systems

Let $g \colon \mathbb{R}^n \to \mathbb{R}^p$ and $h \colon \mathbb{R}^n \to \mathbb{R}^q$ be $C^1$, and define $F \colon \mathbb{R}^n \rightrightarrows \mathbb{R}^p \times \mathbb{R}^q$ by
$$ F(x) = \{ (y, z) : g(x) \le y , \ h(x) = z \} . $$
Then $F^{-1}(y, z)$ is the set of the points that satisfy the perturbed constraints $g(x) \le y$ and $h(x) = z$. The graph of $F$ is closed. To compute its normals we straighten it by a change of variables.

::: lemma lem:vrnl-diffeo (Normals under a change of variables) {lean="none: Mathlib has no Fréchet normal cone of a set"}
Let $W, W' \subseteq \mathbb{R}^N$ be open, and let $\Psi \colon W \to W'$ be a $C^1$ bijection with a $C^1$ inverse. Let $S \subseteq W$ and $p \in S$. Then
$$ \hat N_S(p) = \Psi'(p)^{\mathsf T} \hat N_{\Psi(S)}(\Psi(p)) , \qquad N_S(p) = \Psi'(p)^{\mathsf T} N_{\Psi(S)}(\Psi(p)) , $$
the second when $S$ is locally closed at $p$.
:::

::: proof
Let $q \in S$ and $\zeta \in \hat N_{\Psi(S)}(\Psi(q))$. Near $q$ the maps $\Psi$ and $\Psi^{-1}$ are Lipschitz, so $\lVert \Psi(u) - \Psi(q) \rVert$ and $\lVert u - q \rVert$ are within constant factors of each other. For $u \in S$ near $q$,
$$ \langle \Psi'(q)^{\mathsf T} \zeta, u - q \rangle = \langle \zeta, \Psi(u) - \Psi(q) \rangle + o(\lVert u - q \rVert) \le o(\lVert u - q \rVert) . $$
So $\Psi'(q)^{\mathsf T} \zeta \in \hat N_S(q)$. The same argument for $\Psi^{-1}$, whose derivative at $\Psi(q)$ is $\Psi'(q)^{-1}$, gives the reverse inclusion. For the limiting cones, the map $q \mapsto \Psi'(q)^{\mathsf T}$ is continuous with invertible values, so $v_k = \Psi'(q_k)^{\mathsf T} \zeta_k$ converges exactly when $\zeta_k$ converges. The set $\Psi(S)$ is locally closed at $\Psi(p)$, since $\Psi$ is a homeomorphism.
:::

::: corollary cor:vrnl-mfcq (Regularity of constraint systems) {lean="none: Mathlib has no metric regularity of a set-valued map"}
Let $g$, $h$ and $F$ be as above, and let $g(\bar x) \le 0$, $h(\bar x) = 0$. Then $F$ is metrically regular at $\bar x$ for $(0, 0)$ if and only if the [[mfcq|Mangasarian-Fromovitz condition]] of @def:kkt-mfcq holds at $\bar x$.
:::

::: proof
Let $\mathcal A = \{ i : g_i(\bar x) = 0 \}$ be the set of the active indices of @def:kkt-active. The map $\Psi(x, y, z) = (x, y - g(x), z - h(x))$ is $C^1$ with the $C^1$ inverse $(x, a, b) \mapsto (x, a + g(x), b + h(x))$. It maps $G = \operatorname{gra} F$ onto the closed convex set $K = \mathbb{R}^n \times \mathbb{R}^p_+ \times \{ 0 \}$, and $p = (\bar x, 0, 0)$ to $(\bar x, -g(\bar x), 0)$. By part 5 of @prop:vrnl-limiting-subgradients, $N_K$ is the convex normal cone:
$$ N_K(\bar x, -g(\bar x), 0) = \{ 0 \} \times \{ a \in \mathbb{R}^p : a \le 0 , \ a_i = 0 \text{ for } i \notin \mathcal A \} \times \mathbb{R}^q . $$
The transpose of $\Psi'(p)$ maps $(0, a, b)$ to $(- g'(\bar x)^{\mathsf T} a - h'(\bar x)^{\mathsf T} b, a, b)$. By @lem:vrnl-diffeo,
$$ N_G(p) = \{ (- g'(\bar x)^{\mathsf T} a - h'(\bar x)^{\mathsf T} b, a, b) : a \le 0 , \ a_i = 0 \text{ for } i \notin \mathcal A , \ b \in \mathbb{R}^q \} . $$
Put $\lambda = -a$ and $\mu = -b$. By @thm:vrnl-mordukhovich, $F$ is metrically regular exactly when this holds:
$$ \sum_{i \in \mathcal A} \lambda_i \nabla g_i(\bar x) + \sum_{j} \mu_j \nabla h_j(\bar x) = 0 , \ \lambda \ge 0 \implies \lambda = 0 , \ \mu = 0 . $$ {#eq:vrnl-positive-independence}
Let MFCQ hold with the direction $d$. If the sum in @eq:vrnl-positive-independence is $0$, its inner product with $d$ gives $\sum_{i \in \mathcal A} \lambda_i \langle \nabla g_i(\bar x), d \rangle = 0$ with negative factors, so $\lambda = 0$. Then $\mu = 0$, as the $\nabla h_j(\bar x)$ are linearly independent.

Conversely, let @eq:vrnl-positive-independence hold. With $\lambda = 0$ it says that the $\nabla h_j(\bar x)$ are linearly independent. Let $P$ be the orthogonal projection onto $\ker h'(\bar x)$. If $\mathcal A = \varnothing$, then $d = 0$ satisfies MFCQ. Otherwise apply @cor:cvxs-gordan to the matrix with the rows $(P \nabla g_i(\bar x))^{\mathsf T}$, $i \in \mathcal A$. If some $\lambda \ge 0$, $\lambda \ne 0$ has $\sum_{i \in \mathcal A} \lambda_i P \nabla g_i(\bar x) = 0$, then $\sum_{i \in \mathcal A} \lambda_i \nabla g_i(\bar x)$ lies in the span of the $\nabla h_j(\bar x)$, against @eq:vrnl-positive-independence. So some $d'$ has $\langle P \nabla g_i(\bar x), d' \rangle < 0$ for $i \in \mathcal A$. Then $d = P d'$ lies in $\ker h'(\bar x)$ and $\langle \nabla g_i(\bar x), d \rangle = \langle P \nabla g_i(\bar x), d' \rangle < 0$, so MFCQ holds.
:::

## Two inequality systems

Take $p = 2$ and $q = 0$. The regular system is $g_1 = x_1^2 - x_2$ and $g_2 = x_1 + x_2 - 2$ at $\bar x = (1, 1)$, where both constraints are active. The gradients are $(2, -1)$ and $(1, 1)$, and $d = (-1, 0)$ gives $\langle \nabla g_1, d \rangle = -2$ and $\langle \nabla g_2, d \rangle = -1$. So MFCQ holds and the system is metrically regular. The cusp is $g_1 = -x_2$ and $g_2 = x_2 - x_1^3$ at $0$, with the feasible set $\{ 0 \le x_2 \le x_1^3 \}$. The gradients $(0, -1)$ and $(0, 1)$ have the sum $0$, so @eq:vrnl-positive-independence fails with $\lambda = (1, 1)$, and the system is not regular.

We can see the failure directly. For $y = (-t, 0)$ with $t > 0$ the perturbed set is $\{ t \le x_2 \le x_1^3 \}$, and its point nearest to $0$ is $(t^{1/3}, t)$. The residual at $x = 0$ is $\operatorname{dist}(y, F(0)) = t$. So the ratio in @eq:vrnl-regular is $\sqrt{t^{2/3} + t^2} / t \approx t^{-2/3}$, which is $100.005$ at $t = 10^{-3}$. At $x = (-s, 0)$ and $y = 0$ the residual is $s^3$ and the distance is $s$, with the ratio $s^{-2}$.

The function `KappaGrid` computes the largest ratio over a grid of $7$ points per axis. The points $x$ fill the square of half side $r$ around $\bar x$, and the points $y$ fill the square of half side $r$ around $0$. The distance comes from a scan over $x_1$.

```go file=examples/C17/variational/variational.go region=grid
pt := func(i int) float64 { return -r + 2*r*float64(i)/float64(n-1) }
kappa := 0.0
for i := 0; i < n; i++ {
    for j := 0; j < n; j++ {
        x := [2]float64{xbar[0] + pt(i), xbar[1] + pt(j)}
        for k := 0; k < n; k++ {
            for l := 0; l < n; l++ {
                y := [2]float64{pt(k), pt(l)}
                if res := s.Residual(y, x); res > 1e-12 {
                    kappa = math.Max(kappa, s.Dist(y, x)/res)
                }
            }
        }
    }
}
```

| System | $r = 0.1$ | $r = 0.05$ |
|---|---|---|
| regular at $(1, 1)$ | $0.7071$ | $0.7071$ |
| cusp at $0$ | $900.099$ | $3600.504$ |

For the cusp the grid contains $x = (-r/3, 0)$ and $y = 0$, with the ratio $9 / r^2$. The ratio grows as the square shrinks, as it must when no constant works.

::: check chk:vrnl-coderivative
1. Compute $D^* F(0 \mid 0)$ for $F(x) = x^2$ on $\mathbb{R}$, and test @eq:vrnl-mordukhovich.
2. Let $F(x) = [x, \infty)$ on $\mathbb{R}$, a map with a closed graph. Compute $N_{\operatorname{gra} F}(0, 0)$ and decide whether $F$ is metrically regular at $0$ for $0$.
3. Check MFCQ at $(1, 1)$ for the single constraint $g(x) = x_1^2 + x_2^2 - 2 \le 0$.
:::
