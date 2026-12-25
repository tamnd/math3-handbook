---
title: The criterion of properness
---

## Exactly one lift

Separated means that a moving point has at most one limit. Proper adds that it has a limit. As in @sec:vlc-valuative-separated, the test runs over all valuation rings.

::: theorem thm:vlc-proper (Valuative criterion of properness)
Let $f : X \to S$ be a quasi-separated morphism of finite type. Then $f$ is proper if and only if every valuative diagram for $f$ has exactly one lift.
:::

::: proof
*Exactly one lift gives proper.* By @thm:vlc-separated $f$ is separated. By @lem:vlc-lifts every base change of $f$ has a lift for each diagram, and it is quasi-compact. So it is enough to prove the following: a quasi-compact morphism $f : X \to S$ with a lift for each diagram is a closed map. We use @cor:vlc-closed-map.

Let $x \in X$, and let $s'$ be a specialization of $s = f(x)$. Let $K = \kappa(x)$, and let $\sigma : \kappa(s) \to K$ be the homomorphism given by $f$. By @prop:vlc-valuation there are a valuation ring $R$ of $K$ and a morphism $b : \operatorname{Spec} R \to S$. It maps the closed point to $s'$, and $b \circ j$ is the morphism of the pair $(s, \sigma)$. This is $f \circ i_x$, with the canonical morphism $i_x : \operatorname{Spec} K \to X$. So $(i_x, b)$ is a valuative diagram. Let $c$ be a lift, and let $x'$ be the image of the closed point under $c$. Then $x'$ is a specialization of $x$, because $c$ is continuous and maps the generic point to $x$. Also $f(x') = s'$.

*Proper gives exactly one lift.* A proper morphism is separated, so there is at most one lift by @thm:vlc-separated. Let $(a, b)$ be a diagram, and let $X_R = X \times_S \operatorname{Spec} R$. The pair $(a, j)$ gives a morphism $a' : \operatorname{Spec} K \to X_R$ over $\operatorname{Spec} R$. Let $\xi$ be its image point. The homomorphisms $K \to \kappa(\xi) \to K$ have the composite $\mathrm{id}_K$. So $\kappa(\xi) = K$.

Let $Z = \overline{\{\xi\}} \subseteq X_R$ with its reduced structure. It is an integral scheme with the function field $K$. Since $f$ is universally closed, the image of $Z$ in $\operatorname{Spec} R$ is closed. It contains the generic point, so it contains the closed point. Let $z \in Z$ be a point over the closed point, and $O = \mathcal{O}_{Z,z}$. Then
$$ R \subseteq O \subseteq K , \qquad \mathfrak{m}_R \subseteq \mathfrak{m}_O . $$ {#eq:vlc-domination}
We claim that $O = R$. Let $e \in O$ with $e \notin R$. Since $R$ is a valuation ring, $e^{-1} \in \mathfrak{m}_R \subseteq \mathfrak{m}_O$. Then $1 = e \cdot e^{-1} \in \mathfrak{m}_O$, a contradiction. So the canonical morphism of the point $z$ is a morphism $\operatorname{Spec} R = \operatorname{Spec} O \to Z \to X_R$ over $\operatorname{Spec} R$. At the generic point it is $a'$. So it is a lift of the diagram of $a'$ and the identity of $\operatorname{Spec} R$. By @lem:vlc-lifts its composite with $X_R \to X$ is a lift of $(a, b)$.
:::

::: lean thm:vlc-proper
:::

This is the **valuative criterion of properness**. The proof shows what each hypothesis does.

- "Proper gives exactly one lift" uses only that $f$ is separated and universally closed.
- "A lift exists for each diagram" gives "universally closed" with quasi-compact only. We need this condition for @cor:vlc-closed-map. The disjoint union of infinitely many copies of $\operatorname{Spec} k$ has exactly one lift for each diagram over $k$. It is not quasi-compact, and we see in @chk:vlc-valuative-proper that it is not universally closed.
- "At most one lift" gives "separated" with quasi-separated, as in @thm:vlc-separated.
- Finite type is not a consequence of the lifts. It is a part of the definition of a proper morphism.

In the second half of the proof the valuation ring is maximal among the local rings of $K$ for domination, in the sense of @eq:vlc-domination. The local ring $O$ of the closed set cannot be larger, so it is $R$. For the local ring at a node this argument fails, and we shall see an example in the next section.

::: example ex:vlc-projective-space (Projective space is proper)
Let $S$ be a scheme. Then $\mathbb{P}^n_S \to S$ is proper. It is separated by @prop:vlc-examples and of finite type. Since $\mathbb{P}^n_S$ is a base change of $\mathbb{P}^n_{\mathbb{Z}}$, we can assume $S = \operatorname{Spec}\mathbb{Z}$. Then the diagram has no condition on $b$, and we have to extend a point $[a_0 : \dots : a_n]$ of $\mathbb{P}^n_{\mathbb{Z}}(K)$ to a point with values in $R$.

Let $v$ be the valuation of $R$. Choose $i$ such that $v(a_i)$ is the least of the values. Then $a_i \ne 0$, and all $a_j/a_i$ lie in $R$. The vector $(a_0/a_i, \dots, a_n/a_i)$ has the entry $1$, so it is unimodular in $R^{n+1}$. By @thm:schm-local-points it is a point in $\mathbb{P}^n_{\mathbb{Z}}(R)$, and it extends the given one.

The same theorem shows that the point is unique. Let $\alpha, \beta \in R^{n+1}$ be unimodular with $\beta = \lambda\alpha$ and $\lambda \in K^\times$. Some $\alpha_i$ is a unit, so $\lambda = \beta_i\alpha_i^{-1} \in R$. By symmetry $\lambda^{-1} \in R$. So $\lambda$ is a unit of $R$, and $[\alpha] = [\beta]$ over $R$.
:::

This is the property of $\mathbb{P}^n$ that we saw in @sec:schm-projective-points for $R = \mathbb{Z}_{(p)}$. It was a rule for fractions: clear denominators, and take out the common factor. Now it has a name. A closed subscheme of $\mathbb{P}^n_S$ is proper over $S$ too, by @prop:vlc-finite-proper and @prop:vlc-proper-rules. Chapter 7 comes back to this example, with a second proof by elimination.

## Which valuation rings are needed

::: example ex:vlc-line-criterion (Two failures)
1. *The affine line.* Let $R = k[t]_{(t)}$. The point $t^{-1} \in \mathbb{A}^1_k(K)$ is not in $R$. So there is no lift, and $\mathbb{A}^1_k$ is not proper.
2. *The line with two origins.* Let $X$ be this scheme, with the pieces $U_1$ and $U_2$. Each diagram for $X \to \mathbb{A}^1_k$ has a lift, because $a$ lands in one $U_i$, and $U_i \to \mathbb{A}^1_k$ is an isomorphism. The diagram of the point $t$ has two lifts. So here we have existence without uniqueness.
:::

As in the last section, discrete valuation rings are enough over a good base. Let $S$ be locally Noetherian and $f$ of finite type. If every valuative diagram with a discrete valuation ring has exactly one lift, then $f$ is proper. We do not prove this here [@stacksproject2026, Tag 0CM5]. The proof needs one more step. We tested all base changes of $f$, and a scheme over $S$ need not be Noetherian. But for a quasi-compact $f$ it is enough to test the base changes to $\mathbb{A}^m_S$ for all $m \ge 0$ [@stacksproject2026, Tag 05JX]. With both hypotheses $\mathbb{A}^m_S$ and $\mathbb{A}^m_X$ are locally Noetherian, and the sharper form of @thm:dede-existence applies. In @exr:vlc-dvr-not-enough the base is not Noetherian. There all diagrams with discrete valuation rings have exactly one lift, but the morphism is not proper.

::: check chk:vlc-valuative-proper
1. Let $R$ be a valuation ring with the fraction field $K \ne R$. Give a diagram for $\operatorname{Spec} K \to \operatorname{Spec} R$ that has no lift.
2. Let $X$ be the disjoint union of copies of $\operatorname{Spec} k$, one for each $n \in \mathbb{N}$. Find a closed subset of $X \times_k \mathbb{A}^1_k$ whose image in $\mathbb{A}^1_k$ is not closed, for an infinite field $k$.
3. Find the limit in $\mathbb{P}^2$ over $R = \mathbb{Z}_{(3)}$ of the point $[1/3 : 2 : 5/9]$.
4. Where does the proof of "proper gives exactly one lift" use that $R$ is a valuation ring, and not only a local domain?
:::
