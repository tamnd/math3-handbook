---
title: The Möbius algebra
---

The proof of Weisner's theorem needs a place where the meet or the join of two elements is a product. This section builds that place. In it, the Möbius function changes the basis $L$ into a basis in which the product is computed coordinate by coordinate.

## Two products on the same space

::: definition def:mfl-mobius-algebra (Möbius algebra) {lean="none: planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $L$ be a finite lattice. The **Möbius algebra** $A(L)$ is the vector space over $\mathbb{Q}$ with the basis $L$, so that its elements are the formal sums $\sum_{x \in L} c_x \, x$ with rational $c_x$. Its product is the bilinear map with $x \cdot y = x \wedge y$ for $x, y \in L$. The *dual Möbius algebra* $A^{\vee}(L)$ is the same vector space with the bilinear product $x \cdot y = x \vee y$.
:::

So in $A(L)$ the product of two sums is

$$ \Bigl( \sum_x c_x \, x \Bigr) \cdot \Bigl( \sum_y d_y \, y \Bigr) = \sum_{x, y} c_x d_y \, (x \wedge y) , $$

and then the terms with the same element $x \wedge y$ are collected. The meet is associative and commutative, so the product is too. The top $\hat{1}$ is the unit, since $\hat{1} \wedge x = x$. In $A^{\vee}(L)$ the unit is $\hat{0}$. The dual lattice $L^{*}$ is the set $L$ with the order reversed, and its meet is the join of $L$. So $A^{\vee}(L) = A(L^{*})$, and each fact on $A(L)$ gives a fact on $A^{\vee}(L)$.

For this we need $\mu$ on the dual lattice. An interval $[x, y]$ of $L^{*}$ is the interval $[y, x]$ of $L$ with the order reversed. The second form of @eq:mob-recursion in $L$ is the first form in $L^{*}$, so the two functions satisfy the same recursion, and

$$ \mu_{L^{*}}(x, y) = \mu_L(y, x) \qquad \text{for } y \le x \text{ in } L . $$ {#eq:mfl-dual-mu}

In @sec:mfl-weisner we use $A^{\vee}(L)$ for Weisner's theorem and $A(L)$ for its dual form. All other sections use only the Möbius function.

## A basis of idempotents

An element $e$ of an algebra is *idempotent* if $e \cdot e = e$. Two idempotents $e$, $e'$ are *orthogonal* if $e \cdot e' = 0$. In the algebra $\mathbb{Q}^L$ of all functions $L \to \mathbb{Q}$, the product is taken value by value. In it the functions $\varepsilon_x$ with $\varepsilon_x(x) = 1$ and $\varepsilon_x(y) = 0$ for $y \ne x$ are orthogonal idempotents, and they form a basis. The next result finds such a basis in $A(L)$.

::: proposition prop:mfl-idempotents (Orthogonal idempotents) {lean="none: Mathlib has `IncidenceAlgebra.mu` and `IncidenceAlgebra.zeta`, but no Möbius algebra; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $L$ be a finite lattice. For $x \in L$ let

$$ e_x = \sum_{y \le x} \mu(y, x) \, y \in A(L) . $$ {#eq:mfl-idempotent}

1. $e_x \cdot e_x = e_x$, and $e_x \cdot e_y = 0$ for $x \ne y$.
2. $x = \sum_{y \le x} e_y$ for each $x \in L$. In particular $\hat{1} = \sum_{y \in L} e_y$.
3. The elements $e_x$ form a basis of $A(L)$. The linear map with $e_x \mapsto \varepsilon_x$ is an isomorphism of algebras from $A(L)$ onto $\mathbb{Q}^L$.
:::

::: proof
Let $\varphi : A(L) \to \mathbb{Q}^L$ be the linear map with $\varphi(x) = \sum_{y \le x} \varepsilon_y$ for $x \in L$. So $\varphi(x)$ is the function that is $1$ on the elements below $x$ and $0$ elsewhere.

First, $\varphi$ keeps products. For $x, y \in L$, the product $\varphi(x) \varphi(y)$ is $1$ exactly on the elements $z$ with $z \le x$ and $z \le y$. These are the elements $z \le x \wedge y$. So $\varphi(x) \varphi(y) = \varphi(x \wedge y) = \varphi(x \cdot y)$. Both sides of $\varphi(u) \varphi(v) = \varphi(u \cdot v)$ are bilinear in $u$ and $v$, and they agree on the basis, so they agree for all $u, v \in A(L)$.

Second, $\varphi$ is a bijection. In the bases $L$ and $(\varepsilon_y)$, the coefficient of $\varepsilon_y$ in $\varphi(x)$ is $\zeta(y, x)$. The zeta function has the inverse $\mu$ in the incidence algebra, which is an algebra of matrices (D2 Chapter 9). So the matrix of $\varphi$ is invertible.

Third, $\varphi(e_x) = \varepsilon_x$. Indeed,

$$ \varphi(e_x) = \sum_{y \le x} \mu(y, x) \sum_{z \le y} \varepsilon_z = \sum_{z \le x} \Bigl( \sum_{z \le y \le x} \zeta(z, y) \, \mu(y, x) \Bigr) \varepsilon_z . $$

The inner sum is $(\zeta \mu)(z, x) = \delta(z, x)$, so only $z = x$ is left.

Now $\varphi$ is an isomorphism of algebras that maps $e_x$ to $\varepsilon_x$. The $\varepsilon_x$ are orthogonal idempotents and a basis, and so are the $e_x$. This proves parts 1 and 3. For part 2, $\varphi(x) = \sum_{y \le x} \varepsilon_y = \varphi \bigl( \sum_{y \le x} e_y \bigr)$, and $\varphi$ is injective.
:::

So $A(L)$ is a product of $\lvert L \rvert$ copies of $\mathbb{Q}$, and the coordinate of $u = \sum_y c_y \, y$ at $z$ is $\varphi(u)(z) = \sum_{y \ge z} c_y$. In these coordinates a meet is a product of numbers. Part 2 and @eq:mfl-idempotent have the form of Möbius inversion from below (@thm:mob-inversion-below), with vectors in the place of numbers. For $L$ with one element, $A(L) = \mathbb{Q}$ and $e_{\hat{0}} = \hat{0}$ is the unit. In every lattice $e_{\hat{0}} = \hat{0}$, since only $y = \hat{0}$ lies below $\hat{0}$.

By $A^{\vee}(L) = A(L^{*})$ and @eq:mfl-dual-mu, the proposition holds for the join with the order reversed. Let

$$ f_x = \sum_{y \ge x} \mu(x, y) \, y \in A^{\vee}(L) . $$ {#eq:mfl-idempotent-join}

Then $f_x \cdot f_x = f_x$ and $f_x \cdot f_y = 0$ for $x \ne y$ in $A^{\vee}(L)$, the $f_x$ form a basis, and $x = \sum_{y \ge x} f_y$ for each $x$.

::: example ex:mfl-pentagon-algebra (The algebra of the pentagon)
Name the elements of the pentagon $N_5$ as in Chapter 4: $\hat{0} < a < c < \hat{1}$, and $b$ with $a \vee b = c \vee b = \hat{1}$ and $a \wedge b = c \wedge b = \hat{0}$. The recursion gives $\mu(\hat{0}, a) = \mu(\hat{0}, b) = -1$, $\mu(\hat{0}, c) = 0$ and $\mu(\hat{0}, \hat{1}) = 1$. Also $\mu(a, \hat{1}) = 0$, since $[a, \hat{1}]$ is a chain with three elements, and $\mu(b, \hat{1}) = \mu(c, \hat{1}) = -1$. So

$$ e_{\hat{0}} = \hat{0} , \quad e_a = a - \hat{0} , \quad e_b = b - \hat{0} , \quad e_c = c - a , \quad e_{\hat{1}} = \hat{1} - b - c + \hat{0} . $$

@fig:mfl-idempotents shows the coefficients of $e_{\hat{1}}$. Let us check two products by hand. First, $e_b \cdot e_c = b \wedge c - b \wedge a - \hat{0} \wedge c + \hat{0} \wedge a = \hat{0} - \hat{0} - \hat{0} + \hat{0} = 0$. Second, $e_{\hat{1}} \cdot b = b - b - \hat{0} + \hat{0} = 0$, as part 2 predicts: $b = e_{\hat{0}} + e_b$, and $e_{\hat{1}}$ is orthogonal to both terms.
:::

::: figure fig:mfl-idempotents {fig=d13-mfl-idempotents width=0.7}
Left: the pentagon $N_5$ with the names of its elements. Right: the same diagram with the coefficient of each element in $e_{\hat{1}}$, which is $\mu(y, \hat{1})$ at $y$. The coefficients have the sum $0$.
:::

The sum of the coefficients of $e_x$ is $\sum_{y \le x} \mu(y, x)$, which is $0$ for $x \ne \hat{0}$ by @eq:mob-recursion. The program `examples/D13/mobiuslat` builds both algebras for all lattices with at most 6 elements and checks parts 1 and 2 for the $e_x$ and for the $f_x$.

::: check chk:mfl-mobius-algebra

1. Compute $e_a \cdot e_c$ and $e_c \cdot c$ in $A(N_5)$.
2. Write $\hat{1} - b$ in the basis of the $e_x$ in $A(N_5)$.
3. Write the four elements $f_x$ of $A^{\vee}(B_2)$, where $B_2$ is the lattice of subsets of $\{1, 2\}$.
:::
