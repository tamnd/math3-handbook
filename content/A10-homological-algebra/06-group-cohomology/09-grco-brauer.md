---
title: The Brauer group
---

## Algebras from cocycles {#sec:grco-link-brauer link=A5}

*Recalled from A5 and A6.* Let $L/k$ be a finite Galois extension of degree $n$ with group $G$. The classes of central simple $k$-algebras form the Brauer group $\operatorname{Br}(k)$, with $[A][B] = [A \otimes_k B]$ (@thm:csa-brauer-group). The field $L$ splits $A$ when $A \otimes_k L$ is a matrix algebra over $L$. The classes that $L$ splits form a subgroup $\operatorname{Br}(L/k)$.

*What homological algebra adds.* It counts these classes. In the opening section one square $u^2$ described a group over a kernel. The same idea with $L^\times$ in place of the kernel describes an algebra over a field. Hamilton's quaternions are $\mathbb{C} \oplus \mathbb{C}j$ with $jx = \bar xj$ and $j^2 = -1$, and the square $-1$ is a class in $H^2(C_2, \mathbb{C}^\times)$.

::: definition def:grco-crossed-product (Crossed product algebra) {lean="none: Mathlib has no crossed product algebras"}
Let $f\colon G \times G \to L^\times$ be a normalized cocycle, written with multiplication. The **crossed product algebra** $A_f$ is the $L$-vector space $\bigoplus_{\sigma \in G} L u_\sigma$ with the product
$$ (xu_\sigma)(yu_\tau) = x \, \sigma(y) \, f(\sigma, \tau) \, u_{\sigma\tau} , \qquad x, y \in L . $$ {#eq:grco-crossed-product}
:::

So $u_\sigma x = \sigma(x)u_\sigma$ and $u_\sigma u_\tau = f(\sigma, \tau)u_{\sigma\tau}$. As in the proof of @thm:grco-extensions, the product is associative because $f$ is a cocycle, and $u_1 = 1$ because $f$ is normalized. Each $u_\sigma$ is a unit. The dimension of $A_f$ over $k$ is $n^2$. For $f = 1$ and $n = 3$, @fig:grco-brauer shows $A_f$ as an algebra of matrices.

::: proposition prop:grco-crossed-product (Crossed products are central simple) {lean="none: the statement uses crossed product algebras, which Mathlib does not have"}
$A_f$ is a central simple $k$-algebra of degree $n$, and $L$ splits it.
:::

::: proof
Let $J \neq 0$ be a two-sided ideal, and let $z = \sum_{\sigma \in S} x_\sigma u_\sigma$ be a nonzero element of $J$ with the smallest number of terms $x_\sigma \neq 0$. We may multiply by some $u_\sigma^{-1}$ from the right, so let $1 \in S$. For $y \in L$ the element $yz - zy = \sum_{\sigma \in S} x_\sigma(y - \sigma(y))u_\sigma$ is in $J$ and has no term for $\sigma = 1$. So it is $0$. So each $\sigma \in S$ fixes all $y \in L$, and $S = \{1\}$. Then $z \in L^\times$ is a unit, and $J = A_f$.

Let $z = \sum x_\sigma u_\sigma$ be in the center. Then $yz = zy$ for all $y \in L$, and the same formula shows $z = x_1 \in L$. From $u_\sigma z = zu_\sigma$ we get $\sigma(z) = z$ for all $\sigma$, so $z \in k$. So $A_f$ is central simple. It contains the field $L$ of degree $n$, so $L$ splits it (@prop:csa-subfield-splits).
:::

::: figure fig:grco-brauer {fig=a10-grco-brauer width=0.95}
The crossed product for the trivial cocycle and $G = C_3 = \{1, \sigma, \sigma^2\}$, as matrices over $L$. The element $x \in L$ is the diagonal matrix of its three conjugates, and $u_\sigma$ is a cyclic permutation. The product $xu_\sigma$ occupies one broken diagonal, and the three broken diagonals fill the matrix.
:::

## Classes of algebras are classes of cocycles

::: lemma lem:grco-splitting (An algebra that contains the splitting field) {lean="none: the proof is long and is left to a later pass"}
Let $B$ be a central simple $k$-algebra that $L$ splits. Then the class of $B$ contains an algebra $A$ of degree $n = [L : k]$ with $L \subseteq A$.
:::

::: proof
Let $m$ be the degree of $B$. The opposite algebra is also split, so $B^{\mathrm{op}} \otimes_k L \cong \operatorname{End}_L(V)$ for an $L$-vector space $V$ of dimension $m$. So $V$ is a $k$-vector space of dimension $mn$, and $B^{\mathrm{op}}$ is a subalgebra of $\operatorname{End}_k(V)$, since it is simple. Let $A$ be its centralizer. By @thm:csa-double-centralizer, $A$ is central simple, $B^{\mathrm{op}} \otimes_k A \cong \operatorname{End}_k(V)$ and $\dim_k A = (mn)^2/m^2 = n^2$. So $[A] = [B^{\mathrm{op}}]^{-1} = [B]$. The elements of $B^{\mathrm{op}}$ act on $V$ by $L$-linear maps. So the multiplications by elements of $L$ lie in $A$.
:::

::: theorem thm:grco-brauer (The Brauer group as a cohomology group) {lean="none: Mathlib has no the Brauer group as a cohomology group"}
Let $L/k$ be a finite Galois extension with group $G$. The map $f \mapsto [A_f]$ induces an isomorphism $H^2(G, L^\times) \cong \operatorname{Br}(L/k)$.
:::

::: proof
*Well defined.* Each class contains a normalized cocycle. Let $f$ and $f'$ be normalized with $f' = f \cdot db$. Then $1 = b(1)$, and the elements $b(\sigma)u_\sigma \in A_f$ satisfy the rules of $A_{f'}$, by the calculation for another section in @thm:grco-extensions. So $A_{f'} \cong A_f$.

*Onto.* By @lem:grco-splitting a class in $\operatorname{Br}(L/k)$ contains an algebra $A$ of degree $n$ with $L \subseteq A$. Let $\sigma \in G$. By the Skolem-Noether theorem (@thm:csa-skolem-noether) for the two homomorphisms $1, \sigma\colon L \to A$ there is a unit $u_\sigma \in A$ with $u_\sigma xu_\sigma^{-1} = \sigma(x)$ for all $x \in L$. Take $u_1 = 1$. The element $f(\sigma, \tau) = u_\sigma u_\tau u_{\sigma\tau}^{-1}$ commutes with $L$. The centralizer of $L$ in $A$ is $L$ (@prop:csa-maximal-subfield), so $f(\sigma, \tau) \in L^\times$. As $A$ is associative, $f$ is a cocycle.

The $u_\sigma$ are linearly independent over $L$. If not, let $\sum x_\sigma u_\sigma = 0$ be a relation with the smallest number of nonzero terms. It has at least two terms, for $\sigma \neq \tau$. Choose $y \in L$ with $\sigma(y) \neq \tau(y)$. Multiply the relation by $y$ from the right, and subtract $\tau(y)$ times the relation. The result is a shorter relation, and it is not $0$. This is a contradiction. So $\bigoplus Lu_\sigma \subseteq A$ has the dimension $n^2$, and $A \cong A_f$.

*Injective.* Let $[A_f] = [A_{g}]$. Both algebras have degree $n$, so there is an isomorphism $\theta\colon A_f \to A_g$. By Skolem-Noether we may compose $\theta$ with an inner automorphism, so that $\theta$ is the identity on $L$. Let $v_\sigma$ be the basis of $A_g$. Then $b(\sigma) = \theta(u_\sigma)v_\sigma^{-1}$ commutes with $L$, so $b(\sigma) \in L^\times$. So $f = g \cdot db$.

*Products.* Let $u_\sigma$, $v_\sigma$, $w_\sigma$ be the bases of $A_f$, $A_g$ and $A_{fg}$. Let $V = A_f \otimes_L A_g$, where $xa \otimes b = a \otimes xb$ for $x \in L$. The algebra $A_f \otimes_k A_g$ acts on $V$ from the right. Let $A_{fg}$ act from the left by
$$ (xw_\sigma)(a \otimes b) = xu_\sigma a \otimes v_\sigma b . $$
This is well defined: $u_\sigma xa \otimes v_\sigma b$ and $u_\sigma a \otimes v_\sigma xb$ are both $\sigma(x)(u_\sigma a \otimes v_\sigma b)$. It is an action, since $w_\sigma w_\tau$ acts as $u_\sigma u_\tau \otimes v_\sigma v_\tau = f(\sigma, \tau)g(\sigma, \tau)(u_{\sigma\tau} \otimes v_{\sigma\tau})$. The two actions commute. So $(A_f \otimes_k A_g)^{\mathrm{op}}$ maps to the centralizer $C$ of $A_{fg}$ in $\operatorname{End}_k(V)$. This map is injective, since the algebra is simple. Now $\dim_LV = n^2$, so $\dim_kV = n^3$, and $\dim_kC = n^6/n^2 = n^4$. So the map is an isomorphism. By @thm:csa-double-centralizer, $[A_{fg}][C] = 1$, and so $[A_{fg}] = [A_f][A_g]$.
:::

::: corollary cor:grco-cyclic-algebra (Cyclic algebras) {lean="none: the statement uses the Brauer group as a cohomology group, which Mathlib does not have"}
Let $L/k$ be a cyclic Galois extension of degree $n$ with the generator $\sigma$ of its group, and let $b \in k^\times$. The cyclic algebra
$$ (L/k, \sigma, b) = \bigoplus_{i=0}^{n-1} Lu^i , \qquad ux = \sigma(x)u , \quad u^n = b , $$
is central simple. The map $b \mapsto [(L/k, \sigma, b)]$ induces an isomorphism $k^\times/N(L^\times) \cong \operatorname{Br}(L/k)$, where $N$ is the norm. So the cyclic algebra of $b$ is a matrix algebra exactly when $b$ is a norm from $L$.
:::

::: proof
This is the crossed product for the cocycle $c_b$ of @prop:grco-cyclic-extensions, and $(L^\times)^G/N(L^\times)$ is $k^\times/N(L^\times)$.
:::

::: example ex:grco-quaternions (The real numbers and finite fields)
1. The norm from $\mathbb{C}$ is $N(z) = \lvert z \rvert^2$, so $\operatorname{Br}(\mathbb{C}/\mathbb{R}) = \mathbb{R}^\times/\mathbb{R}_{>0}$ has two elements. The cyclic algebra of $1$ is $M_2(\mathbb{R})$, and the one of $-1$ is Hamilton's algebra $\mathbb{H}$. Since $\mathbb{C}$ is algebraically closed, it splits every algebra (@prop:csa-dimension-square). So $\operatorname{Br}(\mathbb{R})$ has two elements, and $\mathbb{H} \otimes \mathbb{H} \cong M_4(\mathbb{R})$.
2. Let $L/\mathbb{F}_q$ have degree $n$. The generator is $x \mapsto x^q$, so $N(x) = x^{(q^n-1)/(q-1)}$. On the cyclic group $L^\times$ of order $q^n - 1$ this map has a kernel with $(q^n-1)/(q-1)$ elements. So its image has $q - 1$ elements, and it is all of $\mathbb{F}_q^\times$. So $\operatorname{Br}(L/\mathbb{F}_q) = 0$.
:::

## All splitting fields at once

Let $k$ be a perfect field with the algebraic closure $\bar k$. Every central simple algebra $A$ over $k$ is split by a finite Galois extension. Indeed, $A \otimes_k \bar k$ is a matrix algebra, and its matrix units lie in $A \otimes_k L$ for some finite extension $L$ of $k$. We may enlarge $L$ to a Galois extension. So $\operatorname{Br}(k)$ is the union of the groups $\operatorname{Br}(L/k)$.

Let $L \subseteq M$ be two finite Galois extensions of $k$, let $f$ be a cocycle for $L$, and let $f_M(\sigma, \tau) = f(\sigma|_L, \tau|_L)$ for $\sigma, \tau \in \operatorname{Gal}(M/k)$. Then $[A_{f_M}] = [A_f]$. To see this, let $A_{f_M}$ act on $V = M \otimes_L A_f$ by $(xw_\sigma)(y \otimes a) = x\sigma(y) \otimes u_{\sigma|_L}a$. The argument for products works again: with $n = [L : k]$ and $m = [M : L]$ we have $\dim_kV = mn^2$, and the centralizer of $A_{f_M}$ has the dimension $(mn^2)^2/(mn)^2 = n^2$. So it is $A_f^{\mathrm{op}}$. By @thm:grco-profinite we get
$$ \operatorname{Br}(k) \cong H^2(G_k, \bar k^\times) . $$ {#eq:grco-brauer-full}
In particular every element of $\operatorname{Br}(k)$ has finite order, because $[L : k]$ kills $H^2(\operatorname{Gal}(L/k), L^\times)$. This is hard to see from the algebras. By part 2 of the last example, $\operatorname{Br}(\mathbb{F}_q) = 0$. This is Wedderburn's theorem that every finite division ring is a field, by another road (@thm:csa-little-wedderburn).

The isomorphism holds for every field, with $k_s$ in place of $\bar k$. Then one needs that each algebra has a separable splitting field, which we state without proof. We also state two results of arithmetic without proof. For the field $\mathbb{Q}_p$ of $p$-adic numbers $\operatorname{Br}(\mathbb{Q}_p) \cong \mathbb{Q}/\mathbb{Z}$. For the rational numbers there is an exact sequence
$$ 0 \to \operatorname{Br}(\mathbb{Q}) \to \operatorname{Br}(\mathbb{R}) \oplus \bigoplus_p \operatorname{Br}(\mathbb{Q}_p) \to \mathbb{Q}/\mathbb{Z} \to 0 . $$ {#eq:grco-brauer-q}
So a central simple algebra over $\mathbb{Q}$ is a matrix algebra as soon as it is one over $\mathbb{R}$ and over each $\mathbb{Q}_p$. This is due to Brauer, Hasse and Noether [@brauerhassenoether1932]. A planned volume on number theory proves both.

::: check chk:grco-brauer
1. Which element of $A_f$ is the inverse of $u_\sigma$?
2. Let $p$ be an odd prime. Is the cyclic algebra $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, p)$ a matrix algebra for $p = 5$? And for $p = 3$?
3. Let $[A] \in \operatorname{Br}(L/k)$ with $[L : k] = 6$. Which orders of $[A]$ does this allow?
:::
