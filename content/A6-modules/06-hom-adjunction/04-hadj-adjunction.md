---
title: The tensor-Hom adjunction
---

## Bilinear maps as maps into maps

Let $\beta: V \times W \to U$ be a bilinear map of vector spaces. For each $w$, the map $\beta(-, w): V \to U$ is linear, and $w \mapsto \beta(-, w)$ is a linear map $W \to \operatorname{Hom}(V, U)$. Conversely, a linear map $g: W \to \operatorname{Hom}(V, U)$ gives the bilinear map $(v, w) \mapsto g(w)(v)$. With the universal property of @def:tp-tensor-product, linear maps $V \otimes W \to U$ are the linear maps $W \to \operatorname{Hom}(V, U)$. The dimensions agree: both are $(\dim V \dim W) \dim U$.

For example, a bilinear form $\beta(x, y) = x^{\mathsf T} B y$ on $k^m \times k^n$ gives the map $y \mapsto (x \mapsto x^{\mathsf T} B y)$ from $k^n$ to $(k^m)^*$. In the dual basis its matrix is $B$.

Over $\mathbb{Z}$ the same rule holds, with all the torsion of Chapter 5. Take $M = \mathbb{Z}/4$, $N = \mathbb{Z}/6$ and $P = \mathbb{Q}/\mathbb{Z}$. By @prop:tnsm-cyclic-groups and @ex:hadj-cyclic,
$$ \operatorname{Hom}(\mathbb{Z}/4 \otimes \mathbb{Z}/6, \mathbb{Q}/\mathbb{Z}) \cong \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/2 , $$
and by @prop:hadj-cyclic-hom,
$$ \operatorname{Hom}(\mathbb{Z}/6, \operatorname{Hom}(\mathbb{Z}/4, \mathbb{Q}/\mathbb{Z})) \cong \operatorname{Hom}(\mathbb{Z}/6, \mathbb{Z}/4) \cong \mathbb{Z}/2 . $$
@fig:hadj-currying shows how the nonzero elements match.

::: figure fig:hadj-currying {fig=a6-hadj-currying width=0.9}
A bilinear map as a map into maps. The grid gives $\beta(a, b) = ab/2$ in $\mathbb{Q}/\mathbb{Z}$, for $a \in \mathbb{Z}/4$ in the rows and $b \in \mathbb{Z}/6$ in the columns. Each column is a homomorphism $\mathbb{Z}/4 \to \mathbb{Q}/\mathbb{Z}$. The even columns are the zero map, and the odd columns are the map $a \mapsto a/2$. So $b \mapsto \beta(-, b)$ is the nonzero homomorphism $\mathbb{Z}/6 \to \operatorname{Hom}(\mathbb{Z}/4, \mathbb{Q}/\mathbb{Z})$.
:::

## The adjunction

For a ring that is not commutative, $\operatorname{Hom}$ needs a bimodule to be a module. Let $M$ be an $(S, R)$-bimodule (@def:lmod-bimodule). Then $M \otimes_R N$ is a left $S$-module for each left $R$-module $N$ (@prop:tnsm-bimodule).

::: theorem thm:hadj-adjunction (The tensor-Hom adjunction)
Let $R$ and $S$ be rings, $M$ an $(S, R)$-bimodule, $N$ a left $R$-module and $P$ a left $S$-module.

1. $\operatorname{Hom}_S(M, P)$ is a left $R$-module with $(rg)(m) = g(mr)$.
2. The map
$$ \Phi: \operatorname{Hom}_S(M \otimes_R N, P) \to \operatorname{Hom}_R(N, \operatorname{Hom}_S(M, P)), \qquad \Phi(f)(n)(m) = f(m \otimes n) , $$
is an isomorphism of abelian groups. Its inverse sends $g$ to the map with $m \otimes n \mapsto g(n)(m)$.
3. For $u: N' \to N$ and $v: P \to P'$, $\Phi\bigl(v f (1 \otimes u)\bigr) = v_* \Phi(f) u$.
:::

::: proof
1. The map $rg$ is $S$-linear, since $g(smr) = sg(mr)$. It is additive in $r$ and in $g$, and $(r(r'g))(m) = (r'g)(mr) = g(mrr') = ((rr')g)(m)$. The other module rules hold in the same way.

