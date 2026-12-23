---
title: Tables
---

## Coprime orders

::: proposition prop:grss-coprime (Coprime orders) {lean="none: the statement uses the Lyndon Hochschild Serre spectral sequence, which Mathlib does not have"}
Let $N$ and $Q = G/N$ be finite groups of coprime orders. For each $G$-module $A$ and each $n \geq 1$ there is a split exact sequence
$$ 0 \to H^n(Q, A^N) \xrightarrow{\ \operatorname{inf}\ } H^n(G, A) \xrightarrow{\ \operatorname{res}\ } H^n(N, A)^Q \to 0 . $$ {#eq:grss-coprime}
:::

@exr:grss-coprime asks for the proof: the interior of the page is $0$, and no differential from the left edge to the lower edge can be nonzero. For $G = S_3$ and $A = \mathbb{Z}$ this proves that the last line of the table in @ex:grss-opening is $H^n(S_3, \mathbb{Z})$. @fig:grss-s3 shows the page.

::: figure fig:grss-s3 {fig=a10-grss-s3 width=0.95}
The second page for $C_3$ in $S_3$ with $A = \mathbb{Z}$. The dots are $0$. The groups on a diagonal $p + q = n$ give $H^n(S_3, \mathbb{Z})$. The gray diagonal has the total degree $4$ and the order $6$.
:::

::: example ex:grss-dihedral (Dihedral groups)
Let $\ell$ be an odd prime and let $D_\ell$ be the group of order $2\ell$ of the symmetries of a regular polygon with $\ell$ corners. Its rotations form $N = C_\ell$, and a reflection acts on $N$ by $s \mapsto s^{-1}$. As for $S_3 = D_3$, a reflection acts on $H^{2k}(C_\ell, \mathbb{Z}) = \mathbb{Z}/\ell$ by $(-1)^k$. So for $n \geq 1$
$$ H^n(D_\ell, \mathbb{Z}) \cong \begin{cases} \mathbb{Z}/2\ell & \text{if } n \equiv 0 \pmod 4 , \\ \mathbb{Z}/2 & \text{if } n \equiv 2 \pmod 4 , \\ 0 & \text{if } n \text{ is odd} . \end{cases} $$ {#eq:grss-dihedral}
The computer can make such tables for a cyclic normal subgroup and a cyclic quotient of coprime orders. The function `Page` in `examples/A10/grss/lhs.go` does it for each action of the quotient, and its test compares the result with the bar complex.
:::

## The first differential of an extension

If the orders are not coprime, the differentials matter. Let $N$ be abelian. Then $Q$ acts on $N$ by $xn = gng^{-1}$ for $g \in G$ over $x$, and $G$ is an extension of $N$ by $Q$. By @thm:grco-extensions it has a class $c \in H^2(Q, N)$. A homomorphism $\varphi\colon N \to A$ of $Q$-modules gives a class $\varphi_\ast c \in H^2(Q, A)$.

::: proposition prop:grss-transgression (The transgression of an extension) {lean="none: the statement uses the Lyndon Hochschild Serre spectral sequence, which Mathlib does not have"}
Let $N$ be abelian, and let $A$ be a $Q$-module. The transgression $d_2\colon H^1(N, A)^Q \to H^2(Q, A)$ is the map
$$ \operatorname{Hom}_Q(N, A) \to H^2(Q, A) , \qquad \varphi \mapsto -\varphi_\ast c . $$ {#eq:grss-transgression}
:::

@exr:grss-transgression leads to the proof. A homomorphism $\varphi$ with $\varphi_\ast c \neq 0$ does not survive. This means that $\varphi$ is not the restriction of a crossed homomorphism on $G$ (@fig:grss-transgression).

::: figure fig:grss-transgression {fig=a10-grss-transgression width=0.95}
The transgression for $C_2$ in a group of order $4$, with $A = \mathbb{F}_2$. Each place is $\mathbb{F}_2$. Left: for $C_4$ the class $c$ is not $0$, and each arrow is an isomorphism $d_2$. The filled places survive. Right: for $C_2 \times C_2$ all differentials are $0$.
:::

::: example ex:grss-order-four (Two groups of order four)
Let $N = C_2$ be a subgroup of $G$ with $Q = C_2$, and $A = \mathbb{F}_2$. In both cases all $E_2^{p,q}$ are $\mathbb{F}_2$. There is one homomorphism $\varphi \neq 0$, and $H^2(Q, \mathbb{F}_2) = \mathbb{F}_2$.

*The group $C_4$.* It does not split over $N$, so $c \neq 0$ and $d_2\varphi = -\varphi_\ast c \neq 0$. So the place $(0, 1)$ and the place $(2, 0)$ are $0$ on page $3$. The spectral sequence has products, which on page $2$ are the cup products up to sign [@hochschildserre1953]. We use this without proof. Here $E_2 = \mathbb{F}_2[x] \otimes \mathbb{F}_2[t]$, with $x$ at $(1, 0)$, with $t = \varphi$ at $(0, 1)$, and with $d_2t = x^2$. By @eq:spsq-leibniz this one value determines all others: $d_2(x^pt^q) = q\,x^{p+2}t^{q-1}$. So $d_2\colon E_2^{p,q} \to E_2^{p+2,q-1}$ is an isomorphism for odd $q$, and it is $0$ for even $q$. Only the places $(0, q)$ and $(1, q)$ with even $q$ survive. This is one place in each total degree, in agreement with $H^n(C_4, \mathbb{F}_2) \cong \mathbb{F}_2$.

*The group $C_2 \times C_2$.* Now $c = 0$. By the Künneth theorem $\dim H^n(G, \mathbb{F}_2) = n + 1$. This is the number of places with $p + q = n$, so all differentials are $0$.
:::

## From the limit back to the page

We can also use a known limit to learn about $Q$.

::: example ex:grss-periodic (The infinite cyclic group)
Let $G = \mathbb{Z}$, $N = m\mathbb{Z}$ and $Q = C_m$ with $m \geq 2$, and let $A$ be a $C_m$-module. The groups $G$ and $N$ are free, so their cohomology is $0$ from the degree $2$ on. By @thm:grco-free and @prop:grss-action-rows both $H^0(N, A) = A$ and $H^1(N, A) = \operatorname{Hom}(m\mathbb{Z}, A) \cong A$ are the module $A$, because $N$ is central. So the page has two equal rows $H^p(C_m, A)$. The long exact sequence of @prop:spsq-two-rows is
$$ \cdots \to H^{n}(\mathbb{Z}, A) \to H^{n-1}(C_m, A) \xrightarrow{\ d_2\ } H^{n+1}(C_m, A) \to H^{n+1}(\mathbb{Z}, A) \to \cdots . $$
For $n \geq 2$ the outer groups are $0$, and $d_2$ is an isomorphism. For $n = 1$ it is onto. So the cohomology of $C_m$ has the period $2$ in positive degrees, and we have found this without the periodic resolution.
:::

::: check chk:grss-tables
1. Let $G = D_\ell$ as in @ex:grss-dihedral. Find $H^n(D_\ell, \mathbb{F}_\ell)$ for $n \leq 4$. (A reflection acts on $H^q(C_\ell, \mathbb{F}_\ell) \cong \mathbb{F}_\ell$ as $-1$ for $q = 1, 2$ and as $1$ for $q = 3, 4$.)
2. Why is $d_2\varphi = 0$ in @prop:grss-transgression if $G$ is a semidirect product of $N$ and $Q$?
3. Use @ex:grss-periodic with $A = \mathbb{Z}$ to find $H^n(C_m, \mathbb{Z})$ from $H^1(C_m, \mathbb{Z}) = 0$ and $H^2(C_m, \mathbb{Z})$.
:::
