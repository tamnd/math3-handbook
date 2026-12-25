---
title: The cup product
---

Throughout, $R$ is a commutative ring with $1$, such as $\mathbb{Z}$, $\mathbb{Z}/2$ or a field. Cochains with values in $R$ are those of @def:coh-cohomology for the abelian group $R$.

## Front faces and back faces

Let $\sigma \colon \Delta^n \to X$ be a singular simplex, and write $v_i$ for the vertex $e_i$ of $\Delta^n$. For indices $0 \le i_0 < \cdots < i_k \le n$ let
$$ \sigma | [v_{i_0}, \ldots, v_{i_k}] = \sigma \circ [e_{i_0}, \ldots, e_{i_k}] , $$
a singular $k$-simplex, with the affine map $[e_{i_0}, \ldots, e_{i_k}] \colon \Delta^k \to \Delta^n$ of Section 6.3. For $n = p + q$ the front $p$-face of $\sigma$ is $\sigma | [v_0, \ldots, v_p]$ and the back $q$-face is $\sigma | [v_p, \ldots, v_{p+q}]$. They share the vertex $v_p$ (@fig:cup-front-back).

::: definition def:cup-cup (Cup product) {lean="none: the definition uses singular cochains, which Mathlib does not have"}
Let $\varphi \in C^p(X; R)$ and $\psi \in C^q(X; R)$. The **cup product** $\varphi \smile \psi \in C^{p+q}(X; R)$ is the cochain with
$$ (\varphi \smile \psi)(\sigma) = \varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, v_{p+q}]) $$ {#eq:cup-cup}
for each singular $(p+q)$-simplex $\sigma$, the product taken in $R$. For a Delta complex $X$ the same formula defines the cup product of simplicial cochains. There the front face of $x \in X_{p+q}$ is $d_{p+1} \cdots d_{p+q} x$, and the back face is $d_0^{\, p} x$, the face $d_0$ applied $p$ times.
:::

::: figure fig:cup-front-back {fig=g5-cup-front-back width=0.85}
The cup product of two $1$-cochains on a $2$-simplex $\sigma$ with the vertices $v_0$, $v_1$, $v_2$. The front face $[v_0, v_1]$ feeds $\alpha$ and the back face $[v_1, v_2]$ feeds $\beta$, and $(\alpha \smile \beta)(\sigma) = \alpha([v_0, v_1]) \, \beta([v_1, v_2])$. The third edge $[v_0, v_2]$ is not used.
:::

For $p = q = 0$ the formula is the pointwise product of functions on the points. The $0$-cochain $1$, with the value $1$ at each point, is a unit: $(1 \smile \varphi)(\sigma) = 1 \cdot \varphi(\sigma)$, and also $\varphi \smile 1 = \varphi$. The product is bilinear over $R$. It is associative on cochains, since $((\varphi \smile \psi) \smile \omega)(\sigma)$ and $(\varphi \smile (\psi \smile \omega))(\sigma)$ both equal
$$ \varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, v_{p+q}]) \, \omega(\sigma | [v_{p+q}, \ldots, v_{p+q+s}]) . $$
It is not commutative on cochains: for $1$-cochains, $\varphi \smile \psi$ reads $\varphi$ on the first edge and $\psi$ on the second, and $\psi \smile \varphi$ reads them the other way round.

## The Leibniz formula

The coboundary of @eq:coh-coboundary is $\delta \varphi = \varphi \circ \partial$, so $(\delta \varphi)(\sigma) = \sum_i (-1)^i \varphi(\sigma | [v_0, \ldots, \hat{v}_i, \ldots, v_{n}])$, where the hat means that $v_i$ is left out.

