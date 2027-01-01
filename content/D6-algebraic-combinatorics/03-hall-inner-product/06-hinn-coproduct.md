---
title: Two sets of variables
---

A symmetric function does not care about the names of its variables. So we may put into $f \in \Lambda$ the variables $x_1, x_2, \dots$ and $y_1, y_2, \dots$ together. To do this, number the union of the two sets as one sequence $w_1, w_2, \dots$ by some bijection. Then substitute in $f$. The result $f(x, y)$ lies in $\mathbb{Z}[\![x, y]\!]$, and the next paragraph shows that it does not depend on the bijection.

Write $f = \sum_\lambda c_\lambda m_\lambda$. A monomial $x^\alpha y^\beta$ is the image of a monomial $w^\gamma$, where $\gamma$ lists the entries of $\alpha$ and $\beta$ in some order. The coefficient of $w^\gamma$ in $f$ is $c_\lambda$, where $\lambda$ is $\gamma$ sorted. The sorted form of $\gamma$ is the partition $\alpha \cup \beta$ whose parts are the nonzero entries of $\alpha$ and of $\beta$ together. So the coefficient of $x^\alpha y^\beta$ in $f(x, y)$ is $c_{\alpha \cup \beta}$, for every numbering. A change of the names of the variables is a ring isomorphism, so $f \mapsto f(x, y)$ is a ring homomorphism.

For example, let $\lambda = (2, 1)$. The monomials $x^\alpha y^\beta$ with $\alpha \cup \beta = (2, 1)$ fall into four groups: both exponents in $x$, both in $y$, the $2$ in $x$ and the $1$ in $y$, or the other way round. So $m_{21}(x, y) = m_{21}(x) + m_2(x) m_1(y) + m_1(x) m_2(y) + m_{21}(y)$. The same argument in general gives

