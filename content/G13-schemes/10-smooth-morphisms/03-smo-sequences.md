---
title: Two exact sequences
---

## The sequences

A chain of rings $A \to B \to C$ gives three modules of differentials. How are they related? The first sequence below is the chain rule. The second one describes a closed subscheme.

::: theorem thm:smo-sequences (Two exact sequences) {lean="none: this library has only the first exact sequence"}
Let $A \to B \to C$ be homomorphisms of rings.

1. The sequence of $C$-modules
$$ C \otimes_B \Omega_{B/A} \xrightarrow{\ \alpha\ } \Omega_{C/A} \to \Omega_{C/B} \to 0, \qquad \alpha(c \otimes db) = c\,db , $$ {#eq:smo-first}
is exact. The map $\alpha$ is injective with a direct summand as image exactly when, for each $C$-module $M$, each $A$-derivation $B \to M$ extends to an $A$-derivation $C \to M$.
2. Let $C = B/J$. Then $\Omega_{C/B} = 0$, and the sequence of $C$-modules
$$ J/J^2 \xrightarrow{\ \beta\ } C \otimes_B \Omega_{B/A} \xrightarrow{\ \alpha\ } \Omega_{C/A} \to 0, \qquad \beta(b) = 1 \otimes db , $$ {#eq:smo-second}
is exact. The map $\beta$ is injective with a direct summand as image exactly when there is a homomorphism of $A$-algebras $s : C \to B/J^2$ whose composition with $B/J^2 \to C$ is the identity.
:::

::: proof
*Part 1.* The generators and relations of $\Omega_{C/B}$ are those of $\Omega_{C/A}$, together with the relations $db = 0$ for $b \in B$. So $\Omega_{C/B}$ is the quotient of $\Omega_{C/A}$ by the submodule that the $db$ generate, and this is the image of $\alpha$.

A linear map $C \otimes_B \Omega_{B/A} \to M$ is an $A$-derivation $B \to M$, and a linear map $\Omega_{C/A} \to M$ is an $A$-derivation $C \to M$. The composition with $\alpha$ is the restriction of the derivation. If $\alpha$ has a linear map $\rho$ with $\rho\alpha = 1$, then each linear map $u$ on $C \otimes_B \Omega_{B/A}$ is $(u\rho)\alpha$, so each derivation extends. Conversely, let $M = C \otimes_B \Omega_{B/A}$ and extend the derivation $b \mapsto 1 \otimes db$. The extension is a linear map $\rho$ on $\Omega_{C/A}$ with $\rho\alpha = 1$.

*Part 2, exactness.* We have $\Omega_{C/B} = 0$ since $d\bar{b} = 0$ for all $b \in B$. For $b, b' \in J$ the element $1 \otimes d(bb') = \bar{b} \otimes db' + \bar{b}' \otimes db$ is $0$. For $c \in B$ and $b \in J$ we have $1 \otimes d(cb) = \bar{c} \otimes db$. So $\beta$ is well defined and linear, and $\alpha\beta = 0$. Let $Q$ be the cokernel of $\beta$. The derivation $B \to Q$, $b \mapsto 1 \otimes db$, is $0$ on $J$, so it gives a derivation $C \to Q$ and a linear map $\Omega_{C/A} \to Q$. This map is inverse to $Q \to \Omega_{C/A}$, since both keep the classes of the $db$.

*Part 2, splitting.* Let $s$ be given. Put $D(b) = b - s(\bar{b}) \in J/J^2$ for $b \in B$. In the ring $B/J^2$ we have
$$ D(bb') = bb' - s(\bar{b})s(\bar{b}') = b\,D(b') + s(\bar{b}')\,D(b) = \bar{b}\,D(b') + \bar{b}'D(b) . $$
So $D$ is an $A$-derivation $B \to J/J^2$ with $D(b) = b$ for $b \in J$. It gives a linear map $\rho$ on $C \otimes_B \Omega_{B/A}$ with $\rho\beta = 1$. Conversely, let $\rho\beta = 1$, and put $D(b) = \rho(1 \otimes db)$. The map $b \mapsto b - D(b)$ from $B$ to $B/J^2$ is a homomorphism of $A$-algebras, because the products $D(b)D(b')$ are $0$. It is $0$ on $J$, so it gives $s$.
:::

::: example ex:smo-not-injective (The left maps can have a kernel)
*The first sequence.* Let $k$ be any field and $B = k[t^2, t^3] \subset C = k[t]$. With $x = t^2$ and $y = t^3$ the ring $B$ is the cusp $y^2 = x^3$. By @ex:smo-node-cusp the module $C \otimes_B \Omega_{B/k}$ has the generators $dx$, $dy$ and the one relation $t^3(2\,dy - 3t\,dx) = 0$. The element $\omega = 3t\,dx - 2\,dy$ is not a multiple of the relation, since $t^3$ is not a unit. So $\omega \neq 0$. But $\alpha(\omega) = 3t \cdot 2t\,dt - 2 \cdot 3t^2dt = 0$ in $\Omega_{C/k}$.

*The second sequence.* Let $C = k[x]/(x^2)$ and $J = (x^2) \subset B = k[x]$. Then $J/J^2$ is free over $C$ with the basis $x^2$, and $\beta(x^2) = 2x\,dx$. So the class of $x^3$ is not $0$, but $\beta(x^3) = 2x^2dx = 0$.
:::

The kernel of the first kind is visible on the cusp itself. In $\Omega_{B/k}$ consider
$$ \omega = 3y\,dx - 2x\,dy, \qquad y\,\omega = 3x^3dx - x(2y\,dy) = 3x^3dx - 3x^3dx = 0 . $$ {#eq:smo-torsion}
Still, $\omega \neq 0$. Otherwise $(3y, -2x) = c\,(-3x^2, 2y)$ for some $c \in B$. In $k(t)$ this gives $c = -1/t$, from the second entry if $2 \neq 0$ in $k$ and from the first if $2 = 0$. But $-1/t \notin B$. So $\Omega_{B/k}$ has a torsion element, although $B$ is a domain. The map to $k(t) \otimes \Omega_{B/k}$ kills it.

## Localization and base change

::: proposition prop:smo-base-change (Localization and base change) {lean="none: this library has the base change in part 3, but not the localizations in parts 1 and 2"}
Let $A \to B$ be a homomorphism of rings.

1. Let $T$ be a multiplicative subset of $B$. Then $T^{-1}\Omega_{B/A} \to \Omega_{T^{-1}B/A}$ is an isomorphism.
2. Let $A \to A_1$ be a localization of $A$ through which $A \to B$ factors. Then $\Omega_{B/A} = \Omega_{B/A_1}$.
3. Let $A \to A'$ be any homomorphism and $B' = A' \otimes_A B$. Then $A' \otimes_A \Omega_{B/A} \to \Omega_{B'/A'}$, $a' \otimes db \mapsto a'\,d(1 \otimes b)$, is an isomorphism.
:::

::: proof
1. Let $C = T^{-1}B$, let $M$ be a $C$-module and $D : B \to M$ an $A$-derivation. The homomorphism $B \to C \oplus M$, $b \mapsto (b, D(b))$, sends each $t \in T$ to a unit, since $(t, m)$ has the inverse $(t^{-1}, -t^{-2}m)$. So it extends in one way to $C$, and $D$ extends in one way to a derivation of $C$. By @thm:smo-sequences, $\alpha$ is injective. Its cokernel $\Omega_{C/B}$ is $0$, because $0 = d(t \cdot t^{-1}) = t\,d(t^{-1})$ in it.
2. Let $a \in A$ become a unit in $A_1$. Then $0 = d(a \cdot a^{-1}) = a\,d(a^{-1})$ in $\Omega_{B/A}$. So $d$ is $0$ on the image of $A_1$ already.
3. A presentation of $B$ over $A$ is a presentation of $B'$ over $A'$, with the same Jacobian matrix. Apply @prop:smo-jacobian.
:::

Part 3 says that the fibres of $\Omega$ can be computed on the fibres of the morphism. For $\mathbb{Z}[i]$ and $A' = \mathbb{F}_p$ we get $\Omega = 0$ for odd $p$. For $p = 2$ we get $\mathbb{F}_2[x]/(x^2 + 1)$, a free module of rank $1$ over itself.

::: check chk:smo-sequences
1. Compute the sequence @eq:smo-first for $\mathbb{Z} \to \mathbb{Z}[x] \to \mathbb{Z}[x, y]$. Does it split?
2. Compute @eq:smo-second for $A = k$, $B = k[x]$ and $J = (x)$. Give a map $s$.
3. Let $p$ be a prime. Show that $\mathbb{Z}/p^2 \to \mathbb{F}_p$ has no section $s$. What is $\beta$ for $A = B = \mathbb{Z}$ and $J = (p)$?
4. Let $B = k[x]/(x^n)$ with $n \ge 1$. For which characteristics of $k$ is $\Omega_{B/k}$ free of rank $1$ over $B$?
:::
