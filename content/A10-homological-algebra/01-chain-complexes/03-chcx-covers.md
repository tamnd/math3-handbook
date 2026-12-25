---
title: Chasing by covers
---

## Elements of an object without elements

A diagram chase follows elements. An object of an abelian category has no elements, but it has morphisms $x\colon X \to A$ into it, from every object $X$. We use them as elements. A morphism $f\colon A \to B$ sends $x$ to $fx$, and $f$ is mono exactly when $fx = 0$ implies $x = 0$. One step of a chase fails: if $f\colon A \to B$ is epi, a morphism $x\colon X \to B$ need not have the form $fy$ with $y\colon X \to A$. For $\mathbb{Z}/4 \to \mathbb{Z}/2$ and $x = 1_{\mathbb{Z}/2}$ there is no such $y$, since each homomorphism $\mathbb{Z}/2 \to \mathbb{Z}/4$ ends in $\{0, 2\}$. But we may replace $X$ by an object that maps onto it.

::: proposition prop:chcx-covers (Epimorphisms and covers)
A morphism $f\colon A \to B$ in an abelian category is epi exactly when for every $x\colon X \to B$ there are an epi $p\colon Y \to X$ and a morphism $y\colon Y \to A$ with $fy = xp$.
:::

::: proof
Let $f$ be epi and $x\colon X \to B$. Put $r = (x, -f)\colon X \oplus A \to B$, and let $(p, y)\colon Y \to X \oplus A$ be a kernel of $r$. Then $xp = fy$, and we show that $p$ is epi. Let $h\colon X \to T$ satisfy $hp = 0$. Then $(h, 0)\colon X \oplus A \to T$ is $0$ on the kernel of $r$. Since $f$ is epi, $r$ is epi, so $r$ is the cokernel of its kernel, and $(h, 0) = vr$ for some $v\colon B \to T$. So $vf = 0$, and $v = 0$ since $f$ is epi. So $h = vx = 0$.

Conversely, take $x = 1_B$. Then $fy = p$ is epi, so $f$ is epi.
:::

::: lean prop:chcx-covers
:::

We call $p\colon Y \to X$ a *cover* of $X$, and we say that $x$ lifts to $A$ *after a cover*. @fig:chcx-cover shows the square of the proof and the example.

::: figure fig:chcx-cover {fig=a10-chcx-cover width=0.95}
A lift after a cover. Left: $f$ is epi, and $x$ lifts to $A$ after the cover $p$. Right: the identity of $\mathbb{Z}/2$ does not lift along $\mathbb{Z}/4 \to \mathbb{Z}/2$, but it does after the cover $\mathbb{Z}/4 \to \mathbb{Z}/2$, with the identity of $\mathbb{Z}/4$ as the lift.
:::

::: proposition prop:chcx-exact-covers (Exactness and covers)
Let $A \xrightarrow{f} B \xrightarrow{g} C$ satisfy $gf = 0$. It is exact at $B$ exactly when for every $x\colon X \to B$ with $gx = 0$ there are a cover $p\colon Y \to X$ and $y\colon Y \to A$ with $fy = xp$.
:::

::: proof
Let $j\colon K \to B$ be a kernel of $g$, and write $f = je$ with $e\colon A \to K$. The sequence is exact exactly when $e$ is epi. The morphisms $x$ with $gx = 0$ are the $jx'$ with $x'\colon X \to K$, and $fy = xp$ says the same as $ey = x'p$, since $j$ is mono. So the statement is @prop:chcx-covers for $e$.
:::

::: lean prop:chcx-exact-covers
:::

A chase also has to define morphisms.

::: lemma lem:chcx-descent (Descent along a cover) {lean="none: the proof is long and is left to a later pass"}
Let $p\colon Y \to X$ be a cover and $y\colon Y \to T$ a morphism. There is an $x\colon X \to T$ with $y = xp$ exactly when $yu = 0$ for every $u\colon U \to Y$ with $pu = 0$. This $x$ is unique.
:::

::: proof
If $y = xp$, then $yu = xpu = 0$. Conversely, let $u$ be a kernel of $p$. Since $p$ is epi, it is a cokernel of $u$, and $yu = 0$ gives a unique $x$.
:::

So a chase with elements becomes a proof in $\mathcal{A}$ by these rules.

1. An element of $A$ becomes a morphism $x\colon X \to A$. Sums and differences are the ones of $\operatorname{Hom}(X, A)$.
2. "Choose a preimage" becomes "after a cover there is a $y$". We then compose all morphisms chosen so far with the cover, and we keep their names.
3. An equation that holds after a cover holds before it, because a cover is epi.
4. "This does not depend on the choice" becomes @lem:chcx-descent.

Two covers $Y \to X$ and $Y' \to X$ have a common one, by @prop:chcx-covers with $f$ and $x$ equal to them. So a chase may use as many covers as it needs. For sheaves a cover does what an open covering does: a section of a quotient sheaf lifts only on smaller open sets.

