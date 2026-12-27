---
title: Compact groups
---

## The theorem of Tannaka for compact groups {#sec:tnfg-g12-link link=G12}

This section is a link to G12. For an infinite group $\operatorname{Aut}^{\otimes}(\omega)$ can be too large. Which condition brings back the group?

Let $G$ be a compact group, and let $\operatorname{Rep}(G)$ be the category of its continuous representations on complex spaces of finite dimension. The *conjugate representation* $\overline{V}$ has the same vectors and the same action of $G$, and a number $z$ multiplies in it as $\overline{z}$ in $V$. A linear map $\theta_V \colon V \to V$ is also a linear map $\overline{\theta_V} \colon \overline{V} \to \overline{V}$. So the family of an element of $G$ satisfies one more equation:
$$ \theta_{\overline{V}} = \overline{\theta_V} . $$ {#eq:tnfg-conjugation}

::: example ex:tnfg-circle (The circle)
Let $G = U(1)$ be the group of the complex numbers of absolute value 1. Its irreducible representations are the lines $L_n$ on which $z$ acts by $z^n$, for $n \in \mathbb{Z}$, and $L_m \otimes L_n \cong L_{m + n}$. A tensor automorphism $\theta$ of the forgetful functor is a number $t_n \neq 0$ on each $L_n$, with $t_{m + n} = t_m t_n$ and $t_0 = 1$. So $t_n = t^n$ for $t = t_1$, and each $t \in \mathbb{C}^\times$ occurs. Hence $\operatorname{Aut}^{\otimes}(\omega) = \mathbb{C}^\times$, and this is larger than $U(1)$. The conjugate of $L_n$ is $L_{-n}$. So @eq:tnfg-conjugation for $L_1$ says $t^{-1} = \overline{t}$, hence $\lvert t \rvert = 1$ and $t \in U(1)$.
:::

The theorem of Tannaka says the same for each compact group $G$: a tensor automorphism of the forgetful functor of $\operatorname{Rep}(G)$ with @eq:tnfg-conjugation is the action of exactly one $g \in G$. This is @exr:pewe-tannaka of G12, with a proof in its solution, and Theorem 20 of [@joyalstreet1991b]. The element is unique, because the representations separate the points of $G$ by part 3 of @thm:pewe-peter-weyl.

::: check chk:tnfg-link-compact
1. Let $\theta$ be a tensor automorphism for $U(1)$ that is $1$ on $L_2$. What are the possible values on $L_3$?
2. Which subgroup of $\mathbb{C}^\times$ is $\operatorname{Aut}^{\otimes}(\omega)$ for the subgroup $\mathbb{Z}/n$ of $U(1)$?
:::
