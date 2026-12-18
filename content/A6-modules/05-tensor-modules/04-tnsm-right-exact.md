---
title: Right exactness
---

## Tensor products of maps

Let $f : M \to M'$ and $g : N \to N'$ be homomorphisms of right and of left $R$-modules. The map $(m, n) \mapsto f(m) \otimes g(n)$ is additive in each variable and balanced:
$$ f(mr) \otimes g(n) = f(m)r \otimes g(n) = f(m) \otimes r\,g(n) = f(m) \otimes g(rn) . $$
So @thm:tnsm-universal gives a homomorphism $f \otimes g : M \otimes_R N \to M' \otimes_R N'$ with
$$ (f \otimes g)(m \otimes n) = f(m) \otimes g(n) . $$
Checking on pure tensors gives $(f'f) \otimes (g'g) = (f' \otimes g')(f \otimes g)$ and $\mathrm{id}_M \otimes \mathrm{id}_N = \mathrm{id}$. For vector spaces this is the map of @prop:tp-map-product. We write $f \otimes 1$ for $f \otimes \mathrm{id}_N$.

## A one to one map that becomes zero

Over $\mathbb{Z}$, tensoring can destroy a one to one map. The sequence
$$ 0 \to \mathbb{Z} \xrightarrow{\ 2\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}/2 \to 0 $$
is exact, with $\pi$ the reduction modulo $2$ (@def:quo-exact-sequence). Tensor it with $\mathbb{Z}/2$. By @prop:tnsm-unit and @prop:tnsm-cyclic-groups, each term becomes $\mathbb{Z}/2$. The first map becomes
$$ (2 \otimes 1)(k \otimes b) = 2k \otimes b = k \otimes 2b = k \otimes 0 = 0 , $$
and $(\pi \otimes 1)(1 \otimes 1) = \bar 1 \otimes 1$, so $\pi \otimes 1$ is an isomorphism. The new sequence
$$ \mathbb{Z}/2 \xrightarrow{\ 0\ } \mathbb{Z}/2 \xrightarrow{\ \cong\ } \mathbb{Z}/2 \to 0 $$
is exact, but with $0 \to$ in front it is not, since the first map is not one to one (@fig:tnsm-not-left-exact). Up to the isomorphism $2\mathbb{Z} \cong \mathbb{Z}$, this is @ex:tnsm-2z again.

::: figure fig:tnsm-not-left-exact {fig=a6-tnsm-not-left-exact width=0.9}
Tensoring can destroy a one to one map. (a) Multiplication by $2$ on $\mathbb{Z}$ is one to one; the hollow odd numbers are not in its image. (b) Its tensor product with $\mathbb{Z}/2$ is the map $2 \otimes \mathrm{id}$ of $\mathbb{Z} \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$. It sends $1 \otimes 1$ to $2 \otimes 1 = 1 \otimes 2 = 0$, so it is the zero map.
:::

So tensoring is not left exact, but it is right exact in the following sense.

## Right exactness

::: theorem thm:tnsm-right-exact (The tensor product is right exact)
Let $N$ be a left $R$-module and let
$$ M' \xrightarrow{\ f\ } M \xrightarrow{\ g\ } M'' \to 0 $$
be an exact sequence of right $R$-modules. Then
$$ M' \otimes_R N \xrightarrow{\ f \otimes 1\ } M \otimes_R N \xrightarrow{\ g \otimes 1\ } M'' \otimes_R N \to 0 $$
is exact. In the same way, an exact sequence $N' \to N \to N'' \to 0$ of left $R$-modules gives an exact sequence $M \otimes_R N' \to M \otimes_R N \to M \otimes_R N'' \to 0$ for each right $R$-module $M$.
:::

::: proof
We prove the first part; the second is the same. Write $L = \operatorname{im}(f \otimes 1)$.

$g \otimes 1$ is onto. Since $g$ is onto, each pure tensor of $M'' \otimes_R N$ is $g(m) \otimes n = (g \otimes 1)(m \otimes n)$, and these generate $M'' \otimes_R N$.

$L \subseteq \ker(g \otimes 1)$, since $(g \otimes 1)(f \otimes 1) = (gf) \otimes 1 = 0$.

