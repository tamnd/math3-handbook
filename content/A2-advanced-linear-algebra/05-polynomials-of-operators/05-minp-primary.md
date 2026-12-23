---
title: Primary decomposition
---

When $m_T$ factors into coprime pieces, the space splits into invariant pieces, one for each factor. The tool is Bézout's identity, now with $T$ put into it.

::: lemma lem:minp-coprime-kernels (Coprime factors)
Let $p$ and $q$ be coprime polynomials, with $sp + tq = 1$. Then
$$ \ker (pq)(T) = \ker p(T) \oplus \ker q(T), $$
and on $\ker (pq)(T)$ the operator $(tq)(T)$ is the projection onto $\ker p(T)$ along $\ker q(T)$.
:::

::: proof
Put $T$ into the identity: $s(T) p(T) + t(T) q(T) = I$. Let $E = (tq)(T)$ and $E' = (sp)(T)$, so $E + E' = I$. Let $W = \ker (pq)(T)$. Both $E$ and $E'$ map $W$ into $W$, by @cor:minp-kernel-invariant. For $w$ in $W$, $p(T) E w = t(T) (pq)(T) w = 0$, so $Ew$ is in $\ker p(T)$. In the same way $E'w$ is in $\ker q(T)$. So $w = Ew + E'w$ is a sum of a vector of $\ker p(T)$ and a vector of $\ker q(T)$. Both kernels lie in $W$. If $w$ is in both, then $w = t(T) q(T) w + s(T) p(T) w = 0$. So the sum is direct. Finally, $E$ is $I$ on $\ker p(T)$, since $E' = s(T)p(T)$ is $0$ there, and $E$ is $0$ on $\ker q(T)$. So $E$ is the projection onto $\ker p(T)$ along $\ker q(T)$.
:::

::: lean lem:minp-coprime-kernels
:::

::: theorem thm:minp-primary-decomposition (Primary decomposition) {lean="none: Mathlib has the direct sum of the generalized eigenspaces, but not the primary decomposition for irreducible factors of the minimal polynomial with its projections as polynomials in T"}
Let $m_T = p_1^{e_1} \cdots p_k^{e_k}$, with distinct monic irreducible $p_i$, and let $V_i = \ker p_i(T)^{e_i}$. Then:

1. $V = V_1 \oplus \dots \oplus V_k$, and each $V_i$ is invariant under $T$;
2. the minimal polynomial of the restriction $T|_{V_i}$ is $p_i^{e_i}$;
3. the projection $E_i$ onto $V_i$ along the sum of the other $V_j$ is a polynomial in $T$.
:::

::: proof
Let $f_i = p_i^{e_i}$ and $q_i = m_T / f_i$. No irreducible polynomial divides all of $q_1, \dots, q_k$: only $p_1, \dots, p_k$ divide $m_T$, and $p_i$ does not divide $q_i$. So the monic polynomial of least degree of the form $s_1 q_1 + \dots + s_k q_k$ is $1$. The proof is that of @prop:minp-bezout, with $k$ polynomials in place of two. Choose $s_i$ with $s_1 q_1 + \dots + s_k q_k = 1$, and let $E_i = (s_i q_i)(T)$. Then:

- $E_1 + \dots + E_k = I$;
- $E_i E_j = 0$ for $i \neq j$, because $m_T$ divides $q_i q_j$;
- $E_i = E_i (E_1 + \dots + E_k) = E_i^2$, so each $E_i$ is a projection;
- $f_i(T) E_i = s_i(T)\, m_T(T) = 0$, so $\operatorname{im} E_i \subseteq V_i$;
- if $v$ is in $V_j$ and $i \neq j$, then $E_i v = 0$, because $f_j$ divides $q_i$.

Let $v$ be in $V_i$. By the last two facts, $v = E_1 v + \dots + E_k v = E_i v$, so $V_i = \operatorname{im} E_i$. Each $v$ is $E_1 v + \dots + E_k v$, so the $V_i$ span $V$. If $v_1 + \dots + v_k = 0$ with $v_i$ in $V_i$, apply $E_j$: all terms but $E_j v_j = v_j$ vanish, so $v_j = 0$. The sum is direct by Chapter 4 (@thm:inv-direct-sum-many). Each $V_i$ is invariant by @cor:minp-kernel-invariant. This proves parts 1 and 3.

For part 2, $f_i$ kills $T|_{V_i}$, so the minimal polynomial $g$ of $T|_{V_i}$ divides $f_i$. Then $g q_i$ kills $T$: on $V_i$ because $g$ does, and on $V_j$ with $j \neq i$ because $f_j$ divides $q_i$. So $m_T = f_i q_i$ divides $g q_i$, and $f_i$ divides $g$. Both are monic, so $g = f_i$.
:::

