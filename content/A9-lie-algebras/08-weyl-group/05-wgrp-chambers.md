---
title: The group and the chambers
---

We can now explain why $W$ has as many elements as there are chambers.

## Free and transitive

By Section 7.6 each reflection $s_\alpha$ maps chambers onto chambers and bases to bases. So every $w \in W$ does the same. For $v \in E$ we have $(v, w\alpha) = (w^{-1}v, \alpha)$, so
$$ C(w\Delta) = wC(\Delta) . $$ {#eq:wgrp-equivariant}
So the one-to-one correspondence of @prop:rsys-chambers-bases is compatible with $W$.

::: theorem thm:wgrp-regular (The action on chambers and bases) {lean="none: needs Weyl chambers, which Mathlib does not have"}
$W$ acts freely and transitively on the set of the Weyl chambers of $\Phi$, and also on the set of the bases. In other words, for two chambers $C'$ and $C''$ there is exactly one $w \in W$ with $wC' = C''$, and the same holds for bases. So $\lvert W\rvert$ is the number of chambers.
:::

::: proof
By @eq:wgrp-equivariant it is enough to treat chambers.

*Transitive.* Let $C = C(\Delta)$ and $\gamma \in C$, and let $\gamma'$ be a point of a chamber $C'$. Since $W$ is finite, we can choose $w \in W$ such that $(w\gamma', \gamma)$ is as large as possible. For each $i$ this gives
$$ (w\gamma', \gamma) \geq (s_iw\gamma', \gamma) = (w\gamma', \gamma) - \langle w\gamma', \alpha_i\rangle(\alpha_i, \gamma) . $$ {#eq:wgrp-largest}
Here $(\alpha_i, \gamma) > 0$, so $\langle w\gamma', \alpha_i\rangle \geq 0$. The vector $w\gamma'$ is regular, that is, it lies on no mirror. So $\langle w\gamma', \alpha_i\rangle > 0$ for all $i$. So $w\gamma' \in C$, and $wC' = C$. If also $w''C'' = C$, then $w''^{-1}w$ sends $C'$ to $C''$.

*Free.* Let first $wC = C$. By @eq:wgrp-equivariant and @prop:rsys-chambers-bases, $w\Delta = \Delta$. So $w\alpha_i$ is positive for every $i$, and $\ell(ws_i) > \ell(w)$ for every $i$ by @prop:wgrp-length-inversions. But if $w \neq e$, a shortest word of $w$ has a last letter $s_i$, and then $\ell(ws_i) < \ell(w)$. So $w = e$. Now let $wC' = C'$ for any chamber $C'$. There is $u \in W$ with $C' = uC$, so $u^{-1}wu$ sends $C$ to $C$. So $u^{-1}wu = e$ and $w = e$.

If $wC' = w'C'$, then $w^{-1}w'$ fixes $C'$, so $w = w'$. So $w \mapsto wC$ is a bijection from $W$ to the set of chambers.
:::

So $A_3$ has $24$ chambers, and $B_n$ has $2^nn!$. The theorem also shows that all bases of $\Phi$ look alike. For two bases there is a map in $W$ from one to the other, and it keeps lengths and angles.

## Labels for the chambers

After we fix $C$, every chamber has a name: the element $w$ with this chamber $wC$. @fig:wgrp-opening and @fig:wgrp-b2-chambers show the names for $A_2$ and $B_2$, and @fig:wgrp-g2-chambers uses words for $G_2$.

::: figure fig:wgrp-b2-chambers {fig=a9-wgrp-b2-chambers width=0.6}
The eight chambers of $B_2$ with $\alpha_1 = \varepsilon_1 - \varepsilon_2$ and $\alpha_2 = \varepsilon_2$. The chamber $wC$ has the label $w$, and $C$ is shaded. The chamber opposite to $C$ has the longest word.
:::

::: figure fig:wgrp-g2-chambers {fig=a9-wgrp-g2-chambers width=0.62}
The twelve chambers of $G_2$. A label such as $121$ stands for $s_1s_2s_1$. The two ways around the origin from $C$ meet at the opposite chamber, where $121212$ and $212121$ are the same element.
:::

Call two chambers neighbors if exactly one mirror separates them. By Section 8.3 the mirror of $\alpha_i$ is the only one that separates $C$ and $s_iC$. We apply $w$. Then the mirror of $w\alpha_i$ is the only one that separates $wC$ and $ws_iC$. So $wC$ and $ws_iC$ are neighbors, and the step from one to the other multiplies the label by $s_i$ on the right. This is different from the action of the reflection $s_i$ on the plane, which sends $wC$ to $s_iwC$ and multiplies on the left.

A word $(i_1, \dots, i_k)$ therefore describes a path of chambers from $C$ to $wC$, called a gallery:
$$ C, \quad s_{i_1}C, \quad s_{i_1}s_{i_2}C, \quad \dots, \quad s_{i_1}s_{i_2}\cdots s_{i_k}C = wC . $$ {#eq:wgrp-gallery}
We read the word from left to right along the path. In step $a$ the path crosses the mirror of the root $s_{i_1}\cdots s_{i_{a-1}}(\alpha_{i_a})$.

How many mirrors separate $C$ from $wC$? Let $\gamma \in C$ and $\beta \in \Phi^+$. Then $(w\gamma, \beta) = (\gamma, w^{-1}\beta)$ is negative exactly when $\beta \in \operatorname{Inv}(w^{-1})$. So the number is $n(w^{-1}) = \ell(w^{-1}) = \ell(w)$.

In particular $C$ and $uC$ are neighbors exactly when $\ell(u) = 1$, so when $u$ is a simple reflection. We apply $w$. The neighbors of $wC$ are exactly the $\ell$ chambers $ws_1C, \dots, ws_\ell C$, one for each simple root.

Now take a word of $w$. Every path from $C$ to $wC$ has to cross each of these mirrors. If the word is a shortest one, there are only $\ell(w)$ steps. So the gallery crosses each of these mirrors once, and it crosses no other mirror (@fig:wgrp-gallery).

::: figure fig:wgrp-gallery {fig=a9-wgrp-gallery width=1}
Two galleries from $C$ to $s_1s_2C$ in $A_2$. (a) The shortest word $s_1s_2$ crosses two mirrors, each once. (b) The word $s_2s_1s_2s_1$ has the same product and four crossings. It crosses the mirror of $\alpha_2$, drawn thick, at the first and at the last step. These are the two letters that @ex:wgrp-shorten omits.
:::

## One point of each orbit

We now let $W$ act on all of $E$. The closed fundamental chamber is the set
$$ \overline{C} = \{v \in E : (v, \alpha_i) \geq 0 \text{ for } 1 \leq i \leq \ell\} . $$ {#eq:wgrp-closed-chamber}

::: proposition prop:wgrp-fundamental-domain (The closed chamber and the orbits) {lean="none: needs Weyl chambers, which Mathlib does not have"}
Every orbit of $W$ in $E$ meets $\overline{C}$ in exactly one point.
:::

::: proof
*At least one point.* Let $v \in E$ and $\gamma \in C$. Choose $w \in W$ such that $(wv, \gamma)$ is as large as possible. As in @eq:wgrp-largest, $\langle wv, \alpha_i\rangle \geq 0$ for all $i$. So $wv \in \overline{C}$.

*At most one point.* We prove a little more. Let $v, v' \in \overline{C}$ and $wv = v'$. We claim that $v = v'$, and that $w$ is a product of simple reflections that fix $v$. We use induction on $\ell(w)$. If $\ell(w) = 0$, then $w = e$ is the empty product and $v = v'$. Let $\ell(w) > 0$, and let $s_i$ be the last letter of a shortest word of $w$. Then $\ell(ws_i) < \ell(w)$, so $w\alpha_i$ is negative. Since $v \in \overline{C}$ and $v' \in \overline{C}$,
$$ 0 \leq (v, \alpha_i) = (wv, w\alpha_i) = (v', w\alpha_i) \leq 0 . $$ {#eq:wgrp-squeeze}
So $(v, \alpha_i) = 0$ and $s_iv = v$. So $(ws_i)v = v'$, and $ws_i$ is shorter than $w$. By induction $v = v'$, and $ws_i$ is a product of simple reflections that fix $v$. So $w = (ws_i)s_i$ is such a product too.
:::

::: proposition prop:wgrp-stabilizer (Stabilizers) {lean="none: needs Weyl chambers and the generation by simple reflections; Mathlib has neither"}
Let $v \in \overline{C}$. The [[stabilizer]] of $v$ in $W$ is generated by the simple reflections $s_i$ with $(v, \alpha_i) = 0$.
:::

::: proof
These $s_i$ fix $v$. Conversely, if $wv = v$, then the claim in the last proof with $v' = v$ says that $w$ is a product of simple reflections that fix $v$. A simple reflection $s_i$ fixes $v$ exactly when $(v, \alpha_i) = 0$.
:::

::: example ex:wgrp-sorting (Sorting)
For $A_n$ the closed chamber consists of the vectors with $v_1 \geq v_2 \geq \dots \geq v_{n+1}$, and $W$ permutes the coordinates. So the point of the orbit of $v$ in $\overline{C}$ is the sorted vector. It is unique, but a permutation that sorts $v$ is not unique when $v$ has equal coordinates. The stabilizer of $v = (3, 3, 1, -7)$ is $\{e, (1\ 2)\}$, generated by the one exchange of neighbors that fixes $v$. The orbit has $24/2 = 12$ points.
:::

How do we find the point in $\overline{C}$ in practice? Look for a simple root with $(v, \alpha_i) < 0$ and replace $v$ by $s_iv$. Repeat this until there is no such root. For $\gamma \in C$ each step makes $(v, \gamma)$ larger, and the orbit is finite, so this stops.

::: example ex:wgrp-descent (Into the closed chamber of $B_3$)
Here $s_1$ and $s_2$ exchange neighboring coordinates, and $s_3$ changes the sign of the last one. We start at $v = (1, -3, 2)$ and use $s_2, s_1, s_3, s_2, s_1$ in this order:
$$ (1, -3, 2) \to (1, 2, -3) \to (2, 1, -3) \to (2, 1, 3) \to (2, 3, 1) \to (3, 2, 1) . $$
The first reflection acts first, so it is the last letter of the word: $wv = (3, 2, 1)$ with $w = s_1s_2s_3s_1s_2$.

We find $\ell(w)$ without this word. The point $wv$ is in $C$. So for a positive root $\beta$ the root $w\beta$ is negative exactly when $(wv, w\beta) = (v, \beta)$ is negative. So $\operatorname{Inv}(w)$ consists of the positive roots with a negative inner product with $(1, -3, 2)$. They are $\varepsilon_1 - \varepsilon_3$, $\varepsilon_2 - \varepsilon_3$, $\varepsilon_2$, $\varepsilon_1 + \varepsilon_2$ and $\varepsilon_2 + \varepsilon_3$. So $\ell(w) = 5$, and our word is a shortest one.
:::

If $v \in C$, no simple reflection fixes $v$. So the stabilizer is $\{e\}$, and by the orbit-stabilizer theorem (@thm:act-orbit-stabilizer) the orbit has $\lvert W\rvert$ points. The vector with $\langle v, \alpha_j\rangle = 1$ for all $j$ is of this kind. For a point on a mirror the orbit is smaller, as in @ex:wgrp-orbit-a2.

@fig:wgrp-permutohedron is a picture of @fig:wgrp-length-a3 in space, with the same $24$ vertices and $36$ edges. In Chapter 11 the points of $\overline{C}$ with integer values $\langle v, \alpha_i\rangle$ will label modules.

::: figure fig:wgrp-permutohedron {fig=a9-wgrp-permutohedron width=0.6}
The orbit of $\gamma = (2, 1, 0)$ under $W(A_3)$, in the coordinates of $D_3$ with $\alpha_1 = \varepsilon_2 - \varepsilon_3$, $\alpha_2 = \varepsilon_1 - \varepsilon_2$, $\alpha_3 = \varepsilon_2 + \varepsilon_3$. The $24$ points are the corners of a truncated octahedron with $8$ hexagons and $6$ squares. Its edges join $w\gamma$ and $ws_i\gamma$. The three edges at $\gamma$ are drawn in color, and the edges at the back are dashed.
:::

::: check chk:wgrp-chambers
1. In @fig:wgrp-b2-chambers find the two neighbors of the chamber $s_1s_2C$. Which chamber is $s_1(s_1s_2C)$?
2. Find the point of the closed chamber of $B_3$ in the orbit of $(-1, 4, -2)$.
3. Find the stabilizer of $(2, 0, 0)$ in $W(B_3)$, its order and the size of the orbit.
:::
