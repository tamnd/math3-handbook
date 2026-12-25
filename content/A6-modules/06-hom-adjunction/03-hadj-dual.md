---
title: Dual modules
---

## The dual of a module

In this section $R$ is a commutative ring. A2 studied the dual space $V^* = \operatorname{Hom}(V, F)$ of a vector space (@def:dual-space). The same definition works over any commutative ring, but the dual can lose much of the module.

::: definition def:hadj-dual-module (Dual module)
Let $M$ be a module over a commutative ring $R$. The **dual module** of $M$ is $M^* = \operatorname{Hom}_R(M, R)$. For a homomorphism $f: M \to N$, the dual map is $f^*: N^* \to M^*$, $\varphi \mapsto \varphi f$.
:::

::: lean def:hadj-dual-module
:::

Over a field, $M^*$ is the dual space and $f^*$ is the dual map of A2 (@def:dual-map).

::: example ex:hadj-duals (Dual modules)
1. $(R^n)^* \cong R^n$. As in @def:dual-basis, the forms $e_i^*$ with $e_i^*(e_j) = \delta_{ij}$ are a basis of $(R^n)^*$, since a form is fixed by its values on $e_1, \dots, e_n$ (@prop:hadj-sums-products).
2. $(\mathbb{Z}/n)^* = \operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/n, \mathbb{Z}) = 0$ (@ex:hadj-cyclic). More generally, let $R$ be a domain and $M$ a torsion module. For $m \in M$ there is $a \neq 0$ with $am = 0$, so $a\varphi(m) = 0$ and $\varphi(m) = 0$. So $M^* = 0$.
3. $\mathbb{Q}^* = 0$ over $\mathbb{Z}$ (@ex:hadj-cyclic), although $\mathbb{Q}$ has no torsion.
4. For a finitely generated abelian group $A \cong \mathbb{Z}^r \oplus T$ with $T$ finite, $A^* \cong (\mathbb{Z}^r)^* \oplus T^* \cong \mathbb{Z}^r$.
5. Over $R = \mathbb{Z}/6$ the module $\mathbb{Z}/2$ is killed by $2$, but $(\mathbb{Z}/2)^* \cong \{0, 3\} \cong \mathbb{Z}/2$ (@prop:hadj-cyclic-hom). Item 2 needs $R$ to be a domain.
:::

## The double dual

Each $m \in M$ gives a form on $M^*$, evaluation at $m$. The evaluation map is
$$ \mathrm{ev}_M: M \to M^{**}, \qquad \mathrm{ev}_M(m)(\varphi) = \varphi(m) , $$
as in @def:dual-evaluation-map. For a vector space of finite dimension it is an isomorphism (@thm:dual-double-dual). Over $\mathbb{Z}$ it forgets the torsion.

::: proposition prop:hadj-double-dual (The double dual of a module)
1. $\mathrm{ev}_M$ is $R$-linear, and for each homomorphism $f: M \to N$, $f^{**}\, \mathrm{ev}_M = \mathrm{ev}_N\, f$.
2. If $M$ is finitely generated and projective, $\mathrm{ev}_M$ is an isomorphism.
3. For a finitely generated abelian group $A$, $\mathrm{ev}_A$ is onto, and its kernel is the torsion subgroup of $A$.
:::

::: proof
1. $\mathrm{ev}_M(rm)(\varphi) = \varphi(rm) = r\varphi(m)$. For $\psi \in N^*$,
$$ f^{**}(\mathrm{ev}_M(m))(\psi) = \mathrm{ev}_M(m)(\psi f) = \psi(f(m)) = \mathrm{ev}_N(f(m))(\psi) . $$

2. For $M = R^n$, $\mathrm{ev}(e_i)(e_j^*) = \delta_{ij}$, so $\mathrm{ev}$ sends the basis $e_i$ to the dual basis of the $e_j^*$, and it is an isomorphism. Now let $M$ be finitely generated and projective, and let $F = M \oplus Q \cong R^n$ (@thm:proj-equivalent). By part 1 for the inclusions and the projections, $\mathrm{ev}_F$ is $\mathrm{ev}_M \oplus \mathrm{ev}_Q$ under $F^{**} \cong M^{**} \oplus Q^{**}$ (@prop:hadj-sums-products). A map $u \oplus v$ is one to one and onto only if $u$ and $v$ are. So $\mathrm{ev}_M$ is an isomorphism.

3. Write $A = \mathbb{Z}^r \oplus T$ with $T$ finite (@cor:snf-abelian-groups). As in part 2, $\mathrm{ev}_A = \mathrm{ev}_{\mathbb{Z}^r} \oplus \mathrm{ev}_T$. The first map is an isomorphism, and $T^{**} = 0$ since $T^* = 0$. So $\mathrm{ev}_A$ is onto with kernel $T$.
:::

