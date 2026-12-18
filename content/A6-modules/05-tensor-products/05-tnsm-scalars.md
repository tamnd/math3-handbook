---
title: Extension of scalars
---

## A module over a bigger ring

A matrix with integer entries can be read over $\mathbb{Q}$, or modulo a prime $p$. A real matrix can be read over $\mathbb{C}$, where it may get eigenvalues that it does not have over $\mathbb{R}$. In each case a ring map $R \to S$ moves an object over $R$ to an object over $S$. For free modules we apply the map to the entries. The tensor product does the same for every module, with no basis.

Let $\varphi : R \to S$ be a homomorphism of commutative rings. Then $S$ is an $R$-module by $r \cdot s = \varphi(r)s$. Let $M$ be an $R$-module. For each $s' \in S$, the map $S \times M \to S \otimes_R M$, $(s, m) \mapsto s's \otimes m$, is $R$-bilinear. So by @thm:tnsm-universal there is exactly one additive map $S \otimes_R M \to S \otimes_R M$ with $s \otimes m \mapsto s's \otimes m$. We write it as $t \mapsto s't$. The module axioms hold on pure tensors, and the pure tensors generate $S \otimes_R M$ (@sec:tnsm-construction), so they hold everywhere.

::: definition def:tnsm-extension-of-scalars (Extension of scalars)
Let $\varphi : R \to S$ be a homomorphism of commutative rings, and let $M$ be an $R$-module. The $S$-module $S \otimes_R M$, with $s'(s \otimes m) = s's \otimes m$, is the **extension of scalars** of $M$ along $\varphi$. It is also called the **base change** of $M$ to $S$. For an $R$-linear map $f : M \to N$, the base change of $f$ is the map
$$ \mathrm{id}_S \otimes f : S \otimes_R M \to S \otimes_R N, \qquad s \otimes m \mapsto s \otimes f(m) . $$
:::

The map $\mathrm{id}_S \otimes f$ is $S$-linear, since both $s'(\mathrm{id} \otimes f)(s \otimes m)$ and $(\mathrm{id} \otimes f)(s' s \otimes m)$ equal $s's \otimes f(m)$. The map $M \to S \otimes_R M$, $m \mapsto 1 \otimes m$, is $R$-linear, but it need not be one to one. For $\mathbb{Z} \to \mathbb{Q}$ and a finite abelian group $M$, @prop:tnsm-q-torsion gives $\mathbb{Q} \otimes_{\mathbb{Z}} M = 0$: base change to $\mathbb{Q}$ kills all torsion.

## Free modules and matrices

By @thm:tnsm-free, base change sends free modules to free modules of the same rank:
$$ S \otimes_R R^n \cong S^n, \qquad s \otimes (r_1, \dots, r_n) \mapsto (s\varphi(r_1), \dots, s\varphi(r_n)) . $$ {#eq:tnsm-base-change-free}
This map is $S$-linear, and it sends $1 \otimes e_j$ to the standard basis vector $e_j$ of $S^n$. So the elements $1 \otimes e_1, \dots, 1 \otimes e_n$ form a basis of $S \otimes_R R^n$ over $S$.

Now let $f : R^n \to R^m$ have the $m \times n$ matrix $A = [a_{ij}]$, so that $f(e_j) = \sum_i a_{ij} e_i$. Then
$$ (\mathrm{id}_S \otimes f)(1 \otimes e_j) = 1 \otimes \sum_i a_{ij} e_i = \sum_i \varphi(a_{ij}) (1 \otimes e_i) . $$
So in the bases $1 \otimes e_j$, the base change of $f$ has the matrix $\varphi(A) = [\varphi(a_{ij})]$. The base change of a matrix is the matrix with $\varphi$ applied to each entry. Since $\varphi$ is a ring homomorphism, $\varphi(AB) = \varphi(A)\varphi(B)$ and $\det \varphi(A) = \varphi(\det A)$. This is the rule we use each time we reduce an integer matrix modulo $p$.

::: example ex:tnsm-base-change-matrix (An integer matrix modulo p)
Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$ over $\mathbb{Z}$, with $\det A = 5$. Its Smith normal form is $\operatorname{diag}(1, 5)$, so the cokernel of $A$ is $\mathbb{Z}^2/A\mathbb{Z}^2 \cong \mathbb{Z}/5$.

Over $\mathbb{Q}$ the base change of $A$ is invertible, since $\det A \neq 0$. Over $\mathbb{F}_p$ with $p \neq 5$ it is invertible, since $\det \varphi(A) = \varphi(5) \neq 0$. Over $\mathbb{F}_5$ the determinant is $0$, and the kernel is spanned by $(1, 3)$: $2 + 3 = 5$ and $1 + 9 = 10$ are $0$ modulo $5$.

Right exactness (@thm:tnsm-right-exact) says that base change keeps cokernels: the cokernel of $\varphi(A)$ is $\mathbb{F}_p \otimes \mathbb{Z}/5 \cong \mathbb{Z}/\gcd(p, 5)$ by @prop:tnsm-cyclic-groups. This is $\mathbb{F}_5$ for $p = 5$ and $0$ for $p \neq 5$, as the ranks above say. Base change does not keep kernels: $A$ is one to one over $\mathbb{Z}$, but its base change to $\mathbb{F}_5$ is not.
:::

## Complexification

A2 built the complexification $V_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} V$ of a real vector space $V$ (@def:tp-complexification). Over a field the tensor product of @def:tnsm-tensor-product is the tensor product of vector spaces, since both have the same universal property (@thm:tp-universal, @thm:tnsm-universal). So the complexification is the base change along $\mathbb{R} \to \mathbb{C}$, and $T_{\mathbb{C}} = \mathrm{id}_{\mathbb{C}} \otimes T$ is the base change of a linear map $T$. The rule for matrices above is @prop:tp-complex-basis again: $T_{\mathbb{C}}$ has the same matrix as $T$, now read over $\mathbb{C}$.

