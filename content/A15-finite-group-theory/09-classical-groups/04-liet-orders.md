---
title: The groups and their orders
---

Now we name the groups. By Section 9.2 a nondegenerate form is determined up to isometry by its kind, its dimension and, for quadratic forms, one more piece of information. Isometric spaces have isomorphic isometry groups.

::: definition def:liet-groups (Finite classical groups) {lean="none: Mathlib has Matrix.symplecticGroup, Matrix.unitaryGroup and QuadraticMap.IsometryEquiv, and the ties are not made yet"}
Let $n, m \ge 1$, let $q$ be a power of a prime, and let $\varepsilon$ be one of the signs $+$ and $-$.

1. The **symplectic group** $\mathrm{Sp}_{2m}(q)$ is the group of the isometries of a nondegenerate alternating form on $\mathbb{F}_q^{2m}$. The quotient by $\{1, -1\}$ is $\mathrm{PSp}_{2m}(q)$.
2. The **unitary group** $\mathrm{GU}_n(q)$ is the group of the isometries of a nondegenerate Hermitian form on $\mathbb{F}_{q^2}^n$. The subgroup of the elements with determinant 1 is $\mathrm{SU}_n(q)$, and $\mathrm{PSU}_n(q)$ is its quotient by the group of its scalar matrices.
3. The **orthogonal group** $\mathrm{O}_{2m}^\varepsilon(q)$ is the group of the isometries of a quadratic form of type $\varepsilon$ on $\mathbb{F}_q^{2m}$. For odd dimension $\mathrm{O}_{2m+1}(q)$ belongs to a nondegenerate quadratic form on $\mathbb{F}_q^{2m+1}$.

These groups, the groups $\mathrm{GL}_n(q)$, and the groups that we get from them as derived groups and as quotients by scalars, are the **finite classical groups**.
:::

The two forms in odd dimension are multiples of each other for odd $q$, so they have the same isometries. The unitary groups consist of matrices over $\mathbb{F}_{q^2}$. Some books write $\mathrm{U}_n(q^2)$ for this reason, so look at the convention before you compare orders.

To find the order we follow the count of @ex:liet-order-720. We need the number of hyperbolic pairs.

::: lemma lem:liet-isotropic-count (Isotropic vectors) {lean="none: not in Mathlib"}
Let $V$ be a space of dimension $n$ with a nondegenerate form. The number $I$ of isotropic vectors, and the number $J$ of the vectors $f$ that form a hyperbolic pair $(e, f)$ with a given isotropic $e$, are as follows.

| form | $I$ | $J$ |
| --- | --- | --- |
| alternating, $n = 2m$ | $q^{2m} - 1$ | $q^{2m-1}$ |
| Hermitian | $(q^n - (-1)^n)(q^{n-1} - (-1)^{n-1})$ | $q^{2n-3}$ |
| quadratic, $n = 2m$, type $\varepsilon$ | $(q^m - \varepsilon)(q^{m-1} + \varepsilon)$ | $q^{2m-2}$ |
| quadratic, $n = 2m + 1$ | $q^{2m} - 1$ | $q^{2m-1}$ |

In the formulas $\varepsilon$ stands for $1$ or $-1$.
:::

::: proof
*The number $I$.* For the alternating form all nonzero vectors count. For quadratic forms $I = Z(V) - 1$ with $Z(V)$ from @eq:liet-zeros, and $q^{2m-1} + \varepsilon q^m - \varepsilon q^{m-1} - 1$ is the product in the table.

Let $V_n$ be a Hermitian space of dimension $n$ with an orthonormal basis $u_1, \dots, u_n$, and let $Z_n$ be the number of the $v \in V_n$ with $B(v, v) = 0$, with the zero vector. Write $v = w + au_n$ with $w \in V_{n-1} = \langle u_1, \dots, u_{n-1} \rangle$. Then $B(v, v) = B(w, w) + a\bar a$. If $B(w, w) = 0$, only $a = 0$ gives 0. For each of the other $w$ there are $q + 1$ values of $a$. So
$$
Z_n = Z_{n-1} + (q + 1)(q^{2n-2} - Z_{n-1}) = (q + 1)q^{2n-2} - qZ_{n-1} .
$$
With $Z_1 = 1$ we get by induction $Z_n = q^{2n-1} + (-1)^n(q^n - q^{n-1})$, and $I = Z_n - 1$ is the product in the table.