$\ker(g \otimes 1) \subseteq L$. The map $g \otimes 1$ induces $\bar g : (M \otimes_R N)/L \to M'' \otimes_R N$ with $\bar g(m \otimes n + L) = g(m) \otimes n$. We build a left inverse $h$ of $\bar g$. For $m'' \in M''$ and $n \in N$, choose $m$ with $g(m) = m''$, and put
$$ \beta(m'', n) = m \otimes n + L . $$
It does not depend on $m$: if also $g(m_1) = m''$, then $m - m_1 \in \ker g = \operatorname{im} f$, say $m - m_1 = f(m')$, and $m \otimes n - m_1 \otimes n = f(m') \otimes n \in L$. The map $\beta$ is balanced: if $g(m) = m''$ and $g(m_1) = m''_1$, then $g(m + m_1) = m'' + m''_1$ and $g(mr) = m''r$, and $mr \otimes n = m \otimes rn$. So @thm:tnsm-universal gives $h$ with $h(g(m) \otimes n) = m \otimes n + L$. Then $h\bar g$ fixes the classes $m \otimes n + L$, which generate $(M \otimes_R N)/L$, so $h\bar g = \mathrm{id}$. Thus $\bar g$ is one to one and $\ker(g \otimes 1) = L$.
:::

So $M'' \otimes_R N$ is the quotient of $M \otimes_R N$ by the image of $M' \otimes_R N$. Chapter 7 calls a module $N$ flat when $- \otimes_R N$ keeps all one to one maps one to one, and so keeps all exact sequences exact. By the example above, $\mathbb{Z}/2$ is not flat over $\mathbb{Z}$.

## Direct sums

::: proposition prop:tnsm-direct-sums (Tensor products and direct sums)
Let $(M_i)_{i \in I}$ be a family of right $R$-modules and $N$ a left $R$-module. Then
$$ \Bigl(\bigoplus_{i \in I} M_i\Bigr) \otimes_R N \cong \bigoplus_{i \in I} (M_i \otimes_R N), \qquad (m_i)_i \otimes n \mapsto (m_i \otimes n)_i . $$
In the same way, $M \otimes_R \bigoplus_j N_j \cong \bigoplus_j (M \otimes_R N_j)$ for a right $R$-module $M$ and a family of left $R$-modules $N_j$.
:::

::: proof
Let $\iota_k : M_k \to \bigoplus_i M_i$ be the inclusions (@def:modh-direct-sum). For $m = (m_i)_i$, only finitely many $m_i$ are nonzero, so $(m_i \otimes n)_i$ lies in $\bigoplus_i (M_i \otimes_R N)$. The map $(m, n) \mapsto (m_i \otimes n)_i$ is balanced, since each coordinate is, so @thm:tnsm-universal gives $\Phi$ with $\Phi(m \otimes n) = (m_i \otimes n)_i$. In the other direction, let $\Psi(x) = \sum_i (\iota_i \otimes 1)(x_i)$. Then $\Psi\Phi(m \otimes n) = \sum_i \iota_i(m_i) \otimes n = m \otimes n$. If $x$ has one nonzero coordinate $x_k = m_k \otimes n$, then $\Phi\Psi(x) = \Phi(\iota_k(m_k) \otimes n) = x$. Such elements generate the direct sum, so $\Phi$ and $\Psi$ are inverse to each other.
:::

For example, $(\mathbb{Z} \oplus \mathbb{Z}/4) \otimes \mathbb{Z}/10 \cong \mathbb{Z}/10 \oplus \mathbb{Z}/2$.

## Free modules

A [[free-module|free module]] is a direct sum of copies of $R$ (@def:modh-free).

::: theorem thm:tnsm-free (Tensor products of free modules)
Let $R$ be a ring.

1. For each left $R$-module $M$, $R^n \otimes_R M \cong M^n$ as left $R$-modules, by $(r_1, \dots, r_n) \otimes m \mapsto (r_1 m, \dots, r_n m)$.
2. If $R$ is commutative, $R^m \otimes_R R^n \cong R^{mn}$. If $e_1, \dots, e_m$ and $f_1, \dots, f_n$ are the standard bases, the $mn$ tensors $e_i \otimes f_j$ are a basis of $R^m \otimes_R R^n$.
:::

