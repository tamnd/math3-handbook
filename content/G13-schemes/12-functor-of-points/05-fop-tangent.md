---
title: Tangent spaces
---

## Points over the dual numbers

Let $k$ be a field and $F$ a covariant functor from $k$-algebras to sets, for example a $k$-scheme $X$. A point with values in $k[\varepsilon]$ is a point with a direction, as in @ex:lrs-tangent. This makes sense for every functor.

::: definition def:fop-tangent (Tangent space of a functor)
Let $x \in F(k)$. The **tangent space of a functor** $F$ at $x$ is the set
$$ T_xF = \{ v \in F(k[\varepsilon]) : v \mapsto x \text{ under } \varepsilon \mapsto 0 \} . $$ {#eq:fop-tangent}
:::

::: lean def:fop-tangent
:::

Where does the structure of a vector space come from? For $c \in k$ the homomorphism $\varepsilon \mapsto c\varepsilon$ gives a map $T_xF \to T_xF$, the multiplication by $c$. For sums we need the ring $D = k[\varepsilon_1, \varepsilon_2]$ with $\varepsilon_1^2 = \varepsilon_1\varepsilon_2 = \varepsilon_2^2 = 0$. Suppose that two vectors $v, w \in T_xF$ always come from exactly one element of $F(D)$, with $v$ for $\varepsilon_2 \mapsto 0$ and $w$ for $\varepsilon_1 \mapsto 0$. Then $v + w$ is the image of this element under $\varepsilon_1, \varepsilon_2 \mapsto \varepsilon$. For schemes this condition holds.

::: proposition prop:fop-tangent (The tangent space of a scheme) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a $k$-scheme, $x \in X(k)$ and $\mathfrak{m}$ the maximal ideal of $\mathcal{O}_{X,x}$. Then $T_xX$ is a vector space with the operations above, and it is naturally isomorphic to $\operatorname{Hom}_k(\mathfrak{m}/\mathfrak{m}^2, k)$.
:::

::: proof
Let $U = \operatorname{Spec} B$ be an affine open set that contains the image of $x$. The spectra of $k[\varepsilon]$ and $D$ have one point, so all points in question have values in $U$. The point $x$ is a homomorphism $\chi : B \to k$ of $k$-algebras. A map $v : B \to k[\varepsilon]$ over $\chi$ has the form $v(b) = \chi(b) + \lambda(b)\varepsilon$. It is a homomorphism of $k$-algebras exactly when $\lambda$ is $k$-linear and
$$ \lambda(bc) = \chi(b)\lambda(c) + \chi(c)\lambda(b) . $$ {#eq:fop-derivation}
Let $\mathfrak{n} = \ker\chi$. Such a $\lambda$ is $0$ on $k$ and on $\mathfrak{n}^2$, and $B = k \oplus \mathfrak{n}$. So it is given by a linear form on $\mathfrak{n}/\mathfrak{n}^2$. Conversely, each linear form on $\mathfrak{n}/\mathfrak{n}^2$ gives the map $\lambda(b) = \lambda(b - \chi(b))$, and it satisfies @eq:fop-derivation, because $(b - \chi(b))(c - \chi(c)) \in \mathfrak{n}^2$. The ideal $\mathfrak{n}$ is maximal, so $\mathfrak{n}/\mathfrak{n}^2 = \mathfrak{m}/\mathfrak{m}^2$.

The map $\varepsilon \mapsto c\varepsilon$ replaces $\lambda$ by $c\lambda$. A homomorphism $B \to D$ over $\chi$ has the form $\chi + \lambda_1\varepsilon_1 + \lambda_2\varepsilon_2$, and the condition is @eq:fop-derivation for $\lambda_1$ and for $\lambda_2$. So it is the same as a pair of tangent vectors, and $\varepsilon_1, \varepsilon_2 \mapsto \varepsilon$ gives $\lambda_1 + \lambda_2$.
:::

This is the [[zariski-tangent-space|tangent space]] of G7 (@thm:tspc-cotangent). For equations it is a computation. If $X \subseteq \mathbb{A}^n$ is given by $f_1, \dots, f_m$, then $a + \varepsilon v$ is a point of $X$ exactly when $\sum_j (\partial f_i/\partial x_j)(a)\,v_j = 0$ for all $i$, as in @eq:smo-tangent.

::: example ex:fop-tangent-groups (Matrix groups and the circle)
1. For each square matrix $M$ the matrix $1 + \varepsilon M$ is invertible, with the inverse $1 - \varepsilon M$. So the tangent space of $\operatorname{GL}_n$ at $1$ is the space of all $n \times n$ matrices. In the group we have $(1 + \varepsilon M)(1 + \varepsilon N) = 1 + \varepsilon(M + N)$.
2. All products of two entries with $\varepsilon$ are $0$, so $\det(1 + \varepsilon M) = 1 + \varepsilon\operatorname{tr} M$. The tangent space of $\operatorname{SL}_n$ at $1$ is the space of the matrices with trace $0$.
3. The point $(1 + \varepsilon a, \varepsilon b)$ lies on the circle exactly when $2a = 0$. For $\operatorname{char} k \ne 2$ the tangent space at $(1, 0)$ is the line $a = 0$. For $\operatorname{char} k = 2$ it is the whole plane, because then the circle is the double line $(x + y + 1)^2 = 0$.
:::

::: pitfall pit:fop-residue (Points with a larger residue field)
Let $x \in X$ be a point with $\kappa(x) \ne k$. The dual of $\mathfrak{m}_x/\mathfrak{m}_x^2$ then need not be the set of the directions at $x$. An example is the generic point of $\mathbb{A}^1_k$, with $\mathfrak{m}_x = 0$ and $K = \kappa(x) = k(t)$. The homomorphisms $k[t] \to K[\varepsilon]$, $t \mapsto t + c\varepsilon$ with $c \in K$, form a space of dimension $1$. In general such homomorphisms are the $k$-derivations $\mathcal{O}_{X,x} \to \kappa(x)$. They are the tangent space of the $\kappa(x)$-scheme $X_{\kappa(x)}$ at the point that $x$ defines.
:::

## Small motions of a subspace

What is a tangent vector of the Grassmannian? It is a subspace $W$ that moves a little. Each vector $w \in W$ moves to $w + \varepsilon v$, and a motion inside $W$ does not change $W$. So only $v$ modulo $W$ counts (@fig:fop-tangent).

::: figure fig:fop-tangent {fig=g13-fop-tangent width=0.9}
A plane $W$ in space and a nearby plane. The motion sends each $w \in W$ to $w + \varepsilon v$, and $w \mapsto v$ modulo $W$ is a linear map $\varphi : W \to V/W$.
:::

::: proposition prop:fop-tangent-grassmannian (Tangent vectors of the Grassmannian) {lean="none: the proof is long and is left to a later pass"}
Let $V = k^n$ and $W \in \operatorname{Gr}(r, n)(k)$. There is a natural isomorphism of vector spaces
$$ T_W\operatorname{Gr}(r, n) \cong \operatorname{Hom}_k(W, V/W) . $$ {#eq:fop-tangent-grassmannian}
The map $\varphi : W \to V/W$ belongs to the submodule $\widetilde{W}_\varphi = \{ w + \varepsilon v : w \in W,\ v + W = \varphi(w) \}$ of $V \otimes_k k[\varepsilon]$.
:::

::: proof
Write $V[\varepsilon] = V \oplus \varepsilon V$. Let $\widetilde{W}$ be a direct summand of $V[\varepsilon]$ of rank $r$ with the image $W$ in $V$. If $\varepsilon y \in \widetilde{W}$, write $y = y_1 + y_2$ with $y_1 \in \widetilde{W}$ and $y_2$ in a complement. Then $\varepsilon y_2 = 0$, so $\varepsilon y = \varepsilon y_1 \in \varepsilon\widetilde{W} = \varepsilon W$. Hence $\widetilde{W} \cap \varepsilon V = \varepsilon W$. For $w \in W$ choose $w + \varepsilon v \in \widetilde{W}$. Two choices differ by an element of $\varepsilon W$, so $\varphi(w) = v + W$ is well defined, and it is linear. By construction $\widetilde{W} = \widetilde{W}_\varphi$.

Conversely, let $\varphi$ be linear. The set $\widetilde{W}_\varphi$ is closed under addition, and $\varepsilon(w + \varepsilon v) = \varepsilon w$ lies in it, since $w + W = 0 = \varphi(0)$. Choose a basis $w_1, \dots, w_n$ of $V$ that begins with a basis of $W$, and $v_i$ with $v_i + W = \varphi(w_i)$ for $i \le r$. Then $w_1 + \varepsilon v_1, \dots, w_r + \varepsilon v_r, w_{r + 1}, \dots, w_n$ is a basis of $V[\varepsilon]$, because modulo $\varepsilon$ its determinant is not $0$. The first $r$ vectors are a basis of $\widetilde{W}_\varphi$. So $\widetilde{W}_\varphi$ is a direct summand of rank $r$.

The map $\varepsilon \mapsto c\varepsilon$ sends $\widetilde{W}_\varphi$ to $\widetilde{W}_{c\varphi}$. For $\varphi$ and $\psi$ take $u_i$ with $u_i + W = \psi(w_i)$. The span of the vectors $w_i + \varepsilon_1v_i + \varepsilon_2u_i$ over $D$ gives $\widetilde{W}_\varphi$ and $\widetilde{W}_\psi$, and for $\varepsilon_1, \varepsilon_2 \mapsto \varepsilon$ it gives $\widetilde{W}_{\varphi + \psi}$. So the bijection is linear.
:::

The dimension is $r(n - r)$, the relative dimension of @thm:fop-grassmannian. In the chart $U_I$ the point $W$ is the graph of a matrix $X$, and a tangent vector is $X + \varepsilon X'$ with any matrix $X'$. For $r = 1$ we get the tangent space of the projective space at a line $\ell$, namely $\operatorname{Hom}_k(\ell, V/\ell)$.

::: check chk:fop-tangent
1. Find the tangent spaces of the curve $y^2 = x^3$ at $(0, 0)$ and at $(1, 1)$, over any field.
2. Let $W \subseteq k^3$ be spanned by $e_1$. Which line over $k[\varepsilon]$ belongs to $\varphi(e_1) = 2e_2 - e_3 + W$?
3. Let $F(A) = \{ a \in A : a^2 = 0 \}$. Find $T_0F$ and compare it with the number of points of $F(k)$.
:::
