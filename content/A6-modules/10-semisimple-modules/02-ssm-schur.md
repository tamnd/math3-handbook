---
title: Schur's lemma
---

## Maps between simple modules

The kernel and the image of a homomorphism are submodules. When the source and the target are simple, each of them has two choices, and this leaves almost nothing (@fig:ssm-schur).

::: theorem thm:ssm-schur (Schur's lemma)
Let $S$ and $T$ be simple left $R$-modules and $f : S \to T$ an $R$-linear map. Then $f = 0$ or $f$ is an isomorphism. So $\operatorname{Hom}_R(S, T) = 0$ when $S \not\cong T$, and $\operatorname{End}_R(S)$ is a division ring.
:::

::: proof
The kernel $\ker f$ is a submodule of $S$, so it is $0$ or $S$. The image $f(S)$ is a submodule of $T$, so it is $0$ or $T$. If $\ker f = S$, then $f = 0$. Otherwise $\ker f = 0$, so $f(S) \neq 0$ since $S \neq 0$. Then $f(S) = T$, and $f$ is one to one and onto.

For $S = T$, each nonzero $f \in \operatorname{End}_R(S)$ is bijective, and its inverse map is $R$-linear. So each nonzero element of the ring $\operatorname{End}_R(S)$ has an inverse. The ring is not $0$, since the identity of $S \neq 0$ is not $0$. So it is a division ring.
:::

::: lean thm:ssm-schur
:::

This result is **Schur's lemma**. It is the reason why the division rings appear in the theory of modules. They come as the endomorphism rings of the simple modules.

::: figure fig:ssm-schur {fig=a6-ssm-schur width=0.85}
A map $f : S \to T$ between simple modules. The kernel is one of the two submodules $0$ and $S$, and the image is one of $0$ and $T$. Either $f$ sends all of $S$ to $0$ (left), or it is one to one and onto (right).
:::

::: example ex:ssm-end-column (The endomorphisms of the columns)
Let $D$ be a division ring, $R = M_n(D)$, and $S = D^n$. For $d \in D$ let $\rho_d(v) = vd$. This map is $R$-linear, since $A(vd) = (Av)d$. Conversely, let $f \in \operatorname{End}_R(S)$ and $f(e_1) = w$. Since $E_{11} e_1 = e_1$, we get $w = f(E_{11} e_1) = E_{11} w$. So $w = e_1 d$ for some $d \in D$. Each $v$ is $A e_1$, with $A$ the matrix whose first column is $v$ and the others $0$. So $f(v) = A f(e_1) = A e_1 d = vd$, and $f = \rho_d$. Now $\rho_d \rho_{d'}(v) = v d' d$, so $d \mapsto \rho_d$ reverses products. So $\operatorname{End}_R(D^n) \cong D^{\mathrm{op}}$, the opposite ring (@def:lmod-opposite-ring).
:::

## The endomorphisms over an algebraically closed field

Let $k$ be a field. A $k$-algebra $R$ is a ring with a ring homomorphism $k \to R$ into the center of $R$. Then an $R$-module is a $k$-vector space, and each $c \in k$ acts on it by an $R$-linear map, since $c$ commutes with $R$. So $k$ lies in $\operatorname{End}_R(S)$ as the scalar maps.

::: proposition prop:ssm-schur-closed (Schur's lemma over an algebraically closed field)
Let $k$ be an algebraically closed field, $R$ a $k$-algebra, and $S$ a simple $R$-module with $\dim_k S$ finite. Then each $R$-linear map $f : S \to S$ is $c \cdot \mathrm{id}$ for some $c \in k$. So $\operatorname{End}_R(S) = k$.
:::

::: proof
The map $f$ is $k$-linear on the space $S \neq 0$ of finite dimension. Its characteristic polynomial has a root $c \in k$, since $k$ is algebraically closed. So $f - c \cdot \mathrm{id}$ is not one to one. It is $R$-linear, so it is $0$ by @thm:ssm-schur.
:::

::: lean prop:ssm-schur-closed
:::

The condition on $k$ is needed. Over $\mathbb{R}$, the module $S = \mathbb{R}[x]/(x^2 + 1)$ is simple over $A = \mathbb{R}[x]$, since $x^2 + 1$ is irreducible. Its $A$-linear maps are the maps $s \mapsto as$ with $a$ in the commutative ring $S$ (@thm:lmod-end-of-r, with $R = S$, since $A$ acts through $S$). So $\operatorname{End}_A(S) \cong \mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$. This is a division ring larger than $\mathbb{R}$. In the basis $1, x$, the class of $x$ acts as the rotation $J$ by a right angle. The maps that commute with $J$ are the $a I + b J$, the copy of $\mathbb{C}$ in $M_2(\mathbb{R})$.

The same happens for a group algebra. The cyclic group $C_3 = \langle g \rangle$ acts on $S = \mathbb{Q}[x]/(x^2 + x + 1)$ by $g s = u s$, with $u$ the class of $x$. A subspace of $S$ that is invariant under $u$ is $0$, a line, or $S$. A line $\mathbb{Q}s$ would make $s$ an eigenvector, and $u$ has no rational eigenvalue. So $S$ is a simple $\mathbb{Q}[C_3]$-module, and $\operatorname{End}(S) \cong S \cong \mathbb{Q}(\omega)$ has dimension $2$ over $\mathbb{Q}$, with $\omega = e^{2\pi i/3}$. Over $\mathbb{C}$ the operator $u$ has the two eigenvalues $\omega$ and $\omega^2$, and $\mathbb{C} \otimes_{\mathbb{Q}} S$ splits into two lines, each with ring of endomorphisms $\mathbb{C}$.

The finite dimension is also needed. The field $k(t)$ of rational functions is a simple module over itself, as each field is. Its endomorphisms over $k(t)$ are the products by elements of $k(t)$, which is larger than $k$ (@exr:ssm-which-simple).

::: pitfall pit:ssm-schur-converse (The converse fails)
A module whose endomorphism ring is a division ring need not be simple. Let $R = T_2(k)$ be the upper triangular matrices over a field $k$, and $M = k^2$ the column module. An $R$-linear map is a matrix $B$ that commutes with $E_{11}$, $E_{12}$ and $E_{22}$. The first condition makes $B$ diagonal, $B = \operatorname{diag}(a, b)$, and the second gives $a = b$. So $\operatorname{End}_R(M) = k$, a field. But $k e_1$ is a submodule, so $M$ is not simple.
:::

::: check chk:ssm-schur
1. Find $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/p, \mathbb{Z}/q)$ for primes $p \neq q$, and $\operatorname{End}_{\mathbb{Z}}(\mathbb{Z}/p)$.
2. Find $\operatorname{End}_{\mathbb{Q}[x]}(\mathbb{Q}[x]/(x^2 - 2))$.
3. Let $S$ be a simple $\mathbb{C}[x]$-module. Why does $x$ act on $S$ as a scalar?
:::
