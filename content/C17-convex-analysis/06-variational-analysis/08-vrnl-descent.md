---
title: Descent methods and finite length
---

A descent method lowers $f$ at each step, and its steps tend to $0$. Still, the iterates may circle forever. @sec:ncvx-stationary recalls the hat of Absil, Mahony and Andrews, a smooth function. Some of its gradient curves spiral toward the unit circle, and every point of the circle is a limit point of them [@absil2005]. The Kurdyka-Łojasiewicz inequality rules this out: it bounds the length of the path by the drop in value. This section proves the bound for nonsmooth functions, with the limiting subdifferential in place of the gradient.

We work in $\mathbb{R}^n$, and $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ is proper and lower semicontinuous. A point $x$ is critical for $f$ if $0 \in \partial_L f(x)$.

## The inequality

The [[kurdyka-lojasiewicz-inequality|KL inequality]] of @sec:ncvx-pl asks for a concave $\psi$ with $\psi(0) = 0$ and $\psi' > 0$ such that $\lVert \nabla (\psi \circ (f - f(\bar x)))(x) \rVert \ge 1$ near $\bar x$ where $f(x) > f(\bar x)$. For nonsmooth $f$ we replace $\lVert \nabla f(x) \rVert$ by the distance from $0$ to $\partial_L f(x)$, as Attouch, Bolte and Svaiter do in their Definition 2.4 [@attouchboltesvaiter2013]. Let $\bar x \in \operatorname{dom} \partial_L f$. A desingularizing function on $[0, \eta)$ is a continuous concave $\varphi \colon [0, \eta) \to [0, \infty)$ with $\varphi(0) = 0$, of class $C^1$ on $(0, \eta)$ with $\varphi' > 0$. The function $f$ has the KL property at $\bar x$ if some $\eta \in (0, \infty]$, neighborhood $U$ of $\bar x$ and desingularizing $\varphi$ on $[0, \eta)$ give
$$ \varphi'(f(x) - f(\bar x)) \operatorname{dist}(0, \partial_L f(x)) \ge 1 \qquad \text{for } x \in U , \ f(\bar x) < f(x) < f(\bar x) + \eta . $$ {#eq:vrnl-kl}
If $f$ is $C^1$, then $\partial_L f(x) = \{ \nabla f(x) \}$ by @lem:vrnl-smooth-sum with $h = 0$, and @eq:vrnl-kl is the inequality of @sec:ncvx-pl with $\psi = \varphi$. At a point $\bar x$ that is not critical, the property holds with a linear $\varphi$ [@attouchbolteredontsoubeyran2010]. Indeed, suppose that for each $k$ some $x_k$ with $\lVert x_k - \bar x \rVert < 1/k$ and $f(\bar x) < f(x_k) < f(\bar x) + 1/k$ has some $v_k \in \partial_L f(x_k)$ with $\lVert v_k \rVert < 1/k$. Then part 2 of @prop:vrnl-limiting-subgradients gives $0 \in \partial_L f(\bar x)$. So for some $k$ the distance is at least $1/k$ on the set of @eq:vrnl-kl with $\eta = 1/k$ and $U = B(\bar x, 1/k)$, and $\varphi(s) = k s$ works.

## Finite length

::: theorem thm:vrnl-finite-length (Finite length of descent sequences) {lean="none: Mathlib has no limiting subdifferential"}
Let $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ be proper and lower semicontinuous, and let $a, b > 0$. Let $(x_k)$ be a bounded sequence with $x_0 \in \operatorname{dom} f$ such that for all $k$:

1. $f(x_{k+1}) + a \lVert x_{k+1} - x_k \rVert^2 \le f(x_k)$;
2. some $w_{k+1} \in \partial_L f(x_{k+1})$ has $\lVert w_{k+1} \rVert \le b \lVert x_{k+1} - x_k \rVert$.

Let $f$ be continuous along the sequence: $f(x_{k_j}) \to f(\tilde x)$ whenever $x_{k_j} \to \tilde x$. Let $f$ have the KL property at each limit point of $(x_k)$. Then $\sum_k \lVert x_{k+1} - x_k \rVert < \infty$, the sequence converges, and its limit is a critical point of $f$.
:::

