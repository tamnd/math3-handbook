---
title: Exercises
---

::: exercise exr:ubd-one-over-x {level=1}
Let $g(x) = 1/x$ on $(0, 1)$, and let $M_g$ act in $L^2(0, 1)$. Show that $x^s \in D(M_g)$ if and only if $s > \frac12$, that every $f \in L^2(0, 1)$ that vanishes on some interval $(0, \delta)$ lies in $D(M_g)$, and that $1 \notin D(M_g)$. Is $D(M_g)$ a closed subspace?
:::

::: exercise exr:ubd-c1-not-closed {level=1}
Let $B u = u'$ on $D(B) = C^1[0, 1]$, as an operator in $L^2(0, 1)$. Let $u_n(x) = \sqrt{(x - \frac12)^2 + \frac1{n^2}}$. Show that $u_n \to |x - \frac12|$ and that $B u_n$ converges in $L^2(0, 1)$. Deduce that $B$ is not closed. Is it closable?
:::

::: exercise exr:ubd-graph-norm-h2 {level=1}
Let $A = -d^2/dx^2$ on $H^2(\mathbb{R})$, with the transform and the norm of N8. Show that
$$ \frac{16 \pi^4}{1 + 16 \pi^4} \lVert u \rVert_{H^2}^2 \le \lVert u \rVert_A^2 \le 16 \pi^4 \lVert u \rVert_{H^2}^2 $$
for all $u \in H^2(\mathbb{R})$, and that neither constant can be improved.
:::

::: exercise exr:ubd-rationals-range {level=1}
Find the essential range of the indicator $\mathbf{1}_{\mathbb{Q}}$ on $\mathbb{R}$ with the Lebesgue measure, and the spectrum of its multiplication operator on $L^2(\mathbb{R})$. Then show, for any measurable $g$ on a $\sigma$-finite space, that each $z$ with $\mu \{ g = z \} > 0$ lies in the essential range of $g$.
:::

::: exercise exr:ubd-closed-inverse {level=2}
Prove @prop:ubd-closed-inverse. Then show that a closed one to one $A$ whose range is closed but not all of $\mathcal{H}$ has a bounded inverse on $\operatorname{ran} A$, and give an example with $\mathcal{H} = \ell^2$.
:::

::: exercise exr:ubd-closed-sum {level=2}
Prove @prop:ubd-closed-sum. Use the map $\Phi(x, y) = (x, y + T x)$ of $\mathcal{H} \oplus \mathcal{H}$, and show that $\Phi$ is bounded with a bounded inverse and that $\Phi(\Gamma(A)) = \Gamma(A + T)$. Show also that the graph norms of $A$ and $A + T$ are equivalent on $D(A)$.
:::

::: exercise exr:ubd-closure-cc {level=2}
Let $A_{00} u = u'$ on $D(A_{00}) = \{ u \in H^1(0, 1) : u(0) = u(1) = 0 \}$. Show that $A_{00}$ is closed, and that it is the closure of $A_c$. For the second part, let $u \in D(A_{00})$, approximate $u'$ in $L^2$ by functions $\varphi_n \in C_c^\infty(0, 1)$ with $\int_0^1 \varphi_n = 0$, and integrate.
:::

::: exercise exr:ubd-boundary-spectrum {level=2}
For $\alpha \in \mathbb{C}$ let $A_\alpha u = u'$ on $D(A_\alpha) = \{ u \in H^1(0, 1) : u(0) = \alpha u(1) \}$, the condition of Section 1.8. So $A_0$ is the operator of @eq:ubd-four-domains, and $A_1 = A_{per}$. Show that $A_\alpha$ is closed, and that for $\alpha \ne 0$
$$ \sigma(A_\alpha) = \{ z \in \mathbb{C} : \alpha e^z = 1 \} = \{ -\log |\alpha| - i \arg \alpha + 2 \pi i k : k \in \mathbb{Z} \} , $$
that each point of it is an eigenvalue, and find $R(z)$ for $\alpha e^z \ne 1$. What does the spectrum do as $\alpha \to 0$ and as $|\alpha| \to \infty$, and which operators with an empty spectrum are the limits?
:::

::: exercise exr:ubd-square-domain {level=2}
Let $D$ be the space of the polynomials in $L^2(0, 1)$, and let $A p = e^x p$ on $D(A) = D$. Show that $A$ is densely defined and one to one, and that $D(A^2) = \{ 0 \}$. Show that $A$ is closable, find $\overline{A}$, and compare $D(A^2)$ with $D(\overline{A}^2)$.
:::

::: exercise exr:ubd-closable-graph {level=3}
Prove the equivalence of parts 1 and 3 of @prop:ubd-closable-criterion without sequences. First show that a subspace $G$ of $\mathcal{H} \oplus \mathcal{H}$ is the graph of an operator if and only if $G \cap (\{ 0 \} \oplus \mathcal{H}) = \{ 0 \}$. Then compare $\overline{\Gamma(A)}$ with the graph of a closed extension.
:::

::: exercise exr:ubd-given-spectrum {level=3}
Let $K \subset \mathbb{C}$ be closed, possibly empty or unbounded. Find a closed densely defined operator $A$ with $\sigma(A) = K$. Can you also make every point of a countable dense subset of $K$ an eigenvalue?
:::

::: exercise exr:ubd-resolvent-norm {level=3}
Let $R(z)$ be the resolvent @eq:ubd-volterra-resolvent of $A_0$, and $a = \operatorname{Re} z$.

