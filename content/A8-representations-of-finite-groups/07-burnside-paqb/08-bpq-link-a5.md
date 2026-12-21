---
title: Cyclotomic fields
---

## Cyclotomic fields {#sec:bpq-a5-link link=A5}

This section links the chapter to A5, and the rest of the book does not depend on it.

Section 7.4 avoided Galois theory on purpose. With it, the companions become clearer. Let $\zeta = e^{2\pi i/n}$. By A5, @thm:cycl-galois-group, the Galois group of $\mathbb{Q}(\zeta)$ over $\mathbb{Q}$ consists of the automorphisms $\sigma_j$ with $\sigma_j(\zeta) = \zeta^j$, for the $j$ prime to $n$. The proof rests on A5, @thm:cycl-irreducible: the cyclotomic polynomial $\Phi_n$ is irreducible over $\mathbb{Q}$.

For $\alpha = c(\zeta)$ with $c \in \mathbb{Q}[x]$, the companion $c(\zeta^j)$ is $\sigma_j(\alpha)$. So it depends on $\alpha$ only, and not on the choice of $c$. Then @lem:bpq-galois-average says that a number fixed by each $\sigma_j$ lies in $\mathbb{Q}$. This is the fundamental theorem of Galois theory for the whole group. The sums of @prop:bpq-primitive-sums are the power sums of the roots of $\Phi_n$. They are integers since $\Phi_n$ has integer coefficients by A5, @thm:cycl-integer-coeffs.

Galois theory also shortens @lem:bpq-average. If $\alpha$ is a root of a monic $f \in \mathbb{Z}[x]$, then so is each $\sigma_j(\alpha)$, since $\sigma_j$ fixes the coefficients of $f$. So one companion that is an algebraic integer makes all of them algebraic integers. The proof of @thm:bpq-class-lemma then needs only $\alpha = \chi(g)/\chi(1)$, and not the class of $g^j$. The polynomial $P(x) = \prod_j(x - \sigma_j(\alpha))$ is the characteristic polynomial of multiplication by $\alpha$ on $\mathbb{Q}(\zeta)$. Its constant term is $\pm N(\alpha)$, the norm of $\alpha$. The proof says that a nonzero algebraic integer of norm at most $1$ in absolute value has norm $\pm 1$.

The polynomial $P(x)$ is also a power of the minimal polynomial of $\alpha$. If $\alpha$ is an algebraic integer, its minimal polynomial has integer coefficients by @prop:bpq-rational, and so has $P(x)$. So the test of @alg:bpq-central-character fails exactly when the value is not an algebraic integer. Without Galois theory, we only know that a passed test proves integrality.

The table of $A_5$ shows these facts at work. Here $n = 5$, and $\sigma_2$ sends $\sqrt{5} = 2\zeta + 2\zeta^4 + 1$ to $2\zeta^2 + 2\zeta^3 + 1 = -\sqrt{5}$. So $\sigma_2$ swaps $\varphi$ and $1 - \varphi$, and it swaps the rows $\chi_3$ and $\chi_3'$. The central character $\omega_{\chi_3}$ takes the values $4\varphi = 2 + 2\sqrt{5}$ and $4(1 - \varphi) = 2 - 2\sqrt{5}$ on the two classes of $5$-cycles. These are the two roots of $x^2 - 4x - 16$, and $P(x) = (x^2 - 4x - 16)^2$ has degree $4 = [\mathbb{Q}(\zeta) : \mathbb{Q}]$. The average $\chi_3(g)/3 = \varphi/3$ has the minimal polynomial $x^2 - \frac{1}{3}x - \frac{1}{9}$, since $\varphi(1 - \varphi) = -1$. So $\varphi/3$ is not an algebraic integer. This does not contradict @thm:bpq-class-lemma: the class has $12$ elements, and $\gcd(12, 3) = 3$.