::: proposition prop:cup-leibniz (The Leibniz formula) {lean="none: the statement uses singular cochains, which Mathlib does not have"}
For $\varphi \in C^p(X; R)$ and $\psi \in C^q(X; R)$,
$$ \delta (\varphi \smile \psi) = \delta \varphi \smile \psi + (-1)^p \, \varphi \smile \delta \psi . $$ {#eq:cup-leibniz}
The same holds for simplicial cochains on a Delta complex.
:::

::: proof
Let $\sigma$ be a singular simplex of dimension $p + q + 1$. By @eq:cup-cup,
$$ (\delta \varphi \smile \psi)(\sigma) = \sum_{i=0}^{p+1} (-1)^i \varphi(\sigma | [v_0, \ldots, \hat{v}_i, \ldots, v_{p+1}]) \, \psi(\sigma | [v_{p+1}, \ldots, v_{p+q+1}]) , $$
$$ (-1)^p (\varphi \smile \delta \psi)(\sigma) = \sum_{i=p}^{p+q+1} (-1)^i \varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_p, \ldots, \hat{v}_i, \ldots, v_{p+q+1}]) . $$
In the second line the sign $(-1)^p (-1)^{i-p}$ is $(-1)^i$. The term $i = p + 1$ of the first sum and the term $i = p$ of the second sum are both $\pm \varphi(\sigma | [v_0, \ldots, v_p]) \, \psi(\sigma | [v_{p+1}, \ldots, v_{p+q+1}])$, with the opposite signs, so they cancel. The terms with $i \le p$ in the first sum leave out a vertex of the front face. The terms with $i \ge p + 1$ in the second sum leave out a vertex of the back face. Together they are $\sum_{i=0}^{p+q+1} (-1)^i (\varphi \smile \psi)(\sigma | [v_0, \ldots, \hat{v}_i, \ldots, v_{p+q+1}])$, which is $\delta(\varphi \smile \psi)(\sigma)$. The proof for a Delta complex is the same computation with the face maps $d_i$.
:::

If $\varphi$ and $\psi$ are cocycles, @eq:cup-leibniz gives $\delta(\varphi \smile \psi) = 0$, so the product of two cocycles is a cocycle. If $\varphi$ is a cocycle and $\psi = \delta \eta$, then $\varphi \smile \delta \eta = \pm \delta(\varphi \smile \eta)$ is a coboundary. In the same way $\delta \eta \smile \psi = \delta(\eta \smile \psi)$ for a cocycle $\psi$. So the class of $\varphi \smile \psi$ depends only on the classes of $\varphi$ and $\psi$, and
$$ [\varphi] \smile [\psi] = [\varphi \smile \psi] $$
is a well defined product $H^p(X; R) \times H^q(X; R) \to H^{p+q}(X; R)$.

## The cohomology ring

A graded ring is a ring $A = \bigoplus_{n \ge 0} A^n$, a direct sum of abelian groups, with $A^p A^q \subseteq A^{p+q}$. The elements of $A^n$ are homogeneous of degree $n$, and we write $|a| = n$.

::: definition def:cup-ring (Cohomology ring) {lean="none: the definition uses singular cohomology, which Mathlib does not have"}
The **cohomology ring** of a space $X$ with coefficients in $R$ is the graded ring
$$ H^*(X; R) = \bigoplus_{n \ge 0} H^n(X; R) , $$
with the product that extends the cup product of classes by bilinearity. A graded ring $A$ with a unit is a **graded commutative ring** if $a b = (-1)^{p q} \, b a$ for all $a \in A^p$ and $b \in A^q$.
:::

For a pair $(X, A)$ the relative ring $H^*(X, A; R)$ is formed in the same way. A homomorphism of graded rings preserves the degrees, the sums, the products and the unit. Over $\mathbb{Z}$ we write $H^*(X) = H^*(X; \mathbb{Z})$. The exterior algebra $\Lambda V$ of a vector space (@def:wedge-exterior-algebra) is graded commutative, by part 2 of @prop:wedge-product-rules. A polynomial ring $R[x]$ with $x$ in an even degree is graded commutative, and so is $\mathbb{Z}/2[x]$ with $x$ in any degree.

::: theorem thm:cup-properties (Properties of the cup product) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $R$ be a commutative ring with $1$.

1. *Ring.* $H^*(X; R)$ is an associative ring, with the class of the cochain $1$ as its unit, and the product is bilinear over $R$.
2. *Naturality.* A map $f \colon X \to Y$ gives a homomorphism of graded rings $f^* \colon H^*(Y; R) \to H^*(X; R)$, so $f^*(a \smile b) = f^* a \smile f^* b$. Homotopic maps give the same homomorphism, and a homotopy equivalence gives an isomorphism of rings.
3. *Delta complexes.* For a Delta complex $X$, the isomorphism $\theta^* \colon H^*(|X|; R) \to H^*_\Delta(X; R)$ of @prop:coh-cellular preserves cup products.
4. *Coefficients.* A homomorphism of rings $R \to S$, such as $\mathbb{Z} \to \mathbb{Z}/2$, gives a homomorphism of graded rings $H^*(X; R) \to H^*(X; S)$.
:::

