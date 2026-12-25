---
title: Exercises
---

::: exercise exr:exto-table {level=1}
Compute $\operatorname{Tor}_i^{\mathbb{Z}}$ and $\operatorname{Ext}_{\mathbb{Z}}^i$ for the pairs $(\mathbb{Z}/12, \mathbb{Z}/18)$, $(\mathbb{Z}/12, \mathbb{Z})$ and $(\mathbb{Z}, \mathbb{Z}/12)$ and all $i$.
:::

::: exercise exr:exto-sums {level=1}
Let $M = \bigoplus_a M_a$ be a direct sum of right modules. Show that $\operatorname{Tor}_i^R(M, N) \cong \bigoplus_a \operatorname{Tor}_i^R(M_a, N)$. What is $\operatorname{Tor}_i^R(M, N)$ for a free module $M$?
:::

::: exercise exr:exto-koszul-two {level=1}
Write the Koszul complex on $(x, y)$ over $S = k[x, y]$ with all signs, and check $d^2 = 0$. Then compute $H_i(x, y; S/(xy))$ for all $i$, with a cycle for each class.
:::

::: exercise exr:exto-free-quotient {level=1}
Let $B$ be an abelian group. Show that every extension of $\mathbb{Z}$ by $B$ splits. How many classes of extensions of $\mathbb{Z}/m$ by $B$ are there when $B$ is $\mathbb{Z}$, $\mathbb{Q}$ or $\mathbb{Z}/m$?
:::

::: exercise exr:exto-filtered {level=2}
Show that $\operatorname{Tor}_i^R(M, -)$ keeps filtered colimits. Deduce that a filtered colimit of flat modules is flat. (Hint: use @thm:exto-tor-balance and @prop:lexh-filtered.)
:::

::: exercise exr:exto-four {level=2}
1. List the classes of extensions of $\mathbb{Z}/4$ by $\mathbb{Z}/2$, and their groups.
2. Do the same for extensions of $\mathbb{Z}/4$ by $\mathbb{Z}/4$. Which classes have order $2$ in $\operatorname{Ext}^1$, and what is the Baer sum of two extensions with the group $\mathbb{Z}/16$?
:::

::: exercise exr:exto-truncated {level=2}
Let $R = k[x]/(x^3)$. Compute $\operatorname{Ext}_R^n(k, k)$ for all $n$. Show that the Ext algebra of $k$ is $k[\xi, \eta]/(\xi^2)$ with $\xi$ in degree $1$ and $\eta$ in degree $2$. (Hint: lift both classes to morphisms of the resolution.)
:::

::: exercise exr:exto-order {level=2}
Let $R = k[x, y, z]$. Show that the sequence $x,\ y(1 - x),\ z(1 - x)$ is regular on $R$, and that $y(1 - x),\ z(1 - x),\ x$ is not. What is the Koszul homology of both?
:::

::: exercise exr:exto-product-ring {level=2}
Show that $\operatorname{gl.dim}(R \times R') = \max(\operatorname{gl.dim} R, \operatorname{gl.dim} R')$ for rings $R, R' \neq 0$.
:::

::: exercise exr:exto-two-quadrics {level=2}
Let $S$, $q_1$ and $q_3$ be as in @ex:exto-cubic.

1. Find the minimal graded free resolution and the Hilbert series of $S/(q_1, q_3)$.
2. Compare $\dim (S/(q_1, q_3))_j$ with $\dim (S/I)_j$. Which line in projective space explains the difference?
:::

::: exercise exr:exto-yoneda-product {level=3}
Prove @prop:exto-yoneda-product. (Hint: for part 2 let $\varphi\colon P \to X$ and $\psi\colon Q \to Y$ be lifts as in @lem:exto-yoneda-class, and let $t\colon P \to Q$ lower the degree by $p$ and lift $\varphi_p$. Then join $\varphi$ and $\psi t$ to a lift for $Y \circ X$.)
:::

::: exercise exr:exto-multiplicity {level=3}
Let $R$ be a commutative Noetherian ring, $x \in R$, and $M$ a finitely generated $R$-module such that $M/xM$ has finite length. Show that the kernel of $x$ on $M$ has finite length, and that for all large $n$
$$ \ell(M/x^{n+1}M) - \ell(M/x^nM) = \ell(H_0(x; M)) - \ell(H_1(x; M)) . $$
(Hint: the kernels of $x^n$ on $M$ become constant.)
:::

::: exercise exr:exto-flat-sequences {level=3}
1. Let $0 \to N' \to N \to N'' \to 0$ be exact with $N''$ flat. Show that it stays exact after $M \otimes_R -$ for every right module $M$, and that $N'$ is flat exactly when $N$ is.
2. Let $C$ be an acyclic complex of flat modules with $C^i = 0$ for large $i$. Show that $M \otimes_R C$ is acyclic for every $M$.
3. Give an acyclic complex of free modules over $\mathbb{Z}/4$ for which part 2 fails without the bound.
:::

::: exercise exr:exto-p-inverted {level=3}
Let $p$ be a prime. Show that $\operatorname{Ext}_{\mathbb{Z}}^1(\mathbb{Z}[1/p], \mathbb{Z}) \cong \mathbb{Z}_p/\mathbb{Z}$, where $\mathbb{Z}_p$ is the group of $p$-adic integers. (Hint: find a free resolution with generators $e_0, e_1, \dots$ for $1, 1/p, 1/p^2, \dots$)
:::

::: exercise exr:exto-whitehead {level=4 source=shelah1974}
Whitehead asked if every abelian group $A$ with $\operatorname{Ext}^1(A, \mathbb{Z}) = 0$ is free. Show that such a group is torsion-free, and that its finitely generated subgroups are free. Then find in the literature what is true for countable $A$, and what Shelah proved for uncountable $A$.
:::

::: exercise exr:exto-monomial {level=4 source=andre2018}
Let $R$ be a commutative Noetherian local ring of dimension $d$, and let $x_1, \dots, x_d$ generate an ideal that contains a power of the maximal ideal. Hochster's monomial conjecture says that $(x_1 \cdots x_d)^t \notin (x_1^{t+1}, \dots, x_d^{t+1})$ for all $t \geq 0$. Prove it when $x_1, \dots, x_d$ is a regular sequence. You may use that powers of the $x_i$ then form a regular sequence in every order. Then find out how a big Cohen-Macaulay module gives the general case, and what André proved.
:::

::: exercise exr:exto-cycles {level=2 compute=true}
Let $I_n \subseteq \mathbb{F}_p[x_1, \dots, x_n]$ be generated by $x_1x_2, x_2x_3, \dots, x_nx_1$. Compute the graded Betti numbers of $S/I_n$ for $3 \leq n \leq 8$ with @alg:exto-betti. For which $n$ is the last module of the resolution $S(-n)$? Compare $p = 2$ and $p = 3$.
:::

::: exercise exr:exto-lean {level=2 lean=true}
By @prop:exto-tor-z the group $\operatorname{Tor}_1^{\mathbb{Z}}(\mathbb{Z}/m, \mathbb{Z}/n)$ is the kernel of $m$ on $\mathbb{Z}/n$. State and prove in Lean that this kernel has $\gcd(m, n)$ elements for $n \geq 1$.
:::

::: lean exr:exto-lean
:::
