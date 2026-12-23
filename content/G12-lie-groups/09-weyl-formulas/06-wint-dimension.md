---
title: The Weyl dimension formula
---

The dimension of $V(\lambda)$ is $\chi_\lambda(e)$. But at $e$ the quotient of the character formula is $\frac00$. So we go to $e$ along a curve of regular elements.

::: corollary cor:wint-dimension (Weyl dimension formula)
Let $\lambda \in X^*(T)$ be dominant. For each scalar product on $i\mathfrak{t}^*$ that $W$ keeps,
$$ d_{V(\lambda)} = \prod_{\alpha \in \Phi^+} \frac{(\lambda + \rho, \alpha)}{(\rho, \alpha)} = \prod_{\alpha \in \Phi^+} \frac{(\lambda + \rho)(\alpha^\vee)}{\rho(\alpha^\vee)} . $$ {#eq:wint-dimension}
:::

::: proof
The two products agree, because $\mu(\alpha^\vee) = 2(\mu, \alpha)/(\alpha, \alpha)$ for all $\mu \in i\mathfrak{t}^*$. (By $s_\alpha\mu = \mu - \mu(\alpha^\vee)\alpha$ and since $s_\alpha$ keeps the scalar product, both sides give the same reflection.) For $\nu \in i\mathfrak{t}^*$ let $H_\nu \in i\mathfrak{t}$ be the element with $\mu(H_\nu) = (\mu, \nu)$ for all $\mu$.

*One symmetry.* For real $s$ and $\nu, \nu' \in \rho + X^*(T)$
$$ A_\nu(isH_{\nu'}) = \sum_{w \in W} \det(w)\, e^{is(w\nu, \nu')} = \sum_{w \in W} \det(w)\, e^{is(w\nu', \nu)} = A_{\nu'}(isH_\nu) . $$ {#eq:wint-swap}
For the middle step use $(w\nu, \nu') = (\nu, w^{-1}\nu')$, and write $w$ for $w^{-1}$.

*The limit.* We go to $e$ along the one-parameter group $s \mapsto \exp(isH_\rho)$. By @eq:wint-swap with $\nu = \lambda + \rho$ and $\nu' = \rho$, and by @eq:wint-a-rho,
$$ A_{\lambda + \rho}(isH_\rho) = A_\rho(isH_{\lambda + \rho}) = \prod_{\alpha \in \Phi^+} \big( e^{is(\lambda + \rho, \alpha)/2} - e^{-is(\lambda + \rho, \alpha)/2} \big) = \prod_{\alpha \in \Phi^+} 2i\sin\frac{s(\lambda + \rho, \alpha)}{2} . $$
For $\lambda = 0$ this is $A_\rho(isH_\rho)$. The numbers $(\rho, \alpha)$ are positive, so for small $s > 0$ no factor of $A_\rho(isH_\rho)$ is $0$. Hence
$$ \chi_\lambda(\exp(isH_\rho)) = \prod_{\alpha \in \Phi^+} \frac{\sin(s(\lambda + \rho, \alpha)/2)}{\sin(s(\rho, \alpha)/2)} . $$ {#eq:wint-principal}
For $s \to 0$ the left side goes to $\chi_\lambda(e) = d_{V(\lambda)}$, and each factor goes to $(\lambda + \rho, \alpha)/(\rho, \alpha)$.
:::

The proof gives more than the dimension: @eq:wint-principal has all values of $\chi_\lambda$ on one curve.

::: example ex:wint-dimensions (Four groups)
*$SU(3)$.* The positive roots are $\alpha_1$, $\alpha_2$ and $\alpha_1 + \alpha_2$, and the coroot of the last one is $\alpha_1^\vee + \alpha_2^\vee$. So
$$ \dim V(a, b) = \tfrac12(a + 1)(b + 1)(a + b + 2) . $$ {#eq:wint-su3-dimension}

| Dimension | $1$ | $3$ | $6$ | $8$ | $10$ | $15$ | $21$ | $24$ | $27$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $(a, b)$ | $(0,0)$ | $(1,0)$ | $(2,0)$ | $(1,1)$ | $(3,0)$ | $(2,1)$, $(4,0)$ | $(5,0)$ | $(3,1)$ | $(2,2)$ |

With $(a, b)$ also $(b, a)$ has the dimension in the table. So there are four representations of dimension $15$, and a dimension does not determine the representation, even up to duals.

*$U(n)$.* For $\alpha = \theta_j - \theta_k$ we have $\rho(\alpha^\vee) = k - j$, so
$$ d_{V(\lambda)} = \prod_{j < k} \frac{\lambda_j - \lambda_k + k - j}{k - j} . $$ {#eq:wint-un-dimension}

*$Sp(2)$.* The positive roots are $\theta_1 \pm \theta_2$, $2\theta_1$ and $2\theta_2$. So $\rho = 2\theta_1 + \theta_2$, and for $\lambda = \lambda_1\theta_1 + \lambda_2\theta_2$ with $\lambda_1 \ge \lambda_2 \ge 0$ the dimension is $\frac16(\lambda_1 - \lambda_2 + 1)(\lambda_1 + \lambda_2 + 3)(\lambda_1 + 2)(\lambda_2 + 1)$. The smallest dimensions are $1$, $4$, $5$, $10$, $14$, $16$ and $20$.

*$G_2$.* Let $G$ be a compact connected group with the root system $G_2$, and let $\alpha_1$ be the short root of the base. Here $\mathbb{Z}\Phi = P$, so there is a representation for each $(a, b) = a\omega_1 + b\omega_2$. The dimensions start with $1$, $7$, $14$, $27$, $64$, $77$ and $77$ (@fig:wint-g2). The two representations of dimension $77$ are not dual to each other. Each $V(\lambda)$ of this group is its own dual, because $-1 \in W$.
:::

::: figure fig:wint-g2 {fig=g12-wint-g2 width=0.8}
Dominant weights of $G_2$ with the dimensions of the representations. The shaded cone is the closed chamber. It has the angle $30^\circ$. The arrows are the two roots of the base, and each number stands beside its dominant weight.
:::

## Two proofs of one formula

A9 has the character formula (@thm:wchf-character-formula) and the dimension formula (@thm:wchf-dimension) for a semisimple complex Lie algebra. What does each proof need, and what does it give?

The proof in A9 is algebra. It writes the character of $L(\lambda)$ as a combination of characters of Verma modules, which have infinite dimension. The Casimir element and the symmetry under $W$ fix the coefficients. The proof needs no group, no integral and no topology. It also constructs $L(\lambda)$, as a quotient of a Verma module, for each dominant $\lambda \in P$.

The proof here is analysis on a compact group. It needs the Haar measure, the degree of the map $q$ and, for the existence of $V(\lambda)$, the Peter-Weyl theorem. In return the central step is one line: a sum of squares of integers is $1$. The result covers groups with a center of positive dimension, such as $U(n)$. It also says which weights belong to the group and not only to its Lie algebra. But it does not construct $V(\lambda)$.

Both proofs use the denominator identity. Both use it for the same purpose: it turns the alternating sum $A_\rho$ into a product, which shows where it is $0$. The limit in the proof of @cor:wint-dimension also works in A9. For a semisimple $G$ the results agree, because $V(\lambda)$ has the derivative $L(\lambda)$.

::: check chk:wint-dimension
1. Show that $d_{V(\rho)} = 2^N$ with $N = |\Phi^+|$, if $\rho \in X^*(T)$.
2. Find the dimensions of $V(2, 1, 0)$ and $V(5, 4, 3)$ for $U(3)$.
3. Use @eq:wint-principal for $SU(2)$. Which formula do you get?
:::
