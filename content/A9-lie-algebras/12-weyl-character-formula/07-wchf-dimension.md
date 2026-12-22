---
title: The Weyl dimension formula
---

The dimension of $L(\lambda)$ is the sum of the coefficients of its character. So we want to put $e^\mu = 1$ for all $\mu$ in the character formula. But then both alternating sums become $0$, because $W$ has as many elements with the sign $+$ as with the sign $-$. We approach this point along the direction of $\rho$.

::: theorem thm:wchf-dimension (Weyl dimension formula) {lean="none: needs the Weyl character formula, which Mathlib does not have"}
Let $\lambda \in \Lambda^+$. Then
$$ \dim L(\lambda) = \prod_{\alpha \in \Phi^+} \frac{(\lambda + \rho, \alpha)}{(\rho, \alpha)} = \prod_{\alpha \in \Phi^+} \frac{\langle\lambda + \rho, \alpha\rangle}{\langle\rho, \alpha\rangle} . $$ {#eq:wchf-dimension}
:::

::: proof
This is the **Weyl dimension formula**. The plan is to replace $e^\mu$ by the number $e^{t(\mu, \rho)}$. For this special choice both alternating sums are products, by the denominator identity. Then we let $t \to 0$.

*Two homomorphisms.* For $\nu \in E$ and $t \in \mathbb{R}$ let $\psi_{\nu,t} : \mathbb{Z}[\tfrac12\Lambda] \to \mathbb{R}$ be the ring homomorphism with $\psi_{\nu,t}(e^\mu) = e^{t(\mu, \nu)}$, where now the right side is a value of the exponential function. It exists, since $e^{t(\mu + \mu', \nu)} = e^{t(\mu, \nu)}e^{t(\mu', \nu)}$. Let $\nu \in \Lambda$. The form is invariant under $W$, and $\varepsilon(w) = \varepsilon(w^{-1})$. So
$$ \psi_{\rho,t}(A_\nu) = \sum_{w \in W} \varepsilon(w)e^{t(w\nu, \rho)} = \sum_{w \in W} \varepsilon(w^{-1})e^{t(w^{-1}\rho, \nu)} = \psi_{\nu,t}(A_\rho) . $$
Apply $\psi_{\nu,t}$ to the denominator identity:
$$ \psi_{\rho,t}(A_\nu) = \prod_{\alpha \in \Phi^+} \bigl(e^{t(\nu, \alpha)/2} - e^{-t(\nu, \alpha)/2}\bigr) . $$ {#eq:wchf-specialized}

*The quotient.* Apply $\psi_{\rho,t}$ to $A_\rho \cdot \operatorname{ch} L(\lambda) = A_{\lambda + \rho}$ and use @eq:wchf-specialized for $\nu = \rho$ and for $\nu = \lambda + \rho$. For $\alpha \in \Phi^+$ we have $(\rho, \alpha) > 0$. So for $t \neq 0$ no factor of $\psi_{\rho,t}(A_\rho)$ is $0$, and we may divide:
$$ \sum_{\mu} m_\lambda(\mu)\, e^{t(\mu, \rho)} = \prod_{\alpha \in \Phi^+} \frac{e^{t(\lambda + \rho, \alpha)/2} - e^{-t(\lambda + \rho, \alpha)/2}}{e^{t(\rho, \alpha)/2} - e^{-t(\rho, \alpha)/2}} . $$ {#eq:wchf-principal}

*The limit.* The left side is a finite sum of continuous functions of $t$. For $t \to 0$ it tends to $\sum_\mu m_\lambda(\mu) = \dim L(\lambda)$. For real $a$ the quotient $(e^{ta/2} - e^{-ta/2})/t$ tends to $a$. So each factor on the right tends to $(\lambda + \rho, \alpha)/(\rho, \alpha)$. The second form of the product follows when we multiply numerator and denominator by $2/(\alpha, \alpha)$.
:::

The direction matters for the proof. A direction $\nu$ with $(\nu, \alpha) = 0$ for some root $\alpha$ would make the denominator $0$ for all $t$. The vector $\rho$ is in the fundamental chamber, and it gives a product on both sides.

## Rank two

Let $\alpha = \sum_j a_j\alpha_j$ be a positive root and $\lambda = \sum p_j\omega_j$. Put $d_j = \tfrac12(\alpha_j, \alpha_j)$. Then $(\omega_j, \alpha_j) = d_j$ and $(\omega_i, \alpha_j) = 0$ for $i \neq j$, so
$$ (\lambda + \rho, \alpha) = \sum_{j=1}^{\ell} (p_j + 1)a_jd_j . $$ {#eq:wchf-pairing}

::: example ex:wchf-dimension-rank-two (Three formulas)
Write $A = a + 1$ and $B = b + 1$ for $\lambda = (a, b)$.

- $A_2$: all $d_j$ are equal, and the roots give $A$, $B$ and $A + B$. At $\lambda = 0$ these are $1$, $1$, $2$. So $\dim L(a, b) = \tfrac12AB(A + B)$, which proves @eq:wchf-sl3-dimension.
- $B_2$: $d_1 = 2$ and $d_2 = 1$. The roots $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$ and $\alpha_1 + 2\alpha_2$ give $2A$, $B$, $2A + B$ and $2A + 2B$. So
$$ \dim L(a, b) = \tfrac16AB(A + B)(2A + B) . $$
- $G_2$: $d_1 = 1$ and $d_2 = 3$. The roots $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$, $2\alpha_1 + \alpha_2$, $3\alpha_1 + \alpha_2$ and $3\alpha_1 + 2\alpha_2$ give
$$ \dim L(a, b) = \tfrac1{120}AB(A + B)(A + 2B)(A + 3B)(2A + 3B) . $$ {#eq:wchf-g2-dimension}

For $B_2$ this gives $\dim L(1, 0) = 5$, $\dim L(0, 1) = 4$ and $\dim L(0, 2) = 10$. These are the vector module, the spin module and the adjoint module of $\mathfrak{so}_5$. The formula also gives $\dim L(1, 1) = 16$ and $\dim L(2, 0) = 14$. For $G_2$ we get $7$, $14$, $27$ and $64$ at $(1, 0)$, $(0, 1)$, $(2, 0)$ and $(1, 1)$. @fig:wchf-g2-27 shows the weights of the module of dimension $27$.
:::

::: figure fig:wchf-g2-27 {fig=a9-wchf-g2-27 width=0.8}
The $19$ weights of the module $L(2, 0)$ of $G_2$ with their multiplicities. The doubled short roots and the long roots have multiplicity $1$, the short roots have multiplicity $2$, and $0$ has multiplicity $3$. The dimension is $6 + 6 + 6 \cdot 2 + 3 = 27$.
:::

For $\mathfrak{sl}_n$ let $\lambda + \rho = \sum l_i\varepsilon_i$ with $l_1 > \dots > l_n$. Then $\langle\lambda + \rho, \varepsilon_i - \varepsilon_j\rangle = l_i - l_j$ and $\langle\rho, \varepsilon_i - \varepsilon_j\rangle = j - i$. So
$$ \dim L(\lambda) = \prod_{1 \leq i < j \leq n} \frac{l_i - l_j}{j - i} . $$ {#eq:wchf-sl-n-dimension}

## The exceptional algebras

::: algorithm alg:wchf-dimension (Weyl's dimension formula)
Input: the integers $\langle\alpha_i, \alpha_j\rangle$ and a dominant weight $\lambda = \sum p_j\omega_j$. Output: $\dim L(\lambda)$.

1. Find the positive roots $\alpha = \sum a_j\alpha_j$ and the numbers $d_j$ up to a common factor.
2. For each $\alpha$ compute $\sum (p_j + 1)a_jd_j$ and $\sum a_jd_j$, and multiply their quotients.
:::

```go file=examples/A9/characters/characters.go region=dimension
d := big.NewRat(1, 1)
for _, alpha := range s.positive {
    numerator, denominator := 0, 0
    for j, a := range alpha {
        numerator += (lambda[j] + 1) * a * s.lengths[j] // (lambda + rho, alpha)
        denominator += a * s.lengths[j]                 // (rho, alpha)
    }
    d.Mul(d, big.NewRat(int64(numerator), int64(denominator)))
}
return d
```

The product is an integer, but the partial products need not be integers. So the program uses fractions. It gives the dimensions of the modules $L(\omega_i)$ for the five exceptional algebras in @fig:wchf-dimensions, with the numbering of Chapter 9.

::: figure fig:wchf-dimensions {fig=a9-wchf-dimensions width=0.98}
The dimensions of the modules $L(\omega_i)$ of the exceptional simple Lie algebras. Each number stands at the vertex $i$ of the Dynkin diagram, and the small number is $i$. The marked vertices belong to the adjoint modules, of the dimensions $14$, $52$, $78$, $133$ and $248$.
:::

The smallest modules that are not trivial have the dimensions $7$, $26$, $27$, $56$ and $248$, for $G_2$, $F_4$, $E_6$, $E_7$ and $E_8$. The first four belong to $\omega_1$ of $G_2$, $\omega_4$ of $F_4$, $\omega_1$ and $\omega_6$ of $E_6$, and $\omega_7$ of $E_7$. For $E_8$ the smallest one is the adjoint module, with highest weight $\omega_8$. The next fundamental module is $L(\omega_1)$, of dimension $3875$. These are values at fundamental weights, and they are enough: if $\lambda = \lambda' + \omega_i$ with $\lambda' \in \Lambda^+$, then each factor of @eq:wchf-dimension for $\lambda$ is at least the factor for $\omega_i$.

::: check chk:wchf-dimension
1. Find the dimension of $L(3, 0)$ for $G_2$.
2. For $\mathfrak{sl}_2$ write the formula of the theorem and @eq:wchf-principal.
3. How does $\dim L(k\rho)$ depend on the integer $k \geq 0$?
:::
