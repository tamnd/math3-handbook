---
title: The Trotter product formula
---

The Hamiltonian $H = -\Delta + V$ is a sum of two operators whose groups are explicit: $e^{-it(-\Delta)}$ is a Fourier multiplier and $e^{-itV}$ is multiplication by a function. The group of the sum is the limit of products over short times.

::: theorem thm:ston-trotter (The Trotter product formula)
Let $A$ and $B$ be self-adjoint, and suppose that $C = A + B$ is self-adjoint on $D(A) \cap D(B)$. Then for every $x \in \mathcal{H}$ and real $t$,
$$ e^{itC} x = \lim_{n \to \infty} \big( e^{itA/n} e^{itB/n} \big)^n x . $$ {#eq:ston-trotter}
:::

This is the **Trotter product formula for self-adjoint operators**.

::: proof
Let $S(s) = e^{isA} e^{isB}$ and $V(s) = e^{isC}$, unitary operators. *Step 1.* For $x \in D(C) = D(A) \cap D(B)$,
$$ \frac{S(s) x - x}{s} = e^{isA} \frac{e^{isB} x - x}{s} + \frac{e^{isA} x - x}{s} \to i B x + i A x = i C x $$
as $s \to 0$, by part 2 of @prop:ston-exp, since $\lVert e^{isA} z_s - z \rVert \le \lVert z_s - z \rVert + \lVert e^{isA} z - z \rVert$. Also $(V(s) x - x)/s \to i C x$, so $\phi_s x = (S(s) - V(s)) x / s \to 0$ for $x \in D(C)$.

*Step 2: telescoping.* For $\tau = t/n$,
$$ S(\tau)^n - V(\tau)^n = \sum_{k = 0}^{n - 1} S(\tau)^k \big( S(\tau) - V(\tau) \big) V(\tau)^{n - 1 - k} , $$
and $V(\tau)^n = V(t)$. Since $S(\tau)$ is unitary,
$$ \lVert (S(\tau)^n - V(t)) x \rVert \le n \max_{0 \le k < n} \lVert (S(\tau) - V(\tau)) V(k\tau) x \rVert \le |t| \sup_{|r| \le |t|} \lVert \phi_\tau V(r) x \rVert . $$

*Step 3: uniformity.* Since $C$ is closed, $D(C)$ with the graph norm $\lVert x \rVert_C = \lVert x \rVert + \lVert C x \rVert$ is a Banach space, and each $\phi_s$ is a bounded operator from it to $\mathcal{H}$, with norm at most $2/|s|$. By step 1, $\phi_{t/n} x \to 0$ for every $x \in D(C)$, so by the Banach-Steinhaus theorem (@thm:omap-banach-steinhaus) the norms of $\phi_{t/n}$ from $D(C)$ to $\mathcal{H}$ are bounded by some $M$. Let $x \in D(C)$. The map $r \mapsto V(r) x$ is continuous into $D(C)$ with the graph norm, since $C V(r) x = V(r) C x$ by part 3 of @prop:ston-exp, so the set $Q = \{ V(r) x : |r| \le |t| \}$ is compact in $D(C)$. Covering $Q$ by finitely many graph norm balls of radius $\varepsilon$ around $q_1, \dots, q_m$ gives $\sup_{q \in Q} \lVert \phi_{t/n} q \rVert \le M \varepsilon + \max_j \lVert \phi_{t/n} q_j \rVert$, and the maximum tends to $0$. So the bound of step 2 tends to $0$, and @eq:ston-trotter holds for $x \in D(C)$.

*Step 4.* The operators $S(t/n)^n - V(t)$ have norm at most $2$, and they tend to $0$ strongly on the dense set $D(C)$. A $3\varepsilon$ argument extends this to every $x$.
:::

The error comes from the commutator. For bounded $A$ and $B$ the power series give
$$ e^{i\tau A} e^{i\tau B} - e^{i\tau (A + B)} = -\frac{\tau^2}{2} [A, B] + O(\tau^3) , \qquad [A, B] = A B - B A , $$ {#eq:ston-lie-error}
so the $n$ steps of this Lie splitting make a total error of at most about $\frac{t^2}{2n} \lVert [A, B] \rVert$. The Strang splitting $e^{i\tau A/2} e^{i\tau B} e^{i\tau A/2}$ agrees with $e^{i\tau(A + B)}$ up to $O(\tau^3)$, so its total error is $O(1/n^2)$ (@exr:ston-strang-order). @fig:ston-trotter shows both rates.

::: figure fig:ston-trotter {fig=n12-ston-trotter width=0.95}
(a) The errors of the Lie and Strang splittings for the Pauli matrices $A = \sigma_x$, $B = \sigma_z$ at $t = 1$, on logarithmic axes, with $0.70/n$ and $0.27/n^2$ (dashed). (b) The ratios of the error at $n$ to that at $2n$, which tend to $2$ and $4$.
:::

The hypothesis on $A + B$ holds when $B$ is bounded, since then $(A + B)^* = A^* + B = A + B$ by part 3 of @prop:sadj-sum-product, and, by the Kato-Rellich theorem of Chapter 7, when $B$ is small relative to $A$. Kato proved a version for semigroups: for $A, B \ge 0$ with a densely defined form sum $A \dotplus B$ (Chapter 6), $(e^{-tA/n} e^{-tB/n})^n \to e^{-t(A \dotplus B)}$ strongly. With $A = -\Delta$ and $B = V$ it leads to the Feynman-Kac formula of the P shelf.

::: check chk:ston-trotter
1. Let $A$ and $B$ be diagonal $2 \times 2$ matrices. Check that $(e^{itA/n} e^{itB/n})^n = e^{it(A + B)}$ for every $n$.
2. Prove @eq:ston-lie-error for bounded $A$ and $B$, by expanding the three exponentials up to the terms of order $\tau^2$.
:::
