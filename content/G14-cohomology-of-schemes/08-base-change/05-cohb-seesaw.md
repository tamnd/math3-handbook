---
title: Line bundles in families
---

## Trivial on each fibre

Let $\mathcal{L}$ be an invertible sheaf on a product $X \times T$. For each $t \in T$ it gives an invertible sheaf on the fibre $X_t$. So $\mathcal{L}$ is a family of line bundles with the parameter $t$. Suppose that all members of the family are trivial. Is $\mathcal{L}$ trivial? Not always: $\mathcal{L}$ could be the pullback of a line bundle on $T$, which is trivial on each fibre. The next theorem says that over a reduced base nothing else can happen.

::: theorem thm:cohb-seesaw (Seesaw theorem) {lean="none: the statement uses line bundles on a product of schemes and their direct images, which this library has not stated yet"}
Let $k$ be a field, $X$ a proper geometrically integral scheme over $k$, and $T$ a locally Noetherian scheme over $k$. Let $p : X \times_k T \to T$ be the projection, and let $\mathcal{L}$ be an invertible sheaf on $X \times_k T$. For $t \in T$ let $\mathcal{L}_t$ be its restriction to $X_t = X \times_k \operatorname{Spec}\kappa(t)$.

1. The set $T_1 = \{t \in T : \mathcal{L}_t \cong \mathcal{O}_{X_t}\}$ is closed in $T$.
2. If $T$ is reduced and $T_1 = T$, then $\mathcal{M} = p_\ast\mathcal{L}$ is an invertible sheaf on $T$, and the natural map $p^\ast\mathcal{M} \to \mathcal{L}$ is an isomorphism.
3. If $\mathcal{L} \cong p^\ast\mathcal{M}'$ for an invertible sheaf $\mathcal{M}'$ on $T$, then $\mathcal{M}' \cong p_\ast\mathcal{L}$.
:::

This is the **seesaw theorem**. A line bundle that is trivial along $X$ can only move along $T$.

::: proof
The morphism $p$ is proper and flat, as a base change of $X \to \operatorname{Spec} k$, so $\mathcal{L}$ is flat over $T$. Each $X_t$ is integral. By @prop:vlc-constants and @thm:cech-flat-base-change we have $H^0(X_t, \mathcal{O}_{X_t}) = \kappa(t)$.

*A test with sections.* We claim that $\mathcal{L}_t$ is trivial if and only if both $\mathcal{L}_t$ and $\mathcal{L}_t^\vee$ have a nonzero section. For the trivial sheaf this is clear. Conversely, let $s \neq 0$ and $s' \neq 0$ be such sections. The product $s \otimes s'$ is a section of $\mathcal{O}_{X_t}$. It is not $0$, because $X_t$ is integral, so it is a nonzero constant. Hence $s$ vanishes nowhere, and $s : \mathcal{O}_{X_t} \to \mathcal{L}_t$ is an isomorphism.

*Claim 1.* By the test $T_1$ is the set where $h^0(t, \mathcal{L}) \geq 1$ and $h^0(t, \mathcal{L}^\vee) \geq 1$. It is closed by @thm:cohb-semicontinuity.

*Claim 2.* Now $h^0(t, \mathcal{L}) = 1$ for all $t$, and $T$ is reduced. By @thm:cohb-grauert $\mathcal{M}$ is invertible, and $\mathcal{M} \otimes \kappa(t) \to H^0(X_t, \mathcal{L}_t)$ is an isomorphism for each $t$. The restriction of $p^\ast\mathcal{M} \to \mathcal{L}$ to $X_t$ is the map $H^0(X_t, \mathcal{L}_t) \otimes \mathcal{O}_{X_t} \to \mathcal{L}_t$. It is an isomorphism, since $\mathcal{L}_t$ is trivial. So $p^\ast\mathcal{M} \to \mathcal{L}$ is onto on the fibre at each point of $X \times_k T$, and it is onto by @prop:qcoh-nakayama. A map of an invertible sheaf onto another one is an isomorphism.

*Claim 3.* By @thm:cech-flat-base-change for $T \to \operatorname{Spec} k$ we have $p_\ast\mathcal{O}_{X \times T} = \mathcal{O}_T$. So $p_\ast p^\ast\mathcal{M}' = \mathcal{M}'$ by the projection formula (@prop:cech-projection).
:::

Suppose that $X$ has a rational point $x$. It gives a section $\sigma : T \to X \times_k T$ of $p$, and $\sigma^\ast p^\ast\mathcal{M} = \mathcal{M}$. So for reduced $T$ a line bundle on $X \times_k T$ is trivial if it is trivial on all $X_t$ and on $\{x\} \times T$.

In @ex:cohb-elliptic-complex we have seen such a set $T_1$: for the family $\mathcal{O}_E(P - O)$ it is the single point $O$. The hypothesis "reduced" in claim 2 is necessary. Let $T = \operatorname{Spec} k[\varepsilon]$ with $\varepsilon^2 = 0$, and let $H^1(X, \mathcal{O}_X) \neq 0$. In the next section we find nontrivial line bundles on $X \times_k T$ that are trivial on the only fibre $X$. They are no pullbacks, because $\operatorname{Pic} T = 0$.

## Line bundles on a projective bundle

If $H^1(X_t, \mathcal{O}) = 0$, then even the hypothesis "reduced" can be dropped. We show this for projective spaces, and we get the Picard group of each projective bundle. For $\mathbb{P}^n$ over a field it is $\mathbb{Z}$ (@cor:lbd-pic-pn).