::: proof
1. The cochain identities above hold for cocycles, and they pass to classes.
2. For a singular simplex $\sigma$ of $X$, $(f \circ \sigma) | [v_0, \ldots, v_p] = f \circ (\sigma | [v_0, \ldots, v_p])$, and the same holds for the back face. So $f^\sharp(\varphi \smile \psi) = f^\sharp \varphi \smile f^\sharp \psi$ on cochains, and $f^\sharp 1 = 1$. Part 1 of @thm:coh-cohomology-axioms gives $f^* = g^*$ for homotopic maps. If $g$ is a homotopy inverse of $f$, then $f^* g^*$ and $g^* f^*$ are the identities.
3. The map $\theta$ sends a simplex $x \in X_n$ to its characteristic map $\sigma_x$. The front face inclusion $[e_0, \ldots, e_p]$ is $\delta_n \circ \cdots \circ \delta_{p+1}$, and $\sigma_x \circ \delta_i = \sigma_{d_i x}$ (@def:shom-delta-complex). So the front $p$-face of $\sigma_x$ is $\sigma_y$ with $y = d_{p+1} \cdots d_n x$. In the same way the back face is $\sigma_{d_0^{\, p} x}$. Hence $\theta^\sharp(\varphi \smile \psi) = \theta^\sharp \varphi \smile \theta^\sharp \psi$.
4. Composing the values of a cochain with the homomorphism commutes with $\delta$ and with the products in @eq:cup-cup.
:::

By part 2, two spaces whose rings are not isomorphic are not homotopy equivalent. Part 3 turns @eq:cup-cup into a finite table on a finite Delta complex.

## Graded commutativity

