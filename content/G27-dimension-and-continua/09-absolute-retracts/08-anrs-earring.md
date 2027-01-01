---
title: The Hawaiian earring
---

The Hawaiian earring is a compact, path-connected and locally path-connected set in the plane that is not an ANR. Its fundamental group is uncountable, although each finite part of the earring has a free group.

For $n \ge 1$ let $C_n$ be the circle of radius $1/n$ with centre $(1/n, 0)$, and let $W = \bigcup_{n \ge 1} C_n \subseteq \mathbb{R}^2$ (@prop:covr-hawaiian). This space is the **Hawaiian earring**. It is bounded, and it is closed, since the circles shrink to the point $0$, which lies in $W$. So $W$ is compact. The proof of @prop:covr-hawaiian gives retractions $r_n \colon W \to C_n$: each $r_n$ is the identity on $C_n$ and sends the other circles to $0$ (@fig:anrs-earring).

::: figure fig:anrs-earring {fig=g27-anrs-earring width=0.8}
The Hawaiian earring $W$, drawn with the circles $C_1, \dots, C_{12}$. The retraction $r_2$ keeps the circle $C_2$ (dark) and sends all the other circles to the common point $0$. Each disc round $0$ contains all but finitely many of the circles.
:::

::: proposition prop:anrs-earring-not-anr (The earring is not an ANR) {lean="none: Mathlib has no Hawaiian earring; the tie waits for Math3/G27/Ch09Retracts.lean"}
No neighbourhood of $0$ in $W$ contracts in $W$. So $W$ is not locally contractible, and it is not an ANR.
:::

::: proof
Let $V$ be a neighbourhood of $0$ in $W$, and suppose that $H \colon V \times I \to W$ is a homotopy from the inclusion to a constant map. The set $V$ contains $W \cap B(0, \varepsilon)$ for some $\varepsilon > 0$. The circle $C_n$ lies in the closed disc of radius $2/n$ round $0$, so $C_n \subseteq V$ for some $n$. Then $(z, s) \mapsto r_n(H(z, s))$ for $z \in C_n$ is a homotopy in $C_n$ from the identity of $C_n$ to a constant map. By @prop:htpy-nullhomotopic-extends the identity of $C_n$ extends to a map from the disc bounded by $C_n$ into $C_n$. This is a retraction of a disc onto its boundary circle, and @cor:fgrp-no-retraction says that there is none. So $W$ is not locally contractible at $0$ (take $U = W$), and by @prop:anrs-locally-contractible it is not an ANR.
:::

The earring is path-connected and locally path-connected (@prop:covr-hawaiian), so the proof needs the finer property of local contractibility. Now we look at the loops at $0$. Let
$$ \gamma_n(u) = \bigl( \tfrac1n - \tfrac1n \cos 2\pi u, \; \tfrac1n \sin 2\pi u \bigr) \qquad (u \in I) , $$
the loop at $0$ that runs once round $C_n$. Divide $[0, 1)$ into the intervals $J_n = [1 - 2^{-(n - 1)}, 1 - 2^{-n}]$ for $n \ge 1$, so $J_1 = [0, \tfrac12]$ and $J_2 = [\tfrac12, \tfrac34]$. For a set $S$ of positive integers let $\ell_S \colon I \to W$ run $\gamma_n$ on $J_n$ for $n \in S$, at the speed that fits $J_n$, stay at $0$ on $J_n$ for $n \notin S$, and put $\ell_S(1) = 0$ (@fig:anrs-earring-loop).

