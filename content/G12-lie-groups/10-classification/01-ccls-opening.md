---
title: Four groups with one Lie algebra
---

We first look at the four groups of the opening through their maximal tori. This shows what we must compute later.

Let $G_0 = SU(2) \times SU(2)$ with the maximal torus $T_0$ of the pairs $(d(s), d(t))$, where $d(t) = \operatorname{diag}(e^{it}, e^{-it})$. The center is $\{(\pm1, \pm1)\}$, isomorphic to $\mathbb{Z}/2 \times \mathbb{Z}/2$. Its subgroups are the trivial one, three of order $2$, and the whole center. A connected group with the Lie algebra $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$ is $G_0/\Gamma$ with a discrete central subgroup $\Gamma$, because $G_0$ is simply connected (@thm:lcor-universal-cover-group). So $\Gamma$ is one of the five.

::: proposition prop:ccls-four-groups (The groups with the algebra $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$)
Each connected Lie group with a Lie algebra isomorphic to $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$ is isomorphic to exactly one of
$$ SU(2) \times SU(2) , \quad SO(3) \times SU(2) , \quad SO(4) , \quad SO(3) \times SO(3) . $$
:::

::: proof
By @cor:lcor-equivalence the groups $G_0/\Gamma$ and $G_0/\Gamma'$ are isomorphic exactly if an automorphism of $G_0$ takes $\Gamma$ to $\Gamma'$. The two factors $\mathfrak{su}(2)$ are the only simple ideals of the Lie algebra (@thm:kill-simple-ideals). So an automorphism of $G_0$ keeps the two factors $SU(2)$ or exchanges them. In the first case it fixes each element of the center, because each factor has only one element $-1$ of order $2$. In the second case it exchanges $(-1, 1)$ and $(1, -1)$, and fixes $(-1, -1)$. The swap $(a, b) \mapsto (b, a)$ is of the second kind. So the only two of the five subgroups that an automorphism exchanges are those with the generators $(-1, 1)$ and $(1, -1)$.

The quotients by these two are $SO(3) \times SU(2)$ and $SU(2) \times SO(3)$. The quotient by the whole center is $SO(3) \times SO(3)$. And the quotient by $(-1, -1)$ is $SO(4)$ by @thm:lcor-low-rank.
:::

## The same groups as lattices

Write a point of $i\mathfrak{t}$ as $(x, y)$, for the pair of matrices $\operatorname{diag}(x, -x)$ and $\operatorname{diag}(y, -y)$. For a quotient $G = G_0/\Gamma$ the Lie algebra and the space $i\mathfrak{t}$ stay the same. But the cocharacter lattice
$$ X_*(T) = \{ H \in i\mathfrak{t} : \exp(2\pi iH) = e \} $$
of @eq:mtor-lattices changes, because more elements $\exp(2\pi iH)$ become $e$ in $G$. In $G_0$ we have $\exp(2\pi iH) = (d(2\pi x), d(2\pi y))$. This is $(\pm1, \pm1)$ exactly if $x, y \in \tfrac{1}{2}\mathbb{Z}$. So we get @fig:ccls-lattices and this table.

| Group | $X_*(T)$ | $\pi_1(G)$ | Order of $Z(G)$ |
|---|---|---|---|
| $SU(2) \times SU(2)$ | $\mathbb{Z}^2$ | $0$ | $4$ |
| $SO(3) \times SU(2)$ | $\tfrac{1}{2}\mathbb{Z} \times \mathbb{Z}$ | $\mathbb{Z}/2$ | $2$ |
| $SO(4)$ | $\mathbb{Z}^2 \cup \big((\tfrac{1}{2}, \tfrac{1}{2}) + \mathbb{Z}^2\big)$ | $\mathbb{Z}/2$ | $2$ |
| $SO(3) \times SO(3)$ | $\tfrac{1}{2}\mathbb{Z} \times \tfrac{1}{2}\mathbb{Z}$ | $\mathbb{Z}/2 \times \mathbb{Z}/2$ | $1$ |

::: figure fig:ccls-lattices {fig=g12-ccls-lattices width=1.0}
The cocharacter lattices of three groups with the algebra $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$. The arrows are the coroots $(\pm1, 0)$ and $(0, \pm1)$, which are the same in all three. The filled points are the sums of coroots. The open points are the other points of the lattice.
:::

The coroots of $G_0$ are $(\pm1, 0)$ and $(0, \pm1)$, and they do not change either: @thm:mtor-su2-root finds them from the Lie algebra. They generate the lattice $\mathbb{Z}^2$. So in each line of the table
$$ \pi_1(G) \cong X_*(T)/\mathbb{Z}\Phi^\vee , $$ {#eq:ccls-first-pi1}
where $\mathbb{Z}\Phi^\vee$ is the lattice that the coroots generate. In Section 10.3 this becomes a theorem for all compact connected groups.

The table also shows how to see that $SO(4)$ and $SO(3) \times SU(2)$ differ. In both cases $X_*(T)$ has one more class than $\mathbb{Z}\Phi^\vee$. For $SO(3) \times SU(2)$ the new class contains half a coroot. For $SO(4)$ it does not. So we need the lattice together with the position of the coroots in it.

::: pitfall pit:ccls-same-invariants (Groups with the same invariants)
Two compact connected groups can have isomorphic Lie algebras, isomorphic centers and isomorphic fundamental groups, and still differ. The smallest example with a semisimple Lie algebra is the pair $SO(4)$ and $SO(3) \times SU(2)$.
:::

The word "smallest" is justified, because a compact connected semisimple group of dimension less than $6$ is trivial, $SU(2)$ or $SO(3)$. The dimension is the rank plus the number of roots, and a root system of rank $2$ has at least four roots.

::: check chk:ccls-opening
1. Which of the four groups is the quotient of $SU(2) \times SU(2)$ by the subgroup that $(1, -1)$ generates?
2. Which element of $X_*(T)$ for $SO(4)$ gives the loop that is not a sum of coroots?
3. The point $(\tfrac{1}{2}, 0)$ is in the lattice of $SO(3) \times SU(2)$. Which element of $SU(2) \times SU(2)$ is $\exp(2\pi iH)$ for this $H$?
4. Is there an automorphism of $SU(2) \times SU(2)$ that takes $(-1, -1)$ to $(-1, 1)$?
:::
