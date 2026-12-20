---
title: Crossed products
---

## Crossed products {#sec:csa-link-a5 link=A5}

This optional section links to Galois theory. A5 studies a finite [[galois-extension|Galois extension]] $L/k$ through its [[galois-group|Galois group]] $G$. Such an extension builds central simple algebras that contain $L$ as a maximal subfield. Over a number field each central division algebra arises in this way, by @thm:csa-abhn. This section states the facts; A10 proves them with Galois cohomology.

**Crossed products.** Let $L/k$ be Galois of degree $n$ with group $G$. Let $c : G \times G \to L^\times$ satisfy
$$ c(\sigma, \tau)\, c(\sigma\tau, \rho) = \sigma\bigl(c(\tau, \rho)\bigr)\, c(\sigma, \tau\rho) \quad \text{for all } \sigma, \tau, \rho \in G . $$ {#eq:csa-cocycle}
The crossed product $(L, G, c)$ is the vector space over $L$ with a basis $u_\sigma$, one for each $\sigma \in G$, and the product given by
$$ u_\sigma\, x = \sigma(x)\, u_\sigma \quad (x \in L), \qquad u_\sigma u_\tau = c(\sigma, \tau)\, u_{\sigma\tau} . $$
The condition @eq:csa-cocycle says that $(u_\sigma u_\tau) u_\rho = u_\sigma (u_\tau u_\rho)$. The algebra $(L, G, c)$ is central simple over $k$ of degree $n$, and $L$ is a maximal subfield. If we replace each $u_\sigma$ by $b_\sigma u_\sigma$ with $b_\sigma \in L^\times$, the algebra stays the same and $c$ changes to
$$ c'(\sigma, \tau) = b_\sigma\, \sigma(b_\tau)\, b_{\sigma\tau}^{-1}\, c(\sigma, \tau) . $$
The functions $c$ with @eq:csa-cocycle form a group under the product of values, and the classes under this change form the cohomology group $H^2(G, L^\times)$. The classes in $\operatorname{Br}(k)$ that $L$ splits form a subgroup $\operatorname{Br}(L/k)$, and
$$ \operatorname{Br}(L/k) \cong H^2(G, L^\times), \qquad [(L, G, c)] \leftrightarrow [c] . $$

**Cyclic algebras.** Let $G$ be cyclic of order $n$ with generator $\sigma$, and let $b \in k^\times$. The cyclic algebra $(L/k, \sigma, b)$ has the basis $1, u, \dots, u^{n-1}$ over $L$, with $ux = \sigma(x)u$ for $x \in L$ and $u^n = b$. It is the crossed product with $u_{\sigma^r} = u^r$. Its class is $1$ exactly when $b$ is a [[field-norm|field norm]] $N_{L/k}(\gamma)$ for some $\gamma \in L^\times$, and
$$ \operatorname{Br}(L/k) \cong k^\times / N_{L/k}(L^\times) . $$

**Quaternion algebras are cyclic.** Let $a \in k$ be nonzero and not a square, and let $L = k + ki \cong k(\sqrt a)$ inside $(a, b)_k$, with $\sigma(\sqrt a) = -\sqrt a$. Then $ji = -ij = \sigma(i)j$ and $j^2 = b$, so $(a, b)_k = (L/k, \sigma, b)$ with $u = j$. Write $x = \alpha + \beta j$ with $\alpha = x_0 + x_1 i$ and $\beta = x_2 + x_3 i$ in $L$. Then @eq:csa-norm reads
$$ N(x) = N_{L/k}(\alpha) - b\, N_{L/k}(\beta) , $$
since $N_{L/k}(x_0 + x_1\sqrt a) = x_0^2 - ax_1^2$. If $N(x) = 0$ with $x \neq 0$, then $\beta \neq 0$ and $b = N_{L/k}(\alpha/\beta)$. Conversely, if $b = N_{L/k}(\gamma)$, then $\gamma + j$ has norm $0$. So by @prop:csa-quaternion-simple, $(a, b)_k \cong M_2(k)$ exactly when $b$ is a norm from $k(\sqrt a)$.

**Examples.** For $\mathbb{C}/\mathbb{R}$ the norms are the numbers $x^2 + y^2 > 0$, so $\mathbb{R}^\times / N(\mathbb{C}^\times) \cong \mathbb{Z}/2$. Since $\mathbb{C}$ splits each real central simple algebra, this is all of $\operatorname{Br}(\mathbb{R})$, as in @eq:csa-br-r. For $\mathbb{Q}(\sqrt{-1})/\mathbb{Q}$, the number $-1$ is not a norm, since $x^2 + y^2 = -1$ has no rational solution. So $(-1, -1)_{\mathbb{Q}}$ is a division ring, as @ex:csa-hamilton showed. For $\mathbb{F}_{p^2}/\mathbb{F}_p$ each element of $\mathbb{F}_p^\times$ is a norm, which agrees with $\operatorname{Br}(\mathbb{F}_p) = 0$.