::: corollary cor:cohb-projective-bundle-picard (Picard group of a projective bundle) {lean="none: the statement uses projective bundles over a scheme, which this library has not stated yet"}
Let $Y$ be a nonempty connected locally Noetherian scheme, $\mathcal{E}$ a locally free sheaf of rank $r \geq 2$ on $Y$, and $\pi : \mathbb{P}(\mathcal{E}) \to Y$. Then
$$ \mathbb{Z} \times \operatorname{Pic} Y \to \operatorname{Pic}\mathbb{P}(\mathcal{E}) , \qquad (d, \mathcal{M}) \mapsto \mathcal{O}(d) \otimes \pi^\ast\mathcal{M} $$ {#eq:cohb-projective-bundle-picard}
is an isomorphism of groups.
:::

::: proof
*Injective.* Let $\mathcal{O}(d) \otimes \pi^\ast\mathcal{M}$ be trivial. On the fibre over a point $y$ it is $\mathcal{O}(d)$ on $\mathbb{P}^{r-1}_{\kappa(y)}$, and $r - 1 \geq 1$. So $d = 0$. Then $\mathcal{M} = \pi_\ast\pi^\ast\mathcal{M} \cong \pi_\ast\mathcal{O}_{\mathbb{P}(\mathcal{E})} = \mathcal{O}_Y$ by @thm:cpsp-projective-bundle.

*Onto.* Let $\mathcal{L}$ be an invertible sheaf on $\mathbb{P}(\mathcal{E})$. For each $y \in Y$ there is an integer $d(y)$ such that $\mathcal{L}$ restricts to $\mathcal{O}(d(y))$ on the fibre over $y$. Fix a point $y$ and let $\mathcal{N} = \mathcal{L} \otimes \mathcal{O}(-d(y))$. It is trivial on the fibre $F$ over $y$, and $H^1(F, \mathcal{O}_F) = 0$ (@thm:cpsp-cohomology). By @cor:cohb-vanishing with $i = 0$ the sheaf $\pi_\ast\mathcal{N}$ is locally free near $y$ and commutes with base change there. Its rank at $y$ is $h^0(\mathcal{O}_F) = 1$. So there are an open neighbourhood $V$ of $y$ and a section $s$ of $\mathcal{N}$ over $\pi^{-1}(V)$ that generates $\pi_\ast\mathcal{N}|_V$. Its restriction to $F$ generates $H^0(F, \mathcal{N}|_F)$, so it vanishes nowhere on $F$. The set $Z \subseteq \pi^{-1}(V)$ of the zeros of $s$ is closed, because $\mathcal{N}$ is locally $\mathcal{O}$ and $s$ is locally a function. Since $\pi$ is proper, $\pi(Z)$ is closed in $V$, and $y \notin \pi(Z)$. We replace $V$ by $V \setminus \pi(Z)$. Now $s : \mathcal{O} \to \mathcal{N}$ is an isomorphism over $\pi^{-1}(V)$.

It follows that $d(y') = d(y)$ for all $y' \in V$. So the function $d$ is locally constant, and it is a constant because $Y$ is connected. Hence one sheaf $\mathcal{N} = \mathcal{L} \otimes \mathcal{O}(-d)$ serves for all points $y$. Locally on $Y$ it is trivial. So $\mathcal{M} = \pi_\ast\mathcal{N}$ is invertible and $\pi^\ast\mathcal{M} \to \mathcal{N}$ is an isomorphism, because $\pi_\ast\mathcal{O}_{\mathbb{P}(\mathcal{E})} = \mathcal{O}_Y$. Thus $\mathcal{L} \cong \mathcal{O}(d) \otimes \pi^\ast\mathcal{M}$.
:::

::: example ex:cohb-product-picard (Products of projective spaces)
Let $k$ be a field and $m, n \geq 1$. The product $\mathbb{P}^n_k \times \mathbb{P}^m_k$ is the bundle $\mathbb{P}(\mathcal{O}^{n+1})$ over $\mathbb{P}^m_k$. So $\operatorname{Pic}(\mathbb{P}^n_k \times \mathbb{P}^m_k) = \mathbb{Z}^2$, and each line bundle is $\mathcal{O}(a, b) = \mathcal{O}(a) \boxtimes \mathcal{O}(b)$ for one pair $(a, b)$. For $n = m = 1$ this is the Picard group of a quadric with two families of lines.

In general $\operatorname{Pic}(X \times X')$ is larger than $\operatorname{Pic} X \times \operatorname{Pic} X'$. Let $E$ be the cubic of Section 8.1. If $\mathcal{O}_{E \times E}(\Delta)$ were of the form $p_1^\ast\mathcal{M} \otimes p_2^\ast\mathcal{M}'$, then its restrictions $\mathcal{O}_E(P)$ to the fibres of $p_2$ would all be isomorphic to $\mathcal{M}$. But $\mathcal{O}_E(P) \not\cong \mathcal{O}_E(O)$ for $P \neq O$.
:::

::: check chk:cohb-seesaw

1. Let $X = \mathbb{P}^1_k$ and let $T$ be connected and locally Noetherian. For which $\mathcal{L}$ on $X \times T$ is the set $T_1$ of @thm:cohb-seesaw not empty? What is $T_1$ then?
2. Where does the proof of claim 1 of the seesaw theorem use that $X_t$ is integral? Find a proper connected reduced curve with a nontrivial line bundle $\mathcal{L}$ such that $\mathcal{L}$ and $\mathcal{L}^\vee$ have nonzero sections.
3. Why do we need that $Y$ is connected in @cor:cohb-projective-bundle-picard?
:::