## The five lemma

::: theorem thm:chcx-five (Five lemma)
Let the diagram
$$ \begin{array}{ccccccccc} A_1 & \xrightarrow{f_1} & A_2 & \xrightarrow{f_2} & A_3 & \xrightarrow{f_3} & A_4 & \xrightarrow{f_4} & A_5 \\ \downarrow a_1 & & \downarrow a_2 & & \downarrow a_3 & & \downarrow a_4 & & \downarrow a_5 \\ B_1 & \xrightarrow{g_1} & B_2 & \xrightarrow{g_2} & B_3 & \xrightarrow{g_3} & B_4 & \xrightarrow{g_4} & B_5 \end{array} $$
in an abelian category commute and have exact rows.

1. If $a_2$ and $a_4$ are mono and $a_1$ is epi, then $a_3$ is mono.
2. If $a_2$ and $a_4$ are epi and $a_5$ is mono, then $a_3$ is epi.
3. If $a_1$ is epi, $a_2$ and $a_4$ are isomorphisms and $a_5$ is mono, then $a_3$ is an isomorphism.
:::

::: proof
For part 1 let $x\colon X \to A_3$ satisfy $a_3 x = 0$. Then $a_4 f_3 x = g_3 a_3 x = 0$, so $f_3 x = 0$. After a cover $x = f_2 y$. Then $g_2 a_2 y = a_3 f_2 y = 0$, so after a cover $a_2 y = g_1 z'$, and after one more cover $z' = a_1 z$. Now $a_2 f_1 z = g_1 a_1 z = a_2 y$, so $f_1 z = y$, and $x = f_2 f_1 z = 0$. This equation holds before the covers too.

Part 2 is part 1 in $\mathcal{A}^{\mathrm{op}}$. For part 3, a morphism that is mono and epi in an abelian category is an isomorphism.
:::

::: lean thm:chcx-five
:::

F6 proves these lemmas for modules and transfers them with the embedding theorem (@thm:abc-freyd-mitchell), which it does not prove. The proof above needs no embedding.

## The snake lemma

