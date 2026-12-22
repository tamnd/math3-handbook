---
title: The Bockstein sequence
---

## Cohomology modulo n

Let $C$ be a complex of torsion-free abelian groups and $n \geq 1$. Multiplication by $n$ is a morphism $C \to C$ of complexes, and it is mono, because no $C^i$ has an element of order dividing $n$ except $0$. So
$$ 0 \to C \xrightarrow{\ n\ } C \to C/nC \to 0 $$ {#eq:lexh-n}
is a short exact sequence of complexes. For an abelian group $M$ we write ${}_nM = \{x \in M : nx = 0\}$ for its *$n$-torsion*.

::: proposition prop:lexh-bockstein (Bockstein sequence)
Let $C$ be a complex of torsion-free abelian groups and $n \geq 1$.

1. For each $i$ there is a natural short exact sequence
$$ 0 \to H^i(C)/nH^i(C) \to H^i(C/nC) \xrightarrow{\ \delta\ } {}_nH^{i+1}(C) \to 0 . $$ {#eq:lexh-bockstein}
If $c \in C^i$ satisfies $dc = na$, then $\delta$ sends the class of $c$ to the class of $a$.
2. Let $\beta\colon H^i(C/nC) \to H^{i+1}(C/nC)$ be $\delta$ followed by the reduction modulo $n$. Then $\beta^2 = 0$.
3. $\beta$ is the connecting morphism of the short exact sequence $0 \to C/nC \xrightarrow{n} C/n^2C \to C/nC \to 0$.
:::

::: proof
For part 1 take the long exact sequence of @eq:lexh-n. The morphism that $n$ induces on $H^i(C)$ is multiplication by $n$, since $H^i$ is additive. Its cokernel is $H^i(C)/nH^i(C)$, and on $H^{i+1}(C)$ its kernel is ${}_nH^{i+1}(C)$. Exactness at the three terms between them gives @eq:lexh-bockstein. The formula is @prop:lexh-delta-formula with the lift $b = c$. A morphism $C \to D$ of complexes of torsion-free groups gives a morphism of the sequences @eq:lexh-n, so @prop:lexh-natural gives naturality.

For part 2 let $\rho\colon H^i(C) \to H^i(C/nC)$ be the reduction, in every degree. Then $\beta^2 = \rho\,(\delta\rho)\,\delta$, and $\delta\rho = 0$ since the long sequence is exact.

For part 3, multiplication by $n$ is well defined and mono from $C/nC$ to $C/n^2C$, because $C$ is torsion-free. The reductions $C \to C/nC$ and $C \to C/n^2C$ and the identity of $C/nC$ form a morphism from @eq:lexh-n to the new sequence. By @prop:lexh-natural the new connecting morphism is $\rho\delta = \beta$.
:::

The morphism $\beta$ is the **Bockstein homomorphism**. By part 3 it needs only the complex $C/n^2C$. For $n = p$ prime, $H(C/pC)$ is a graded vector space with a differential $\beta$ of degree $1$.

## The opening question

For a chain complex, @eq:lexh-bockstein reads
$$ 0 \to H_i(C)/nH_i(C) \to H_i(C/nC) \to {}_nH_{i-1}(C) \to 0 . $$ {#eq:lexh-bockstein-chain}
Take $n = 2$ and the homology $\mathbb{Z}, \mathbb{Z}/2, 0$ of @eq:lexh-opening. The quotients $H_i/2H_i$ have the dimensions $1, 1, 0$, and the torsion groups ${}_2H_{i-1}$ in the same degrees $i = 0, 1, 2$ have the dimensions $0, 0, 1$. So the homology of $C/2C$ has the dimensions $1, 1, 1$, for every complex of torsion-free groups with this homology. The integral homology determines the size of the homology modulo $n$.

It works for all complexes of torsion-free groups with finitely generated cohomology. A summand $\mathbb{Z}$ of $H^i(C)$ gives $\mathbb{Z}/n$ in $H^i(C/nC)$. A summand $\mathbb{Z}/m$ gives $\mathbb{Z}/\gcd(m, n)$ in two degrees: in $H^i(C/nC)$ as a quotient, and in $H^{i-1}(C/nC)$ as torsion. Chapter 5 shows that @eq:lexh-bockstein splits when the $C^i$ are free, but there is no natural choice of the splitting.

## What the Bockstein homomorphism sees

::: example ex:lexh-four (A class of order four)
Let $C$ be $\mathbb{Z} \xrightarrow{4} \mathbb{Z}$ in the degrees $0$ and $1$, and let $n = 2$. Then $H^0(C) = 0$ and $H^1(C) = \mathbb{Z}/4$. The complex $C/2C$ is $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2$, so $H^0(C/2C) = H^1(C/2C) = \mathbb{Z}/2$. This agrees with @eq:lexh-bockstein, since ${}_2(\mathbb{Z}/4) = \{0, 2\}$ and $(\mathbb{Z}/4)/2(\mathbb{Z}/4)$ have two elements each.

Let $c = 1$ be the generator of $C^0$. Then $dc = 4 = 2 \cdot 2$, so $\delta[c]$ is the class of $2$ in $\mathbb{Z}/4$. It is not $0$. But its reduction modulo $2$ is $0$, so $\beta = 0$.
:::

::: figure fig:lexh-bockstein {fig=a10-lexh-bockstein width=0.95}
Two traces of a cyclic group modulo $2$. Left: for $H^1(C) = \mathbb{Z}/2$, the morphism $\beta$ joins the two traces. Right: for $H^1(C) = \mathbb{Z}/4$, the lower class goes to $2$ in $\mathbb{Z}/4$, whose reduction is $0$, and $\beta$ does not see the pair.
:::

For $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ the same computation gives $dc = 2 \cdot 1$, and $\beta$ is an isomorphism. @fig:lexh-bockstein compares the two. In general, let $p$ be a prime and let $H^{i+1}(C)$ be finitely generated. The rank of $\beta$ on $H^i(C/pC)$ is the number of summands $\mathbb{Z}/p$ in the decomposition of $H^{i+1}(C)$ into cyclic groups of prime power or infinite order. Each summand $\mathbb{Z}/p^k$ of it has one element of order $p$ up to multiples, namely $p^{k-1}$, and its reduction modulo $p$ is not $0$ exactly when $k = 1$. The summands with $k = 2$ need a second operation, on the cohomology of $\beta$. This leads to an exact couple (@exr:lexh-couple) and to the spectral sequences of Chapter 8.

::: check chk:lexh-bockstein
1. Let $H^i(C) = \mathbb{Z}/6$ for $i = 3$ and $0$ otherwise, for a complex $C$ of torsion-free groups. Find the orders of the groups $H^i(C/4C)$.
2. Why does @prop:lexh-bockstein need that the $C^i$ are torsion-free? Test it on $C = \mathbb{Z}/2$ in degree $0$ with $n = 2$.
3. In @ex:lexh-four, what are $\delta$ and $\beta$ for $n = 4$?
:::
