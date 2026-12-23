---
title: Embeddings
---

An *embedding* of a number field $K$ is a field homomorphism $\sigma \colon K \to \mathbb{C}$. It is injective (A5, @prop:fext-hom-injective), and it fixes every rational number, since $\sigma(1) = 1$. So an embedding shows $K$ as a subfield of $\mathbb{C}$. We now count these pictures, and we look at all of them together.

::: proposition prop:nfld-embeddings (The embeddings of a number field)
Let $K = \mathbb{Q}(\theta)$ be a number field of degree $n$, and let $f$ be the minimal polynomial of $\theta$.

1. $f$ has $n$ distinct roots $\theta_1, \dots, \theta_n$ in $\mathbb{C}$. For each $i$ there is exactly one embedding $\sigma_i$ of $K$ with $\sigma_i(\theta) = \theta_i$, and $\sigma_1, \dots, \sigma_n$ are all embeddings of $K$.
2. Let $\alpha \in K$ have the minimal polynomial $m_\alpha$ of degree $d$. Then
$$ \prod_{i=1}^{n} (x - \sigma_i(\alpha)) = m_\alpha(x)^{n/d} . $$ {#eq:nfld-char-poly}
:::

::: proof
1. The polynomial $f$ is irreducible over a field of characteristic $0$, so it has no multiple root (A5, @thm:sepn-char-zero), and it has $n$ distinct roots in $\mathbb{C}$. For each $i$ the map $u(x) \mapsto u(\theta_i)$ on $\mathbb{Q}[x]$ sends $f$ to $0$. By @eq:nfld-presentation it gives a homomorphism $\sigma_i \colon K \to \mathbb{C}$ with $\sigma_i(\theta) = \theta_i$. An embedding $\sigma$ is known when $\sigma(\theta)$ is known, because $\sigma(u(\theta)) = u(\sigma(\theta))$ for $u \in \mathbb{Q}[x]$. Since $f(\sigma(\theta)) = \sigma(f(\theta)) = 0$, the value $\sigma(\theta)$ is one of the $\theta_i$.
2. Let $P(x)$ be the product on the left. Write $\alpha = u(\theta)$ with $u \in \mathbb{Q}[x]$. Then $P(x) = \prod_i (x - u(\theta_i))$ is symmetric in the roots of $f$, so its coefficients are in $\mathbb{Q}$ (A5, @cor:splf-symmetric-roots). Each root $\sigma_i(\alpha)$ of $P$ is a root of $m_\alpha$, since $m_\alpha(\sigma_i(\alpha)) = \sigma_i(m_\alpha(\alpha)) = 0$. Let $g$ be a monic irreducible factor of $P$ in $\mathbb{Q}[x]$. It has a common root with $m_\alpha$, and both are irreducible, so $g = m_\alpha$. Then $P$ is a power of $m_\alpha$, and the degrees give the exponent $n/d$.
:::

::: lean prop:nfld-embeddings
:::

The roots of $m_\alpha$ in $\mathbb{C}$ are the *conjugates* of $\alpha$. By part 2 the numbers $\sigma_1(\alpha), \dots, \sigma_n(\alpha)$ are the conjugates of $\alpha$, each $n/d$ times. In particular $K = \mathbb{Q}(\alpha)$ exactly when the numbers $\sigma_i(\alpha)$ are all different. The polynomial in @eq:nfld-char-poly is also the characteristic polynomial of the multiplication by $\alpha$ on $K$. To see it, choose a basis of $K$ over $\mathbb{Q}(\alpha)$. Then $K$ is a direct sum of $n/d$ copies of $\mathbb{Q}(\alpha)$, and on each copy the characteristic polynomial is $m_\alpha$ (A5, @prop:fext-operator-minpoly). So the trace and the norm of $\alpha$ are
$$ \operatorname{Tr}(\alpha) = \sum_{i=1}^{n} \sigma_i(\alpha), \qquad \operatorname{N}(\alpha) = \prod_{i=1}^{n} \sigma_i(\alpha) . $$ {#eq:nfld-trace-norm}
Chapter 2 puts these two numbers to work.

@fig:nfld-conjugates shows the conjugates of three numbers that generate number fields.

::: figure fig:nfld-conjugates {fig=t2-nfld-conjugates width=1}
The conjugates of three numbers in the complex plane. Left: $\sqrt[3]{2}$, with one real conjugate and a complex pair on the same circle. Middle: $\zeta_5$, with four conjugates on the unit circle. Right: $\sqrt 2 + \sqrt 3$, with the four real conjugates $\pm\sqrt 2 \pm \sqrt 3$.
:::

For $K = \mathbb{Q}(\sqrt[3]{2})$ the first embedding has the image $K$ on the real line. The images of the other two are the fields $\mathbb{Q}(\zeta_3\sqrt[3]{2})$ and $\mathbb{Q}(\zeta_3^2\sqrt[3]{2})$, which contain numbers that are not real.

## Real and complex embeddings

If $\sigma$ is an embedding of $K$, then so is $\overline{\sigma}$, with $\overline{\sigma}(\alpha) = \overline{\sigma(\alpha)}$. We have $\overline{\sigma} = \sigma$ exactly when $\sigma(K) \subset \mathbb{R}$. In this case $\sigma$ is a *real embedding*. The other embeddings, called complex, come in pairs $\sigma, \overline{\sigma}$.

::: definition def:nfld-signature (Signature)
Let $r_1$ be the number of real embeddings of $K$, and let $r_2$ be the number of pairs of complex embeddings. The pair $(r_1, r_2)$ is the **signature of a number field** $K$, and
$$ r_1 + 2r_2 = n . $$ {#eq:nfld-signature}
A **totally real field** is a number field with $r_2 = 0$, and a *totally complex field* is one with $r_1 = 0$.
:::

::: lean def:nfld-signature
:::

The definition uses no primitive element. But it can be read from one: $\sigma_i$ is real exactly when $\theta_i$ is real, since $\sigma_i(K) = \mathbb{Q}(\theta_i)$. So $r_1$ is the number of real roots of $f$, for every choice of $\theta$. @fig:nfld-signature shows how to read it from a graph.

::: figure fig:nfld-signature {fig=t2-nfld-signature width=0.95}
The graphs of $x^3 - 2$, with one real root, and of $x^3 - 3x + 1$, with three. The fields that these polynomials define have the signatures $(1, 1)$ and $(3, 0)$.
:::

::: example ex:nfld-signature (Signatures)
1. The quadratic field $\mathbb{Q}(\sqrt d)$ has the signature $(2, 0)$ for $d > 0$ and $(0, 1)$ for $d < 0$. These are the *real* and the *imaginary quadratic fields*.
2. The polynomial $x^3 - 2$ is increasing and has one real root, so $\mathbb{Q}(\sqrt[3]{2})$ has the signature $(1, 1)$.
3. Let $f(x) = x^3 - 3x + 1$. The values $f(-2) = -1$, $f(-1) = 3$, $f(1) = -1$ and $f(2) = 3$ show a root in each of the intervals $(-2, -1)$, $(-1, 1)$ and $(1, 2)$. The numbers $\pm 1$ are not roots, so $f$ is irreducible over $\mathbb{Q}$, and its field is totally real with the signature $(3, 0)$.
4. For $m \geq 3$ no primitive $m$-th root of unity is real. So $\mathbb{Q}(\zeta_m)$ is totally complex, with the signature $(0, \varphi(m)/2)$.
:::

A field can be neither totally real nor totally complex, as $\mathbb{Q}(\sqrt[3]{2})$ shows. For an odd degree $n$, @eq:nfld-signature gives $r_1 \geq 1$: a field of odd degree has a real embedding.

## Dense on the line, discrete in the plane

A single real embedding is a bad picture of the integers of $\mathbb{Q}(\sqrt 2)$. The number $\varepsilon = \sqrt 2 - 1$ is in $\mathbb{Z}[\sqrt 2]$ and lies between $0$ and $1$, so its powers are elements of $\mathbb{Z}[\sqrt 2]$ that tend to $0$. Every interval longer than $\varepsilon^k$ contains a multiple of $\varepsilon^k$ by a rational integer. So the numbers $a + b\sqrt 2$ with $a, b \in \mathbb{Z}$ are dense on the line.

Now use both embeddings at once, and draw $\alpha = a + b\sqrt 2$ as the point
$$ (s, t) = (\sigma_1(\alpha), \sigma_2(\alpha)) = (a + b\sqrt 2,\; a - b\sqrt 2) $$ {#eq:nfld-two-embeddings}
of the plane. From $a = (s + t)/2$ and $b = (s - t)/(2\sqrt 2)$ we see that a bounded part of the plane contains finitely many of these points. They form a lattice with the basis $(1, 1)$, $(\sqrt 2, -\sqrt 2)$. If $\alpha$ is close to $0$ on the first axis, it is far away on the second. For example, $\varepsilon^3 = 5\sqrt 2 - 7 \approx 0.071$, and its conjugate is $-7 - 5\sqrt 2 \approx -14.071$.

@fig:nfld-real-dense shows the two pictures together.

::: figure fig:nfld-real-dense {fig=t2-nfld-real-dense width=0.8}
The numbers $a + b\sqrt 2$ with $a, b \in \mathbb{Z}$, drawn by @eq:nfld-two-embeddings. The points of the plane form a lattice. The marks on the line below are the first coordinates of the points drawn above it, and more points of the lattice would fill the line densely.
:::

The idea works for each number field: the integers form a lattice when we use all embeddings together. It is the start of the geometry of numbers in Chapter 5. The next sections need less: a basis of $\mathcal{O}_K$, and the fact that finitely many integers have all their conjugates in a given disc.

::: check chk:nfld-embeddings
1. What are the conjugates of $1 + \sqrt 2$ in $\mathbb{Q}(\sqrt 2)$, and what are the numbers $\sigma_i(1 + \sqrt 2)$ for $K = \mathbb{Q}(\sqrt 2, \sqrt 3)$?
2. Find the signature of $\mathbb{Q}(\sqrt 2, i)$.
3. A field has the degree $5$. Which signatures are possible by @eq:nfld-signature?
:::