$$ m_\lambda(x, y) = \sum_{\mu \cup \nu = \lambda} m_\mu(x) \, m_\nu(y) , $$ {#eq:hinn-m-coproduct}

over the pairs of partitions $(\mu, \nu)$ whose parts together are the parts of $\lambda$. The pair $(\mu, \nu)$ with $\mu = \alpha$ sorted and $\nu = \beta$ sorted is the only one that contains $x^\alpha y^\beta$. This is a finite sum. So for every $f \in \Lambda$ the series $f(x, y)$ is a finite sum $\sum_i a_i(x) b_i(y)$ with $a_i, b_i \in \Lambda$.

## The product of two forms

Let $\Lambda \otimes \Lambda$ be the set of finite sums $\sum_i a_i(x) b_i(y)$ with $a_i, b_i \in \Lambda$, a subring of $\mathbb{Z}[\![x, y]\!]$. The products $m_\mu(x) m_\nu(y)$ span it. They are linearly independent by @lem:hinn-independent, so they form a $\mathbb{Z}$-basis. The products $h_\rho(x) h_\sigma(y)$ form another $\mathbb{Z}$-basis, in the same way. This is the picture of A2, where @thm:tp-basis builds a basis of a [[tensor-product|tensor product]] from bases of the factors, and polynomials in two sets of variables model the tensor product of two polynomial rings. Here $a(x) b(y)$ plays the part of $a \otimes b$. With rational coefficients we get $\Lambda_{\mathbb{Q}} \otimes \Lambda_{\mathbb{Q}}$ in the same way.

On $\Lambda \otimes \Lambda$ we define a bilinear form, again written $\langle \cdot , \cdot \rangle$, by its values on two bases:

$$ \langle h_\rho(x) h_\sigma(y), \, m_\mu(x) m_\nu(y) \rangle = \langle h_\rho, m_\mu \rangle \, \langle h_\sigma, m_\nu \rangle . $$

Expand $a, c$ and $b, d$ in these bases. By bilinearity, $\langle a(x) b(y), c(x) d(y) \rangle = \langle a, c \rangle \langle b, d \rangle$ for all $a, b, c, d \in \Lambda$. In words: we pair the $x$ parts and the $y$ parts separately and multiply the results. This is the product of the two forms.

::: theorem thm:hinn-coproduct (The coproduct is adjoint to the product) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
For all $f, g, w \in \Lambda$,

$$ \langle f(x, y), \, g(x) w(y) \rangle = \langle f, \, g w \rangle . $$ {#eq:hinn-coproduct}

The same holds for $f, g, w \in \Lambda_{\mathbb{Q}}$.
:::

::: proof
Both sides are linear in $f$, and both are bilinear in $(g, w)$. So it suffices to take $f = h_\lambda$, $g = m_\mu$ and $w = m_\nu$. Let $r = \ell(\lambda)$.

The monomials of degree $j$ in the variables $x$ and $y$ split into a monomial of degree $a$ in $x$ and one of degree $j - a$ in $y$. So $h_j(x, y) = \sum_{a=0}^{j} h_a(x) h_{j-a}(y)$. Take the product over the parts of $\lambda$:

$$ h_\lambda(x, y) = \sum_{\alpha + \beta = \lambda} h_{\alpha_1}(x) \cdots h_{\alpha_r}(x) \, h_{\beta_1}(y) \cdots h_{\beta_r}(y) , $$

over the pairs of sequences $\alpha, \beta \in \mathbb{N}^r$ with $\alpha_i + \beta_i = \lambda_i$ for all $i$. The product $h_{\alpha_1} \cdots h_{\alpha_r}$ is $h_\rho$ for $\rho = \alpha$ sorted. By the definition of the form, the term of $(\alpha, \beta)$ pairs with $m_\mu(x) m_\nu(y)$ to $1$ if $\alpha$ sorts to $\mu$ and $\beta$ sorts to $\nu$, and to $0$ otherwise. So the left side counts the pairs $(\alpha, \beta)$ with $\alpha + \beta = \lambda$, $\alpha$ sorted equal to $\mu$, and $\beta$ sorted equal to $\nu$.

The right side $\langle h_\lambda, m_\mu m_\nu \rangle$ is the coefficient of $x^\lambda$ in $m_\mu m_\nu$. A term $x^\lambda$ of the product is a pair of monomials $x^\alpha$ of $m_\mu$ and $x^\beta$ of $m_\nu$ with $\alpha + \beta = \lambda$. Both $\alpha$ and $\beta$ vanish beyond the place $r$. So the right side counts the same pairs.

For $\Lambda_{\mathbb{Q}}$ the same reduction works, since the $h_\lambda$ and the $m_\mu$ are also bases over $\mathbb{Q}$.
:::

So multiplication and the split into two sets of variables are adjoint to each other. If $f(x, y) = \sum_i a_i(x) b_i(y)$, the theorem reads

$$ \langle f, g w \rangle = \sum_i \langle a_i, g \rangle \, \langle b_i, w \rangle . $$

Three splits are worth remembering. Each monomial of $p_n(x, y)$ is a power of one variable, so $p_n(x, y) = p_n(x) + p_n(y)$. From the proof, $h_n(x, y) = \sum_{a + b = n} h_a(x) h_b(y)$. In the same way, a monomial without squares in $x$ and $y$ splits into two monomials without squares, so $e_n(x, y) = \sum_{a + b = n} e_a(x) e_b(y)$.

::: example ex:hinn-coproduct-check (A check in degree 2) {lean="none: a worked example"}
Take $f = h_{11}$, $g = w = m_1$. Since $m_1^2 = m_2 + 2 m_{11}$, the right side is $\langle h_{11}, m_1^2 \rangle = 2$. On the left, $h_{11}(x, y) = (h_1(x) + h_1(y))^2 = h_{11}(x) + 2 h_1(x) h_1(y) + h_{11}(y)$. Only the middle term pairs with $m_1(x) m_1(y)$, and it gives $2 \langle h_1, m_1 \rangle^2 = 2$.
:::

The kernel of @sec:hinn-kernel fits this picture. It is a series in $\mathbb{Z}[\![x, y]\!]$ of the form $\sum_\lambda u_\lambda(x) v_\lambda(y)$, an infinite sum whose part of each bidegree $(n, n)$ is a finite sum in $\Lambda \otimes \Lambda$. @thm:hinn-dual-bases says that its parts of bidegree $(n, n)$ are the same element for all pairs of dual bases.

::: check chk:hinn-coproduct
1. Write $m_{211}(x, y)$ with @eq:hinn-m-coproduct. How many terms are there?
2. Use $p_n(x, y) = p_n(x) + p_n(y)$ and @eq:hinn-coproduct to show that $\langle p_n, g w \rangle = 0$ if $g$ and $w$ are homogeneous of positive degree.
3. Compute $\langle h_{21}, m_1 m_2 \rangle$ in two ways: from the coefficient of $x^{(2,1)}$ in $m_1 m_2$, and from $h_{21}(x, y)$.
:::
