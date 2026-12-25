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

The sequence
$$ 0 \to \mathbb{Z} \xrightarrow{\ 2\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}/2 \to 0 $$
is exact (@ex:exsq-two). Tensor it with $\mathbb{Z}/2$. By @prop:tnsm-unit and @prop:tnsm-cyclic-groups, each term becomes $\mathbb{Z}/2$, and the first map becomes
$$ (2 \otimes \mathrm{id})(k \otimes b) = 2k \otimes b = k \otimes 2b = k \otimes 0 = 0 , $$
and $\pi \otimes \mathrm{id}$ is an isomorphism. The new sequence
$$ \mathbb{Z}/2 \xrightarrow{\ 0\ } \mathbb{Z}/2 \xrightarrow{\ \cong\ } \mathbb{Z}/2 \to 0 $$
is exact, but not with $0 \to$ in front (@fig:tnsm-not-left-exact). Up to $2\mathbb{Z} \cong \mathbb{Z}$, this is @ex:tnsm-2z.

::: figure fig:tnsm-not-left-exact {fig=a6-tnsm-not-left-exact width=0.9}
Tensoring can destroy a one to one map. (a) Multiplication by $2$ on $\mathbb{Z}$ is one to one; the hollow odd numbers are not in its image. (b) Its tensor product with $\mathbb{Z}/2$ is the map $2 \otimes \mathrm{id}$ of $\mathbb{Z} \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$. It sends $1 \otimes 1$ to $2 \otimes 1 = 1 \otimes 2 = 0$, so it is the zero map.
:::

So tensoring is not left exact, but it is right exact.

## Right exactness

::: theorem thm:tnsm-right-exact (The tensor product is right exact)
Let $N$ be a left $R$-module and let
$$ M' \xrightarrow{\ f\ } M \xrightarrow{\ g\ } M'' \to 0 $$
be an exact sequence of right $R$-modules. Then
$$ M' \otimes_R N \xrightarrow{\ f \otimes 1\ } M \otimes_R N \xrightarrow{\ g \otimes 1\ } M'' \otimes_R N \to 0 $$
is exact. In the same way, an exact sequence $N' \to N \to N'' \to 0$ of left $R$-modules gives an exact sequence $M \otimes_R N' \to M \otimes_R N \to M \otimes_R N'' \to 0$ for each right $R$-module $M$.
:::

::: proof
We prove the first part. Let $L = \operatorname{im}(f \otimes 1)$.

$g \otimes 1$ is onto, since each pure tensor $g(m) \otimes n$ of $M'' \otimes_R N$ is $(g \otimes 1)(m \otimes n)$.

$L \subseteq \ker(g \otimes 1)$, since $(g \otimes 1)(f \otimes 1) = (gf) \otimes 1 = 0$.