*The number $J$.* Let $A$ be the set of the $w \in V$ with $B(e, w) = 1$. It has $q^{n-1}$ elements, or $q^{2(n-1)}$ in the Hermitian case. It is a union of the sets $\{w + ae\}$, where $a$ runs through the field. In the alternating case all elements of $A$ are isotropic. In the quadratic case $Q(w + ae) = Q(w) + a$, so each of the $q^{n-2}$ sets contains one isotropic vector. In the Hermitian case $B(w + ae, w + ae) = B(w, w) + a + \bar a$ is 0 for $q$ values of $a$. There are $q^{2n-4}$ sets, and we get $q^{2n-3}$ vectors.
:::

::: theorem thm:liet-orders (Orders of the classical groups) {lean="none: not in Mathlib"}
For $m, n \ge 1$
$$
\begin{aligned}
|\mathrm{Sp}_{2m}(q)| &= q^{m^2}\prod_{i=1}^{m}(q^{2i} - 1), \\
|\mathrm{GU}_n(q)| &= q^{n(n-1)/2}\prod_{i=1}^{n}(q^i - (-1)^i), \qquad |\mathrm{SU}_n(q)| = \frac{|\mathrm{GU}_n(q)|}{q + 1}, \\
|\mathrm{O}_{2m}^\varepsilon(q)| &= 2q^{m(m-1)}(q^m - \varepsilon)\prod_{i=1}^{m-1}(q^{2i} - 1), \\
|\mathrm{O}_{2m+1}(q)| &= \gcd(2, q - 1)\,q^{m^2}\prod_{i=1}^{m}(q^{2i} - 1) .
\end{aligned}
$$ {#eq:liet-orders}
Moreover $|\mathrm{PSp}_{2m}(q)| = |\mathrm{Sp}_{2m}(q)|/\gcd(2, q - 1)$ and $|\mathrm{PSU}_n(q)| = |\mathrm{SU}_n(q)|/\gcd(n, q + 1)$.
:::

::: proof
Let $G$ be the isometry group of $V$, and suppose that there is a hyperbolic pair. By @cor:liet-witt $G$ is transitive on the $IJ$ hyperbolic pairs. The stabilizer of $(e, f)$ keeps the space $V' = \{e, f\}^\perp$. The restriction to $V'$ is an isomorphism of this stabilizer onto the isometry group of $V'$, because $V = \langle e, f \rangle \oplus V'$, and each isometry of $V'$ extends by the identity on $e$ and $f$. By @lem:liet-hyperbolic and @thm:liet-forms the form on $V'$ is nondegenerate of the same kind and type, in dimension $n - 2$. So
$$
|G| = I \cdot J \cdot |G'|,
$$ {#eq:liet-order-step}
where $G'$ is the isometry group of $V'$. If $V' = 0$, then $|G'| = 1$. We multiply the factors of @lem:liet-isotropic-count.

*Symplectic groups.* The factor for the dimension $2i$ is $(q^{2i} - 1)q^{2i-1}$, and $1 + 3 + \cdots + (2m - 1) = m^2$.

*Unitary groups.* The factor for the dimension $i$ is $(q^i - (-1)^i)(q^{i-1} - (-1)^{i-1}) \cdot q^{(i-1)+(i-2)}$. This is the product of the two factors that belong to $i$ and $i - 1$ in @eq:liet-orders. For $n = 1$ the group consists of the $a \in \mathbb{F}_{q^2}$ with $a\bar a = 1$. It has $q + 1$ elements, as in the formula. For any $n$ let $M$ be the matrix of $g \in \mathrm{GU}_n(q)$ in an orthonormal basis. Then $\overline{M}^{\,T}M = 1$, so $a = \det M$ satisfies $a\bar a = 1$. All these $a$ occur, for example for the diagonal matrix with the entries $a, 1, \dots, 1$. So $\mathrm{SU}_n(q)$ has index $q + 1$.

*Orthogonal groups in dimension $2m$.* The factor for the dimension $2i$ is $(q^i - \varepsilon)(q^{i-1} + \varepsilon)q^{2i-2}$. For $\varepsilon = +$ the product for $i = 1, \dots, m$ is
$$
q^{m(m-1)} \cdot (q^m - 1)\prod_{i=1}^{m-1}(q^i - 1)(q^i + 1) \cdot 2,
$$
where the factor 2 is $q^0 + 1$. For $\varepsilon = -$ the last space is the anisotropic plane, which we take as $\mathbb{F}_{q^2}$ with the norm $N$. The $q + 1$ multiplications by an $a$ with $N(a) = 1$ are isometries. They are transitive on the vectors of norm 1. Let $g$ be an isometry with $g(1) = 1$, and let $z \in \mathbb{F}_{q^2}$. Then $g(z)$ and $z$ have the same norm and the same value of the polar form with 1, which is $z + \bar z$. So $g(z)$ is a root of $X^2 - (z + \bar z)X + z\bar z$, and $g(z) \in \{z, \bar z\}$. Fix one $z \notin \mathbb{F}_q$. As $g$ is linear, it is the identity or the map $z \mapsto \bar z$. So the order is $2(q + 1)$. The product with the factors for $i = 2, \dots, m$ is the stated one.

*Orthogonal groups in dimension $2m + 1$.* The factor for the dimension $2i + 1$ is $(q^{2i} - 1)q^{2i-1}$. In dimension 1 the isometries are the factors $a$ with $a^2 = 1$, and there are $\gcd(2, q - 1)$ of them.

*Quotients.* The scalar $\lambda$ keeps an alternating form if $\lambda^2 = 1$, and these are the scalars in $\{1, -1\}$. It lies in $\mathrm{SU}_n(q)$ if $\lambda^{q+1} = 1$ and $\lambda^n = 1$. In the cyclic group $\mathbb{F}_{q^2}^\times$ there are $\gcd(n, q + 1)$ such elements.
:::

::: figure fig:liet-orders {fig=a15-liet-orders width=0.92}
The choices in the proof. Top: for $\mathrm{Sp}_4(3)$ there are $80 \cdot 27$ hyperbolic pairs in dimension 4, and then $8 \cdot 3$ pairs in dimension 2. Bottom: for $\mathrm{O}_4^-(2)$ there are $5 \cdot 4$ pairs. Then an anisotropic plane is left, and it has 6 isometries.
:::

::: example ex:liet-small-orders (Some small orders)
We put small numbers into the theorem.

- $|\mathrm{Sp}_4(2)| = 2^4 \cdot 3 \cdot 15 = 720$, as we counted in Section 9.1.
- $|\mathrm{Sp}_4(3)| = 3^4 \cdot 8 \cdot 80 = 51840$, and $|\mathrm{PSp}_4(3)| = 25920$.
- $|\mathrm{PSU}_3(3)| = |\mathrm{SU}_3(3)| = 3^3 \cdot 8 \cdot 28 = 6048$, because $\gcd(3, 4) = 1$.
- $|\mathrm{PSU}_4(2)| = |\mathrm{SU}_4(2)| = 2^6 \cdot 3 \cdot 9 \cdot 15 = 25920$. This is the order of $\mathrm{PSp}_4(3)$ again.
- $|\mathrm{O}_4^-(2)| = 2 \cdot 2^2 \cdot 5 \cdot 3 = 120$ and $|\mathrm{O}_4^+(2)| = 2 \cdot 2^2 \cdot 3 \cdot 3 = 72$.
- $|\mathrm{O}_6^+(2)| = 2 \cdot 2^6 \cdot 7 \cdot 3 \cdot 15 = 40320 = 8!$.

The equalities with $6!$ and $8!$ are not accidents, as Section 9.7 shows. For even $q$ the orders of $\mathrm{O}_{2m+1}(q)$ and $\mathrm{Sp}_{2m}(q)$ agree. Step 5 in the proof of @thm:liet-witt gives the reason: $g \mapsto \tilde g$ is an isomorphism between the two groups.
:::

The proof of @eq:liet-order-step also counts in the other direction. The number of forms of one kind on a fixed space is $|\mathrm{GL}_n(q)|$ divided by the order of the isometry group. On $\mathbb{F}_2^2$ there are $6/|\mathrm{O}_2^+(2)| = 3$ quadratic forms of type $+$ and $6/|\mathrm{O}_2^-(2)| = 1$ of type $-$. We listed them in @ex:liet-two-planes.

The exponent of $q$ in each order counts dimensions of a different kind. For $\mathrm{Sp}_{2m}(q)$ the number $q^{m^2}$ is the order of a Sylow $p$-subgroup. In Section 9.8 we find this subgroup in the stabilizer of a chain of subspaces, and we compare the $m$ factors $q^{2i} - 1$ of the different families.

::: check chk:liet-orders
1. How many isotropic points has a nondegenerate Hermitian form on $\mathbb{F}_4^3$? What is the order of $\mathrm{PSU}_3(2)$?
2. Compute the order of $\mathrm{O}_3(3)$ and compare it with $|\mathrm{PGL}_2(3)|$.
3. Compute the orders of $\mathrm{O}_4^+(3)$ and $\mathrm{O}_4^-(3)$. How many quadratic forms of each type are there on $\mathbb{F}_3^4$?
:::
