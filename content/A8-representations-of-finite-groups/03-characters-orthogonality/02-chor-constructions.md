---
title: Characters of constructions
---

Chapter 1 builds new representations from old ones by sums, duals, tensor products and spaces of linear maps. Their characters follow from the traces of block matrices.

::: proposition prop:chor-constructions (Characters of constructions)
Let $V$ and $W$ be representations of $G$ with the characters $\chi_V$ and $\chi_W$. Then for all $g \in G$:

1. $\chi_{V \oplus W}(g) = \chi_V(g) + \chi_W(g)$;
2. $\chi_{V^{*}}(g) = \overline{\chi_V(g)}$;
3. $\chi_{V \otimes W}(g) = \chi_V(g)\chi_W(g)$;
4. $\chi_{\operatorname{Hom}(V, W)}(g) = \overline{\chi_V(g)}\,\chi_W(g)$.
:::

::: proof
1. In a basis of $V$ followed by a basis of $W$, the matrix of $g$ on $V \oplus W$ is block diagonal with the blocks $\rho(g)$ and $\sigma(g)$. Its trace is the sum of their traces.
2. By @def:rgal-dual, the matrix of $\rho^{*}(g)$ in the dual basis is $\rho(g^{-1})^{\mathsf{T}}$. A transpose has the same trace, so $\chi_{V^{*}}(g) = \chi_V(g^{-1})$, and this is $\overline{\chi_V(g)}$ by @prop:chor-basic.
3. By @def:rgal-tensor, the matrix of $g$ is the Kronecker product $A \otimes B$ of $A = \rho(g)$ and $B = \sigma(g)$. Its diagonal blocks are $a_{ii}B$, so its trace is $\sum_i a_{ii}\operatorname{tr}B = \operatorname{tr}A \cdot \operatorname{tr}B$.
4. $\operatorname{Hom}(V, W)$ is equivalent to $V^{*} \otimes W$ by @prop:rgal-dual-tensor-hom, and equivalent representations have the same character. Now apply parts 2 and 3.
:::

::: lean prop:chor-constructions
:::

So the characters of the representations of $G$ are closed under sums and products. For example, the sign representation of $S_3$ tensored with the plane has the character $\operatorname{sgn} \cdot \chi$, which is $2, 0, -1$ again. The plane of $S_3$ tensored with itself has the character $\chi^2 = 4, 0, 1$.

## Symmetric and exterior squares

The tensor square $V \otimes V$ has the swap $\tau(u \otimes v) = v \otimes u$. By A2, @prop:wedge-tensor-square, $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$, where $\mathrm{Sym}$ and $\mathrm{Alt}$ are the tensors with $\tau t = t$ and $\tau t = -t$. Also $\mathrm{Sym} \cong S^2 V$ and $\mathrm{Alt} \cong \Lambda^2 V$. The swap commutes with each $\rho(g) \otimes \rho(g)$, so both parts are subrepresentations. We call them the symmetric square $S^2 V$ and the exterior square $\Lambda^2 V$ of the representation.

::: proposition prop:chor-sym-alt (Symmetric and exterior squares) {lean="none: Mathlib has no symmetric or exterior square of a representation"}
Let $\chi$ be the character of $V$. Then for all $g \in G$,
$$ \chi_{S^2 V}(g) = \frac{\chi(g)^2 + \chi(g^2)}{2}, \qquad \chi_{\Lambda^2 V}(g) = \frac{\chi(g)^2 - \chi(g^2)}{2}. $$
:::

::: proof
Fix $g$. By @prop:chor-basic there is a basis $e_1, \dots, e_n$ of $V$ with $\rho(g)e_i = \lambda_i e_i$. The tensors $e_i \otimes e_j + e_j \otimes e_i$ with $i \le j$ are a basis of $\mathrm{Sym}$, and $e_i \otimes e_j - e_j \otimes e_i$ with $i < j$ are a basis of $\mathrm{Alt}$. The element $g$ multiplies each of them by $\lambda_i\lambda_j$. So
$$ \chi_{S^2 V}(g) = \sum_{i \le j}\lambda_i\lambda_j, \qquad \chi_{\Lambda^2 V}(g) = \sum_{i < j}\lambda_i\lambda_j. $$
Now $\chi(g)^2 = (\sum_i \lambda_i)^2 = \sum_i \lambda_i^2 + 2\sum_{i<j}\lambda_i\lambda_j$, and $\chi(g^2) = \sum_i \lambda_i^2$, since $\rho(g^2)$ has the eigenvalues $\lambda_i^2$. Solve for the two sums.
:::

The two values add up to $\chi(g)^2$, as they must, since $S^2 V \oplus \Lambda^2 V = V \otimes V$. At $g = 1$ they give the degrees $n(n+1)/2$ and $n(n-1)/2$.

For the plane $V$ of $S_3$, the squares of $1$, $(1\ 2)$ and $(1\ 2\ 3)$ lie in the classes of $1$, $1$ and $(1\ 2\ 3)$. So $\chi(g^2) = 2, 2, -1$, and $\chi(g)^2 = 4, 0, 1$. The symmetric square has the character $3, 1, 0$, and the exterior square has the character $1, -1, 1$, which is $\operatorname{sgn}$.

For the standard representation of $S_4$, with $\chi = 3, 1, -1, 0, -1$, the squares of the five classes lie in the classes of $1$, $1$, $1$, $(1\ 2\ 3)$ and $(1\ 2)(3\ 4)$. So $\chi(g^2) = 3, 3, 3, 0, -1$, and @fig:chor-sym-alt shows the result: $S^2 V$ has the character $6, 2, 2, 0, 0$, and $\Lambda^2 V$ has the character $3, -1, -1, 0, 1$. Section 3.4 splits both of them.

::: figure fig:chor-sym-alt {fig=a8-chor-sym-alt width=0.95}
The characters of $V \otimes V$, $S^2 V$ and $\Lambda^2 V$ for the standard representation $V$ of $S_4$, as bars over the five classes. In each column the bars of $S^2 V$ and $\Lambda^2 V$ add up to the bar of $V \otimes V$: $9 = 6 + 3$, $1 = 2 - 1$, $1 = 2 - 1$, $0 = 0 + 0$ and $1 = 0 + 1$.
:::

## Class functions

Characters are constant on the conjugacy classes, so they lie in a space of functions with this property.

::: definition def:chor-class-function (Class function)
A **class function** on $G$ is a function $\varphi: G \to \mathbb{C}$ with $\varphi(hgh^{-1}) = \varphi(g)$ for all $g, h \in G$. The class functions form a complex vector space $\mathcal{C}(G)$.
:::

::: lean def:chor-class-function
:::

A class function is fixed by its values on the classes $C_1, \dots, C_r$ of $G$, and these values are free. So the indicator functions of the classes are a basis of $\mathcal{C}(G)$, and $\dim \mathcal{C}(G) = r$, the number of classes. For $S_3$ this is $3$, and for $S_4$ it is $5$. Every character is a class function by @prop:chor-basic, and so is every sum and difference of characters. Section 3.5 shows that the irreducible characters are a basis of $\mathcal{C}(G)$.

::: check chk:chor-constructions
1. Find the character of $V \otimes V^{*}$ for the plane $V$ of $S_3$.
2. What is the character of $\operatorname{sgn} \otimes \operatorname{sgn}$ for $S_n$?
3. For which degrees $n$ is $\Lambda^2 V$ equal to $0$?
:::
