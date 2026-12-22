---
title: Sesquilinear forms
---

An energy such as $\int |\nabla u|^2$ is a quadratic expression in $u$, defined on a subspace of a Hilbert space. This section names such expressions and the property, closedness, that makes them the energies of self-adjoint operators.

::: definition def:qfrm-form (Sesquilinear form)
Let $Q$ be a dense subspace of $\mathcal{H}$. A **sesquilinear form** with the **form domain** $Q(q) = Q$ is a map $q : Q \times Q \to \mathbb{C}$ that is antilinear in the first argument and linear in the second. It is symmetric if $q(u, v) = \overline{q(v, u)}$, and it is bounded below by $m \in \mathbb{R}$ if $q(u) \ge m \lVert u \rVert^2$ for all $u \in Q$, where $q(u) = q(u, u)$.
:::

In this chapter a form is a sesquilinear form that is symmetric and bounded below. A symmetric form is determined by its values $q(u)$, by the polarization identity $q(u, v) = \frac14 \sum_{k=0}^{3} i^k q(i^k u + v)$.

::: definition def:qfrm-semibounded (Semibounded operator)
A symmetric operator $S$ is **semibounded**, bounded below by $m$, if $\langle u, S u \rangle \ge m \lVert u \rVert^2$ for all $u \in D(S)$. We then write $S \ge m$. The form of $S$ is $q_S(u, v) = \langle u, S v \rangle$ with $Q(q_S) = D(S)$.
:::