::: proof
1. By @prop:tnsm-direct-sums and @prop:tnsm-unit,
$$ R^n \otimes_R M \cong \bigoplus_{i = 1}^n (R \otimes_R M) \cong M^n, \qquad (r_i)_i \otimes m \mapsto (r_i \otimes m)_i \mapsto (r_i m)_i . $$
Both maps are $R$-linear for the action of @prop:tnsm-bimodule, since $s(r_i)_i = (s r_i)_i$ goes to $(s r_i m)_i$.
2. With $M = R^n$ in item 1, $e_i \otimes f_j$ goes to the element of $(R^n)^m = R^{mn}$ with $f_j$ in the place $i$ and $0$ elsewhere. These form the standard basis of $R^{mn}$, so the $e_i \otimes f_j$ are a basis.
:::

For $x = \sum_i x_i e_i$ and $y = \sum_j y_j f_j$, $x \otimes y = \sum_{i, j} x_i y_j\, e_i \otimes f_j$, with the coefficient matrix $x y^{\mathsf T}$. In $\mathbb{Z}^2 \otimes \mathbb{Z}^3$, for example, $(1, 2) \otimes (3, -1, 4)$ has the coefficients $\begin{pmatrix} 3 & -1 & 4 \\ 6 & -2 & 8 \end{pmatrix}$. A pure tensor has a coefficient matrix of rank at most $1$, so $e_1 \otimes f_1 + e_2 \otimes f_2$ is not a pure tensor. Free modules of any rank behave in the same way: $R^{(I)} \otimes_R R^{(J)}$ is free on the $e_i \otimes f_j$.

## Tensor products from a presentation

Right exactness turns a presentation of $M$ into one of $M \otimes_R N$. Let $R$ be commutative and let $M = R^l / AR^k$ for an $l \times k$ matrix $A$ (@def:modh-presentation), so that $R^k \xrightarrow{A} R^l \to M \to 0$ is exact. By @thm:tnsm-right-exact and item 1 of @thm:tnsm-free,
$$ N^k \xrightarrow{\ A\ } N^l \to M \otimes_R N \to 0 $$
is exact, where $A$ acts on columns of elements of $N$: $e_j \otimes n$ goes to $Ae_j \otimes n = \sum_i a_{ij}\, e_i \otimes n$, the column $(a_{1j} n, \dots, a_{lj} n)$. So $M \otimes_R N \cong N^l / AN^k$. For $N = R/I$, this is the module presented by $A$ with its entries read modulo $I$.

Take $M = \mathbb{Z}^2/A\mathbb{Z}^2$ with $A = \begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$. Modulo $2$, $A$ is $0$, so $M \otimes \mathbb{Z}/2 \cong (\mathbb{Z}/2)^2$. Modulo $5$, $A$ is $\begin{pmatrix} 4 & 1 \\ 1 & 4 \end{pmatrix}$, of rank $1$ over $\mathbb{Z}/5$, so $M \otimes \mathbb{Z}/5 \cong \mathbb{Z}/5$. The Smith normal form $\operatorname{diag}(2, 10)$ of $A$ gives $M \cong \mathbb{Z}/2 \oplus \mathbb{Z}/10$, and @eq:tnsm-groups agrees. The method needs no Smith normal form.

::: check chk:tnsm-right-exact
1. Tensor $0 \to \mathbb{Z} \xrightarrow{3} \mathbb{Z} \to \mathbb{Z}/3 \to 0$ with $\mathbb{Z}/3$. Which maps become zero, and where does exactness fail?
2. Tensor the same sequence with $\mathbb{Z}/2$. Is the result exact, with $0 \to$ in front?
3. Write $(1, 2) \otimes (3, 1)$ in $\mathbb{Z}^2 \otimes \mathbb{Z}^2$ in the basis $e_i \otimes f_j$.
4. Find $(\mathbb{Z} \oplus \mathbb{Z}/3) \otimes \mathbb{Z}/6$ with @prop:tnsm-direct-sums.
:::
