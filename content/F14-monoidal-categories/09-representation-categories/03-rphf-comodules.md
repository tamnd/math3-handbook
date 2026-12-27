---
title: Comodules
---

A representation of a group $G$ on a space $V$ with the basis $e_1, \dots, e_n$ is a matrix whose entries depend on $g \in G$. So it is also a list of $n^2$ functions $c_{ij}$ on $G$, with
$$ g e_j = \sum_i c_{ij}(g) \, e_i , \qquad c_{ij}(gh) = \sum_k c_{ik}(g) \, c_{kj}(h) . $$
The group algebra has disappeared. We need only a space of functions on $G$ that contains all $c_{ij}$. The second equation is the coproduct of such functions, $\Delta(c_{ij}) = \sum_k c_{ik} \otimes c_{kj}$. For which coalgebras can we do this?

## The definition

::: definition def:rphf-comodule (Comodule and subcoalgebra)
Let $C$ be a [[coalgebra]] over $K$. A right **comodule** over $C$ is a vector space $V$ with a linear map $\rho \colon V \to V \otimes C$, the *coaction*, such that
$$ (\rho \otimes 1) \circ \rho = (1 \otimes \Delta) \circ \rho , \qquad (1 \otimes \varepsilon) \circ \rho = 1_V . $$ {#eq:rphf-comodule}
A map of comodules is a linear map $f \colon V \to W$ with $\rho_W \circ f = (f \otimes 1) \circ \rho_V$. A *subcomodule* is a subspace $U$ of $V$ with $\rho(U) \subseteq U \otimes C$. A **subcoalgebra** of $C$ is a subspace $D$ with $\Delta(D) \subseteq D \otimes D$.
:::

A left comodule has a map $V \to C \otimes V$ instead. In this chapter "comodule" means right comodule. As for coproducts we write $\rho(v) = \sum v_0 \otimes v_1$ with $v_0 \in V$ and $v_1 \in C$. The first law says that $\sum v_0 \otimes v_1 \otimes v_2$ has one meaning, and the second one is $\sum v_0 \, \varepsilon(v_1) = v$. @fig:rphf-coaction shows both.

::: figure fig:rphf-coaction {fig=f14-rphf-coaction width=0.95}
The two laws of a comodule. The strand of $V$ goes straight down, and each coaction sends a strand of $C$ out to the right. Left: two coactions one after the other are one coaction followed by $\Delta$. Right: a coaction whose strand of $C$ ends in $\varepsilon$ can be removed.
:::

Let $V$ have a finite basis $e_1, \dots, e_n$. Then a linear map $\rho$ is given by elements $c_{ij} \in C$ with $\rho(e_j) = \sum_i e_i \otimes c_{ij}$. They are the *matrix coefficients* of $V$ in this basis. The laws @eq:rphf-comodule become
$$ \Delta(c_{ij}) = \sum_k c_{ik} \otimes c_{kj} , \qquad \varepsilon(c_{ij}) = \delta_{ij} . $$ {#eq:rphf-coefficients}
So the span of the $c_{ij}$ is a subcoalgebra of $C$. For $n = 1$ there is one coefficient $c$ with $\Delta(c) = c \otimes c$ and $\varepsilon(c) = 1$. Hence the comodule structures on $K$ are the [[grouplike-element|group-like elements]] of $C$.

::: example ex:rphf-comodules (Four kinds of comodules)
1. *Representations of a finite group.* Let $V$ be a representation of $G$, and let $\delta_g \in K^G$ be 1 at $g$ and 0 elsewhere. Then $\rho(v) = \sum_g gv \otimes \delta_g$ is a coaction of $K^G$. Both sides of the first law are $\sum_{g, h} ghv \otimes \delta_g \otimes \delta_h$. So the left representations of $G$ are the right comodules over $K^G$.
2. *Graded spaces.* Let $G$ be any group and $V$ a comodule over $K[G]$. Write $\rho(v) = \sum_g v_g \otimes g$. The first law says $\rho(v_g) = v_g \otimes g$, and the second one says $v = \sum_g v_g$. So $V$ is the direct sum of the spaces $V_g = \{ v : \rho(v) = v \otimes g \}$, and the comodules over $K[G]$ are the $G$-graded spaces.
3. *The regular comodule.* The space $V = C$ with $\rho = \Delta$ is a comodule. The laws are those of the coalgebra.
4. *Functions on $\mathbb{Z}/3$.* Let $C$ be the functions on $\mathbb{Z}/3$. The regular comodule has $\Delta(\delta_k) = \sum_a \delta_a \otimes \delta_{k - a}$, so the coefficient $c_{ak}$ is $\delta_{k - a}$. By item 1 this is the representation with $m \cdot \delta_k = \delta_{k - m}$. If $K$ contains a root of unity $\zeta$ of order 3, then the functions $\chi_j(k) = \zeta^{jk}$ satisfy $\Delta(\chi_j) = \chi_j \otimes \chi_j$, and $C$ is the sum of three lines. Over $\mathbb{Q}$ it is the line of the constants plus a plane that contains no smaller subcomodule except 0.
:::

Items 1 and 2 are two sides of one table. Modules over $K[G]$ are comodules over $K^G$, and modules over $K^G$ are comodules over $K[G]$. This holds in general.

::: proposition prop:rphf-dual-modules (Comodules are modules over the dual)
Let $C$ be a coalgebra and $C^*$ its dual algebra with the [[convolution-of-linear-maps|convolution]] $(f f')(c) = \sum f(c_1) f'(c_2)$. Each right comodule $V$ over $C$ is a left module over $C^*$ by
$$ f v = \sum v_0 \, f(v_1) . $$ {#eq:rphf-dual-action}
A map of comodules is a map of modules. If $C$ has finite dimension, this is an isomorphism from the category of right $C$-comodules to the category of left $C^*$-modules, and subcomodules correspond to submodules.
:::

::: proof
We have $f (f' v) = \sum f(v_1) f'(v_2) v_0 = (f f') v$, and $\varepsilon v = v$ by the second law. Now let $c_1, \dots, c_n$ be a basis of $C$ with the dual basis $c^1, \dots, c^n$. If $V$ is a comodule, then
$$ \rho(v) = \sum_i c^i v \otimes c_i . $$ {#eq:rphf-coaction-basis}
So the action determines $\rho$. Conversely let $V$ be a left $C^*$-module, and define $\rho$ by @eq:rphf-coaction-basis. Apply $1 \otimes f \otimes f'$ to the two sides of the first law. The left side becomes $\sum_{i, k} f(c_k) f'(c_i) \, c^k c^i v = f (f' v)$, since $f = \sum_k f(c_k) c^k$. The right side becomes $\sum_i (f f')(c_i) c^i v = (f f') v$. The two agree for all $f$ and $f'$, so the first law holds. The second one is $\varepsilon v = v$. The statement on maps and on subspaces follows from @eq:rphf-dual-action and @eq:rphf-coaction-basis.
:::

## Everything is finite

The regular module of $K[x]$ is not a union of modules of finite dimension, since already $1$ generates the whole space. For comodules this cannot happen. The reason is that $\rho(v)$ is one element of $V \otimes C$, so it is a finite sum.

::: theorem thm:rphf-finiteness (Fundamental theorem of coalgebras)
Let $C$ be a coalgebra over a field $K$.

1. Each element of a comodule $V$ over $C$ lies in a subcomodule of finite dimension.
2. Each element of $C$ lies in a subcoalgebra of finite dimension.

So each comodule is the union of its finite-dimensional subcomodules, and $C$ is the union of its finite-dimensional subcoalgebras. This is the **fundamental theorem of coalgebras**.
:::

::: proof
*Part 1.* Let $(c_i)$ be a basis of $C$. Write $\rho(v) = \sum_i v_i \otimes c_i$. Only finitely many $v_i$ are not 0, and we let $U$ be their span. By the second law $v = \sum_i \varepsilon(c_i) v_i \in U$. We show $\rho(U) \subseteq U \otimes C$. Write $\Delta(c_i) = \sum_{j, k} a_{ijk} \, c_j \otimes c_k$ with numbers $a_{ijk}$. The first law for $v$ is
$$ \sum_k \rho(v_k) \otimes c_k = \sum_i v_i \otimes \Delta(c_i) = \sum_k \Bigl( \sum_{i, j} a_{ijk} \, v_i \otimes c_j \Bigr) \otimes c_k . $$
The $c_k$ are independent, so we can compare the factors in front of each $c_k$. Hence $\rho(v_k) = \sum_{i, j} a_{ijk} \, v_i \otimes c_j \in U \otimes C$.

*Part 2.* Let $c \in C$. By part 1 it lies in a finite-dimensional subcomodule $U$ of the regular comodule. Let $e_1, \dots, e_n$ be a basis of $U$ with the coefficients $c_{ij}$. Their span $D$ is a subcoalgebra of finite dimension by @eq:rphf-coefficients. Apply $\varepsilon \otimes 1$ to $\Delta(e_j) = \sum_i e_i \otimes c_{ij}$. This gives $e_j = \sum_i \varepsilon(e_i) c_{ij} \in D$. So $c \in U \subseteq D$.
:::

::: pitfall pit:rphf-infinite-group (Functions on an infinite group)
For an infinite group $G$ the space of all functions is not a coalgebra with $\Delta(f)(g, h) = f(gh)$. The function $(g, h) \mapsto f(gh)$ need not be a finite sum of products $f'(g) f''(h)$. The functions for which it is one are the coefficients of the finite-dimensional representations, and they form a coalgebra. For example, the polynomials on $(K, +)$ for an infinite field $K$ are such functions, and they form a coalgebra with $\Delta(x) = x \otimes 1 + 1 \otimes x$.
:::

## Products and duals of comodules

For comodules the parts of a Hopf algebra change their roles. The product now gives the tensor product.

::: proposition prop:rphf-comodule-tensor (Comodules over a Hopf algebra)
Let $A$ be a bialgebra. The right comodules over $A$ form a monoidal category with
$$ \rho(v \otimes w) = \sum v_0 \otimes w_0 \otimes v_1 w_1 , \qquad \rho(1_K) = 1_K \otimes 1 . $$ {#eq:rphf-comodule-tensor}
If $A$ is commutative, then the flip is a symmetry. If $A$ is a Hopf algebra and $V$ has a basis $e_1, \dots, e_n$ with the coefficients $c_{ij}$, then $V^*$ with $\rho(e^i) = \sum_j e^j \otimes S(c_{ij})$ is a left dual of $V$.
:::

::: proof
The laws @eq:rphf-comodule for $V \otimes W$ say that $\Delta(v_1 w_1) = \Delta(v_1) \Delta(w_1)$ and $\varepsilon(v_1 w_1) = \varepsilon(v_1) \varepsilon(w_1)$ in the sums, and this holds in a bialgebra. The associator and the unitors of vector spaces are maps of comodules since the product of $A$ is associative with the unit $1$. The flip needs $v_1 w_1 = w_1 v_1$.

For the dual put $d_{ji} = S(c_{ij})$. By @thm:hpfm-antipode, $\Delta(d_{ji}) = \sum_k S(c_{kj}) \otimes S(c_{ik}) = \sum_k d_{jk} \otimes d_{ki}$ and $\varepsilon(d_{ji}) = \delta_{ij}$. So $V^*$ is a comodule. The maps $\operatorname{ev}$ and $\operatorname{coev}$ are those of vector spaces, and the zigzag equations hold as in @prop:rphf-dual. It is enough that both are maps of comodules. The coaction sends $e^i \otimes e_j$ to $\sum_{k, l} e^k \otimes e_l \otimes S(c_{ik}) c_{lj}$. If we evaluate, only $k = l$ remains, and $\sum_k S(c_{ik}) c_{kj} = \varepsilon(c_{ij}) 1 = \delta_{ij} 1$. So $\operatorname{ev}$ is a map of comodules. For $\operatorname{coev}$ the coaction sends $\sum_i e_i \otimes e^i$ to $\sum_{i, k, l} e_k \otimes e^l \otimes c_{ki} S(c_{il})$, and this is $\sum_k e_k \otimes e^k \otimes 1$.
:::

For $A = K^G$ the function $v_1 w_1$ is a product of values, so @eq:rphf-comodule-tensor is again $g (v \otimes w) = gv \otimes gw$. For $A = K[G]$ it is the tensor product of graded spaces.

::: check chk:rphf-comodules
1. Which comodule over $K[x]$, with $x$ primitive, has the coefficients $\begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}$? Check @eq:rphf-coefficients.
2. Find the subcoalgebra of $K[x]$ that $x^2$ generates.
3. Where does the proof of @thm:rphf-finiteness use that $K$ is a field?
:::