The product of classes is commutative up to a sign. The proof reads each simplex backwards. For a singular $n$-simplex $\sigma$ let $\bar{\sigma} = \sigma | [v_n, v_{n-1}, \ldots, v_0]$, the simplex with its vertices in the opposite order, and let
$$ \varepsilon_n = (-1)^{n(n+1)/2} , \qquad \kappa(\sigma) = \varepsilon_n \, \bar{\sigma} . $$ {#eq:cup-reverse}
The sign $\varepsilon_n$ is the sign of the permutation that reverses $n + 1$ letters, which is a product of $n(n+1)/2$ transpositions of neighbours.

::: theorem thm:cup-commutative (Graded commutativity) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
For $a \in H^p(X; R)$ and $b \in H^q(X; R)$,
$$ a \smile b = (-1)^{p q} \, b \smile a . $$
So $H^*(X; R)$ is a graded commutative ring. The same holds for $H^*(X, A; R)$.
:::

::: proof
The plan has four steps.

1. The map $\kappa$ of @eq:cup-reverse is a chain map $C_\bullet(X) \to C_\bullet(X)$.
2. It is chain homotopic to the identity.
3. On cochains, $\kappa^\sharp \varphi \smile \kappa^\sharp \psi = (-1)^{p q} \kappa^\sharp (\psi \smile \varphi)$.
4. Steps 2 and 3 give the theorem.

*Step 1.* The face of $\bar{\sigma}$ that leaves out its vertex $i$ leaves out $v_{n-i}$. So $\partial \kappa \sigma = \varepsilon_n \sum_i (-1)^i \, \sigma | [v_n, \ldots, \hat{v}_{n-i}, \ldots, v_0]$. Also $\kappa \partial \sigma = \varepsilon_{n-1} \sum_j (-1)^j \, \sigma | [v_n, \ldots, \hat{v}_j, \ldots, v_0]$. With $j = n - i$ the two sums agree term by term, since $\varepsilon_n = (-1)^n \varepsilon_{n-1}$ and $(-1)^{i} = (-1)^{n} (-1)^{n-i}$.

*Step 2.* We build maps $D \colon C_n(X) \to C_{n+1}(X)$ with $\partial D + D \partial = \kappa - 1$, by induction on $n$. They are natural: $f_\sharp D = D f_\sharp$ for each map $f$. In degree $0$, $\kappa = 1$ and $D = 0$. Let $n \ge 1$, and let $D$ be built in the degrees below $n$. Let $\iota \colon \Delta^n \to \Delta^n$ be the identity, a singular simplex of $\Delta^n$, and let $c = \kappa \iota - \iota - D \partial \iota$. Then $\partial c = \kappa \partial \iota - \partial \iota - (\kappa \partial \iota - \partial \iota - D \partial \partial \iota) = 0$. The simplex $\Delta^n$ is contractible, so $H_n(\Delta^n) = 0$ (@cor:shom-contractible), and $c = \partial b$ for some $b \in C_{n+1}(\Delta^n)$. Put $D \iota = b$ and $D \sigma = \sigma_\sharp b$ for each $\sigma \colon \Delta^n \to X$. Since $\sigma = \sigma_\sharp \iota$ and $\kappa$, $\partial$ and the old $D$ commute with $\sigma_\sharp$,
$$ \partial D \sigma = \sigma_\sharp c = \kappa \sigma - \sigma - D \partial \sigma . $$

*Step 3.* The front $q$-face of the reversed simplex $\overline{\sigma}$ is $\sigma | [v_{p+q}, \ldots, v_p]$, and its back $p$-face is $\sigma | [v_p, \ldots, v_0]$. So
$$ (\kappa^\sharp \varphi \smile \kappa^\sharp \psi)(\sigma) = \varepsilon_p \varepsilon_q \, \varphi(\sigma | [v_p, \ldots, v_0]) \, \psi(\sigma | [v_{p+q}, \ldots, v_p]) , $$
$$ \kappa^\sharp (\psi \smile \varphi)(\sigma) = \varepsilon_{p+q} \, \psi(\sigma | [v_{p+q}, \ldots, v_p]) \, \varphi(\sigma | [v_p, \ldots, v_0]) . $$
Since $R$ is commutative and $(p+q)(p+q+1)/2 = p(p+1)/2 + q(q+1)/2 + p q$, the two agree up to the sign $(-1)^{p q}$.

*Step 4.* By Step 2 and part 1 of @lem:coh-dual, $\kappa^* = 1$ on cohomology. Let $a = [\varphi]$ and $b = [\psi]$. Then Step 3 gives $a \smile b = \kappa^* a \smile \kappa^* b = (-1)^{p q} \kappa^* (b \smile a) = (-1)^{p q} \, b \smile a$. The maps $\kappa$ and $D$ send chains of $A$ to chains of $A$, so the same proof works for a pair.
:::

For a class $a$ of odd degree the theorem gives $a \smile a = - a \smile a$, so $2 (a \smile a) = 0$. Over $\mathbb{Z}$ with $H^{2p}(X)$ free this forces $a \smile a = 0$. Modulo $2$ the sign disappears, and Section 10.3 shows that $a \smile a \ne 0$ can happen for $a$ of degree $1$.

## Relative products

If $\varphi$ vanishes on the simplices of a subspace $A$, so does $\varphi \smile \psi$, since a simplex in $A$ has its front face in $A$. So the cup product gives products
$$ H^p(X, A; R) \times H^q(X; R) \to H^{p+q}(X, A; R) , \qquad H^p(X; R) \times H^q(X, A; R) \to H^{p+q}(X, A; R) . $$
More generally, let $A$ and $B$ be open subsets of $X$, with $\varphi$ zero on the simplices of $A$ and $\psi$ zero on those of $B$. Then $\varphi \smile \psi$ is zero on $C_\bullet(A) + C_\bullet(B)$. The inclusion of $C_\bullet(A) + C_\bullet(B)$ into $C_\bullet(A \cup B)$ induces isomorphisms on homology, by @prop:exc-small-chains for the open cover $\{ A, B \}$ of $A \cup B$. By the five lemma and @cor:coh-quasi-iso, the cochains that vanish on $C_\bullet(A) + C_\bullet(B)$ have the cohomology $H^*(X, A \cup B; R)$. This gives the relative cup product
$$ H^p(X, A; R) \times H^q(X, B; R) \to H^{p+q}(X, A \cup B; R) . $$ {#eq:cup-relative}
It is natural for maps of triples, and it agrees with the absolute product after the maps $j^*$ of @thm:coh-cohomology-axioms. For subcomplexes $A$ and $B$ of a CW complex, the product @eq:cup-relative exists as well, since they have open neighbourhoods that deformation retract onto them [@hatcher2002, Section 3.2].

::: check chk:cup-product
1. Let $\varphi$ and $\psi$ be $1$-cochains. Write $(\varphi \smile \psi)(\sigma)$ and $(\psi \smile \varphi)(\sigma)$ for a $2$-simplex $\sigma$, and find a $\sigma$ in $\mathbb{R}^2$ and $\varphi$, $\psi$ with different values.
2. Check @eq:cup-leibniz for two $0$-cochains on a $1$-simplex.
3. Compute $\varepsilon_n$ for $n = 0, 1, 2, 3, 4$, and check $\varepsilon_{p+q} = (-1)^{p q} \varepsilon_p \varepsilon_q$ for $p = q = 1$.
:::
