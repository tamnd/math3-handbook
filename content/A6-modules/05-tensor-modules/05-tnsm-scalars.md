---
title: Extension of scalars
---

## A module over a bigger ring

To read an integer matrix modulo $p$, or a real matrix over $\mathbb{C}$, we apply a ring map $R \to S$ to the entries. The tensor product does this for every module.

Let $\varphi : R \to S$ be a homomorphism of commutative rings. Then $S$ is an $R$-module by $r \cdot s = \varphi(r)s$. For an $R$-module $M$ and $s' \in S$, the bilinear map $(s, m) \mapsto s's \otimes m$ gives an additive map $t \mapsto s't$ on $S \otimes_R M$ (@thm:tnsm-universal). The module axioms hold on pure tensors, which generate $S \otimes_R M$ (@sec:tnsm-construction), so they hold everywhere.

::: definition def:tnsm-extension-of-scalars (Extension of scalars)
Let $\varphi : R \to S$ be a homomorphism of commutative rings, and let $M$ be an $R$-module. The $S$-module $S \otimes_R M$, with $s'(s \otimes m) = s's \otimes m$, is the **extension of scalars** of $M$ along $\varphi$. It is also called the **base change** of $M$ to $S$. For an $R$-linear map $f : M \to N$, the base change of $f$ is the map
$$ \mathrm{id}_S \otimes f : S \otimes_R M \to S \otimes_R N, \qquad s \otimes m \mapsto s \otimes f(m) . $$
:::

::: lean def:tnsm-extension-of-scalars
:::

The map $\mathrm{id}_S \otimes f$ is $S$-linear, since it sends $s's \otimes m$ to $s's \otimes f(m)$. The map $m \mapsto 1 \otimes m$ need not be one to one: for a finite abelian group $M$, @prop:tnsm-q-torsion gives $\mathbb{Q} \otimes_{\mathbb{Z}} M = 0$.

## Free modules and matrices

By @thm:tnsm-free, base change sends free modules to free modules of the same rank:
$$ S \otimes_R R^n \cong S^n, \qquad s \otimes (r_1, \dots, r_n) \mapsto (s\varphi(r_1), \dots, s\varphi(r_n)) . $$ {#eq:tnsm-base-change-free}
This $S$-linear map sends $1 \otimes e_j$ to $e_j$, so the $1 \otimes e_j$ form a basis over $S$.

Let $f : R^n \to R^m$ have the matrix $A = [a_{ij}]$. Then
$$ (\mathrm{id}_S \otimes f)(1 \otimes e_j) = 1 \otimes \sum_i a_{ij} e_i = \sum_i \varphi(a_{ij}) (1 \otimes e_i) . $$
So the base change of $f$ has the matrix $\varphi(A) = [\varphi(a_{ij})]$: base change applies $\varphi$ to each entry. Since $\varphi$ is a ring homomorphism, $\varphi(AB) = \varphi(A)\varphi(B)$ and $\det \varphi(A) = \varphi(\det A)$.

::: example ex:tnsm-base-change-matrix (An integer matrix modulo p)
Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$ over $\mathbb{Z}$. Its Smith normal form is $\operatorname{diag}(1, 5)$, so its cokernel is $\mathbb{Z}^2/A\mathbb{Z}^2 \cong \mathbb{Z}/5$. Since $\det A = 5$, the base change of $A$ to $\mathbb{Q}$, or to $\mathbb{F}_p$ with $p \neq 5$, is invertible. Over $\mathbb{F}_5$ the kernel is spanned by $(1, 3)$, since $2 + 3$ and $1 + 9$ are $0$ modulo $5$.

Base change keeps cokernels (@thm:tnsm-right-exact): the cokernel of $\varphi(A)$ is $\mathbb{F}_p \otimes \mathbb{Z}/5 \cong \mathbb{Z}/\gcd(p, 5)$ by @prop:tnsm-cyclic-groups. This is $\mathbb{F}_5$ for $p = 5$ and $0$ otherwise. Base change does not keep kernels: $A$ is one to one over $\mathbb{Z}$, but not over $\mathbb{F}_5$.
:::

## Complexification

Over a field, @def:tnsm-tensor-product agrees with the tensor product of vector spaces (@thm:tp-universal, @thm:tnsm-universal). So the complexification $V_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} V$ of A2 (@def:tp-complexification) is base change along $\mathbb{R} \to \mathbb{C}$, with the matrix rule of @prop:tp-complex-basis. For example, the rotation $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ has no real eigenvalue, but over $\mathbb{C}$ it has the eigenvectors $(1, -i)$ for $i$ and $(1, i)$ for $-i$.

