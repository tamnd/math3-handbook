---
title: Braidings and symmetry
---

This section adds a natural isomorphism $A \otimes B \to B \otimes A$ to a monoidal category. The isomorphism must satisfy two hexagons. Graded vector spaces have a second braiding, and the braid groups give braidings whose square is not the identity.

## The definition

::: definition def:mcc-braided (Braided and symmetric monoidal category)
A **braided monoidal category** is a monoidal category $\mathcal{C}$ with a natural isomorphism $\sigma_{A, B} \colon A \otimes B \to B \otimes A$, the **braiding**, such that for all objects $A$, $B$ and $C$ the two hexagons commute:
$$ \alpha_{B, C, A} \circ \sigma_{A, B \otimes C} \circ \alpha_{A, B, C} = (1_B \otimes \sigma_{A, C}) \circ \alpha_{B, A, C} \circ (\sigma_{A, B} \otimes 1_C) , $$ {#eq:mcc-hexagon}
$$ \alpha^{-1}_{C, A, B} \circ \sigma_{A \otimes B, C} \circ \alpha^{-1}_{A, B, C} = (\sigma_{A, C} \otimes 1_B) \circ \alpha^{-1}_{A, C, B} \circ (1_A \otimes \sigma_{B, C}) . $$
It is a **symmetric monoidal category** when moreover $\sigma_{B, A} \circ \sigma_{A, B} = 1_{A \otimes B}$ for all $A$ and $B$.
:::

::: lean def:mcc-braided
:::

The first hexagon compares two ways to move $A$ to the right, past $B \otimes C$ in one step or past $B$ and then past $C$ (@fig:mcc-hexagon). The second does the same for $C$ moving to the left. In a symmetric monoidal category the second hexagon follows from the first, since $\sigma_{A, B}$ is the inverse of $\sigma_{B, A}$. If we suppress the associators, as the coherence theorem allows, the hexagons read
$$ \sigma_{A, B \otimes C} = (1_B \otimes \sigma_{A, C}) \circ (\sigma_{A, B} \otimes 1_C) , \qquad \sigma_{A \otimes B, C} = (\sigma_{A, C} \otimes 1_B) \circ (1_A \otimes \sigma_{B, C}) . $$

Four instances follow.

1. *Products.* In a category with finite products, the swap $\sigma = \langle \pi_2, \pi_1 \rangle \colon A \times B \to B \times A$ is a symmetry. Both sides of @eq:mcc-hexagon are morphisms $(A \times B) \times C \to B \times (C \times A)$ whose components are the projections onto $B$, $C$ and $A$, so they are equal, and $\sigma \circ \sigma$ has the components of the identity. So $\mathsf{Set}$, $\mathsf{Top}$ and $\mathsf{Cat}$ are symmetric monoidal.
2. *Vector spaces.* In $(\mathsf{Vect}_K, \otimes, K)$ the swap $v \otimes w \mapsto w \otimes v$ is a symmetry, by a check on pure tensors.
3. *A commutative monoid.* In the discrete monoidal category of a monoid $M$, a braiding is an identity $1_{m n} \colon m n \to n m$. So it exists exactly when $M$ is commutative, and then it is a symmetry.
4. *Graded vector spaces.* The sign rule of @prop:mcc-graded-symmetric below gives a symmetry that is not the swap.

The endofunctors of $\mathsf{Set}$ have no braiding, since $F \circ G$ and $G \circ F$ need not be isomorphic (@sec:mcc-opening).

::: figure fig:mcc-hexagon {fig=f6-mcc-hexagon width=0.95}
The first hexagon of a braiding, and the signs of the sign rule on graded vector spaces. Left: the two paths from $(A \otimes B) \otimes C$ to $B \otimes (C \otimes A)$, written $A B$ for $A \otimes B$, are equal. The top path moves $A$ past $B \otimes C$ in one step, and the bottom path moves $A$ past $B$ and then past $C$. Right: for homogeneous vectors $a$, $b$ and $c$ of degrees $|a|$, $|b|$ and $|c|$, the top path multiplies $a \otimes b \otimes c$ by $(-1)^{|a| (|b| + |c|)}$ and the bottom path by $(-1)^{|a| |b|} (-1)^{|a| |c|}$. The table lists both signs for the eight choices of degrees. The program checks both hexagons and $\sigma \circ \sigma = 1$ as signed permutation matrices on all triples of graded spaces of dimension at most $2$.
:::

## Graded vector spaces

A graded vector space is a vector space $V$ with a decomposition $V = V_0 \oplus V_1$. The vectors of $V_0$ are even and those of $V_1$ are odd. A vector in $V_0$ or in $V_1$ is homogeneous, and its degree $|v|$ is $0$ or $1$. A morphism of graded spaces is a linear map $f$ with $f(V_0) \subseteq W_0$ and $f(V_1) \subseteq W_1$. The tensor product $V \otimes W$ is graded by
$$ (V \otimes W)_0 = (V_0 \otimes W_0) \oplus (V_1 \otimes W_1) , \qquad (V \otimes W)_1 = (V_0 \otimes W_1) \oplus (V_1 \otimes W_0) , $$
so that $|v \otimes w| = |v| + |w|$ modulo $2$. The field $K$ is graded with $K_1 = 0$. The associator and the unitors of $\mathsf{Vect}_K$ keep the degrees, so graded vector spaces form a monoidal category.

::: proposition prop:mcc-graded-symmetric (The sign rule) {lean="none: this library has not stated the hexagon identities yet"}
Let $K$ be a field. On graded vector spaces over $K$, the linear maps with
$$ \sigma_{V, W}(v \otimes w) = (-1)^{|v| |w|} \, w \otimes v $$
for homogeneous $v$ and $w$ form a symmetry. If the characteristic of $K$ is not $2$, this symmetry is not the swap.
:::

::: proof
On $V_i \otimes W_j$ the map $\sigma$ is $(-1)^{i j}$ times the swap, so it is linear, it keeps the degree, and it is an isomorphism. For morphisms $f$ and $g$, $\sigma((f \otimes g)(v \otimes w)) = (-1)^{|f(v)| |g(w)|} g(w) \otimes f(v)$, and $|f(v)| = |v|$ and $|g(w)| = |w|$ when these vectors are not $0$. So $\sigma$ is natural. In @eq:mcc-hexagon, the associators send pure tensors to pure tensors with the same factors. On $(a \otimes b) \otimes c$ with homogeneous factors, the left side gives the sign $(-1)^{|a| (|b| + |c|)}$, since $|b \otimes c| = |b| + |c|$. The right side gives $(-1)^{|a| |b|} (-1)^{|a| |c|}$, the same sign. The second hexagon gives $(-1)^{(|a| + |b|) |c|}$ on both sides in the same way. Finally $\sigma \circ \sigma$ multiplies $v \otimes w$ by $(-1)^{2 |v| |w|} = 1$. For an odd vector $v \ne 0$, $\sigma(v \otimes v) = -v \otimes v$, which is not $v \otimes v$ when $2 \ne 0$ in $K$.
:::

The forgetful functor from graded spaces to $\mathsf{Vect}_K$ is strong monoidal, with identities as $\varphi$ and $\varphi_0$. It does not send the sign rule to the swap. The swap is also a symmetry of graded spaces, so one monoidal category has two different symmetries.

## Braidings as matrices

The package `monoidal` stores a graded space by the list of the degrees of its basis vectors. The function `Braid` builds the matrix of $\sigma_{U, V}$: it sends $e_i \otimes f_k$, in place $i n + k$, to $\pm f_k \otimes e_i$, in place $k m + i$, with the sign $-1$ when both vectors are odd.

```go file=examples/F6/monoidal/monoidal.go region=swap
m, n := u.Dim(), v.Dim()
perm := make([]int, m*n)
sign := make([]int64, m*n)
for i := 0; i < m; i++ {
    for k := 0; k < n; k++ {
        perm[i*n+k] = k*m + i // e_i ⊗ f_k goes to f_k ⊗ e_i
        sign[i*n+k] = 1
        if u[i] == 1 && v[k] == 1 { // two odd vectors pass each other
            sign[i*n+k] = -1
        }
    }
}
```

Since the associators are identity matrices, the function `Hexagons` checks the two short forms of the hexagons above with @alg:mcc-kronecker, on all triples of graded spaces of dimension at most $2$.

## Braids

A braiding need not be a symmetry. On $n$ strands, the braid group $B_n$ has generators $s_1, \dots, s_{n - 1}$, where $s_i$ crosses strand $i$ over strand $i + 1$, and the relations $s_i s_{i + 1} s_i = s_{i + 1} s_i s_{i + 1}$ and $s_i s_j = s_j s_i$ for $|i - j| \ge 2$. The braids form a strict braided monoidal category with the natural numbers as objects, the group $B_n$ as the morphisms $n \to n$, and no morphisms between different numbers. The product puts two braids side by side, and $\sigma_{1, 1} = s_1$. Here $s_1 \circ s_1$ is not the identity, since $B_2$ is infinite cyclic. In any braided monoidal category, $B_n$ acts on $A \otimes \cdots \otimes A$ with $n$ factors, and in a symmetric one the action factors through the symmetric group $S_n$.

::: check chk:mcc-braided
1. Check the first hexagon in $(\mathsf{Set}, \times, 1)$ on the element $((a, b), c)$.
2. In graded spaces, let $u$ be even and $v$ and $w$ odd. Compute $\sigma(u \otimes v)$, $\sigma(v \otimes w)$ and $\sigma(v \otimes (u \otimes w))$.
3. In $(\mathsf{Set}, \times, 1)$, show that $\sigma_{1, A} = \rho_A^{-1} \circ \lambda_A$.
:::