2. Let $f \in \operatorname{Hom}_S(M \otimes_R N, P)$. The map $\Phi(f)(n)$ is $S$-linear, since $f$ is $S$-linear and $s(m \otimes n) = sm \otimes n$. The map $\Phi(f)$ is $R$-linear, since
$$ \Phi(f)(rn)(m) = f(m \otimes rn) = f(mr \otimes n) = \Phi(f)(n)(mr) = \bigl(r\, \Phi(f)(n)\bigr)(m) . $$
Conversely, let $g \in \operatorname{Hom}_R(N, \operatorname{Hom}_S(M, P))$ and $\beta(m, n) = g(n)(m)$. Then $\beta$ is additive in each variable, and
$$ \beta(mr, n) = g(n)(mr) = (rg(n))(m) = g(rn)(m) = \beta(m, rn) . $$
So $\beta$ is balanced (@def:tnsm-balanced-map), and @thm:tnsm-universal gives an additive map $\Psi(g)$ with $\Psi(g)(m \otimes n) = g(n)(m)$. It is $S$-linear, since $\Psi(g)(sm \otimes n) = g(n)(sm) = s\, g(n)(m)$ and the pure tensors generate $M \otimes_R N$. Now $\Phi(\Psi(g)) = g$ by the definitions, and $\Psi(\Phi(f))$ agrees with $f$ on the pure tensors, so it is $f$. Last, $\Phi$ is additive.

3. Both sides send $n' \in N'$ to the map $m \mapsto v\bigl(f(m \otimes u(n'))\bigr)$.
:::

::: lean thm:hadj-adjunction
:::

The isomorphism $\Phi$ is the **tensor-Hom adjunction**. Part 3 says that $\Phi$ is compatible with maps in $N$ and in $P$. @sec:hadj-functors uses it to compare exact sequences. When $R$ is commutative and $S = R$, each $R$-module $M$ is an $(R, R)$-bimodule with $mr = rm$. Then the theorem reads
$$ \operatorname{Hom}_R(M \otimes_R N, P) \cong \operatorname{Hom}_R(N, \operatorname{Hom}_R(M, P)) , $$
and both sides are the $R$-bilinear maps $M \times N \to P$. Here $\Phi$ is an isomorphism of $R$-modules.

::: example ex:hadj-cyclic-adjunction (Cyclic groups)
For $m, n, k \geq 1$, the theorem, @prop:tnsm-cyclic-groups and @prop:hadj-cyclic-hom give
$$ \operatorname{Hom}(\mathbb{Z}/m \otimes \mathbb{Z}/n, \mathbb{Z}/k) \cong \operatorname{Hom}(\mathbb{Z}/\gcd(m, n), \mathbb{Z}/k) \cong \mathbb{Z}/\gcd(m, n, k) , $$
$$ \operatorname{Hom}(\mathbb{Z}/n, \operatorname{Hom}(\mathbb{Z}/m, \mathbb{Z}/k)) \cong \operatorname{Hom}(\mathbb{Z}/n, \mathbb{Z}/\gcd(m, k)) \cong \mathbb{Z}/\gcd(m, n, k) . $$
The two computations agree, as the theorem says. The test `TestAdjunction` of `examples/A6/hom` checks the orders for all $m, n, k \leq 12$.
:::

The adjunction also finds groups of maps out of a tensor product without the tensor product. For each abelian group $N$, $\operatorname{Hom}(\mathbb{Q} \otimes N, \mathbb{Z}) \cong \operatorname{Hom}(N, \operatorname{Hom}(\mathbb{Q}, \mathbb{Z})) = 0$, since $\operatorname{Hom}(\mathbb{Q}, \mathbb{Z}) = 0$ (@ex:hadj-cyclic).

::: check chk:hadj-adjunction
1. Use @ex:hadj-cyclic-adjunction to find $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/6 \otimes \mathbb{Z}/10, \mathbb{Z}/4)$.
2. Let $\beta(x, y) = x_1 y_2 - x_2 y_1$ on $\mathbb{Z}^2 \times \mathbb{Z}^2$. Find the matrix of $\Phi(\beta): \mathbb{Z}^2 \to (\mathbb{Z}^2)^*$ in the basis $e_1^*, e_2^*$.
3. For abelian groups $N$ and $P$ and $n \geq 1$, show that $\operatorname{Hom}(\mathbb{Z}/n \otimes N, P) \cong \operatorname{Hom}(N, P[n])$, with $P[n] = \{y \in P : ny = 0\}$.
:::