::: theorem thm:chcx-snake (Snake lemma)
Let the diagram
$$ \begin{array}{ccccccccc} & & A & \xrightarrow{f} & B & \xrightarrow{g} & C & \to & 0 \\ & & \downarrow a & & \downarrow b & & \downarrow c & & \\ 0 & \to & A' & \xrightarrow{f'} & B' & \xrightarrow{g'} & C' & & \end{array} $$ {#eq:chcx-snake-diagram}
in an abelian category commute and have exact rows. Let $\kappa\colon \ker c \to C$ and $\pi\colon A' \to \operatorname{coker} a$ be the canonical morphisms. There is a unique $\delta\colon \ker c \to \operatorname{coker} a$ with this property:
$$ \text{if } p \text{ is a cover of } X \text{ and } gy = \kappa x p, \ f'w = by, \ \text{ then } \ \delta x p = \pi w $$ {#eq:chcx-snake-rule}
for all $x\colon X \to \ker c$, $p\colon Y \to X$, $y\colon Y \to B$ and $w\colon Y \to A'$. The sequence
$$ \ker a \to \ker b \to \ker c \xrightarrow{\ \delta\ } \operatorname{coker} a \to \operatorname{coker} b \to \operatorname{coker} c $$ {#eq:chcx-snake}
is exact. If $f$ is mono, so is $\ker a \to \ker b$. If $g'$ is epi, so is $\operatorname{coker} b \to \operatorname{coker} c$. The morphism $\delta$ is natural: a morphism from the diagram to a second one gives a commutative square with the two connecting morphisms.
:::

::: proof
*Construction.* By @prop:chcx-covers for the epi $g$ there are a cover $p\colon Y \to \ker c$ and $y\colon Y \to B$ with $gy = \kappa p$. Then $g'by = cgy = c\kappa p = 0$, so $by = f'w$ for a unique $w\colon Y \to A'$. To descend $\pi w$ along $p$, let $u\colon U \to Y$ satisfy $pu = 0$. Then $gyu = 0$, so after a cover $yu = fv$. So $f'wu = bfv = f'av$, and $wu = av$, since $f'$ is mono. So $\pi wu = 0$, and @lem:chcx-descent gives a unique $\delta$ with $\delta p = \pi w$.

*The rule.* Let $x, p_1, y_1, w_1$ be as in @eq:chcx-snake-rule. After a cover $x p_1 = p t$ for some $t$, since $p$ is epi. Then $g(y_1 - yt) = \kappa(xp_1 - pt) = 0$, so after a cover $y_1 - yt = fv$. As before $w_1 - wt = av$, so $\pi w_1 = \pi wt = \delta pt = \delta x p_1$. The rule with $x = 1$ determines $\delta$.

*Exactness.* The composites of two neighbors are $0$. For the two with $\delta$ this follows from the rule. If $x$ comes from $\ker b$, take $w = 0$. And $\pi w$ goes to the class of $f'w = by$ in $\operatorname{coker} b$, which is $0$. Now we use @prop:chcx-exact-covers.

- At $\ker b$: let $x\colon X \to B$ satisfy $bx = 0$ and $gx = 0$. After a cover $x = fv$. Then $f'av = bfv = 0$, so $av = 0$, and $v$ factors through $\ker a$.
- At $\ker c$: let $\delta x = 0$, and choose $y$ and $w$ after a cover as in the rule. Then $\pi w = 0$, so after a cover $w = av$. So $b(y - fv) = f'w - f'av = 0$, and $y - fv$ factors through $\ker b$ and goes to $gy = \kappa x$.
- At $\operatorname{coker} a$: let $x\colon X \to \operatorname{coker} a$ go to $0$ in $\operatorname{coker} b$. After a cover $x = \pi w$, and after one more $f'w = by$. Then $cgy = g'f'w = 0$, so $gy = \kappa z$ for some $z$, and the rule gives $\delta z = \pi w = x$.
- At $\operatorname{coker} b$: the diagram in $\mathcal{A}^{\mathrm{op}}$ has the same form, and there this is the case of $\ker b$.

If $f$ is mono, then so is its restriction to $\ker a$, and the statement on $g'$ is dual.

*Naturality.* Let $\varphi\colon \ker c \to \ker \tilde c$ and $\psi\colon \operatorname{coker} a \to \operatorname{coker} \tilde a$ come from a morphism to a second diagram, whose connecting morphism is $\tilde\delta$. Compose $y$ and $w$ of the construction with this morphism. The rule for $\tilde\delta$, with $x = \varphi$, gives $\tilde\delta \varphi p = \psi \pi w = \psi \delta p$, so $\tilde\delta\varphi = \psi\delta$.
:::

::: lean thm:chcx-snake
:::

The rule @eq:chcx-snake-rule is the recipe of A6 (@thm:exsq-snake): lift, apply $b$, pull back, take the class. There is no sign in it.

::: lemma lem:chcx-three-by-three (Three by three lemma) {lean="none: the proof is long and is left to a later pass"}
Let the diagram
$$ \begin{array}{ccccccccc} 0 & \to & A_1 & \xrightarrow{u_1} & A_2 & \xrightarrow{u_2} & A_3 & \to & 0 \\ & & \downarrow \alpha_1 & & \downarrow \alpha_2 & & \downarrow \alpha_3 & & \\ 0 & \to & B_1 & \xrightarrow{v_1} & B_2 & \xrightarrow{v_2} & B_3 & \to & 0 \\ & & \downarrow \gamma_1 & & \downarrow \gamma_2 & & \downarrow \gamma_3 & & \\ 0 & \to & C_1 & \xrightarrow{w_1} & C_2 & \xrightarrow{w_2} & C_3 & \to & 0 \end{array} $$
in an abelian category commute, and let the columns $0 \to A_j \to B_j \to C_j \to 0$ be exact.

1. If the first two rows are exact, so is the third.
2. If the last two rows are exact, so is the first.
3. If the first and the third row are exact and $v_2 v_1 = 0$, then the second row is exact.
:::

::: proof
For part 1 apply @thm:chcx-snake to the first two rows. The kernels of the $\alpha_j$ are $0$ and their cokernels are the $C_j$, so @eq:chcx-snake is the third row. Part 2 is dual.

For part 3 let $v_1 x = 0$. Then $w_1\gamma_1 x = \gamma_2 v_1 x = 0$, so $\gamma_1 x = 0$ and $x = \alpha_1 s$. Now $\alpha_2 u_1 s = v_1\alpha_1 s = 0$ gives $s = 0$, so $v_1$ is mono. Dually $v_2$ is epi. At $B_2$ let $v_2 x = 0$. Then $w_2 \gamma_2 x = 0$, so after a cover $\gamma_2 x = w_1 \gamma_1 y$ for some $y$ into $B_1$. So $\gamma_2(x - v_1 y) = 0$ and $x - v_1 y = \alpha_2 s$. Then $\alpha_3 u_2 s = v_2 x - v_2 v_1 y = 0$, so $u_2 s = 0$, and after a cover $s = u_1 t$. So $x = v_1(y + \alpha_1 t)$.
:::

::: check chk:chcx-covers
1. In $\mathsf{Mod}_R$, why can one always take the cover $Y$ in @prop:chcx-covers to be a free module?
2. Which step in the construction of $\delta$ uses that $f'$ is mono, and which uses exactness at $B$?
3. Give a diagram with $v_2v_1 \neq 0$ and all other hypotheses of part 3 of @lem:chcx-three-by-three. (Hint: take $A_1 = 0$, $A_2 = A_3$ and $C_3 = 0$.)
:::