$\ker(g \otimes 1) \subseteq L$. $g \otimes 1$ induces $\bar g : (M \otimes_R N)/L \to M'' \otimes_R N$ with $\bar g(m \otimes n + L) = g(m) \otimes n$. We build a left inverse $h$ of $\bar g$. For $m'' \in M''$, choose $m$ with $g(m) = m''$, and put
$$ \beta(m'', n) = m \otimes n + L . $$
It does not depend on $m$: if $g(m_1) = m''$, then $m - m_1 = f(m')$ for some $m'$, so $(m - m_1) \otimes n \in L$. The map $\beta$ is balanced, since $g(m + m_1) = g(m) + g(m_1)$, $g(mr) = g(m)r$ and $mr \otimes n = m \otimes rn$. So @thm:tnsm-universal gives $h$ with $h(g(m) \otimes n) = m \otimes n + L$. Then $h\bar g$ fixes the classes $m \otimes n + L$, which generate $(M \otimes_R N)/L$, so $h\bar g = \mathrm{id}$. Thus $\bar g$ is one to one and $\ker(g \otimes 1) = L$.
:::

::: lean thm:tnsm-right-exact
:::

So $M'' \otimes_R N$ is the quotient of $M \otimes_R N$ by the image of $M' \otimes_R N$. Chapter 7 calls a module $N$ flat when $- \otimes_R N$ keeps all one to one maps one to one, and so keeps all exact sequences exact. By the example above, $\mathbb{Z}/2$ is not flat over $\mathbb{Z}$.

## Direct sums

::: proposition prop:tnsm-direct-sums (Tensor products and direct sums)
Let $(M_i)_{i \in I}$ be a family of right $R$-modules and $N$ a left $R$-module. Then
$$ \Bigl(\bigoplus_{i \in I} M_i\Bigr) \otimes_R N \cong \bigoplus_{i \in I} (M_i \otimes_R N), \qquad (m_i)_i \otimes n \mapsto (m_i \otimes n)_i . $$
In the same way, $M \otimes_R \bigoplus_j N_j \cong \bigoplus_j (M \otimes_R N_j)$ for a right $R$-module $M$ and a family of left $R$-modules $N_j$.
:::

::: proof
For $m = (m_i)_i$, only finitely many $m_i$ are nonzero, so $(m, n) \mapsto (m_i \otimes n)_i$ is a balanced map into $\bigoplus_i (M_i \otimes_R N)$. So @thm:tnsm-universal gives $\Phi$ with $\Phi(m \otimes n) = (m_i \otimes n)_i$. With the inclusions $\iota_i$ (@def:modh-direct-sum), let $\Psi(x) = \sum_i (\iota_i \otimes 1)(x_i)$. Then $\Psi\Phi(m \otimes n) = m \otimes n$, and $\Phi\Psi(x) = x$ when $x$ has one nonzero coordinate $x_k = m_k \otimes n$. Such elements generate the direct sum, so $\Phi$ and $\Psi$ are inverse to each other.
:::

::: lean prop:tnsm-direct-sums
:::

For example, $(\mathbb{Z} \oplus \mathbb{Z}/4) \otimes \mathbb{Z}/10 \cong \mathbb{Z}/10 \oplus \mathbb{Z}/2$.

## Free modules

A [[free-module|free module]] is a direct sum of copies of $R$ (@def:modh-free).

::: theorem thm:tnsm-free (Tensor products of free modules)
Let $R$ be a ring.

1. For each left $R$-module $M$, $R^n \otimes_R M \cong M^n$ as left $R$-modules, by $(r_1, \dots, r_n) \otimes m \mapsto (r_1 m, \dots, r_n m)$.
2. Let $R$ be commutative, and let $E$ and $F$ be free $R$-modules with bases $(e_i)_{i \in I}$ and $(f_j)_{j \in J}$. Then the tensors $e_i \otimes f_j$ are a basis of $E \otimes_R F$. So $R^m \otimes_R R^n \cong R^{mn}$.
:::

::: proof
1. By @prop:tnsm-direct-sums and @prop:tnsm-unit,
$$ R^n \otimes_R M \cong \bigoplus_{i = 1}^n (R \otimes_R M) \cong M^n, \qquad (r_i)_i \otimes m \mapsto (r_i \otimes m)_i \mapsto (r_i m)_i . $$
Both maps are $R$-linear for the action of @prop:tnsm-bimodule.
2. Write $E = \bigoplus_i R e_i$. As in item 1, @prop:tnsm-direct-sums and @prop:tnsm-unit give $E \otimes_R F \cong \bigoplus_{i \in I} F$, and $e_i \otimes f_j$ goes to $f_j$ in place $i$. These elements are a basis of $\bigoplus_i F$.
:::

::: lean thm:tnsm-free
:::

For $x = \sum_i x_i e_i$ and $y = \sum_j y_j f_j$, $x \otimes y = \sum_{i, j} x_i y_j\, e_i \otimes f_j$, with the coefficient matrix $x y^{\mathsf T}$. In $\mathbb{Z}^2 \otimes \mathbb{Z}^3$, for example, $(1, 2) \otimes (3, -1, 4)$ has the coefficients $\begin{pmatrix} 3 & -1 & 4 \\ 6 & -2 & 8 \end{pmatrix}$. A pure tensor has a coefficient matrix of rank at most $1$, so $e_1 \otimes f_1 + e_2 \otimes f_2$ is not a pure tensor.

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