## The Gaussian integers modulo p

The Gaussian integers $\mathbb{Z}[i]$ form a free $\mathbb{Z}$-module with basis $1, i$. By @thm:tnsm-quotient,
$$ \mathbb{Z}[i] \otimes_{\mathbb{Z}} \mathbb{Z}/p \cong \mathbb{Z}[i]/p\mathbb{Z}[i] . $$
By @eq:tnsm-base-change-free this is $\mathbb{F}_p^2$ for every prime $p$. As a ring it depends on $p$. Since $\mathbb{Z}[i] \cong \mathbb{Z}[x]/(x^2 + 1)$ (@ex:rquo-integer-adjoin), the argument of @ex:rquo-two-steps gives
$$ \mathbb{Z}[i]/(p) \cong \mathbb{F}_p[x]/(x^2 + 1) . $$
So the ring depends on how $x^2 + 1$ factors over $\mathbb{F}_p$, as @fig:tnsm-scalars shows.

::: example ex:tnsm-gaussian-mod-p (Three rings on the same vector space)
1. For $p = 2$, $x^2 + 1 = (x + 1)^2$. So $1 + i \neq 0$ is a [[nilpotent-element|nilpotent element]]: $(1 + i)^2 = 2i = 0$ (@ex:rquo-f2-not-field).
2. For $p = 3$, $x^2 + 1$ has no root in $\mathbb{F}_3$, so $\mathbb{Z}[i]/(3) \cong \mathbb{F}_9$ is a field (@ex:rquo-f9).
3. For $p = 5$, $x^2 + 1 = (x - 2)(x + 2)$. By the Chinese remainder theorem (@thm:rcrt-crt),
$$ \mathbb{Z}[i]/(5) \cong \mathbb{F}_5 \times \mathbb{F}_5, \qquad a + bi \mapsto (a + 2b, \ a - 2b) , $$
where $i$ goes to the square roots $2$ and $-2$ of $-1$. The [[idempotent-element|idempotents]] $e = 3 + 4i$ and $1 - e = 3 + i$ go to $(1, 0)$ and $(0, 1)$.
:::

::: figure fig:tnsm-scalars {fig=a6-tnsm-scalars width=0.9}
The elements $a + bi$ of $\mathbb{Z}[i]/(p)$ for $p = 2, 3, 5$, with $a$ across and $b$ up; the dot $0$ is hollow and the units are black. (a) The nilpotent $1 + i$. (b) All eight nonzero elements are units, since $\mathbb{Z}[i]/(3)$ is a field. (c) The nonzero elements that are not units lie on the lines $a + 2b = 0$ and $a - 2b = 0$, the multiples of $1 - e$ and of $e$; the other $16 = 4 \cdot 4$ dots are the units of $\mathbb{F}_5 \times \mathbb{F}_5$.
:::

@sec:tnsm-algebras explains this product, and @sec:tnsm-fields replaces $\mathbb{F}_p$ by a field $L$.

::: check chk:tnsm-scalars
1. Find the base change of the $\mathbb{Z}$-module $\mathbb{Z}/6 \oplus \mathbb{Z}$ to $\mathbb{Q}$ and to $\mathbb{F}_3$.
2. For which primes $p$ is the base change of $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ to $\mathbb{F}_p$ invertible?
3. In $\mathbb{Z}[i]/(5)$, find the images of $2 + i$ and $2 - i$ in $\mathbb{F}_5 \times \mathbb{F}_5$, and explain why their product is $0$.
:::
