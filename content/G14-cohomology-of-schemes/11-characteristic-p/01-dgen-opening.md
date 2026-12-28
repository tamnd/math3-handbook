---
title: Powers of p on the line
---

## Forms without an integral

From now on $p$ is a prime number and the characteristic of a field. In Chapter 10 the letter $p$ was the degree of a form and $\ell$ the characteristic. In this chapter forms have the degree $i$ and Čech cochains the degree $j$. So the first page of the Hodge-to-de Rham spectral sequence is $E_1^{i,j} = H^j(X, \Omega^i_X)$.

Let $k$ be a field of characteristic $p$. On the line $\mathbb{A}^1_k$ every form $h\,dz$ with $h \in k[z]$ is closed, and $d(z^m) = mz^{m-1}\,dz$. The factor $m$ is $0$ for $m = p, 2p, 3p, \dots$. This has two effects. The functions $z^p, z^{2p}, \dots$ have the differential $0$, as if they were constants. And the forms
$$ z^{p-1}\,dz, \quad z^{2p-1}\,dz, \quad z^{3p-1}\,dz, \quad \dots $$ {#eq:dgen-strips}
have no integral. For $p = 3$ no polynomial has the differential $z^2\,dz$, $z^5\,dz$ or $z^8\,dz$.

So $H^0_{\mathrm{dR}}(\mathbb{A}^1/k)$ and $H^1_{\mathrm{dR}}(\mathbb{A}^1/k)$ have infinite dimension over $k$. Nothing in the topology of a line looks like this.

## A second line

The groups are large, but they have a pattern (@fig:dgen-cartier). Put $t = z^p$. The differential is linear over $k[t]$, because $d(z^p g) = z^p\,dg$. The kernel of $d$ on $k[z]$ is the ring $k[t]$. The forms in @eq:dgen-strips are $t^m \cdot z^{p-1}\,dz$ with $m \geq 0$. So
$$ H^0_{\mathrm{dR}}(\mathbb{A}^1/k) = k[t] , \qquad H^1_{\mathrm{dR}}(\mathbb{A}^1/k) = k[t] \cdot [z^{p-1}\,dz] . $$ {#eq:dgen-line}
The functions and the forms on a line with the coordinate $t$ look the same: they are $k[t]$ and $k[t]\,dt$. The class of $z^{p-1}\,dz$ takes the place of $dt$.

::: figure fig:dgen-cartier {fig=g14-dgen-cartier width=0.95}
The complex $k[z] \to k[z]\,dz$ in characteristic $3$. A dot in the upper row is a function $z^m$, and a dot in the lower row is a form $z^m\,dz$. An arrow joins $z^m$ to $z^{m-1}\,dz$ if $m$ is not divisible by $3$. The number at an arrow is $m$ modulo $3$, the factor in $d(z^m) = mz^{m-1}\,dz$. The filled dots have no arrow. They are the powers of $t = z^3$ above, and the forms $t^m z^2\,dz$ below.
:::

Why this form? Over the integers $d(z^p) = p\,z^{p-1}\,dz$. So $z^{p-1}\,dz$ is the differential of $t = z^p$ after a division by $p$. In characteristic $p$ we cannot divide by $p$. But a multiple of $p$ modulo $p^2$ has a quotient modulo $p$.

## Three questions

1. *Smooth schemes.* Are the cohomology sheaves of $\Omega^\bullet_X$ the sheaves of forms on a second scheme for each smooth $X$ over $k$? @sec:dgen-cartier gives the answer.
2. *Proper schemes.* Let $X$ also be proper. If the complex $\Omega^\bullet_X$ were the direct sum of its cohomology sheaves, we could read off $\dim_k H^m_{\mathrm{dR}}(X/k)$ as a sum of Hodge numbers. When is this so? For perfect $k$ Deligne and Illusie found a condition: $X$ has a version modulo $p^2$, and its dimension is less than $p$ [@deligneillusie1987, Theorem 2.1]. We prove their theorem in @sec:dgen-deligne-illusie.
3. *Characteristic $0$.* A smooth projective scheme over $\mathbb{Q}$ has equations with integer coefficients. We can reduce them modulo $p$ and modulo $p^2$ for all large $p$. Does characteristic $p$ then say something over $\mathbb{Q}$? In @sec:dgen-degeneration this gives the degeneration of the spectral sequence, and the vanishing theorem of Kodaira, Akizuki and Nakano.

::: check chk:dgen-opening

1. Let $p = 3$. Which of the forms $z^4\,dz$, $(z^5 + z)\,dz$ and $(z + 1)^2\,dz$ have an integral in $k[z]$?
2. Find a basis of $k[z]$ over $k[z^p]$, and the matrix of $d$ for this basis.
3. The ring $k[z, z^{-1}]$ belongs to $\mathbb{G}_m$. What are the kernel and the cokernel of $d$ now?
:::
