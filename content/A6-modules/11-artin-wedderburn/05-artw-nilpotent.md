---
title: Artinian rings without nilpotent ideals
---

## Brauer's lemma

Wedderburn did not state his theorem for semisimple rings in the sense of Chapter 10. His condition was that the algebra has no nilpotent ideal other than $0$. This section shows that the two conditions agree for left Artinian rings.

A left ideal $I$ is *nilpotent* when $I^m = 0$ for some $m$, where $I^m$ is the set of sums of products $x_1 \cdots x_m$ with all $x_i \in I$. In the ring $T_2(k)$ of upper triangular matrices, $I = k E_{12}$ is a nilpotent left ideal, since $E_{12}^2 = 0$. A semisimple ring has no nilpotent left ideal other than $0$. Each left ideal $I$ has a complement $J$, and $1 = e + f$ with $e \in I$, $f \in J$. For $x \in I$, the element $x - xe = xf$ lies in $I \cap J = 0$, so $x = xe$. With $x = e$ this gives $e^2 = e$, and $I = Re$. So $e = e^m \in I^m$ for each $m$, and $I^m \neq 0$ when $I \neq 0$.

The converse needs an idempotent inside each minimal left ideal.

::: lemma lem:artw-brauer (Brauer's lemma) {lean="none: Brauer's lemma needs an annihilator and a minimality argument in several steps, a long argument that is not in Lean yet"}
Let $L$ be a minimal left ideal of a ring $R$ with $L^2 \neq 0$. Then $L = Re$ for an idempotent $e \in L$.
:::

::: proof
Since $L^2 \neq 0$, there is $a \in L$ with $La \neq 0$. The set $La$ is a left ideal inside $L$, so $La = L$ by minimality. In particular $ea = a$ for some $e \in L$. Let $N = \{ x \in L : xa = 0 \}$. It is a left ideal inside $L$, and $N \neq L$ since $La \neq 0$. So $N = 0$. Now $e^2 - e \in L$ and $(e^2 - e)a = e(ea) - ea = 0$, so $e^2 - e \in N$ and $e^2 = e$. Since $ea = a \neq 0$, $e \neq 0$. So $Re$ is a nonzero left ideal inside $L$, and $Re = L$.
:::

@fig:artw-brauer shows the proof in $R = M_2(\mathbb{Q})$. Let $L$ be the left ideal of matrices whose second column is $0$, drawn as the plane of first columns $(u, v)$. For $a$ with first column $(2, 1)$, a short computation gives $xa = 2x$ for each $x \in L$. So $La = L$, $N = 0$, and $e = \tfrac{1}{2} a$, with first column $(1, \tfrac{1}{2})$. Then $e^2 = e$, and $xe = x$ for $x \in L$, so $Re = L$.

::: figure fig:artw-brauer {fig=a6-artw-brauer width=0.6}
Brauer's lemma in $M_2(\mathbb{Q})$. A matrix of $L$ is drawn as its first column $(u, v)$. Right multiplication by $a$, with first column $(2, 1)$, doubles each point: it sends $e = (1, \tfrac{1}{2})$ to $a$ and $x = (\tfrac{3}{2}, -1)$ to $(3, -2)$. The element $e$ with $ea = a$ is the idempotent of the lemma.
:::

The condition $L^2 \neq 0$ is needed. In $T_2(k)$ the left ideal $L = kE_{12}$ is minimal, and $L^2 = 0$. If $L = Re$ with $e^2 = e$, then $e \in L^2 = 0$, so $L = 0$, which is false.

## The criterion

::: theorem thm:artw-no-nilpotent (Semisimple rings by nilpotent ideals)
A left Artinian ring with no nilpotent left ideal other than $0$ is semisimple. So a left Artinian ring is semisimple exactly when it has no nonzero nilpotent left ideal.
:::

::: proof
Let $R$ be left Artinian with no nonzero nilpotent left ideal. Each minimal left ideal $L$ has $L^2 \neq 0$, since otherwise $L$ is nilpotent. Let $\mathcal{J}$ be the set of left ideals $J$ for which
$$ R = L_1 \oplus \dots \oplus L_m \oplus J $$
for some minimal left ideals $L_1, \dots, L_m$, with $m \geq 0$. It contains $R$, so it has a minimal element $J$ (@def:flen-artinian-module).

Suppose $J \neq 0$. Then $J$ contains a minimal left ideal $L$, a minimal element of the nonzero left ideals inside $J$. By @lem:artw-brauer, $L = Re$ with $e^2 = e$. Let $J' = J \cap R(1 - e)$. Each $x \in J$ is $x = xe + x(1 - e)$. Here $xe \in L \subseteq J$, so $x(1 - e) \in J'$. If $y = re = s(1 - e)$ lies in $L \cap J'$, then $y = ye = s(1 - e)e = 0$. So $J = L \oplus J'$ and
$$ R = L_1 \oplus \dots \oplus L_m \oplus L \oplus J' . $$
Thus $J' \in \mathcal{J}$, and $J' \subsetneq J$ since $L \neq 0$. This contradicts the choice of $J$. So $J = 0$, and $R$ is a direct sum of minimal left ideals, which are simple left modules. So $R$ is semisimple. The second statement adds the converse shown above.
:::

::: lean thm:artw-no-nilpotent
:::

In every ring the left and two-sided versions agree. If $L$ is a nilpotent left ideal with $L^m = 0$, then $LR$ is a two-sided ideal, and $(LR)^m \subseteq L^m R = 0$, since $RL \subseteq L$. So for an algebra of finite dimension, @thm:artw-no-nilpotent is Wedderburn's condition. Without the Artinian condition the theorem fails: $\mathbb{Z}$ has no nilpotent ideal other than $0$, and it is not semisimple. Chapter 12 studies the largest nilpotent ideal of an Artinian ring, the Jacobson radical.

The theorem also gives the converse of Maschke's theorem. Let $G$ be a finite group, $k$ a field with $\operatorname{char} k$ dividing $|G|$, and $s = \sum_{g \in G} g \in k[G]$. Then $hs = sh = s$ for each $h \in G$, so $ks$ is a two-sided ideal. Also $s^2 = \sum_{h} hs = |G| \, s = 0$. So $ks$ is a nonzero nilpotent ideal, and $k[G]$ is not semisimple. For example $\mathbb{F}_2[S_3]$ and $\mathbb{F}_3[S_3]$ are not semisimple, while $\mathbb{F}_5[S_3]$ is semisimple by Maschke's theorem. For $G = C_2$ and $k = \mathbb{F}_2$, $ks$ is the line $L = \{0, 1 + g\}$ of @prop:ssm-f2-c2.

::: check chk:artw-nilpotent
1. Find a nonzero nilpotent ideal of $\mathbb{Z}/12$. Is $\mathbb{Z}/30$ semisimple?
2. In $M_2(\mathbb{Q})$, let $L$ be the matrices whose first column is $0$, and $a = E_{12} + 3E_{22}$. Is $La = L$? Find $e \in L$ with $ea = a$.
3. Is $\mathbb{Q}[x]$ semisimple? Does it have a nonzero nilpotent ideal?
:::
