---
title: Inverting morphisms
---

## Localization of a category

A ring $R$ has fractions with denominators in a set $S$. A category has them too, with a class of morphisms as denominators.

::: definition def:tria-localization (Localization of a category)
Let $S$ be a class of morphisms of a category $\mathcal{C}$. A **localization of a category** $\mathcal{C}$ at $S$ is a functor $Q\colon \mathcal{C} \to \mathcal{C}[S^{-1}]$ that sends each $s \in S$ to an isomorphism, and that is universal. This means that every functor $F$ on $\mathcal{C}$ with this property is $\bar{F}Q$ for exactly one functor $\bar{F}$.
:::

::: lean def:tria-localization
:::

A morphism of $\mathcal{C}[S^{-1}]$ is a chain of morphisms and of inverses, such as $f_1 s_1^{-1} f_2 s_2^{-1}$. In general it is hard to see when two chains are equal. Three conditions make one denominator enough.

::: definition def:tria-calculus (Calculus of fractions)
The class $S$ admits a **calculus of fractions** if three conditions hold.

- **F1.** $S$ contains the identities, and it is closed under composition.
- **F2.** For $f\colon X \to Y$ and $s\colon Y' \to Y$ in $S$ there are $t\colon X' \to X$ in $S$ and $f'\colon X' \to Y'$ with $sf' = ft$.
- **F3.** If $sf = sg$ with $s \in S$, then $ft = gt$ for some $t \in S$.
:::

::: lean def:tria-calculus
:::

F2 turns $s^{-1}f$ into $f't^{-1}$ (@fig:tria-ore). A *roof* from $X$ to $Y$ is a pair
$$ X \xleftarrow{\ s\ } X' \xrightarrow{\ f\ } Y, \qquad s \in S , $$
written $(s, f)$, and it stands for $fs^{-1}$. Two roofs $(s, f)$ and $(t, g)$ from $X$ to $Y$ are *equivalent* if there are $a$ and $b$ with $sa = tb \in S$ and $fa = gb$ (@fig:tria-roof). The morphisms $a$ and $b$ need not be in $S$. In particular $(s, f)$ is equivalent to $(sa, fa)$ when $sa \in S$. We assume that the equivalence classes of roofs from $X$ to $Y$ form a set.

::: figure fig:tria-ore {fig=a10-tria-ore width=0.8}
The condition F2. Left: $f$ and $s$ are given, and the condition gives the dashed arrows $t$ and $f'$. Arrows of $S$ are colored. Right: integers as morphisms. For $f = 4$ and $s = 6$ we can take $t = 3$ and $f' = 2$, since $4 \cdot 3 = 6 \cdot 2$.
:::

::: figure fig:tria-roof {fig=a10-tria-roof width=0.85}
Two equivalent roofs from $X$ to $Y$. The arrows $a$ and $b$ come from a common object. The path $sa = tb$ to $X$ is in $S$, and the two paths to $Y$ agree.
:::

::: theorem thm:tria-fractions (Morphisms are roofs)
Let $S$ admit a calculus of fractions in $\mathcal{C}$.

1. The equivalence classes of roofs are the morphisms of a category $\mathcal{C}[S^{-1}]$ with the objects of $\mathcal{C}$. The functor $Q(f) = (1, f)$ is a localization of $\mathcal{C}$ at $S$, and $(s, f) = Q(f)Q(s)^{-1}$.
2. $Q(f) = Q(g)$ exactly when $ft = gt$ for some $t \in S$.
3. If $\mathcal{C}$ is additive, then so are $\mathcal{C}[S^{-1}]$ and $Q$.
:::

::: proof
*Equivalence.* Let $sa = tb \in S$, $fa = gb$, and $tb' = rc \in S$, $gb' = hc$, for three roofs $(s, f)$, $(t, g)$, $(r, h)$. F2 for $tb$ and $tb'$ gives $p \in S$ and $q$ with $tbp = tb'q$. By F3 there is an $m \in S$ with $bpm = b'qm$. Then $s(apm) = tbpm = tb'qm = r(cqm)$ is in $S$, since $sa$, $p$ and $m$ are. Also $fapm = gbpm = gb'qm = hcqm$.