::: lean prop:hadj-double-dual
:::

@fig:hadj-double-dual shows part 3 for $A = \mathbb{Z} \oplus \mathbb{Z}/2$. The rule in part 1 says that $\mathrm{ev}$ does not depend on choices. A finite abelian group $A$ and its dual $\operatorname{Hom}(A, \mathbb{Q}/\mathbb{Z})$ are isomorphic, but only through a choice of generators (@exr:hadj-pontryagin).

::: figure fig:hadj-double-dual {fig=a6-hadj-double-dual width=0.85}
The map $\mathrm{ev}: A \to A^{**}$ for $A = \mathbb{Z} \oplus \mathbb{Z}/2$. The elements $(k, t)$ with $-2 \leq k \leq 2$ stand in two rows, $t = 0$ and $t = 1$. Here $A^* \cong \mathbb{Z}$ is spanned by the form $(k, t) \mapsto k$, and $A^{**} \cong \mathbb{Z}$. The map sends $(k, 0)$ and $(k, 1)$ to the same point $k$, so its kernel is the torsion $\{(0, 0), (0, 1)\}$.
:::

## Maps as tensors

A2 wrote each linear map $V \to W$ of spaces of finite dimension as a tensor in $V^* \otimes W$ (@thm:tp-hom). For modules the same map exists, and it is an isomorphism when $M$ is finitely generated and projective.

::: theorem thm:hadj-dual-tensor (Maps out of a projective module are tensors)
Let $M$ and $N$ be modules over a commutative ring $R$. There is exactly one $R$-linear map
$$ \theta: M^* \otimes_R N \to \operatorname{Hom}_R(M, N), \qquad \theta(\varphi \otimes n)(m) = \varphi(m)\, n . $$
If $M$ is finitely generated and projective, $\theta$ is an isomorphism.
:::

::: proof
The map $(\varphi, n) \mapsto (m \mapsto \varphi(m)n)$ is $R$-bilinear, so $\theta$ exists and is unique by @thm:tnsm-universal, and it is $R$-linear by @prop:tnsm-commutative. For $u: M' \to M$, both $\theta_{M'}(u^*\varphi \otimes n)$ and $\theta_M(\varphi \otimes n)u$ send $m'$ to $\varphi(u(m'))n$.

For $M = R$, use $R^* \cong R$ by $\varphi \mapsto \varphi(1)$, $R \otimes N \cong N$ (@prop:tnsm-unit) and $\operatorname{Hom}(R, N) \cong N$ by $h \mapsto h(1)$ (@prop:modh-hom-from-r). Both $\varphi \otimes n$ and $\theta(\varphi \otimes n)$ go to $\varphi(1)n$, so $\theta_R$ is an isomorphism.

For $M = M_1 \oplus M_2$, both sides split into two summands, by @prop:hadj-sums-products and @prop:tnsm-direct-sums. By the rule for $u$, applied to the inclusions and the projections, $\theta_M = \theta_{M_1} \oplus \theta_{M_2}$. So $\theta$ is an isomorphism for $M = R^n$. For $M \oplus Q \cong R^n$, $\theta_{R^n} = \theta_M \oplus \theta_Q$ is an isomorphism, so $\theta_M$ is one.
:::

::: lean thm:hadj-dual-tensor
:::

The condition on $M$ is needed. For $M = N = \mathbb{Z}/2$ over $\mathbb{Z}$, $M^* = 0$, so $M^* \otimes N = 0$, but $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2$. For a vector space of infinite dimension, the image of $\theta$ is the set of maps of finite rank (@exr:hadj-finite-rank). For $M = N = R^n$, $\theta(e_j^* \otimes e_i)$ is the matrix unit $E_{ij}$, and the map $\varphi \otimes m \mapsto \varphi(m)$ sends $E_{ij}$ to $\delta_{ij}$. So it is the trace, as in @prop:tp-trace-contraction.

::: check chk:hadj-dual
1. Find the rank of $(\mathbb{Z}^2 \oplus \mathbb{Z}/5)^*$, and the kernel of $\mathrm{ev}$ for this group.
2. Write the form $\varphi(x, y) = 2x + 3y$ on $\mathbb{Z}^2$ in the dual basis $e_1^*, e_2^*$.
3. Over $R = \mathbb{Z}/4$, find $(\mathbb{Z}/2)^*$.
4. Write the matrix $\begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix}$ as $\theta(t)$ for a pure tensor $t \in (\mathbb{Z}^2)^* \otimes \mathbb{Z}^2$.
:::
