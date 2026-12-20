---
title: The Weil pairing and the Tate module
---

In this section $n \geq 2$ is an integer with $p \nmid n$, so $E[n] \cong (\mathbb{Z}/n)^2$ by @prop:isog-deg-n. The proof of @thm:ecff-structure took on credit a pairing on $E[n]$ with values in the roots of unity. We now define it and use it to make the absolute Galois group act on a module over the $\ell$-adic integers.

## Miller's functions

For points $R$ and $S$ of $E$, let $\ell_{R,S}$ be the line through $R$ and $S$, the tangent if $R = S$, written as $y - \lambda x - c$. When $R = -S \neq O$ the line is vertical, and we put $\ell_{R,S} = x - x_R$. Let $v_R = x - x_R$ for $R \neq O$, and $v_O = 1$. Fix $P \in E[n]$ of order $n$. *Miller's functions* are
$$ f_{1,P} = 1 , \qquad f_{i+1,P} = f_{i,P} \, \frac{\ell_{iP,P}}{v_{(i+1)P}} \quad (1 \leq i < n) . $$ {#eq:isog-miller}
The line $\ell_{iP,P}$ meets $E$ at $iP$, $P$ and $-(i+1)P$, and $v_{(i+1)P}$ meets it at $\pm(i+1)P$. So the new factor has zeros at $iP$ and $P$ and poles at $(i + 1)P$ and $O$. By induction, $f_{i,P}$ has zeros of total order $i$ at $P$, a pole at $iP$ and poles of order $i - 1$ at $O$. For $i = n$ the pole at $nP = O$ joins the others: $f_{n,P}$ has a zero of order $n$ at $P$, a pole of order $n$ at $O$, and no other zeros or poles. The factor $v_O = 1$ in the last step reflects this.

::: definition def:isog-weil-pairing (Weil pairing)
Let $P, Q \in E[n]$ both have order $n$, with $Q \notin \langle P \rangle$. The **Weil pairing** of $P$ and $Q$ is
$$ e_n(P, Q) = (-1)^n \frac{f_{n,P}(Q)}{f_{n,Q}(P)} . $$ {#eq:isog-weil}
:::

Since $Q \notin \langle P \rangle$, the point $Q$ is not a zero or pole of any factor in @eq:isog-miller. Also $P \notin \langle Q \rangle$, since both have order $n$, so the quotient is defined. Part 1 of the next theorem extends $e_n$ to a bilinear map on all of $E[n] \times E[n]$. A bilinear map is fixed by its values on a basis, and bases are pairs as in the definition, so the extension is unique. When $P$ and $Q$ lie in a cyclic group $\langle R \rangle$, part 2 gives $e_n(aR, bR) = e_n(R, R)^{ab} = 1$. Two conventions exist in the literature; the other one is the inverse of ours. Miller proved that @eq:isog-weil agrees with Weil's definition [@miller2004].

::: theorem thm:isog-weil-properties (Properties of the Weil pairing)
Let $E$ be an elliptic curve over $K$ and $p \nmid n$. Let $\mu_n \subseteq \overline{K}^{\times}$ be the group of $n$-th roots of 1.

1. $e_n$ extends to a map $E[n] \times E[n] \to \mu_n$ that is bilinear in $P$ and in $Q$. For $P \in E[mn]$ and $Q \in E[n]$, $e_{mn}(P, Q) = e_n(mP, Q)$.
2. $e_n(P, P) = 1$, so $e_n(Q, P) = e_n(P, Q)^{-1}$.
3. If $e_n(P, Q) = 1$ for all $Q \in E[n]$, then $P = O$. The values fill $\mu_n$.
4. For every automorphism $\sigma$ of $\overline{K}$ over $K$, $e_n(\sigma P, \sigma Q) = \sigma(e_n(P, Q))$.
5. If $\phi : E \to E'$ is an isogeny, $P \in E[n]$ and $Q' \in E'[n]$, then $e'_n(\phi P, Q') = e_n(P, \hat{\phi}Q')$. In particular $e_n(\alpha P, \alpha Q) = e_n(P, Q)^{\deg \alpha}$ for $\alpha \in \operatorname{End}(E)$.
:::

::: proof
Part 4 follows from the definition. The coefficients of $E$ lie in $K$, so $\sigma$ maps the lines and the multiples $iP$ for $P$ to those for $\sigma P$. Hence $f_{n,\sigma P} = \sigma(f_{n,P})$, where $\sigma$ acts on coefficients, and $f_{n,\sigma P}(\sigma Q) = \sigma(f_{n,P}(Q))$. The same holds with $P$ and $Q$ swapped, and @eq:isog-weil gives part 4.

The second claim of part 5 follows from the first: $e_n(\alpha P, \alpha Q) = e_n(P, \hat{\alpha}\alpha Q) = e_n(P, Q)^{\deg \alpha}$, by bilinearity. The second claim of part 3 follows from the first: the image is a subgroup $\mu_d$ of $\mu_n$, and then $e_n(dP, Q) = e_n(P, Q)^d = 1$ for all $Q$, so $dP = O$ for all $P \in E[n]$, and $d = n$. In part 2, the second claim follows from the first by expanding $e_n(P + Q, P + Q) = 1$.

The other claims are in [@silverman2009, Proposition III.8.1] and [@washington2008, Theorem 11.7]. The idea is this. Since $p \nmid n$, there is a function $g$ with $g(X)^n = f_{n,P}(nX)$, by a count of zeros and poles. Then $g(X + Q)/g(X)$ is an $n$-th root of 1 that does not depend on $X$, and it is $e_n(P, Q)$ up to the choice of convention. Bilinearity in $Q$ follows from this description at once, and the rest takes some work with functions on $E$.
:::

For the Frobenius endomorphism $\varphi$ of a curve over $\mathbb{F}_q$, part 4 with $\sigma(z) = z^q$ gives $e_n(\varphi P, \varphi Q) = e_n(P, Q)^q$, in agreement with part 5 since $\deg \varphi = q$.

::: algorithm alg:isog-miller (The Weil pairing by Miller's functions)
Input: $P, Q \in E[n]$ of order $n$ with $Q \notin \langle P \rangle$.
1. for $(A, B)$ in $(P, Q)$ and $(Q, P)$:
2. | $h \gets 1$; $R \gets A$
3. | for $i = 1, \dots, n - 1$: $h \gets h \cdot \ell_{R,A}(B)/v_{R + A}(B)$; $R \gets R + A$
4. | record $h$ as $f_{n,A}(B)$
5. return $(-1)^n f_{n,P}(Q)/f_{n,Q}(P)$
:::

The loop takes $n - 1$ steps. Miller's own algorithm combines the factors along the binary digits of $n$ and takes $O(\log n)$ steps [@miller2004]. That speed makes the MOV attack of Chapter 7 practical when the embedding degree is small.

```go file=examples/T4/isogeny/miller.go region=miller
```

Take $y^2 = x^3 + 2$ over $\mathbb{F}_7$. It has the 9 points $O$, $(0, 3)$, $(0, 4)$, $(3, 1)$, $(3, 6)$, $(5, 1)$, $(5, 6)$, $(6, 1)$ and $(6, 6)$, and each has order dividing 3, so $E(\mathbb{F}_7) = E[3]$. Let $P = (0, 3)$ and $Q = (3, 1)$, so $P + Q = (6, 1)$. Since $3P = O$, the point $2P = -P$, so $\ell_{2P,P} = v_{2P}$ and $f_{3,P} = \ell_{P,P}$ is the tangent at $P$. The slope there is $3x_P^2/(2y_P) = 0$, so $f_{3,P} = y - 3$. The tangent at $Q$ has slope $27/2 = 3$, so $f_{3,Q} = y - 3x + 1$. Then
$$ e_3(P, Q) = - \frac{f_{3,P}(Q)}{f_{3,Q}(P)} = - \frac{1 - 3}{3 - 0 + 1} = \frac{2}{4} = 4 , $$
a primitive cube root of 1 in $\mathbb{F}_7$. By bilinearity $e_3(aP + bQ, cP + dQ) = 4^{ad - bc}$, and @fig:isog-weil shows the values on three points. The test `TestWeilThree` computes all of them from @eq:isog-weil.

::: figure fig:isog-weil {fig=t4-isog-weil width=0.55}
The Weil pairing $e_3$ on $y^2 = x^3 + 2$ over $\mathbb{F}_7$ as a 3 by 3 table. The rows and columns are $P = (0, 3)$, $Q = (3, 1)$ and $P + Q = (6, 1)$, and the entry in row $S$ and column $T$ is $e_3(S, T)$. The diagonal holds 1, and the other six entries are the cube roots $4$ and $2$ of 1, three of each.
:::

The pairing gives a condition on fields that contain all of $E[n]$.

::: proposition prop:isog-roots-of-unity (Torsion forces roots of unity)
If $E[n] \subseteq E(K)$ with $p \nmid n$, then $\mu_n \subseteq K$. So $E[n] \not\subseteq E(\mathbb{Q})$ for $n \geq 3$, and $n \mid q - 1$ when $E[n] \subseteq E(\mathbb{F}_q)$.
:::

The proof is @exr:isog-roots-of-unity, and it is the argument of @thm:ecff-structure with part 4 in place of the credit. In the example above, $3 \mid 7 - 1$. Over $\mathbb{Q}$ the proposition agrees with @thm:tors-mazur, whose list has $\mathbb{Z}/2 \times \mathbb{Z}/2m$ but no $\mathbb{Z}/n \times \mathbb{Z}/n$ with $n \geq 3$.

## The Tate module

Let $\ell \neq p$ be prime. For $k \geq 1$ the map $\ell : E[\ell^{k+1}] \to E[\ell^k]$ is onto, since $E[\ell^{k+1}] \cong (\mathbb{Z}/\ell^{k+1})^2$ and its image is the subgroup $\ell E[\ell^{k+1}]$ of order $\ell^{2k}$.

::: definition def:isog-tate-module (Tate module)
The **Tate module** of $E$ at $\ell$ is the inverse limit
$$ T_\ell(E) = \varprojlim E[\ell^k] = \{ (P_1, P_2, \dots) : P_k \in E[\ell^k], \ \ell P_{k+1} = P_k \} , $$
with coordinatewise addition. It is a $\mathbb{Z}_\ell$-module: for $c = (c_k)$ in $\mathbb{Z}_\ell = \varprojlim \mathbb{Z}/\ell^k$ put $c(P_k) = (c_kP_k)$.
:::

Choose a basis $P_1, Q_1$ of $E[\ell]$. Given a basis $P_k, Q_k$ of $E[\ell^k]$, pick $P_{k+1}, Q_{k+1}$ with $\ell P_{k+1} = P_k$ and $\ell Q_{k+1} = Q_k$. The subgroup $H$ they generate maps onto $E[\ell^k]$ under $\ell$. It contains $\ell^kP_{k+1} = P_1$ and $\ell^kQ_{k+1} = Q_1$, which generate the kernel $E[\ell]$. So $\#H = \ell^{2k} \cdot \ell^2$, and $P_{k+1}, Q_{k+1}$ is a basis of $E[\ell^{k+1}]$. With these compatible bases, $(c_k, d_k) \mapsto (c_kP_k + d_kQ_k)$ is an isomorphism $\mathbb{Z}_\ell^2 \to T_\ell(E)$. @fig:isog-tate-tower draws the first three groups for $\ell = 2$.

::: figure fig:isog-tate-tower {fig=t4-isog-tate-tower width=0.9}
The tower behind $T_2(E)$: the groups $E[2]$, $E[4]$ and $E[8]$ as square grids of 4, 16 and 64 dots, where $(a, b)$ stands for $aP_k + bQ_k$. The two arrows are multiplication by 2, and each is onto. In each grid the 4 tinted dots form $E[2]$, the kernel of the arrow that leaves the grid.
:::

Now let $E$ be defined over $\mathbb{Q}$ and $\sigma \in G_{\mathbb{Q}} = \operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$, the absolute Galois group of @sec:igal-absolute. Since $\sigma$ commutes with the group law and with $\ell$, it acts on $T_\ell(E)$ by $\mathbb{Z}_\ell$-linear maps. In the basis above, write the image of the first basis vector as the first column, as in Chapter 8. This gives $\rho_\ell(\sigma) \in \operatorname{GL}_2(\mathbb{Z}_\ell)$.

::: proposition prop:isog-galois-gl2 (The Galois representation on the Tate module)
The map $\rho_\ell : G_{\mathbb{Q}} \to \operatorname{GL}_2(\mathbb{Z}_\ell)$ is a homomorphism. It is continuous for the Krull topology of @def:igal-krull and the $\ell$-adic topology, and $\det \rho_\ell = \chi_\ell$ is the cyclotomic character of @thm:igal-cyclotomic.
:::

::: proof
The action is by group automorphisms, so $\rho_\ell(\sigma\tau) = \rho_\ell(\sigma)\rho_\ell(\tau)$. The basic open subgroups of $\operatorname{GL}_2(\mathbb{Z}_\ell)$ are the matrices congruent to $I$ modulo $\ell^k$. Their preimage is the group of $\sigma$ that fix $E[\ell^k]$ pointwise, which is $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q}(E[\ell^k]))$. By @prop:ctor-galois-torsion, $\mathbb{Q}(E[\ell^k])$ is a finite Galois extension, so this is an open set of the form $N_E$ in @def:igal-krull. So $\rho_\ell$ is continuous.

Let $\zeta_k = e_{\ell^k}(P_k, Q_k)$, a primitive $\ell^k$-th root of 1 by part 3 of @thm:isog-weil-properties. If $\rho_\ell(\sigma)$ has entries $a, b, c, d$ modulo $\ell^k$, so that $\sigma P_k = aP_k + cQ_k$ and $\sigma Q_k = bP_k + dQ_k$, parts 1, 2 and 4 give
$$ \sigma(\zeta_k) = e_{\ell^k}(aP_k + cQ_k, \ bP_k + dQ_k) = \zeta_k^{ad - bc} . $$
By the two claims of part 1, $\zeta_{k+1}^\ell = e_{\ell^{k+1}}(P_{k+1}, Q_k) = e_{\ell^k}(P_k, Q_k) = \zeta_k$. So $\det \rho_\ell(\sigma)$ is the element of $\mathbb{Z}_\ell^{\times}$ by which $\sigma$ acts on all $\ell$-power roots of 1, which is $\chi_\ell(\sigma)$.
:::

The cyclotomic character is the same construction one dimension down: $\mu_{\ell^\infty}$ gives a module $\varprojlim \mu_{\ell^k} \cong \mathbb{Z}_\ell$, and $G_{\mathbb{Q}}$ acts on it through $\operatorname{GL}_1(\mathbb{Z}_\ell) = \mathbb{Z}_\ell^{\times}$. The pairing identifies the determinant of the two-dimensional action with this one-dimensional one.

::: check chk:isog-weil
1. In the example over $\mathbb{F}_7$, find $e_3(2P, Q)$ and $e_3(P + Q, P - Q)$.
2. Can $E[4] \subseteq E(\mathbb{F}_{13})$? Can $E[4] \subseteq E(\mathbb{F}_{11})$?
3. What is $\det \rho_\ell(c)$ for complex conjugation $c$?
:::
