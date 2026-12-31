---
title: A determinant over a lattice
---

In 1875 H. J. S. Smith computed the determinant of the matrix of the greatest common divisors $\gcd(i, j)$ for $1 \le i, j \le n$ [@smith1875b]. The Möbius function turns this into a short computation, which works in any finite lattice. No later section uses this one.

::: proposition prop:mfl-determinant (The determinant of a meet matrix) {lean="none: Mathlib has `Matrix.det` and `IncidenceAlgebra.mu`, but not this result; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $L$ be a finite lattice, let $S \subseteq L$ be a down-set, and let $f : L \to \mathbb{Q}$. For $x \in L$ let $g(x) = \sum_{y \le x} \mu(y, x) \, f(y)$. Then

$$ \det \bigl[ f(x \wedge y) \bigr]_{x, y \in S} = \prod_{x \in S} g(x) . $$ {#eq:mfl-determinant}
:::

::: proof
By @thm:mob-inversion-below, $f(z) = \sum_{w \le z} g(w)$ for each $z$. For $x, y \in S$, an element $w$ is below $x \wedge y$ exactly when $w \le x$ and $w \le y$, and then $w \in S$. So

$$ f(x \wedge y) = \sum_{w \in S} \zeta(w, x) \, g(w) \, \zeta(w, y) . $$

This says that the matrix is $Z^{\mathsf{T}} D Z$, where $Z = [\zeta(w, x)]_{w, x \in S}$ and $D$ is the diagonal matrix with the entries $g(w)$. List $S$ along a linear extension. Then $Z$ is upper triangular with ones on the diagonal, so $\det Z = 1$, and $\det D = \prod_{w \in S} g(w)$.
:::

The empty set $S$ gives the empty matrix, with determinant $1$, and an empty product. A finite meet-semilattice with a new top element added is a lattice, and its old elements form a down-set. So @prop:mfl-determinant holds for each finite meet-semilattice. For Smith's case, order the positive integers by divisibility, so that $x \wedge y = \gcd(x, y)$. The set $S = [n]$ is a down-set of the lattice of the divisors of $n!$. Take $f(k) = k$. By @prop:mob-totient-sum, $k = \sum_{d \mid k} \varphi(d)$, where $\varphi$ is Euler's function. By @thm:mob-inversion-below, $g = \varphi$, and

$$ \det \bigl[ \gcd(i, j) \bigr]_{i, j = 1}^{n} = \varphi(1) \, \varphi(2) \cdots \varphi(n) . $$ {#eq:mfl-smith}

For $n = 5$ this is $1 \cdot 1 \cdot 2 \cdot 2 \cdot 4 = 16$. The function `MeetDet` of `examples/D13/mobiuslat` computes the determinant directly, and the tests compare it with @eq:mfl-determinant on each lattice with at most 6 elements, and with @eq:mfl-smith for $n \le 12$.

::: check chk:mfl-determinant

1. Compute $\det [\gcd(i, j)]_{i, j = 1}^{3}$ directly, and compare with @eq:mfl-smith.
2. For the chain $0 < 1 < 2$, write the matrix of @eq:mfl-determinant and the three values $g(x)$.
:::
