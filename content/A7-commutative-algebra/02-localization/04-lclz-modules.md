---
title: Localization of modules
---

A6 localized modules over any commutative ring. For an $A$-module $M$, the module $S^{-1}M$ has the classes $m/s$, with $m/s = m'/s'$ when $u(s'm - sm') = 0$ for some $u \in S$ (A6, @def:injf-localized-module). It is a module over the ring $S^{-1}A$. A6 proved three facts that this chapter uses throughout.

1. $S^{-1}A \otimes_A M \cong S^{-1}M$, by $(a/s) \otimes m \mapsto am/s$ (A6, @thm:injf-localization-tensor). So $S^{-1}M$ is the base change of $M$ along $\iota$ (A6, @def:tnsm-extension-of-scalars).
2. Localization keeps exact sequences exact (A6, @prop:injf-localization-exact).
3. So $S^{-1}A$ is a flat $A$-module.

Fact 1 has a version for rings. Let $\varphi : A \to B$ be a ring map, and $T = \varphi(S)$. Then $S^{-1}B$, the localization of $B$ as an $A$-module, is the ring $T^{-1}B$. The isomorphism $S^{-1}A \otimes_A B \to T^{-1}B$, $(a/s) \otimes b \mapsto \varphi(a)b/\varphi(s)$, respects products, so it is an isomorphism of rings. For $B = A/I$ it gives
$$ S^{-1}(A/I) \cong S^{-1}A / S^{-1}I , \qquad (A/I)_{\mathfrak{p}} \cong A_{\mathfrak{p}} / IA_{\mathfrak{p}} . $$ {#eq:lclz-quotient}
So localizing and passing to a quotient can be done in either order.

For $\mathbb{Z} \to \mathbb{Z}[i]$ and $S = \mathbb{Z} \setminus (5)$, the ring $\mathbb{Z}_{(5)} \otimes_{\mathbb{Z}} \mathbb{Z}[i]$ is $\mathbb{Z}[i]$ with every integer prime to $5$ inverted. By @thm:lclz-prime-correspondence, its primes are the primes of $\mathbb{Z}[i]$ that meet $\mathbb{Z}$ in $(0)$ or $(5)$. A nonzero prime contains the norm $\alpha\bar\alpha \neq 0$ of each of its nonzero elements $\alpha$, so only $(0)$ lies over $(0)$. Over $(5)$ lie $(2 + i)$ and $(2 - i)$, by @sec:prsp-opening. So this ring has two maximal ideals and is not local. @sec:lclz-fibres returns to such rings.

Exactness turns many constructions into ones that commute with localization.

::: proposition prop:lclz-operations (Localization and the operations on submodules)
Let $N$ and $P$ be submodules of $M$, and $I$ an ideal of $A$. Then, inside $S^{-1}M$ and $S^{-1}A$,

1. $S^{-1}(N + P) = S^{-1}N + S^{-1}P$;
2. $S^{-1}(N \cap P) = S^{-1}N \cap S^{-1}P$;
3. $S^{-1}(M/N) \cong S^{-1}M / S^{-1}N$;
4. $S^{-1}\operatorname{rad}(I) = \operatorname{rad}(S^{-1}I)$.
:::

::: proof
By exactness, $S^{-1}N \to S^{-1}M$ is injective, so $S^{-1}N$ is a submodule of $S^{-1}M$. Part 1 holds since $(n + p)/s = n/s + p/s$, and a sum $n/s + p/t$ equals $(tn + sp)/st$. For part 3, localize the exact sequence $0 \to N \to M \to M/N \to 0$. For part 2, the sequence $0 \to N \cap P \to M \to M/N \oplus M/P$ is exact. Localization keeps it exact and commutes with finite direct sums, by fact 1. With part 3 this says that $S^{-1}(N \cap P)$ is the kernel of $S^{-1}M \to S^{-1}M/S^{-1}N \oplus S^{-1}M/S^{-1}P$, which is $S^{-1}N \cap S^{-1}P$. Part 4 is @exr:lclz-radical.
:::

::: lean prop:lclz-operations
:::

For example, $\operatorname{nil}(S^{-1}A) = S^{-1}\operatorname{nil}(A)$, by part 4 with $I = 0$. Localization does not commute with infinite intersections. In $\mathbb{Z}$ the ideals $(p)$ for all primes $p$ meet in $0$, but in $\mathbb{Q} = S^{-1}\mathbb{Z}$, with $S = \mathbb{Z} \setminus \{0\}$, each $S^{-1}(p)$ is $\mathbb{Q}$.

::: example ex:lclz-axes (The local rings of the two axes)
Let $A = k[x, y]/(xy)$, the ring of the two axes. At $\mathfrak{p} = (x, y - 1)$, a point on the $y$-axis away from the origin, $y \notin \mathfrak{p}$ is a unit of $A_{\mathfrak{p}}$. So $x = xy/y = 0$ there, and by @eq:lclz-quotient
$$ A_{\mathfrak{p}} \cong k[x, y]_{(x, y - 1)}/(x) \cong k[y]_{(y - 1)} , $$
the local ring of the line at the point $1$. It is a domain. At the origin $\mathfrak{m} = (x, y)$ both $x$ and $y$ stay nonzero, since each nonzero element of $A$ that kills $x$ lies in $(y) \subseteq \mathfrak{m}$. As $xy = 0$, the ring $A_{\mathfrak{m}}$ is not a domain. Localization sees that the two branches meet only at the origin.
:::

Finiteness conditions also pass to a localization. If $m_1, \dots, m_n$ generate $M$, then $m_1/1, \dots, m_n/1$ generate $S^{-1}M$, since $m/s = (1/s)(m/1)$.

::: proposition prop:lclz-noetherian (Localizations of Noetherian rings)
If $A$ is Noetherian, then so is $S^{-1}A$.
:::

::: proof
Let $J$ be an ideal of $S^{-1}A$. The ideal $\iota^{-1}(J)$ of $A$ has generators $a_1, \dots, a_n$. By @lem:lclz-ideals, $J = S^{-1}(\iota^{-1}(J))$, so $a_1/1, \dots, a_n/1$ generate $J$.
:::

::: lean prop:lclz-noetherian
:::

So $k[x, y]_{(x, y)}$, $\mathbb{Z}_{(p)}$ and every $A_f$ for Noetherian $A$ are Noetherian. The converse fails: @exr:lclz-product-fields gives a ring that is not Noetherian, although each of its localizations at a prime is a field.

::: check chk:lclz-modules
1. Find $(\mathbb{Z}/12)_{(2)}$ as a $\mathbb{Z}$-module, and $\mathbb{Q} \otimes_{\mathbb{Z}} \mathbb{Z}/12$.
2. Find $(k[x]/(x^2 - x))_{(x)}$ by @eq:lclz-quotient.
3. Let $N = (4)$ and $P = (6)$ in $M = \mathbb{Z}$. Check part 2 of @prop:lclz-operations at the prime $(2)$.
:::
