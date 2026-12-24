---
title: The Künneth spectral sequence
---

## Homology after a tensor product

Let $C$ be a complex of flat right $R$-modules and $N$ a left $R$-module. The groups $H_n(C)$ do not determine $H_n(C \otimes_R N)$, but they determine a second page.

::: theorem thm:dbcx-kunneth (Künneth spectral sequence) {lean="none: the statement uses the two spectral sequences of a double complex, which Mathlib does not have"}
Let $C$ be a complex of flat right $R$-modules with $C_q = 0$ for all $q < q_0$, and let $N$ be a left $R$-module. There is a spectral sequence
$$ E^2_{p,q} = \operatorname{Tor}_p^R(H_q(C), N) \Rightarrow H_{p+q}(C \otimes_R N) , $$ {#eq:dbcx-kunneth}
the **Künneth spectral sequence**.
:::

::: proof
Let $Q \to N$ be a projective resolution, and let $D_{p,q} = C_q \otimes_R Q_p$, with $d_Q$ in the horizontal and $d_C$ in the vertical direction. The place $(p, q)$ is $0$ for $p < 0$ and for $q < q_0$, so all diagonals are finite. The functor $- \otimes_R Q_p$ is exact, so the column $p$ has the homology $H_q(C) \otimes_R Q_p$. This gives $E^2_{p,q} = \operatorname{Tor}_p^R(H_q(C), N)$ in the first sequence.

The row $q$ is $C_q \otimes_R Q$. Since $C_q$ is flat, its homology is $C_q \otimes_R N$ at $p = 0$ and $0$ elsewhere. So the second sequence has one row, and the limit is $H_n(C \otimes_R N)$.
:::

If all $H_q(C)$ are flat, then only the column $p = 0$ is left, and $H_n(C \otimes_R N) \cong H_n(C) \otimes_R N$.

*Two columns.* Let $N$ have a projective resolution of length $1$. For a principal ideal domain $R$ this is the case for all $N$. Then $Q_p = 0$ for $p \geq 2$. All diagonals are finite, also if $C$ has no bound. The page has the columns $p = 0$ and $p = 1$, and $d^2$ goes two columns to the left, so $E^2 = E^\infty$. As in @prop:spsq-two-columns there are exact sequences
$$ 0 \to H_n(C) \otimes_R N \to H_n(C \otimes_R N) \to \operatorname{Tor}_1^R(H_{n-1}(C), N) \to 0 . $$ {#eq:dbcx-two-columns}
This is @thm:exto-kunneth for a complex $D = N$ in degree $0$, and @fig:dbcx-kunneth shows it.

::: figure fig:dbcx-kunneth {fig=a10-dbcx-kunneth width=0.8}
The Künneth spectral sequence over a principal ideal domain. There are two columns, so there is no room for a differential. Each diagonal has two places, and they are the two ends of the exact sequence for $H_n(C \otimes_R N)$.
:::

::: example ex:dbcx-kunneth-z4 (Infinitely many places and a small limit)
Let $R = \mathbb{Z}/4$, let $C$ be $R \xrightarrow{2} R$ in the degrees $1$ and $0$, and $N = \mathbb{Z}/2$. Then $H_0(C) = R/2R$ and $H_1(C) = 2R$ are isomorphic to $\mathbb{Z}/2$. By @ex:exto-tor-z4 the page has $E^2_{p,q} = \mathbb{Z}/2$ for $q = 0, 1$ and all $p \geq 0$.

The complex $C \otimes_R N$ is $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2$. So $H_0$ and $H_1$ have order $2$, and all other $H_n$ are $0$. The only possible differentials are $d^2\colon E^2_{p,0} \to E^2_{p-2,1}$. The place $(p, 1)$ has the total degree $p + 1$. For $p \geq 1$ nothing may be left there, so $d^2$ is an isomorphism for $p \geq 3$. At the total degree $1$ we have the places $(1, 0)$ and $(0, 1)$, and the first one stays, since no differential meets it. So $(0, 1)$ goes away, and $d^2$ is an isomorphism for $p = 2$ too.
:::

The bound on $C$ is needed. The complex of @eq:chcx-periodic, with $\mathbb{Z}/4$ in each degree and $d = 2$, is an acyclic complex of free modules. So all $E^2_{p,q}$ are $0$. But after the tensor product with $\mathbb{Z}/2$ the differentials are $0$, and the homology is $\mathbb{Z}/2$ in each degree.

::: check chk:dbcx-kunneth
1. Let $C$ be a projective resolution of a right module $M$. What does @eq:dbcx-kunneth say?
2. In @ex:dbcx-kunneth-z4 replace $N$ by $\mathbb{Z}/4$. What is the page?
3. Why does an acyclic complex of flat modules that is $0$ for $q < q_0$ stay acyclic after $- \otimes_R N$?
:::
