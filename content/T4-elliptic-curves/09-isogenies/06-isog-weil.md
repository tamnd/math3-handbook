---
title: The Weil pairing and the Tate module
---

In this section $n \geq 2$ and $p \nmid n$, so $E[n] \cong (\mathbb{Z}/n)^2$ by @prop:isog-deg-n. The proof of @thm:ecff-structure took on credit a pairing on $E[n]$ with values in the roots of unity. We now define it, but we cite its bilinearity and nondegeneracy.

## Miller's functions

For points $R$ and $S$ of $E$, let $\ell_{R,S}$ be the line through $R$ and $S$, the tangent if $R = S$, written as $y - \lambda x - c$. When $R = -S \neq O$ the line is vertical, and we put $\ell_{R,S} = x - x_R$. Let $v_R = x - x_R$ for $R \neq O$, and $v_O = 1$. Fix $P \in E[n]$ of order $n$. *Miller's functions* are
$$ f_{1,P} = 1 , \qquad f_{i+1,P} = f_{i,P} \, \frac{\ell_{iP,P}}{v_{(i+1)P}} \quad (1 \leq i < n) . $$ {#eq:isog-miller}
The line $\ell_{iP,P}$ meets $E$ at $iP$, $P$ and $-(i+1)P$, and $v_{(i+1)P}$ meets it at $\pm(i+1)P$. So the new factor has zeros at $iP$ and $P$ and poles at $(i + 1)P$ and $O$. By induction, $f_{i,P}$ has a zero of order $i$ at $P$, a pole at $iP$ and a pole of order $i - 1$ at $O$. For $i = n$ we have $nP = O$, so $f_{n,P}$ has a zero of order $n$ at $P$, a pole of order $n$ at $O$, and no other zeros or poles.

::: definition def:isog-weil-pairing (Weil pairing)
Let $P, Q \in E[n]$ both have order $n$, with $Q \notin \langle P \rangle$. The **Weil pairing** of $P$ and $Q$ is
$$ e_n(P, Q) = (-1)^n \frac{f_{n,P}(Q)}{f_{n,Q}(P)} . $$ {#eq:isog-weil}
:::

Since $Q \notin \langle P \rangle$, the point $Q$ is not a zero or pole of any factor in @eq:isog-miller. Also $P \notin \langle Q \rangle$, so the quotient is defined. Part 1 of the next theorem extends $e_n$ to all of $E[n]$. Miller proved that @eq:isog-weil agrees with Weil's definition [@miller2004].

::: theorem thm:isog-weil-properties (Properties of the Weil pairing)
Let $E$ be an elliptic curve over $K$ and $p \nmid n$. Let $\mu_n \subseteq \overline{K}^{\times}$ be the group of $n$-th roots of 1.

1. $e_n$ extends to a map $E[n] \times E[n] \to \mu_n$ that is bilinear in $P$ and in $Q$. For $P \in E[mn]$ and $Q \in E[n]$, $e_{mn}(P, Q) = e_n(mP, Q)$.
2. $e_n(P, P) = 1$, so $e_n(Q, P) = e_n(P, Q)^{-1}$.
3. If $e_n(P, Q) = 1$ for all $Q \in E[n]$, then $P = O$. The values fill $\mu_n$.
4. For every automorphism $\sigma$ of $\overline{K}$ over $K$, $e_n(\sigma P, \sigma Q) = \sigma(e_n(P, Q))$.
5. If $\phi : E \to E'$ is an isogeny, $P \in E[n]$ and $Q' \in E'[n]$, then $e'_n(\phi P, Q') = e_n(P, \hat{\phi}Q')$. In particular $e_n(\alpha P, \alpha Q) = e_n(P, Q)^{\deg \alpha}$ for $\alpha \in \operatorname{End}(E)$.
:::

::: proof
Part 4 follows from the definition. The coefficients of $E$ lie in $K$, so $\sigma$ maps the lines for $P$ to those for $\sigma P$. Hence $f_{n,\sigma P}(\sigma Q) = \sigma(f_{n,P}(Q))$, and the same with $P$ and $Q$ swapped.

The second claim of part 5 follows from the first: $e_n(\alpha P, \alpha Q) = e_n(P, \hat{\alpha}\alpha Q) = e_n(P, Q)^{\deg \alpha}$, by bilinearity. The second claim of part 3 follows from the first. Take a basis $P_1, Q_1$ of $E[n]$ and put $\zeta = e_n(P_1, Q_1)$. By parts 1 and 2 every value is $\zeta^{ad - bc}$ for integers $a, b, c, d$, so the image is $\langle \zeta \rangle$, of order $m$ say. Then $e_n(mP, Q) = e_n(P, Q)^m = 1$ for all $Q$, so $mP = O$ for all $P \in E[n]$, and $m = n$. In part 2, the second claim follows from the first by expanding $e_n(P + Q, P + Q) = 1$.

We cite part 1 and the first claims of parts 2, 3 and 5 from [@silverman2009, Propositions III.8.1 and III.8.2] and [@washington2008, Theorem 11.7]. There the pairing of $S$ and $T$ is $g(X + S)/g(X)$, for a function $g$ with $g(X)^n = f_{n,T}(nX)$. It is @eq:isog-weil or its inverse [@miller2004], and the cited claims hold for both.
:::

For the Frobenius endomorphism of a curve over $\mathbb{F}_q$, part 5 gives $e_n(\varphi P, \varphi Q) = e_n(P, Q)^{\deg \varphi} = e_n(P, Q)^q$. With bilinearity and part 3, this is what @thm:ecff-structure used.

::: algorithm alg:isog-miller (The Weil pairing by Miller's functions)
Input: $P, Q \in E[n]$ of order $n$ with $Q \notin \langle P \rangle$.
1. for $(A, B)$ in $(P, Q)$ and $(Q, P)$:
2. | $h \gets 1$; $R \gets A$
3. | for $i = 1, \dots, n - 1$: $h \gets h \cdot \ell_{R,A}(B)/v_{R + A}(B)$; $R \gets R + A$
4. | record $h$ as $f_{n,A}(B)$
5. return $(-1)^n f_{n,P}(Q)/f_{n,Q}(P)$
:::

The loop takes $n - 1$ steps. Miller's own algorithm follows the binary digits of $n$ and takes $O(\log n)$ steps [@miller2004], which makes the MOV attack of Chapter 7 practical.

```go file=examples/T4/isogeny/miller.go region=miller
// MillerF returns f_{n,P}(Q), where f_{1,P} = 1 and f_{i+1,P} =
// f_{i,P} l_{iP,P}/v_{(i+1)P}. The divisor of f_{n,P} is n(P) - n(O)
// when nP = O.
func MillerF[E any](c *ellcurve.Curve[E], n int, P, Q ellcurve.Point[E]) (E, error) {
    F := c.F
    val, R := F.One(), P
    for i := 1; i < n; i++ {
        if R.Inf {
            return val, ErrOrder
        }
        s, err := step(c, R, P, Q)
        if err != nil {
            return val, err
        }
        if F.Equal(s, F.Zero()) {
            return val, ErrDependent
        }
        val = F.Mul(val, s)
        if R, err = c.Add(R, P); err != nil {
            return val, err
        }
    }
    if !R.Inf {
        return val, ErrOrder
    }
    return val, nil
}

```

Take $y^2 = x^3 + 2$ over $\mathbb{F}_7$. It has 9 points, and each has order dividing 3, so $E(\mathbb{F}_7) = E[3]$. Let $P = (0, 3)$ and $Q = (3, 1)$, so $P + Q = (6, 1)$. Since $2P = -P$, we have $\ell_{2P,P} = v_{2P}$, so $f_{3,P} = \ell_{P,P}$ is the tangent at $P$. The slope there is $3x_P^2/(2y_P) = 0$, so $f_{3,P} = y - 3$. The tangent at $Q$ has slope $27/2 = 3$, so $f_{3,Q} = y - 3x + 1$. Then
$$ e_3(P, Q) = - \frac{f_{3,P}(Q)}{f_{3,Q}(P)} = - \frac{1 - 3}{3 - 0 + 1} = \frac{2}{4} = 4 , $$
a primitive cube root of 1 in $\mathbb{F}_7$. By bilinearity $e_3(aP + bQ, cP + dQ) = 4^{ad - bc}$, and @fig:isog-weil shows the values on three points.

::: figure fig:isog-weil {fig=t4-isog-weil width=0.55}
The values $e_3(S, T)$ on $y^2 = x^3 + 2$ over $\mathbb{F}_7$, for $S$ and $T$ among $P = (0, 3)$, $Q = (3, 1)$ and $P + Q = (6, 1)$. The diagonal holds 1, and the other six entries are $4$ and $2$, three of each.
:::

::: proposition prop:isog-roots-of-unity (Torsion forces roots of unity)
If $E[n] \subseteq E(K)$ with $p \nmid n$, then $\mu_n \subseteq K$. So $E[n] \not\subseteq E(\mathbb{Q})$ for $n \geq 3$, and $n \mid q - 1$ when $E[n] \subseteq E(\mathbb{F}_q)$ and $p \nmid n$.
:::

The proof is @exr:isog-roots-of-unity. Over $\mathbb{Q}$ it agrees with the list of @thm:tors-mazur.

## The Tate module

Let $\ell \neq p$ be prime. The map $\ell : E[\ell^{k+1}] \to E[\ell^k]$ is onto, since $E[\ell^{k+1}] \cong (\mathbb{Z}/\ell^{k+1})^2$.

::: definition def:isog-tate-module (Tate module)
The **Tate module** of $E$ at $\ell$ is the inverse limit
$$ T_\ell(E) = \varprojlim E[\ell^k] = \{ (P_1, P_2, \dots) : P_k \in E[\ell^k], \ \ell P_{k+1} = P_k \} , $$
with coordinatewise addition. It is a $\mathbb{Z}_\ell$-module: for $c = (c_k)$ in $\mathbb{Z}_\ell = \varprojlim \mathbb{Z}/\ell^k$ put $c(P_k) = (c_kP_k)$.
:::

Choose a basis $P_1, Q_1$ of $E[\ell]$. Given a basis $P_k, Q_k$ of $E[\ell^k]$, pick $P_{k+1}, Q_{k+1}$ with $\ell P_{k+1} = P_k$ and $\ell Q_{k+1} = Q_k$, so $\ell^kP_{k+1} = P_1$ and $\ell^kQ_{k+1} = Q_1$. The group $H$ they generate maps onto $E[\ell^k]$ and contains the kernel $E[\ell]$, so $\#H = \ell^{2k + 2}$ and $H = E[\ell^{k+1}]$. With these compatible bases, $(c_k, d_k) \mapsto (c_kP_k + d_kQ_k)$ is an isomorphism $\mathbb{Z}_\ell^2 \to T_\ell(E)$. @fig:isog-tate-tower draws the first three groups for $\ell = 2$.

::: figure fig:isog-tate-tower {fig=t4-isog-tate-tower width=0.9}
The groups $E[2]$, $E[4]$ and $E[8]$ behind $T_2(E)$, as grids of 4, 16 and 64 dots, where $(a, b)$ stands for $aP_k + bQ_k$. The two arrows are multiplication by 2. In each grid the 4 tinted dots form $E[2]$.
:::

Now let $E$ be defined over $\mathbb{Q}$ and $\sigma$ in the absolute Galois group $G_{\mathbb{Q}}$ of @sec:igal-absolute. It commutes with the group law, so it acts on $T_\ell(E)$ by $\mathbb{Z}_\ell$-linear maps. Its matrix in the basis above, with images as columns, is $\rho_\ell(\sigma) \in \operatorname{GL}_2(\mathbb{Z}_\ell)$.

::: proposition prop:isog-galois-gl2 (The Galois representation on the Tate module)
The map $\rho_\ell : G_{\mathbb{Q}} \to \operatorname{GL}_2(\mathbb{Z}_\ell)$ is a homomorphism. It is continuous for the Krull topology of @def:igal-krull and the $\ell$-adic topology, and $\det \rho_\ell = \chi_\ell$. Here the cyclotomic character $\chi_\ell$ is the restriction $G_{\mathbb{Q}} \to \operatorname{Gal}(\mathbb{Q}(\zeta_{\ell^\infty})/\mathbb{Q})$ followed by the isomorphism onto $\mathbb{Z}_\ell^{\times}$ of @thm:igal-cyclotomic.
:::

::: proof
The action is by group automorphisms, so $\rho_\ell$ is a homomorphism. The basic open subgroups of $\operatorname{GL}_2(\mathbb{Z}_\ell)$ are the matrices congruent to $I$ modulo $\ell^k$. Their preimage is $\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q}(E[\ell^k]))$, which is open in the sense of @def:igal-krull, since $\mathbb{Q}(E[\ell^k])$ is finite and Galois by @prop:ctor-galois-torsion.

Let $\zeta_k = e_{\ell^k}(P_k, Q_k)$, a primitive $\ell^k$-th root of 1 by part 3 of @thm:isog-weil-properties. If $\sigma P_k = aP_k + cQ_k$ and $\sigma Q_k = bP_k + dQ_k$, parts 1, 2 and 4 give
$$ \sigma(\zeta_k) = e_{\ell^k}(aP_k + cQ_k, \ bP_k + dQ_k) = \zeta_k^{ad - bc} . $$
By the two claims of part 1, $\zeta_{k+1}^\ell = e_{\ell^{k+1}}(P_{k+1}, Q_k) = e_{\ell^k}(P_k, Q_k) = \zeta_k$. So $\det \rho_\ell(\sigma)$ is the element of $\mathbb{Z}_\ell^{\times}$ by which $\sigma$ acts on all $\ell$-power roots of 1, which is $\chi_\ell(\sigma)$.
:::

::: check chk:isog-weil
1. In the example over $\mathbb{F}_7$, find $e_3(2P, Q)$ and $e_3(P + Q, P - Q)$.
2. Can $E[4] \subseteq E(\mathbb{F}_{13})$? Can $E[4] \subseteq E(\mathbb{F}_{11})$?
3. What is $\det \rho_\ell(c)$ for complex conjugation $c$?
:::