::: proof
Put $\Delta_k = \lVert x_k - x_{k-1} \rVert$. As $(x_k)$ is bounded, a subsequence has $x_{k_j} \to \tilde x$. By condition 1 the values $f(x_k)$ decrease, and $f(x_{k_j}) \to f(\tilde x)$, so $f(x_k) \downarrow \tilde f = f(\tilde x)$, a finite number. Summing condition 1 gives $a \sum_k \Delta_{k+1}^2 \le f(x_0) - \tilde f$, so $\Delta_k \to 0$. Then $\lVert w_{k_j} \rVert \le b \Delta_{k_j} \to 0$, and part 2 of @prop:vrnl-limiting-subgradients gives $0 \in \partial_L f(\tilde x)$. So $\tilde x \in \operatorname{dom} \partial_L f$.

Case A: $f(x_K) = \tilde f$ for some $K$. Then $f(x_k) = \tilde f$ for $k \ge K$, and condition 1 gives $\Delta_{k+1} = 0$. The sequence is constant from $K$ on, and its limit is $\tilde x$.

Case B: $f(x_k) > \tilde f$ for all $k$. Take $\eta$, $U$ and $\varphi$ from @eq:vrnl-kl at $\tilde x$, and $\rho > 0$ with $B(\tilde x, \rho) \subseteq U$. Put $r_k = f(x_k) - \tilde f > 0$, so $r_k \downarrow 0$. Let $k \ge 1$ with $x_k \in B(\tilde x, \rho)$ and $r_k < \eta$. Then @eq:vrnl-kl and condition 2 give $1 \le \varphi'(r_k) \lVert w_k \rVert \le \varphi'(r_k) \, b \Delta_k$, so $\Delta_k > 0$. As $\varphi$ is concave, condition 1 gives
$$ \varphi(r_k) - \varphi(r_{k+1}) \ge \varphi'(r_k)(r_k - r_{k+1}) \ge \varphi'(r_k) \, a \Delta_{k+1}^2 \ge \frac{a \Delta_{k+1}^2}{b \Delta_k} . $$
Put $\Phi_k = \varphi(r_k)$. Then $\Delta_{k+1}^2 \le \Delta_k \cdot \frac{b}{a} (\Phi_k - \Phi_{k+1})$, and $2 \sqrt{s t} \le s + t$ gives
$$ 2 \Delta_{k+1} \le \Delta_k + \frac{b}{a} (\Phi_k - \Phi_{k+1}) . $$ {#eq:vrnl-length-step}
As $r_k \to 0$, $\Phi_k \to 0$ by the continuity of $\varphi$ at $0$. Choose $N = k_j \ge 1$ so large that $r_N < \eta$ and
$$ \lVert x_N - \tilde x \rVert + \Delta_N + \frac{b}{a} \Phi_N < \rho . $$
We show by induction that $x_k \in B(\tilde x, \rho)$ for all $k \ge N$. This holds for $k = N$. Let it hold for $N, \ldots, k - 1$. Then @eq:vrnl-length-step holds for these indices, as $r_i \le r_N < \eta$. Summing it from $N$ to $k - 1$ gives
$$ 2 \sum_{i = N + 1}^{k} \Delta_i \le \sum_{i = N}^{k - 1} \Delta_i + \frac{b}{a} (\Phi_N - \Phi_k) , \qquad \text{so} \qquad \sum_{i = N + 1}^{k} \Delta_i \le \Delta_N + \frac{b}{a} \Phi_N . $$
So $\lVert x_k - \tilde x \rVert \le \lVert x_N - \tilde x \rVert + \sum_{i = N + 1}^{k} \Delta_i < \rho$, which completes the induction. The bound on the sums holds for all $k$, so $\sum \Delta_i < \infty$. Then $(x_k)$ is a Cauchy sequence, and its limit is the limit point $\tilde x$, which is critical.
:::

Each hypothesis has a role. Take $f(x) = e^{-x}$ and $x_k = \log(k + 1)$, so $f(x_k) = 1/(k + 1)$ and $\Delta_{k+1} = \log(1 + u)$ with $u = 1/(k + 1)$. From $u/(1 + u) \le \log(1 + u) \le u$ we get $f(x_k) - f(x_{k+1}) = u^2/(1 + u) \ge \frac12 \Delta_{k+1}^2$ and $\lvert f'(x_{k+1}) \rvert = u/(1 + u) \le \Delta_{k+1}$. So conditions 1 and 2 hold with $a = \frac12$ and $b = 1$, but the sequence is unbounded and $\sum \Delta_k = \infty$. The KL property fails on the hat, where gradient curves have infinite length (@exr:vrnl-mexican-hat). In the proof, continuity along the sequence ties $\tilde f$ to the value at the limit, which @eq:vrnl-kl compares with $f(x)$. @fig:vrnl-length sets a path of finite length beside a gradient curve on the hat.

::: figure fig:vrnl-length {fig=c17-vrnl-length width=0.8}
Left: the iterates of the sparse projected gradient method below, in the coordinates $x_2$ and $x_3$, from $0$ to the limit $(0.975470, -1.048294)$. The path has the finite length $1.433667$. Right: the curve $r^2 = 1 - 1/\theta$ on the hat of Absil, Mahony and Andrews, a gradient curve that winds toward the unit circle (dashed) with infinite length.
:::

## Semialgebraic functions

A function $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ is semialgebraic if its graph is a semialgebraic subset of $\mathbb{R}^{n+1}$. Polynomials are semialgebraic, and so are indicators of semialgebraic sets and finite sums of semialgebraic functions [@attouchbolteredontsoubeyran2010].

::: theorem thm:vrnl-semialgebraic-kl (KL property of semialgebraic functions) {lean="none: Mathlib has no limiting subdifferential and no semialgebraic functions"}
Let $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ be proper, lower semicontinuous and semialgebraic. Then $f$ has the KL property at each point of $\operatorname{dom} \partial_L f$, with $\varphi(s) = c s^{1 - \theta}$ for some $c > 0$ and $\theta \in [0, 1) \cap \mathbb{Q}$.
:::

This theorem is stated, and we do not prove it here. Attouch, Bolte, Redont and Soubeyran state it in their Section 4.3, and they cite, among others, Bolte, Daniilidis and Lewis for it [@attouchbolteredontsoubeyran2010; @boltedaniilidislewis2007]. For the smooth case, Attouch, Bolte and Svaiter refer to Łojasiewicz and to Kurdyka, whose paper treats functions definable in o-minimal structures [@attouchboltesvaiter2013; @kurdyka1998].

## Sparse least squares

Let $A$ be an $m \times n$ matrix, $b \in \mathbb{R}^m$, $h(x) = \frac12 \lVert A x - b \rVert^2$ and $S = \{ x : x \text{ has at most } s \text{ nonzero entries} \}$, a closed set. We minimize $f = h + \iota_S$ by the projected gradient method, which starts at some $x_0 \in S$ and takes
$$ x_{k+1} \in P_S(x_k - \gamma \nabla h(x_k)) , \qquad 0 < \gamma < 1/L , $$
where $L$ is the largest eigenvalue of $A^{\mathsf T} A$ and $P_S(z)$ is the set of the points of $S$ nearest to $z$. A point of $P_S(z)$ keeps $s$ entries of $z$ of largest absolute value. On ties there are several, and any choice works below. Attouch, Bolte and Svaiter treat this method in their Theorem 5.3 [@attouchboltesvaiter2013]. We check the hypotheses of @thm:vrnl-finite-length.

Condition 1. The point $x_{k+1}$ minimizes $\langle \nabla h(x_k), u - x_k \rangle + \frac{1}{2 \gamma} \lVert u - x_k \rVert^2$ over $u \in S$, and $u = x_k \in S$ gives the value $0$. On $S$ we have $f = h$. With @thm:cvxf-descent-lemma, as $\nabla h$ is $L$-Lipschitz,
$$ h(x_{k+1}) \le h(x_k) + \langle \nabla h(x_k), x_{k+1} - x_k \rangle + \frac{L}{2} \lVert x_{k+1} - x_k \rVert^2 \le h(x_k) - a \lVert x_{k+1} - x_k \rVert^2 , $$
with $a = \frac12 (1/\gamma - L) > 0$.

Condition 2. The point $x_{k+1}$ minimizes $\iota_S(u) + \frac{1}{2 \gamma} \lVert u - x_k + \gamma \nabla h(x_k) \rVert^2$. By part 4 of @prop:vrnl-limiting-subgradients (Fermat's rule), @lem:vrnl-smooth-sum and part 3, $-(x_{k+1} - x_k)/\gamma - \nabla h(x_k) \in N_S(x_{k+1})$. As $h$ is $C^1$, @lem:vrnl-smooth-sum gives $\partial_L f(x_{k+1}) = \nabla h(x_{k+1}) + N_S(x_{k+1})$, so
$$ w_{k+1} = \nabla h(x_{k+1}) - \nabla h(x_k) - \frac{x_{k+1} - x_k}{\gamma} \in \partial_L f(x_{k+1}) , \qquad \lVert w_{k+1} \rVert \le \Bigl( L + \frac{1}{\gamma} \Bigr) \lVert x_{k+1} - x_k \rVert . $$
Continuity. The iterates lie in the closed set $S$, where $f = h$ is continuous.

Boundedness. Let every set of $s$ columns of $A$ be linearly independent. On the points of $S$ with a given support $T$, $h(x) \ge \frac12 (\sigma_T \lVert x \rVert - \lVert b \rVert)^2$ when $\sigma_T \lVert x \rVert \ge \lVert b \rVert$, where $\sigma_T > 0$ is the least singular value of the columns in $T$. As $h(x_k) \le h(x_0)$ and there are finitely many supports, $(x_k)$ is bounded.

KL. The function $h$ is a polynomial and $S$ is a finite union of coordinate subspaces, so $f$ is semialgebraic. Attouch, Bolte and Svaiter note this for the counting function $\lVert x \rVert_0$ in their Example 5.4 [@attouchboltesvaiter2013]. The limit points are critical, so they lie in $\operatorname{dom} \partial_L f$, and @thm:vrnl-semialgebraic-kl applies.

So the iterates converge to a critical point of $f$, and the path has finite length. Take
$$ A = \begin{pmatrix} 1 & 0.2 & 0 & 0.5 \\ 0 & 1 & 0.3 & -0.4 \\ 0.4 & 0 & 1 & 0.6 \end{pmatrix} , \qquad b = (1, 0.5, -1) , \qquad s = 2 . $$
Any two columns are linearly independent. Here $L = 2.1168$, and we take $\gamma = 0.9/L = 0.425170$, so $a = L/18 = 0.1176$. From $x_0 = 0$ the function `Sparse` runs the method, and `ProjectSparse` keeps the lower index on ties.

```go file=examples/C17/variational/variational.go region=sparse
xs := [][]float64{x0}
x := x0
for k := 0; k < steps; k++ {
    _, g := Objective(a, b, x)
    z := make([]float64, len(x))
    for j := range x {
        z[j] = x[j] - gamma*g[j]
    }
    x = ProjectSparse(z, s)
    xs = append(xs, x)
}
```

The support $\{ 2, 3 \}$ is fixed from the first step on. The values $h(x_k)$ are $1.125$, $0.694454$, $0.500119$ for $k = 0, 1, 2$. After $200$ steps $x = (0, 0.975470, -1.048294, 0)$ with $h = 0.338061$, and this point is a fixed point of the method. It is critical, but it is not the global minimizer: with the support $\{ 1, 4 \}$ the least value of $h$ is $0.1875$. Condition 1 holds at every step. The path has the length $1.433667$, while $\lVert x_{200} - x_0 \rVert = 1.431943$, so the path is nearly straight.

::: check chk:vrnl-descent
1. Show that $f(x) = \lvert x \rvert$ has the KL property at $0$, and find $\varphi$.
2. For gradient descent $x_{k+1} = x_k - \gamma \nabla f(x_k)$ on an $L$-smooth $f$ with $0 < \gamma < 2/L$, find $a$ and $b$ of @thm:vrnl-finite-length.
3. Why does the proof treat the case $f(x_K) = \tilde f$ apart?
:::