The rotation $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ has no real eigenvalue. Its base change to $\mathbb{C}$ has the eigenvector $(1, -i)$ for $i$ and $(1, i)$ for $-i$. The matrix does not change. The new scalars give new eigenvectors.

## The Gaussian integers modulo p

The Gaussian integers $\mathbb{Z}[i]$ form a free $\mathbb{Z}$-module with basis $1, i$. Their base change along $\mathbb{Z} \to \mathbb{F}_p$ is
$$ \mathbb{Z}[i] \otimes_{\mathbb{Z}} \mathbb{Z}/p \cong \mathbb{Z}[i]/p\mathbb{Z}[i] $$
by @thm:tnsm-quotient. By @eq:tnsm-base-change-free it is the vector space $\mathbb{F}_p^2$, with basis $1 \otimes 1$ and $i \otimes 1$, for every prime $p$. But $\mathbb{Z}[i]/(p)$ is also a ring, and as a ring it depends on $p$. Since $\mathbb{Z}[i] \cong \mathbb{Z}[x]/(x^2 + 1)$ (@ex:rquo-integer-adjoin), the argument of @ex:rquo-two-steps gives
$$ \mathbb{Z}[i]/(p) \cong \mathbb{F}_p[x]/(x^2 + 1) . $$
So the ring is fixed by the way $x^2 + 1$ factors over $\mathbb{F}_p$. The first three primes give the three kinds of behaviour.

::: example ex:tnsm-gaussian-mod-p (Three rings on the same vector space)
1. For $p = 2$, $x^2 + 1 = (x + 1)^2$. The element $1 + i$ is not $0$, but $(1 + i)^2 = 2i = 0$. So $\mathbb{Z}[i]/(2)$ has a nonzero [[nilpotent-element|nilpotent element]] (@ex:rquo-f2-not-field).
2. For $p = 3$, $x^2 + 1$ has no root in $\mathbb{F}_3$, so it is irreducible, and $\mathbb{Z}[i]/(3) \cong \mathbb{F}_9$ is a field (@ex:rquo-f9).
3. For $p = 5$, $x^2 + 1 = (x - 2)(x + 2)$. By the Chinese remainder theorem (@thm:rcrt-crt),
$$ \mathbb{Z}[i]/(5) \cong \mathbb{F}_5 \times \mathbb{F}_5, \qquad a + bi \mapsto (a + 2b, \ a - 2b) , $$
where $i$ goes to the two square roots $2$ and $-2$ of $-1$ in $\mathbb{F}_5$. The [[idempotent-element|idempotents]] $e = 3 + 4i$ and $1 - e = 3 + i$ go to $(1, 0)$ and $(0, 1)$. Indeed $e^2 = 9 - 16 + 24i = -7 + 24i = 3 + 4i$ modulo $5$, and $e(1 - e) = 9 + 15i + 4i^2 = 5 + 15i = 0$.
:::

::: figure fig:tnsm-scalars {fig=a6-tnsm-scalars width=0.9}
The elements $a + bi$ of $\mathbb{Z}[i]/(p)$ for $p = 2, 3, 5$, with $a$ across and $b$ up; the dot $0$ is hollow and the units are black. (a) The nilpotent $1 + i$. (b) All eight nonzero elements are units, since $\mathbb{Z}[i]/(3)$ is a field. (c) The nonzero elements that are not units lie on the lines $a + 2b = 0$ and $a - 2b = 0$, the multiples of $1 - e$ and of $e$; the other $16 = 4 \cdot 4$ dots are the units of $\mathbb{F}_5 \times \mathbb{F}_5$.
:::

The module $\mathbb{Z}[i] \otimes \mathbb{Z}/p$ is the same in all three cases. The ring is not, and @sec:tnsm-algebras shows that the product on $\mathbb{Z}[i]/(p)$ is the one that the tensor product of two rings always has. @sec:tnsm-fields does the same computation with a field $L$ in place of $\mathbb{F}_p$.

::: check chk:tnsm-scalars
1. Find the base change of the $\mathbb{Z}$-module $\mathbb{Z}/6 \oplus \mathbb{Z}$ to $\mathbb{Q}$ and to $\mathbb{F}_3$.
2. For which primes $p$ is the base change of $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ to $\mathbb{F}_p$ invertible?
3. In $\mathbb{Z}[i]/(5)$, find the images of $2 + i$ and $2 - i$ in $\mathbb{F}_5 \times \mathbb{F}_5$, and explain why their product is $0$.
:::
