---
title: Real classes and real characters
---

## Real classes

By @prop:chor-basic, $\chi(g^{-1}) = \overline{\chi(g)}$, so a character is real at $g$ when $g$ is conjugate to $g^{-1}$.

::: definition def:fsi-real-class (Real class)
An element $g \in G$ is a **real element** if $g$ is conjugate to $g^{-1}$. A conjugacy class is a **real class** if it contains the inverses of its elements.
:::

::: lean def:fsi-real-class
:::

By @sec:ctab-columns the column of $g^{-1}$ is the conjugate of the column of $g$, so a class is real exactly when its column is real. In $S_n$ every class is real, since $\sigma$ and $\sigma^{-1}$ have the same cycle type. In $A_4$ the classes of $1$ and $(1\ 2)(3\ 4)$ are real, and those of $(1\ 2\ 3)$ and $(1\ 3\ 2)$ are inverse to each other. In $C_7$ only the class of $1$ is real (@fig:fsi-real-classes).

::: figure fig:fsi-real-classes {fig=a8-fsi-real-classes width=0.95}
The map $C \mapsto C^{-1}$ on the classes. Left: $A_4$, where it fixes the classes of $1$ and $(1\ 2)(3\ 4)$ and swaps the two classes of $3$-cycles. Right: $C_7$, where it fixes only $1$ and swaps $g^k$ with $g^{7 - k}$.
:::

In $A_4$ there are two real classes and two real valued characters, $1$ and $\psi$. In $C_7$ there is one real class and one real valued character. This is no accident.

::: proposition prop:fsi-real-count (Real characters and real classes) {lean="none: the proof needs Brauer's permutation lemma on the character table, which is left to a later pass"}
The number of real valued irreducible characters of $G$ is the number of real classes of $G$.
:::

::: proof
Let $\chi_1, \dots, \chi_r$ be the irreducible characters and $g_1, \dots, g_r$ representatives of the classes, and let $X$ be the table, with $X_{st} = \chi_s(g_t)$. Complex conjugation permutes the rows: $\overline{\chi_s}$ is an irreducible character, so $\overline{\chi_s} = \chi_{\alpha(s)}$ for a permutation $\alpha$. It also permutes the columns: $\overline{\chi(g_t)} = \chi(g_t^{-1}) = \chi(g_{\beta(t)})$, where $g_{\beta(t)}$ is the representative of the class of $g_t^{-1}$. Let $P$ and $Q$ be the permutation matrices of $\alpha$ and $\beta$, so that row $s$ of $PX$ is row $\alpha(s)$ of $X$, and column $t$ of $XQ$ is column $\beta(t)$ of $X$. Then
$$ \overline{X} = PX = XQ . $$
The rows of $X$ are linearly independent by @thm:chor-orthogonality, so $X$ is invertible, and $P = XQX^{-1}$. Similar matrices have the same trace. The trace of $P$ is the number of $s$ with $\alpha(s) = s$, the number of real valued $\chi_s$. The trace of $Q$ is the number of real classes.
:::

This argument is *Brauer's permutation lemma*. If permuting the rows of an invertible matrix by $\alpha$ gives the same matrix as permuting its columns by $\beta$, then $\alpha$ and $\beta$ fix the same number of points. @fig:fsi-conjugation shows the two permutations for $A_4$. The proposition gives no matching of the characters with the classes.

::: figure fig:fsi-conjugation {fig=a8-fsi-conjugation width=0.85}
Complex conjugation on the table of $A_4$ swaps the rows $\chi_2$, $\chi_3$ and the columns of $(1\ 2\ 3)$, $(1\ 3\ 2)$. Each permutation fixes two lines.
:::

## Groups of odd order

::: corollary cor:fsi-odd-order (Groups of odd order) {lean="none: the proof rests on the count of the real valued irreducible characters by the real classes, which is left to a later pass"}
Let $|G|$ be odd. Then the trivial character is the only real valued irreducible character of $G$. Every other irreducible character has complex type.
:::

::: proof
Let $g$ be real, with $hgh^{-1} = g^{-1}$. Then $h^2 g h^{-2} = g$, so $h^2$ commutes with $g$. The order $m$ of $h$ is odd, so $h = (h^2)^{(m + 1)/2}$ also commutes with $g$. So $g = hgh^{-1} = g^{-1}$, and $g^2 = 1$. As $|G|$ is odd, $g = 1$. So the class of $1$ is the only real class, and by @prop:fsi-real-count the trivial character is the only real valued irreducible character.
:::

So the other irreducible characters come in pairs $\chi \ne \overline{\chi}$, and the number of classes is odd. @exr:fsi-odd-squares gives a second proof with the indicator.

::: check chk:fsi-real-classes
1. Show that every class of $D_4$ and of $Q_8$ is real.
2. Find the real classes and the real valued characters of $C_6$.
3. A group of order $15$ has how many real valued irreducible characters?
:::