The spaces $V_i$ are the [primary components]{.idx} of $T$. In a basis made of bases of $V_1, \dots, V_k$, the matrix of $T$ is block diagonal, with one block for each $V_i$ (Chapter 4, @thm:inv-block-triangular). The block for $V_i$ has minimal polynomial $p_i^{e_i}$. Each eigenspace lies in a primary component: $E_\lambda = \ker(T - \lambda I)$ lies in $V_i$ for $p_i = x - \lambda$.

::: example ex:minp-primary-2x2 (Two lines)
Let $A = \begin{bmatrix} 4 & -2 \\ 1 & 1 \end{bmatrix}$. Then $\chi_A = x^2 - 5x + 6 = (x - 2)(x - 3)$, and $m_A = \chi_A$ since $A$ is not scalar. Bézout for $p_1 = x - 2$ and $p_2 = x - 3$ is $(x - 2) - (x - 3) = 1$, so $q_1 = x - 3$ with $s_1 = -1$, and $q_2 = x - 2$ with $s_2 = 1$. The projections are
$$ E_1 = 3I - A = \begin{bmatrix} -1 & 2 \\ -1 & 2 \end{bmatrix}, \qquad E_2 = A - 2I = \begin{bmatrix} 2 & -2 \\ 1 & -1 \end{bmatrix}. $$
Their images are the eigenlines: $E_1$ projects onto the line of $(1, 1)$, with $A(1, 1) = (2, 2)$, and $E_2$ onto the line of $(2, 1)$, with $A(2, 1) = (6, 3)$. Here $E_1 + E_2 = I$ and $E_1 E_2 = 0$, and we found them with no eigenvector.
:::

::: example ex:minp-primary-r4 (Two planes in four dimensions)
Let $A$ act on $\mathbb{R}^4$ with $m_A = (x^2 + 1)(x - 2)^2$. Both factors have degree $2$, and the theorem splits $\mathbb{R}^4$ into the planes $V_1 = \ker(A^2 + I)$ and $V_2 = \ker(A - 2I)^2$. On $V_1$, $A$ acts as a rotation by a right angle in a suitable basis. On $V_2$, it acts as $2I$ plus a shear. The plane $V_1$ holds no invariant line, and the plane $V_2$ holds one invariant line with no invariant complement in $V_2$. So $A$ splits no further (@fig:minp-primary). The program of `examples/A2/minpoly` finds $E_1$ and $E_2$ for such a matrix, written in a basis that hides the blocks, and checks that $E_1 + E_2 = I$, $E_1 E_2 = 0$ and $AE_1 = E_1 A$.
:::

::: figure fig:minp-primary {fig=a2-minp-primary width=0.9}
The two primary components of a matrix on $\mathbb{R}^4$ with $m_A = (x^2 + 1)(x - 2)^2$, each drawn in its own basis. Left: on $V_1$, the vectors $v$, $Av$, $A^2 v = -v$ and $A^3 v = -Av$. Right: on $V_2$, the vector $w$ and its image $Aw = 2w + u$, with $u$ on the only eigenline of $V_2$.
:::

The algorithm follows the proof. It needs the factors of $m_A$ but no eigenvectors, and over $\mathbb{Q}$ it is exact.

::: algorithm alg:minp-primary-projections (Projections of the primary decomposition)
1. input: $A$ and coprime $f_1, \dots, f_k$ with $(f_1 \cdots f_k)(A) = 0$
2. for $i = 1, \dots, k$
3. | let $q_i$ be the product of the $f_j$ with $j \neq i$
4. | find $s_i$ and $t_i$ with $s_i q_i + t_i f_i = 1$, by @alg:minp-gcd
5. | set $E_i = (s_i q_i)(A)$
6. return $E_1, \dots, E_k$
:::

```go file=examples/A2/minpoly/minpoly.go region=projections
es := make([]Matrix, len(fs))
for i, f := range fs {
    q := poly.New(1)
    for j, g := range fs {
        if j != i {
            q = poly.Mul(q, g)
        }
    }
    g, s, _ := poly.ExtGCD(q, f) // s q + t f = 1
    if g.Degree() != 0 {
        return nil, ErrNotCoprime
    }
    es[i] = Eval(poly.Mul(s, q), a) // u_i = s q is 1 mod f_i and 0 mod f_j
}
return es, nil
```

The algorithm uses $k$ pairs, not one identity with $k$ terms. Each $u_i = s_i q_i$ is $1$ modulo $f_i$ and $0$ modulo each $f_j$ with $j \neq i$. So $u_1 + \dots + u_k - 1$ is divisible by each $f_j$, and so by their product, which kills $A$. Hence $E_1 + \dots + E_k = I$, as in the proof.

Since each $E_i$ is a polynomial in $T$, each operator that commutes with $T$ commutes with each $E_i$, and keeps each primary component. This is the step that Chapter 6 needs to build the Jordan form one component at a time.

::: check chk:minp-primary
Let $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$. Find the projections $E_1$ and $E_2$ of the primary decomposition from Bézout for $x - 1$ and $x - 2$, and their images.
:::