1. Show that $\lVert R(z) \rVert = \lVert R(a) \rVert$.
2. Find $R(a)^*$, and show that an eigenfunction $f$ of $R(a)^* R(a)$ for the eigenvalue $\mu > 0$ gives $v = R(a)^* R(a) f$ with $v'' = (a^2 - 1/\mu) v$, $v(1) = 0$ and $v'(0) + a v(0) = 0$.
3. Deduce that for $a > 1$, $\lVert R(a) \rVert = (a^2 - \kappa^2)^{-1/2}$, where $\kappa$ is the positive root of $\tanh \kappa = \kappa / a$, and that $\lVert R(1) \rVert = 1$. Compute $\lVert R(z) \rVert$ for $\operatorname{Re} z = 2$ and $3$.
4. Show that $\lVert R(a) \rVert \sim e^{a} / (2a)$ as $a \to \infty$.
:::

::: exercise exr:ubd-wielandt-banach {level=3 source=wielandt1949}
Let $\mathcal{A}$ be a Banach algebra with unit $1$.

1. Show that $x y - y x = 1$ has no solution $x, y \in \mathcal{A}$, by the method of @thm:ubd-wielandt.
2. Deduce that $x y - y x = \lambda 1$ has no solution for $\lambda \ne 0$.
3. For $\mathcal{A}$ the $n \times n$ matrices, give a second proof by the trace. Why does it not extend to the bounded operators on $\ell^2$?
:::

::: exercise exr:ubd-sum-not-closable {level=3}
Let $h \in L^2(0, 1)$, $h \ne 0$, and let $N u = u(0) h$ for $u \in H^1(0, 1)$.

1. Show that $|u(0)| \le \delta^{-1/2} \lVert u \rVert + \delta^{1/2} \lVert u' \rVert$ for $0 < \delta \le 1$.
2. Show that $A = A_{max} + N$ on $H^1(0, 1)$ is closed.
3. Deduce that $A$ and $B = -A_{max}$ are closed operators whose sum is not closable.
:::

::: exercise exr:ubd-von-neumann {level=4 source=vonneumann1929b}
For a densely defined $T$, let $D(T^*)$ be the set of the $y \in \mathcal{H}$ for which $x \mapsto \langle y, T x \rangle$ is bounded on $D(T)$. This is the domain of the adjoint of Chapter 2.

1. Let $A = M_x$ on $L^2(\mathbb{R})$. Show that $D(A^*) = D(A)$.
2. Let $U$ be unitary and $T = U A$ on $D(T) = D(A)$. Show that $T$ is closed and $D(T^*) = U D(A)$.
3. Von Neumann proved that for every unbounded self-adjoint $A$, such as $M_x$, there is a unitary $U$ with $U D(A) \cap D(A) = \{ 0 \}$. Deduce that there is a closed densely defined $T$ with $D(T) \cap D(T^*) = \{ 0 \}$.
:::

::: exercise exr:ubd-wintner {level=4 source=wintner1947}
Wintner gave the first proof that bounded operators cannot satisfy the commutation relation, by an argument on spectra. Here is such an argument. Let $P$ and $Q$ be bounded operators on $\mathcal{H}$.

1. Show that if $1 - P Q$ is invertible, then so is $1 - Q P$, with the inverse $1 + Q (1 - P Q)^{-1} P$. Deduce that $\sigma(P Q) \cup \{ 0 \} = \sigma(Q P) \cup \{ 0 \}$.
2. Suppose that $P Q - Q P = c I$ with $c \ne 0$. Show that $\sigma(P Q) = \sigma(Q P) + c$, and use that $\sigma(Q P)$ is compact and not empty (@thm:sptr-nonempty) to reach a contradiction.
:::

::: exercise exr:ubd-difference-compute {level=2 compute=true}
Use `Spectrum` and `ResolventNorm` of `examples/N12/unbounded`.

1. For $N = 8, 64, 512$ and $\alpha = 1$, compute the distance from $\lambda_1$ to $-2 \pi i$, and compare it with $2 \pi^2 / N$.
2. Check that all eigenvalues for $\alpha = 0$ equal $N$. Then take $\alpha = 10^{-16}$ and $N = 32$, and find the distance of the eigenvalues from $N$.
3. Compute the norm of the discrete $R(0)$ for the same $N$, and compare its distance to $2/\pi$ with $1/(N \pi)$.
:::

::: exercise exr:ubd-lean-closable {level=2 lean=true}
In Mathlib an operator is a `LinearPMap`, written `E →ₗ.[ℂ] F`, and `LinearPMap.IsClosable` says that the closure of the graph is a graph, which is part 3 of @prop:ubd-closable-criterion. State in Lean that a closable `f` has a closed extension `g` with `f ≤ g`, and prove it with `f.closure`, `LinearPMap.IsClosable.closure_isClosed` and `LinearPMap.le_closure`. Prove the converse with `LinearPMap.IsClosable.leIsClosable`, and compare with `LinearPMap.isClosable_iff_exists_closed_extension`.
:::

## Talk about it

- The momentum operator is $-i \, d/dx$, but on which functions? Explain to a classmate why the choice of the domain is part of the operator, using the four derivatives of @eq:ubd-four-domains and their spectra.
- An operator with an empty spectrum can have a huge resolvent. Discuss what the spectrum tells you about $A_0$, and what it hides.
- Physicists often write $[P, Q] = -i$ and compute with it freely. Discuss which steps of such a computation need domains, and where Wielandt's theorem forces them.
- Project: plot the level curves $\lVert (z - D_0)^{-1} \rVert = 10^k$ of the matrices of Section 1.8 in the complex plane for $N = 16$ and $N = 64$, and compare them with the resolvent norm of $A_0$.