::: proposition prop:anrs-earring-uncountable (An uncountable group) {lean="none: Mathlib has no Hawaiian earring; the tie waits for Math3/G27/Ch09Retracts.lean"}
Each $\ell_S$ is a loop at $0$, and $[\ell_S] \ne [\ell_{S'}]$ in $\pi_1(W, 0)$ for $S \ne S'$. So $\pi_1(W, 0)$ is uncountable.
:::

::: proof
On each $J_n$ the map $\ell_S$ is continuous with the value $0$ at both ends. A point $s < 1$ has a neighbourhood that meets at most two of the intervals, so $\ell_S$ is continuous on $[0, 1)$ (@thm:tmap-pasting). On $J_n$ the values lie in $C_n$, so $|\ell_S(s)| \le 2/n$ there. Hence $|\ell_S(s)| \le 2/N$ for $s \ge 1 - 2^{-(N - 1)}$, and $\ell_S$ is continuous at $1$.

Fix $n$. If $n \in S$, then $r_n \circ \ell_S$ is $\gamma_n \circ \varphi$, where $\varphi \colon I \to I$ is $0$ before $J_n$, rises linearly on $J_n$ and is $1$ after $J_n$. By @lem:fgrp-reparametrize it is homotopic to $\gamma_n$, a generator of $\pi_1(C_n, 0) \cong \mathbb{Z}$ (@thm:fgrp-circle). If $n \notin S$, then $r_n \circ \ell_S$ is constant. So $(r_n)_* [\ell_S] \ne 1$ exactly when $n \in S$, and $[\ell_S]$ determines $S$. By Cantor's diagonal argument the sets of positive integers are uncountable, and so is $\pi_1(W, 0)$.
:::

::: figure fig:anrs-earring-loop {fig=g27-anrs-earring-loop width=0.9}
(a) The time interval $I$ cut into $J_1, J_2, J_3, \dots$, with lengths $\tfrac12, \tfrac14, \tfrac18, \dots$. The loop $\ell_S$ for the odd numbers $S = \{ 1, 3, 5, \dots \}$ runs round $C_n$ on the dark intervals and rests at $0$ on the light ones. (b) The circles that this loop runs round, dark.
:::

The finite stages $W_n = C_1 \cup \dots \cup C_n$ are wedges of $n$ circles. The continuous bijection from the quotient wedge onto $W_n$ is a homeomorphism, since the wedge is compact and $W_n$ is Hausdorff (@thm:tcpt-homeomorphism). So $\pi_1(W_n, 0)$ is the free group $F_n$ on the classes $a_k$ of $\gamma_k$ (@prop:svk-wedge). The retraction $\rho_n \colon W \to W_n$ that is the identity on $W_n$ and sends the other circles to $0$ is continuous, by the argument for $r_n$. On $W_{n + 1}$ it induces the map $F_{n + 1} \to F_n$ that deletes $a_{n + 1}$. So the maps $(\rho_n)_*$ send $\pi_1(W, 0)$ to the sequences of words that agree under these deletions.

The commutator loop $c$ runs $\gamma_k$, $\gamma_{k + 1}$, $\gamma_k$ backwards and $\gamma_{k + 1}$ backwards on the four quarters of $J_k$, for each $k \ge 1$. It is continuous at $1$ by the argument above. By @lem:fgrp-reparametrize the image of $[c]$ in $F_n$ is the reduced form of
$$ [a_1, a_2] [a_2, a_3] \cdots [a_{n - 1}, a_n] , \qquad [a, b] = a b a^{-1} b^{-1} , $$
since the piece on $J_n$ becomes $a_n a_n^{-1}$. Our program cancels the pairs $a_k^{-1} a_k$ at the joins and finds a reduced word of length $2n$ for $2 \le n \le 8$, for example $a_1 a_2 a_1^{-1} a_3 a_2^{-1} a_3^{-1}$ for $n = 3$. It also checks that the words for $n$ and $n + 1$ agree under the deletion. @exr:anrs-earring-words asks you to prove the length in general. The lengths grow without bound, so $c$ is not homotopic to a loop in one finite stage $W_n$.

The group $\pi_1(W, 0)$ is not free. Cannon and Conner describe its elements by words of infinite length [@cannonconner2000]. Higman proved that each homomorphism from this group to a free group factors through one of the maps $(\rho_n)_*$ [@higman1952a]. Corson states Higman's theorem in this form [@corson2016, introduction and Definition 3]. We do not prove it. If $\pi_1(W, 0)$ were free, the identity would be $g \circ (\rho_n)_*$ for some $n$ and some homomorphism $g \colon F_n \to \pi_1(W, 0)$. Then $\pi_1(W, 0)$ would be the image of the countable group $F_n$, against @prop:anrs-earring-uncountable. The earring shows that compact metric spaces can have wild fundamental groups, while compact ANRs have the homotopy type of finite complexes, by the theorem of West in @sec:anrs-domination.

::: check chk:anrs-earring
1. What is the image of $[\ell_S]$ in $F_n$?
2. For $S = \{ 2 \}$, on which time interval does $\ell_S$ move, and which class does it have?
3. Is $W \setminus \{ 0 \}$ an ANR?
:::