For a self-adjoint $A$ the lower bound is read off the spectrum: $A \ge m$ if and only if $\sigma(A) \subset [m, \infty)$, and
$$ \inf \sigma(A) = \inf \{ \langle x, A x \rangle : x \in D(A), \ \lVert x \rVert = 1 \} . $$ {#eq:qfrm-bottom}
Indeed $\langle x, A x \rangle = \int \lambda \, d\mu_x(\lambda)$ for $x \in D(A)$ by @prop:spub-integral, and $\mu_x$ lives on $\sigma(A)$ by @prop:spub-spectrum-support, so the integral is at least $\inf \sigma(A) \, \lVert x \rVert^2$. If $\lambda_0 \in \sigma(A)$ and $\varepsilon > 0$, the projection $E((\lambda_0 - \varepsilon, \lambda_0 + \varepsilon))$ is not $0$ by the same proposition, and a unit vector $x$ in its range has $\langle x, A x \rangle \le \lambda_0 + \varepsilon$.

## Closed forms

Let $q$ be bounded below by $m$. The inner product $\langle u, v \rangle_q = q(u, v) + (1 - m) \langle u, v \rangle$ on $Q(q)$ has the form norm
$$ \lVert u \rVert_q = \big( q(u) + (1 - m) \lVert u \rVert^2 \big)^{1/2} \ge \lVert u \rVert . $$
Another lower bound $m' < m$ gives an equivalent norm, since $q(u) + (1 - m') \lVert u \rVert^2 \le (1 + m - m') \lVert u \rVert_q^2$.

::: definition def:qfrm-closed (Closed form)
A form $q$ bounded below is a **closed sesquilinear form**, or closed, if $Q(q)$ is complete in the form norm.
:::

::: definition def:qfrm-form-core (Closable form, form core)
A form $q$ is closable if it has a closed extension, a closed form $p$ with $Q(q) \subset Q(p)$ and $p = q$ on $Q(q)$. The smallest closed extension is the closure $\bar q$. A subspace $D \subset Q(p)$ of a closed form $p$ is a **form core** of $p$ if it is dense in $Q(p)$ for the form norm.
:::

A form $q$ bounded below by $m$ is closable if and only if
$$ u_n \in Q(q) , \quad \lVert u_n \rVert \to 0 , \quad q(u_n - u_k) \to 0 \text{ as } n, k \to \infty \quad \text{imply} \quad q(u_n) \to 0 . $$ {#eq:qfrm-closable}
To see this, let $\hat Q$ be the completion of $Q(q)$ in the form norm. The inclusion of $Q(q)$ in $\mathcal{H}$ has norm at most $1$, so it extends to a map $\iota : \hat Q \to \mathcal{H}$ of norm at most $1$. A sequence as in @eq:qfrm-closable is Cauchy in the form norm, and its limit $x \in \hat Q$ has $\iota x = 0$. So @eq:qfrm-closable says that $\iota$ is injective. If it is, $\bar q(\iota x) = \lVert x \rVert_{\hat Q}^2 - (1 - m) \lVert \iota x \rVert^2$ on $\iota(\hat Q)$ is a closed extension, and $Q(q)$ is a form core of it. Every closed extension $p$ contains it: a form Cauchy sequence in $Q(q)$ that tends to $u$ in $\mathcal{H}$ converges in $Q(p)$, and its limit there is $u$, since $\lVert \cdot \rVert_p \ge \lVert \cdot \rVert$. Conversely, if $p$ is a closed extension, a sequence as in @eq:qfrm-closable converges in $Q(p)$ to some $v$, and $v = 0$ as the limit in $\mathcal{H}$, so $q(u_n) \to 0$.

The next proposition is the form of closedness that the rest of the chapter uses. A closed form cannot jump up at a limit (@fig:qfrm-closed).

::: proposition prop:qfrm-lower-semicontinuous (Closed means lower semicontinuous)
A form $q$ bounded below is closed if and only if it has the following property: if $u_n \in Q(q)$, $u_n \to u$ in $\mathcal{H}$ and $L = \liminf q(u_n) < \infty$, then $u \in Q(q)$ and $q(u) \le L$.
:::

::: proof
Both properties stay the same if $c \lVert u \rVert^2$ is added to $q$, so we may assume $q(u) \ge \lVert u \rVert^2$ and $\lVert u \rVert_q^2 = q(u)$.

Assume the property, and let $(u_n)$ be Cauchy in the form norm. It is Cauchy in $\mathcal{H}$, with a limit $u$. Given $\varepsilon > 0$, choose $N$ with $q(u_k - u_n) \le \varepsilon^2$ for $k, n \ge N$. For a fixed $n \ge N$, $u_k - u_n \to u - u_n$ as $k \to \infty$, so the property gives $u - u_n \in Q(q)$ and $q(u - u_n) \le \varepsilon^2$. So $u \in Q(q)$ and $u_n \to u$ in the form norm.

Conversely let $q$ be closed, $u_n \to u$ in $\mathcal{H}$ and $L < \infty$. Pass to a subsequence with $q(u_n) \to L$. Let $C_N$ be the set of convex combinations of the $u_n$ with $n \ge N$, and $d_N = \inf \{ \lVert v \rVert_q : v \in C_N \}$. Then $d_N$ increases with $N$, and $d_N^2 \le \inf_{n \ge N} q(u_n) \le L$, so $d_N \to d$ with $d^2 \le L$. Choose $v_N \in C_N$ with $\lVert v_N \rVert_q^2 \le d_N^2 + 1/N$. For $M \ge N$ the midpoint $\frac12 (v_N + v_M)$ lies in $C_N$, so its form norm is at least $d_N$, and the parallelogram law gives
$$ \lVert v_N - v_M \rVert_q^2 = 2 \lVert v_N \rVert_q^2 + 2 \lVert v_M \rVert_q^2 - 4 \big\lVert \tfrac12 (v_N + v_M) \big\rVert_q^2 \le 2 (d_M^2 - d_N^2) + \tfrac{2}{N} + \tfrac{2}{M} . $$
So $(v_N)$ is Cauchy in the form norm and converges in $Q(q)$ to some $w$ with $\lVert w \rVert_q = d$. In $\mathcal{H}$, $v_N$ is a convex combination of points $u_n$ with $n \ge N$, so $\lVert v_N - u \rVert \le \sup_{n \ge N} \lVert u_n - u \rVert \to 0$. Hence $w = u$, $u \in Q(q)$ and $q(u) = d^2 \le L$.
:::

::: figure fig:qfrm-closed {fig=n12-qfrm-closed width=0.95}
The values $q(u_n)$ along a sequence $u_n \to u$ in $L^2$, and the value $q(u)$ as a separate mark. (a) The closed form $\int_0^1 |u'|^2$ on $H_0^1(0, 1)$ and $u_n = \sin \pi x + \frac1n \sin n\pi x$: $q(u_n) = \pi^2$ for $n \ge 2$, and the limit $\sin \pi x$ has the smaller value $\pi^2/2$. (b) The point form $|u(0)|^2$ of @ex:qfrm-point-form and $u_n = (1 - e^{-n^2 x^2}) e^{-x^2}$: $q(u_n) = 0$, and the limit $e^{-x^2}$ has the larger value $1$, so this form is not lower semicontinuous.
:::

::: example ex:qfrm-point-form (A form that is closable in one space and not in another)
Elements of $H^1(\mathbb{R})$ are continuous, and by @thm:tdis-sobolev-embedding with $s = 1$, $\sup |u|^2 \le C^2 \lVert u \rVert_{H^1}^2$ with $C^2 = \int (1 + |\xi|^2)^{-1} \, d\xi = \pi$. Let $p(u) = |u(0)|^2$.

In $L^2(\mathbb{R})$ with $Q(p) = H^1(\mathbb{R})$, $p$ is a nonnegative form with a dense domain, and it is not closable. The functions $u_n = e^{-n^2 x^2}$ have $\lVert u_n \rVert^2 = \sqrt{\pi/2} / n \to 0$ and $p(u_n - u_k) = 0$, but $p(u_n) = 1$, so @eq:qfrm-closable fails.

In the Hilbert space $H^1(\mathbb{R})$ itself, with the same domain, $p$ is bounded: $p(u) \le \pi \lVert u \rVert_{H^1}^2$. Its form norm is then equivalent to the norm of $H^1$, so $p$ is closed. Whether a form is closable depends on the space, and the norm of the space enters through @eq:qfrm-closable.
:::

::: check chk:qfrm-forms
1. Show that a bounded form $q$ on all of $\mathcal{H}$, with $|q(u, v)| \le C \lVert u \rVert \lVert v \rVert$, is closed.
2. In @fig:qfrm-closed (a), find $\lVert u_n - u \rVert$ and check that $u_n \to u$ in $L^2$ but not in the form norm.
:::
