---
title: Many returns at once
---

Color each positive integer red or blue, in any way. Must there be three numbers $a, a + n, a + 2n$ of the same color? D1 stated van der Waerden's theorem, which says yes for each number of colors and each length (@thm:van-der-waerden). We prove it now as a statement about recurrence, without a measure.

## The theorem of Furstenberg and Weiss

::: theorem thm:prc-multiple-recurrence (Furstenberg and Weiss, for the powers of one map)
Let $X$ be a nonempty compact metric space with the distance $d$, let $T \colon X \to X$ be continuous, $k \ge 1$ and $\varepsilon > 0$. Then there are a point $x \in X$ and an $n \ge 1$ with
$$ d(T^{jn} x, x) < \varepsilon \qquad \text{for } j = 1, 2, \dots, k . $$ {#eq:prc-multiple}
:::

For $k = 1$ this follows from Birkhoff's recurrence theorem (@thm:erg-birkhoff-recurrence). For larger $k$ the points $T^n x, T^{2n} x, \dots, T^{kn}x$ must be near $x$ together.

*The plan.* We may replace $X$ by a minimal set $M$. Let $U \subseteq M$ be open. By compactness there is a finite list of times such that *each* point of $M$ is in $U$ at one of them. We use this list as a finite set of colors. By induction on $k$ we build open sets $V_0, V_1, V_2, \dots$ with steps $n_1, n_2, \dots$ such that $T^{n_s}, T^{2n_s}, \dots, T^{kn_s}$ all carry $V_s$ into $V_{s-1}$. Each $V_s$ gets a color. When a color comes twice, the sum of the steps between is the $n$ that we want.

::: lemma lem:prc-minimal-return (Returns in a minimal set)
Let $M$ be a minimal set of $T$, let $U \subseteq M$ be nonempty and open in $M$, and $k \ge 0$. Then there is an $n \ge 1$ with
$$ U \cap T^{-n}U \cap T^{-2n}U \cap \dots \cap T^{-kn}U \ne \emptyset . $$
Here $T^{-c}U$ is the set of the points $x \in M$ with $T^c x \in U$.
:::

::: proof
The set $T(M)$ is a nonempty closed subset of $M$ that $T$ maps into itself, so $T(M) = M$. Hence $T^{-c}V \ne \emptyset$ for each nonempty open $V \subseteq M$. Each orbit is dense in $M$ (@prop:erg-minimal-exists), so the open sets $T^{-c}U$ with $c \ge 0$ cover $M$. Finitely many of them do:
$$ M = T^{-c_1}U \cup \dots \cup T^{-c_q}U . $$ {#eq:prc-colors}
The numbers $c_1, \dots, c_q$ depend on $U$, and not on a point.

We use induction on $k$. For $k = 0$ there is nothing to prove. Let $k \ge 1$, and let the lemma hold for $k - 1$ and all nonempty open sets of $M$. We build nonempty open sets $V_s$, numbers $n_s \ge 1$ and colors $a_s \in \{c_1, \dots, c_q\}$ with
$$ V_s \subseteq T^{-a_s}U \; (s \ge 0) , \qquad T^{jn_s} V_s \subseteq V_{s-1} \; \text{ for } s \ge 1 \text{ and } 1 \le j \le k . $$ {#eq:prc-chain}
Let $V_0 = T^{-c_1}U$ and $a_0 = c_1$. If $V_{s-1}$ is given, the lemma for $k - 1$ and the set $V_{s-1}$ gives an $n_s \ge 1$ such that
$$ W = V_{s-1} \cap T^{-n_s}V_{s-1} \cap \dots \cap T^{-(k-1)n_s}V_{s-1} $$
is not empty. The set $T^{-n_s}W$ is open and not empty, so it meets one of the sets in @eq:prc-colors, say $T^{-a_s}U$. Let $V_s = T^{-n_s}W \cap T^{-a_s}U$. If $y \in V_s$ and $1 \le j \le k$, then $T^{n_s}y \in W$, so $T^{jn_s}y = T^{(j-1)n_s}(T^{n_s}y) \in V_{s-1}$. This is @eq:prc-chain.

Among $a_0, a_1, \dots, a_q$ two are equal, say $a_s = a_t = a$ with $s < t$. Let $n = n_{s+1} + \dots + n_t$, and take a point $y \in V_t$. For $1 \le j \le k$ the second part of @eq:prc-chain, used for $t, t - 1, \dots, s + 1$, leads from $V_t$ down to $V_s$, so $T^{jn}y \in V_s \subseteq T^{-a}U$. Also $y \in V_t \subseteq T^{-a}U$. So $z = T^a y$ is in $U$, and $T^{jn}z = T^a T^{jn} y$ is in $U$ for $1 \le j \le k$.
:::

::: proof {of=thm:prc-multiple-recurrence}
By @prop:erg-minimal-exists the space $X$ contains a minimal set $M$. Let $U$ be the ball in $M$ with radius $\frac\varepsilon2$ around a point of $M$. The lemma gives an $x \in U$ with $T^{jn}x \in U$ for $1 \le j \le k$. Two points of $U$ have a distance below $\varepsilon$.
:::

## Van der Waerden's theorem

::: theorem thm:prc-vdw (Van der Waerden)
Let $r, k \ge 1$. If each positive integer has one of $r$ colors, there are $a, n \ge 1$ such that the $k$ numbers $a, a + n, \dots, a + (k-1)n$ have the same color.
:::

::: proof
Let $k \ge 2$. A coloring $c$ is a point $s = (c(1), c(2), c(3), \dots)$ of the space $\Sigma_r$ of all sequences of $r$ symbols, and the shift $\sigma$ drops the first symbol (@def:symb-shift). The space is compact (@prop:symb-cantor), and two sequences with a distance below $1$ have the same first symbol (@prop:symb-cylinders). Let $X$ be the closure of the orbit $\{ \sigma^m s : m \ge 0 \}$. It is compact and $\sigma(X) \subseteq X$.

By @thm:prc-multiple-recurrence for $k - 1$ and $\varepsilon = 1$ there are $x \in X$ and $n \ge 1$ such that $x, \sigma^n x, \dots, \sigma^{(k-1)n}x$ have the same first symbol. So $x$ has the same symbol at the places $0, n, \dots, (k-1)n$. The sequences that agree with $x$ at the first $(k-1)n + 1$ places form an open set around $x$, so it contains some $\sigma^m s$. The symbol of $\sigma^m s$ at the place $i$ is $c(m + 1 + i)$. So $a = m + 1$ and $n$ are the numbers that we need.
:::

::: corollary cor:prc-vdw-finite (The finite form)
For all $r, k \ge 1$ there is an $N$ such that each coloring of $1, \dots, N$ by $r$ colors has a progression of $k$ terms in one color.
:::

The least such $N$ is the **van der Waerden number** $W(r, k)$. The finite form follows by compactness (@exr:prc-vdw-finite). D1 showed that $W(2, 3) = 9$ (@exr:ram-vdw-9). Up to an exchange of the colors, three colorings of $1, \dots, 8$ have no progression of three terms in one color. @fig:prc-vdw shows why none of them goes on to $9$.

::: figure fig:prc-vdw {fig=n16-prc-vdw width=0.85}
The three colorings of $1, \dots, 8$ without three equal colors in progression. At the place $9$ the color R completes the progression of the upper arcs, and the color B that of the lower arcs.
:::

::: pitfall pit:prc-vdw (Long, but not infinite)
The theorem gives progressions of each finite length, and not an infinite one. Color the blocks $[2^m, 2^{m+1})$ red for even $m$ and blue for odd $m$. A progression with the step $n$ meets each long block, so it has both colors.
:::

The proof gives no bound for $W(r, k)$. @exr:prc-gallai extends it to several maps that commute, and to patterns in the plane. Chapter 11 uses a measure to find progressions in each set of positive density.

::: check chk:prc-vdw
1. Let $T$ be the rotation of the circle by $\alpha$. Which $n$ satisfy @eq:prc-multiple, and for which points $x$?
2. Where does the proof of the lemma use that the list $c_1, \dots, c_q$ does not depend on a point?
3. Find $W(r, 2)$ and $W(1, k)$.
:::
