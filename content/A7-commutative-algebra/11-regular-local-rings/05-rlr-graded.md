---
title: The graded ring
label: sec:rlr-graded
---

Chapter 9 attached to a local ring the graded ring $\operatorname{gr}_{\mathfrak{m}}(A) = \bigoplus_{i \ge 0} \mathfrak{m}^i/\mathfrak{m}^{i+1}$. For a hypersurface with lowest form $f_s$ it is $k[x_1, \dots, x_n]/(f_s)$ (@lem:hsam-lowest-form), the ring of the tangent cone. The cotangent space is its part of degree $1$. For a regular local ring this part determines all the others.

## Polynomial rings appear

::: theorem thm:rlr-graded (The graded ring of a regular local ring)
Let $(A, \mathfrak{m}, k)$ be a Noetherian local ring of dimension $d$. Then $A$ is regular if and only if $\operatorname{gr}_{\mathfrak{m}}(A) \cong k[X_1, \dots, X_d]$ as graded $k$-algebras, where each $X_i$ has degree $1$.

If $A$ is regular and $x_1, \dots, x_d$ generate $\mathfrak{m}$, then sending $X_i$ to the class of $x_i$ in $\mathfrak{m}/\mathfrak{m}^2$ gives such an isomorphism.
:::

::: proof
If $\operatorname{gr}_{\mathfrak{m}}(A) \cong k[X_1, \dots, X_d]$, compare the parts of degree $1$. They give $\operatorname{edim} A = \dim_k \mathfrak{m}/\mathfrak{m}^2 = d$, so $A$ is regular.

Conversely, let $\mathfrak{m} = (x_1, \dots, x_d)$ and $S = k[X_1, \dots, X_d]$. The classes of the $x_i$ generate $\operatorname{gr}_{\mathfrak{m}}(A)$ as a $k$-algebra (@lem:hsam-associated-graded). So the map $\varphi : S \to \operatorname{gr}_{\mathfrak{m}}(A)$ of the theorem is surjective and keeps degrees. We show that a relation would make $A$ too small for its dimension.

For $d = 0$ both rings are $k$. Let $d \ge 1$, and suppose that $\varphi$ is not injective. Its kernel is a graded ideal, so it contains a nonzero form $g$. Its degree $s$ is at least $1$, since $\varphi$ is the identity on the constants $k$. The kernel contains $gS$, and multiplication by $g$ is injective on $S$. The forms of degree $i$ in $S$ have dimension $\binom{i+d-1}{d-1}$. So for $i \ge s$
$$ \dim_k \mathfrak{m}^i/\mathfrak{m}^{i+1} \le \binom{i+d-1}{d-1} - \binom{i-s+d-1}{d-1} , $$
and for $i < s$ the first term is a bound. Sum over $i < n$, as in @prop:hsam-hypersurface-lengths. For $n \ge s$
$$ \ell(A/\mathfrak{m}^n) \le \binom{n+d-1}{d} - \binom{n-s+d-1}{d} . $$ {#eq:rlr-too-small}
Both binomials are polynomials in $n$ with the leading term $n^d/d!$, so the right side is a polynomial of degree at most $d - 1$. Hence the degree $d(A)$ of the Hilbert-Samuel polynomial of $A$ (Chapter 9) is at most $d - 1$, against $d(A) = \dim A = d$ (@thm:hsam-dimension). So $\varphi$ is an isomorphism.
:::

::: lean thm:rlr-graded
:::

The proof does not use @thm:rlr-domain. In fact it leads to a second proof of that theorem, since leading forms multiply in a polynomial ring (@exr:rlr-domain).

::: corollary cor:rlr-lengths (Lengths in a regular local ring)
Let $(A, \mathfrak{m}, k)$ be a regular local ring of dimension $d$. Then $\ell(A/\mathfrak{m}^n) = \binom{n+d-1}{d}$ for all $n \ge 1$, and $A$ has multiplicity $1$.
:::

::: proof
The layer $\mathfrak{m}^i/\mathfrak{m}^{i+1}$ has the dimension $\binom{i+d-1}{d-1}$ of the forms of degree $i$. Summing over $i < n$ gives the length, with the leading term $n^d/d!$. For $d = 0$ the length is $1$.
:::

::: lean cor:rlr-lengths
:::

So the lengths see a regular local ring of dimension $d$ as affine space of dimension $d$, whatever the ring is. For $\mathbb{Z}[x]_{(p, x)}$ and $\mathbb{F}_p[x, y]_{(x, y)}$ they agree. The converse of the second statement fails. The local ring of $k[x, y]/(x^2, xy)$ has multiplicity $1$ and is not regular.

## The tangent cone of a regular point

By @thm:rlr-graded the tangent cone at a regular point is a linear space of dimension $d$. For a hypersurface $f = 0$ through the origin this says that the lowest form of $f$ is linear, and the tangent cone is the hyperplane where this form vanishes. @fig:rlr-graded shows two points of the node.

::: figure fig:rlr-graded {fig=a7-rlr-graded width=0.92}
Two points of the node $y^2 = x^2 + x^3$ with their tangent cones. Left, the smooth point $(-1, 0)$: the lowest form is $-u$ for $u = x + 1$, and the cone is one line. Right, the origin: the lowest form is $y^2 - x^2$, and the cone is two lines.
:::

At $(-1, 0)$ put $u = x + 1$. Then $y^2 - x^2(1 + x) = y^2 - (u - 1)^2u$ has the lowest form $-u$, and the graded ring is $k[u, y]/(u) \cong k[y]$. At the origin the graded ring is $k[x, y]/(y^2 - x^2)$, which is not a polynomial ring.

::: check chk:rlr-graded
1. What is the dimension of $\mathfrak{m}^2/\mathfrak{m}^3$ in a regular local ring of dimension $3$?
2. For which $c \in k$ is the graded ring of $y^2 = cx + x^3$ at the origin a polynomial ring?
3. A local ring of dimension $1$ has $\dim_k \mathfrak{m}^i/\mathfrak{m}^{i+1} = 2$ for all $i \ge 1$. Is it regular?
:::
