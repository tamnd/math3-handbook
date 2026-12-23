---
title: Uniqueness
---

A module has many presentations, and their Smith normal forms differ. The matrices $(2)$ and $\operatorname{diag}(1, 2)$ both present $\mathbb{Z}/2$. So @prop:snf-minors, which says that one matrix has one Smith normal form, does not show that the invariant factors of a module are well defined. We need invariants of the module itself. The rank comes from the torsion submodule, and the elementary divisors from counting dimensions over the fields $R/(p)$.

::: theorem thm:snf-uniqueness (Uniqueness of the invariants)
Let $M$ be a finitely generated module over a principal ideal domain $R$. In @thm:snf-structure the rank $s$ and the invariant factors $d_1, \dots, d_t$, each up to a unit, are determined by $M$. In @thm:snf-elementary the elementary divisors are determined by $M$, up to units and their order. So two finitely generated $R$-modules are isomorphic exactly when they have the same rank and the same invariant factors.
:::

::: proof
Let $N = R^s \oplus T$ with $T = R/(d_1) \oplus \dots \oplus R/(d_t)$, and let $M \cong N$.

The rank. An element $(v, x)$ of $N$ is a torsion element exactly when $v = 0$. Indeed, if $r(v, x) = 0$ with $r \neq 0$, then $rv = 0$ in $R^s$, so $v = 0$ since $R$ is a domain. Conversely, $d_t$ kills every $x \in T$, and $d_t \neq 0$. So $N_{\mathrm{tors}} = 0 \oplus T$, and $N / N_{\mathrm{tors}} \cong R^s$. An isomorphism maps torsion elements to torsion elements, so $M_{\mathrm{tors}} \cong T$ and $M / M_{\mathrm{tors}} \cong R^s$. By @thm:modh-rank, $s$ is determined by $M$, and $T$ is determined up to isomorphism.

The elementary divisors. Write $T = R/(q_1) \oplus \dots \oplus R/(q_l)$ with prime powers $q_j$, by @prop:snf-crt-split. Fix an irreducible $p$ and an integer $k \geq 1$, and put
$$ V_k(T) = p^{k-1}T / p^k T . $$
The element $p$ kills $V_k(T)$, so $V_k(T)$ is a vector space over the field $R/(p)$ (@prop:ufd-pid-irreducible-maximal), with $(a + (p)) \cdot y = ay$. An isomorphism $T \to T'$ maps $p^j T$ onto $p^j T'$ for each $j$, so it induces an isomorphism $V_k(T) \to V_k(T')$ of vector spaces. So $c_k(p) = \dim V_k(T)$ depends only on $M$.

We compute $c_k(p)$. Since $p^j(X \oplus Y) = p^j X \oplus p^j Y$, $V_k$ of a direct sum is the direct sum of the $V_k$, and the dimensions add. Take one summand $X = R/(q)$.

- If $q = p'^e$ with $p'$ not an associate of $p$, then $p$ and $q$ have the gcd $1$, and $sp + uq = 1$ for some $s, u \in R$. So $p$ acts on $X$ as an invertible map, $p^j X = X$ for all $j$, and $V_k(X) = 0$.
- If $q = p^e$ and $k > e$, then $p^{k-1}X = 0$ and $V_k(X) = 0$.
- If $q = p^e$ and $k \leq e$, then $p^{k-1}X = (p^{k-1})/(p^e)$ and $p^k X = (p^k)/(p^e)$, so $V_k(X) \cong (p^{k-1})/(p^k)$. The map $a \mapsto p^{k-1}a$ from $R$ onto $(p^{k-1})/(p^k)$ has the kernel $(p)$, since $R$ is a domain. So $V_k(X) \cong R/(p)$, of dimension $1$.

So $c_k(p)$ is the number of $j$ with $q_j \sim p^e$ for some $e \geq k$. The number of elementary divisors associate to $p^e$ is then $c_e(p) - c_{e+1}(p)$, which depends only on $M$.

The invariant factors. Let $d_1 \mid \dots \mid d_t$ be non-units with the elementary divisors $q_j$. For each $p$, the exponent of $p$ in $d_i$ does not decrease as $i$ grows. Its nonzero values are the exponents of the powers of $p$ among the $q_j$. Since $d_1$ is not a unit, some $p$ divides $d_1$ and so every $d_i$, and no $p$ has more than $t$ powers. So the $d_i$ are given by the rule of @thm:snf-elementary, part 2, from the $q_j$, and they are determined by $M$.
:::

The numbers $c_k(p)$ have a picture. Draw the elementary divisors that are powers of $p$ as the rows of a diagram, a row of $e$ boxes for $p^e$, longest first. Then $c_k(p)$ is the number of boxes in column $k$, as in @fig:snf-young. A3 proved the uniqueness for finite abelian groups (@thm:fab-uniqueness) by counting the elements killed by $p^k$. The proof here counts images instead of kernels, and it works over every principal ideal domain.

::: figure fig:snf-young {fig=a4-snf-young width=0.7}
The elementary divisors $p^3, p^2, p^2, p$ of a module as a diagram with rows of $3$, $2$, $2$ and $1$ boxes. The column $k$ has $c_k(p) = \dim p^{k-1}T / p^k T$ boxes: $c_1 = 4$, $c_2 = 3$ and $c_3 = 1$. The rows and the columns carry the same information.
:::

::: example ex:snf-not-isomorphic (Telling groups apart)
1. Let $T = \mathbb{Z}/4 \oplus \mathbb{Z}/4$ and $T' = \mathbb{Z}/2 \oplus \mathbb{Z}/8$, both of order $16$. With $p = 2$, $T/2T \cong (\mathbb{Z}/2)^2$ and $T'/2T' \cong (\mathbb{Z}/2)^2$, so $c_1 = 2$ for both. But $2T/4T \cong (\mathbb{Z}/2)^2$, while $2T'/4T' \cong \mathbb{Z}/2$. So $c_2 = 2$ for $T$ and $c_2 = 1$ for $T'$, and the groups are not isomorphic.
2. Over $\mathbb{Q}[x]$, let $T = \mathbb{Q}[x]/((x - 1)^2)$ and $T' = \mathbb{Q}[x]/(x - 1) \oplus \mathbb{Q}[x]/(x - 1)$. Both have dimension $2$ over $\mathbb{Q}$. With $p = x - 1$, $T/pT$ has dimension $1$ and $T'/pT'$ has dimension $2$. So the modules are not isomorphic. In the language of A2, the Jordan block $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ is not similar to the identity matrix.
:::

::: pitfall pit:snf-matrix-not-module (A matrix is not a module)
Two presentation matrices of one module need not be equivalent. They may have different sizes, and they may differ by diagonal entries that are units, as $(2)$ and $\operatorname{diag}(1, 2)$ do. What @thm:snf-uniqueness says is about their Smith normal forms: the nonzero diagonal entries that are not units, each up to a unit, and the number of rows minus the rank, are the same for all of them.
:::

::: check chk:snf-uniqueness
1. Are $\mathbb{Z}/6 \oplus \mathbb{Z}/4$ and $\mathbb{Z}/12 \oplus \mathbb{Z}/2$ isomorphic?
2. Let $T = \mathbb{Z}/8 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/3$. Find $c_1(2)$, $c_2(2)$, $c_3(2)$ and $c_1(3)$.
3. Show that $\mathbb{Z}/9 \oplus \mathbb{Z}/3$ and $\mathbb{Z}/27$ are not isomorphic by comparing $T/3T$.
:::