*Composition.* Let $(s, f)$ be a roof from $X$ to $Y$ with the source $A$, and $(t, g)$ a roof from $Y$ to $Z$ with the source $B$. A *completion* is a pair $x\colon D \to A$, $f'\colon D \to B$ with $sx \in S$ and $fx = tf'$. By F2 there is one with $x \in S$. The composite is the class of the roof $(sx, gf')$.

Two completions $(x, f')$ and $(y, f'')$ give the same class. By F2 and F3, as before, there are $p, m \in S$ and $q$ with $xpm = yqm$. Then $tf'pm = fxpm = fyqm = tf''qm$. By F3 there is an $n \in S$ with $f'pmn = f''qmn$. So $pmn$ and $qmn$ show the equivalence of $(sx, gf')$ and $(sy, gf'')$.

The class of the composite does not depend on the roofs. It is enough to replace $(s, f)$ by $(sa, fa)$, or $(t, g)$ by $(tb, gb)$. A completion $(x, f')$ for $(sa, fa)$ gives the completion $(ax, f')$ for $(s, f)$, with the same composite. A completion $(x, f')$ for $(tb, gb)$ gives $(x, bf')$ for $(t, g)$, with the same composite.

For three roofs with the sources $A$, $B$ and $C$, take completions $D \to A$, $D \to B$ of the first two and $E \to B$, $E \to C$ of the last two, with $D \to A$ and $E \to B$ in $S$. Complete $D \to B \leftarrow E$ to $D \leftarrow H \to E$ with $H \to D$ in $S$. Both composites are the class of the roof with the source $H$. So composition is associative, and the $(1, 1)$ are the identities.

*Universal property.* $Q$ is a functor. For $s \in S$ the roof $(s, 1)$ is inverse to $Q(s)$: one composite is $(s, s) \sim (1, 1)$, and the other is $(1, 1)$. The composite of $(s, 1)$ and $(1, f)$ is $(s, f)$. Let $F$ send $S$ to isomorphisms. We must put $\bar{F}(s, f) = F(f)F(s)^{-1}$. If $sa \in S$, then $F(a)$ is invertible, so $\bar{F}(sa, fa) = \bar{F}(s, f)$. For a completion, $F(x)$ is invertible and $F(t)F(f') = F(f)F(x)$. So
$$ \bar{F}(t, g)\bar{F}(s, f) = F(g)F(t)^{-1}F(f)F(s)^{-1} = F(gf')F(sx)^{-1} , $$
and $\bar{F}$ is a functor.

*Part 2.* An equivalence of $(1, f)$ and $(1, g)$ is a pair $a = b \in S$ with $fa = gb$.

*Part 3.* By F2 two roofs from $X$ to $Y$ are equivalent to roofs $(r, f)$ and $(r, g)$ with one denominator. Their sum is $(r, f + g)$. Let $(r', f')$ and $(r', g')$ be another choice, with $rc = r'c' \in S$. Then $Q(fc) = Q(f'c')$ and $Q(gc) = Q(g'c')$. By part 2 there is an $m \in S$ with $fcm = f'c'm$ and $gcm = g'c'm$, and $(r, f + g) \sim (r', f' + g')$. Composition is bilinear: roofs that we add have a common denominator, and $f \mapsto fc$ and $f \mapsto gf$ are additive in $\mathcal{C}$. So $Q$ is additive. It keeps the zero object and the equations of a biproduct.
:::

::: lean thm:tria-fractions
:::

The conditions here are for denominators on the right, as in $fs^{-1}$. The conditions with all arrows reversed give fractions $s^{-1}f$, and if both sets hold, the two categories are the same localization.

::: check chk:tria-fractions
1. Let $\mathcal{C}$ have one object with the endomorphism ring $\mathbb{Z}$, and let $S = \mathbb{Z} \setminus \{0\}$. What is $\mathcal{C}[S^{-1}]$?
2. Let $0 \in S$, where $0\colon X \to X$. What is $Q(X)$?
3. Compose the roofs $(2, 3)$ and $(6, 5)$ of part 1.
:::
