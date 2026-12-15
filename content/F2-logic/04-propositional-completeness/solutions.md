---
title: Solutions
---

## Check yourself

::: answer chk:psc-soundness
1. $v(p) = 1$, $v(q) = 0$. Then $p \vee q$ has the value $1$ and $p \wedge q$ the value $0$.
2. The cases ${\bot}\mathrm{E}$ and RAA. In both, the conclusion would follow from a premise $\bot$ that is true under $v$, and the proof rules this out with $\overline{v}(\bot) = 0$.
3. $\overline{w}(p \vee \neg p) = \max(\tfrac{1}{2}, 0) = \tfrac{1}{2}$, so $\neg (p \vee \neg p)$ has the value $0$ and $\neg \neg (p \vee \neg p)$ the value $1$. This agrees: the formula is intuitionistically derivable, and @prop:psc-peirce-not-intuitionistic says that such a formula has the value $1$.
:::

::: answer chk:psc-consistent
1. No. From $p$ and $p \to q$, ${\to}\mathrm{E}$ gives $q$; with $q \to r$ it gives $r$; with $\neg r$ it gives $\bot$.
2. If both are inconsistent, then $\Gamma \vdash \neg \varphi$ by part 3 and $\Gamma \vdash \varphi$ by part 2 of @prop:psc-consistent-iff. Then ${\to}\mathrm{E}$ gives $\Gamma \vdash \bot$, against the consistency of $\Gamma$.
3. $\{p_0, \ p_0 \to p_1, \ p_1 \to p_2, \ p_2 \to p_3\}$, with three steps of ${\to}\mathrm{E}$.
:::

::: answer chk:psc-maximal
1. $p \to q \notin \Gamma$, by part 6, since $p \in \Gamma$ and $q \notin \Gamma$. $q \to p \in \Gamma$, since $q \notin \Gamma$. $\neg q \in \Gamma$ by part 3, and $p \wedge \neg q \in \Gamma$ by part 4.
2. No. It contains $p_i$ or $\neg p_i$ for each $i$, so it has infinitely many members.
3. The set after step 6 is $\{p \vee q, \neg p, q, r\}$, and with $q \wedge r$ it is satisfied by $p = 0$, $q = r = 1$. So $q \wedge r$ is added.
:::

::: answer chk:psc-completeness
1. Yes. By the truth lemma $\overline{v}(r) = 1$, so $\overline{v}((p \to q) \vee r) = 1$, and the truth lemma again puts the formula in $\Gamma^*$.
2. Part 6. Its proof used ${\to}\mathrm{I}$, ${\to}\mathrm{E}$ and ${\bot}\mathrm{E}$, and part 3, which used @prop:pnd-move-assumption.
3. $p \to (q \to p)$ is a tautology, so it is derivable. $(p \to q) \to p$ has the value $0$ at $p = 0$, so it is not.
:::

::: answer chk:psc-compactness
1. Yes to both. Take $p_0 = 0$, $p_1 = 1$, and $p_n = 0$ for $n \geq 2$. Then $p_1 \to \neg p_2$ holds, and each $p_n \to \neg p_{n + 1}$ with $n \geq 2$ holds since $p_n = 0$.
2. No. $\{p, \neg p\}$ is unsatisfiable, and each of its formulas is satisfiable. Compactness gives a finite unsatisfiable subset, which may have more than one formula.
3. In part 1, through part 4 of @prop:psc-consistent-iff, and in part 2 directly. Both rest on @prop:pnd-finite-assumptions.
:::

::: answer chk:psc-konig
1. Yes: an initial segment of a string has at most as many symbols $1$ as the string. Each sequence with at most two symbols $1$ is an infinite path, for example $0, 0, 0, \dots$.
2. The search returns to the node $0$ and visits $01$.
3. The variables $p_{i, c}$ must be renamed to $p_0, p_1, \dots$, and Chapter 1 has countably many variables. @sec:psc-zorn removes the condition.
:::

## Exercises

::: solution exr:psc-not-derivable
In each case the countermodel satisfies the assumptions and gives the conclusion the value $0$, so soundness excludes a derivation.

1. $p = 0$, $q = 1$: $p \to q = 1$, $\neg p = 1$, $\neg q = 0$.
2. $p = 0$, $q = 1$: $p \to q = 1$ and $q \to p = 0$.
3. $p = 1$, $q = 0$: $\neg (p \wedge q) = 1$ and $\neg p = 0$.
4. $p = 0$, $q = 1$, $r = 0$: $p \vee q = 1$, $p \to r = 1$, $r = 0$.
:::

::: solution exr:psc-consistent-sets
1. Inconsistent. ${\vee}\mathrm{E}$ on $p \vee q$: in the case $[p]^1$, ${\to}\mathrm{E}$ with $\neg p$ gives $\bot$; in the case $[q]^2$, ${\to}\mathrm{E}$ with $\neg q$ gives $\bot$.
2. Inconsistent. ${\vee}\mathrm{E}$ on $p \vee q$: from $[p]^1$, ${\to}\mathrm{E}$ with $p \to q$ gives $q$, and with $\neg q$ gives $\bot$; from $[q]^2$, ${\to}\mathrm{E}$ with $\neg q$ gives $\bot$.
3. Consistent: $p_n = 1$ for even $n$ and $p_n = 0$ for odd $n$.
4. Consistent: $p_0 = 1$ and $p_n = 0$ for $n \geq 1$. Then $p_0 \to \neg p_1$ holds, and the other implications have a false premise.
:::

::: solution exr:psc-maximal-basic
1. A tautology $\tau$ satisfies $\vdash \tau$ by @cor:psc-strong-completeness, so $\Gamma \vdash \tau$ and $\tau \in \Gamma$ by part 1 of @prop:psc-maximal-properties.
2. $\varphi \notin \Gamma$ by part 3, so $\psi \in \Gamma$ by part 5.
3. $\neg (\varphi \wedge \psi) \in \Gamma$ if and only if $\varphi \wedge \psi \notin \Gamma$ (part 3), if and only if $\varphi \notin \Gamma$ or $\psi \notin \Gamma$ (part 4), if and only if $\neg \varphi \in \Gamma$ or $\neg \psi \in \Gamma$ (part 3).
4. $\Gamma \setminus \{\varphi\}$ is consistent, as a subset of $\Gamma$. It does not contain $\varphi$, and adding $\varphi$ gives $\Gamma$, which is consistent. So it is not maximal.
:::

::: solution exr:psc-completeness-converse
1. Let $\Gamma$ be consistent, and suppose that no assignment satisfies it. Then $\Gamma \models \bot$, since the condition on the assignments that satisfy $\Gamma$ holds for no assignment. By the hypothesis $\Gamma \vdash \bot$, which is false.
2. If $\Gamma \vdash \bot$, take any $\varphi$: ${\bot}\mathrm{E}$ gives $\varphi$ and $\neg \varphi$. Conversely, ${\to}\mathrm{E}$ on $\neg \varphi = \varphi \to \bot$ and $\varphi$ gives $\bot$.
3. If $\Gamma$ is inconsistent, ${\bot}\mathrm{E}$ gives $\varphi \wedge \neg \varphi$. If $\Gamma \vdash \varphi \wedge \neg \varphi$, then ${\wedge}\mathrm{E}$ and part 2 give $\Gamma \vdash \bot$.
:::

::: solution exr:psc-iff-case
1. By part 4 of @prop:psc-maximal-properties, $\varphi \leftrightarrow \psi \in \Gamma$ if and only if $\varphi \to \psi \in \Gamma$ and $\psi \to \varphi \in \Gamma$. By part 6, this holds if and only if ($\varphi \notin \Gamma$ or $\psi \in \Gamma$) and ($\psi \notin \Gamma$ or $\varphi \in \Gamma$), that is, if both or neither lie in $\Gamma$.
2. $\overline{v}(\varphi \leftrightarrow \psi) = 1$ if and only if $\overline{v}(\varphi) = \overline{v}(\psi)$. By the hypothesis of the induction this holds if and only if both or neither of $\varphi$, $\psi$ lie in $\Gamma$, and by part 1 if and only if $\varphi \leftrightarrow \psi \in \Gamma$.
:::

::: solution exr:psc-maximal-is-assignment
1. By @lem:psc-truth-lemma, $\varphi \in \Gamma$ if and only if $\overline{v}(\varphi) = 1$, if and only if $\varphi \in \Gamma_v$.
2. Let $v(p) \neq u(p)$, say $v(p) = 1$ and $u(p) = 0$. Then $p \in \Gamma_v$ and $p \notin \Gamma_u$.
3. Each $\Gamma_v$ is maximal consistent, as shown after @def:psc-maximal-consistent. The map is injective by part 2 and onto by part 1.
:::

::: solution exr:psc-infinite-path
1. These are the strings without $11$, the tree of @fig:psc-binary-tree. Its infinite paths are the sequences with no two adjacent symbols $1$. There are uncountably many of them.
2. A tree: an initial segment of $0^n 1^m$ is $0^k$ with $k \leq n$, or $0^n 1^j$ with $j \leq m \leq n$. It is infinite, and its only infinite path is $0, 0, 0, \dots$: a path that has a $1$ at place $n$ continues with $1$ only, and it leaves the tree after $n$ more places.
3. Not a tree: $10$ is in the set, and its initial segment $1$ is not.
4. A tree, since the condition is on all initial segments. Its infinite paths are the sequences in which each initial segment has at most one more $1$ than $0$, for example $1, 0, 1, 0, \dots$ and $0, 0, 0, \dots$.
:::

::: solution exr:psc-three-valued
1. Take $w(p) = \tfrac{1}{2}$, $w(q) = 1$. Then $\neg p = 0$ and $\neg q = 0$, so $\neg p \to \neg q = 1$. Also $q \to p = (1 \to \tfrac{1}{2}) = \tfrac{1}{2}$. The formula has the value $1 \to \tfrac{1}{2} = \tfrac{1}{2}$.
2. Of two values $a$ and $b$, one is at most the other, so $a \to b = 1$ or $b \to a = 1$, and the maximum is $1$. It does not follow: @prop:psc-peirce-not-intuitionistic gives only one direction. In fact $(p \to q) \vee (q \to p)$ is not intuitionistically derivable, which Kripke models show [@vandalen2013].
3. At $p = 0$, $\neg p = 1$. At $p = \tfrac{1}{2}$ and at $p = 1$, $\neg p = 0$ and $\neg \neg p = 1$. So the value is always $1$. This formula is not intuitionistically derivable either [@vandalen2013]. The three values show some non-derivabilities, and they cannot show all of them.
:::

::: solution exr:psc-finite-cover
No assignment satisfies $\Delta = \{\neg \varphi : \varphi \in \Gamma\}$, since each assignment makes some $\varphi \in \Gamma$ true. By part 1 of @thm:psc-compactness, a finite subset $\{\neg \varphi_1, \dots, \neg \varphi_k\}$ of $\Delta$ is unsatisfiable. So each assignment makes some $\varphi_i$ true, and $\varphi_1 \vee \dots \vee \varphi_k$ is a tautology.
:::

::: solution exr:psc-konig-from-compactness
The tree $T$ has a node of each length $n$: if all nodes had length less than $n$, then $T$ would have at most $2^n - 1$ members. Let $\Gamma$ contain, for each $n$, the disjunction of the $p_\sigma$ over the strings $\sigma \in T$ of length $n$, a finite nonempty disjunction. Add $\neg (p_\sigma \wedge p_\tau)$ for different strings $\sigma$, $\tau$ of the same length, $\neg p_\sigma$ for $\sigma \notin T$, and $p_{\sigma i} \to p_\sigma$ for each $\sigma$ and $i \in \{0, 1\}$. A finite subset of $\Gamma$ mentions strings of length at most $N$. Take $\tau \in T$ of length $N$, and let $p_\sigma$ be true exactly when $\sigma$ is an initial segment of $\tau$. This satisfies the subset. By compactness some $v$ satisfies $\Gamma$. For each $n$ exactly one string $\sigma^{(n)}$ of length $n$ has $p_{\sigma^{(n)}}$ true, and it lies in $T$. The last formulas make $\sigma^{(n)}$ an initial segment of $\sigma^{(n + 1)}$, so these strings are the initial segments of one infinite path.
:::

::: solution exr:psc-order-extension
1. The formulas $p_{x, x}$ give reflexivity. The formulas $p_{x, y} \wedge p_{y, x} \to \bot$ give antisymmetry, the third kind gives transitivity, and $p_{x, y} \vee p_{y, x}$ gives totality. The formulas $p_{x, y}$ for $x \leq y$ give $x \preceq y$.
2. By induction on the size of $Y$. The empty set is clear. A nonempty finite $Y$ has a minimal element $m$: no $y \neq m$ in $Y$ has $y \leq m$, since a strictly decreasing chain in $Y$ is finite. Order $Y \setminus \{m\}$ by the hypothesis of the induction and put $m$ first. If $x \leq y$ with $x \neq y$, then $y \neq m$, so either $x = m$, which comes first, or both lie in $Y \setminus \{m\}$, where the order contains $\leq$.
3. A finite subset $\Delta$ of $\Gamma$ mentions finitely many elements; let $Y$ be the set of them. Order $Y$ totally by part 2, and let $p_{x, y}$ be true when $x$, $y \in Y$ and $x$ comes before or equals $y$. Each formula of $\Delta$ mentions only elements of $Y$, so it holds. By compactness $\Gamma$ is satisfiable, and part 1 gives the total order.
:::

::: solution exr:psc-three-colors
Take the variables $p_{u, c}$ for $u \in V$ and $c \in \{1, 2, 3\}$. Let $\Gamma$ contain $p_{u, 1} \vee p_{u, 2} \vee p_{u, 3}$ and $\neg (p_{u, c} \wedge p_{u, d})$ for $c \neq d$, for each vertex $u$, and $\neg (p_{u, c} \wedge p_{w, c})$ for each edge $\{u, w\}$ and each $c$. An assignment that satisfies $\Gamma$ gives each vertex exactly one color, with different colors at the ends of each edge. A finite subset of $\Gamma$ mentions a finite set $W$ of vertices. Color $W$ with the edges between its vertices by the hypothesis, and let $p_{u, c}$ be true when $u \in W$ has the color $c$. This satisfies the subset. By compactness $\Gamma$ is satisfiable.
:::

::: solution exr:psc-interpolation
1. Let $v$ satisfy $\varphi$. If $v(p) = 1$, then $\varphi[\top/p]$ has the value of $\varphi$ under $v$, which is $1$, since $\top$ has the value $1$. If $v(p) = 0$, the same holds for $\varphi[\bot/p]$. So $\models \varphi \to \varphi'$. Now let $v$ satisfy $\varphi[\top/p]$, and let $v'$ agree with $v$ except that $v'(p) = 1$. Then $v'$ satisfies $\varphi$, since $p$ does not occur in $\varphi[\top/p]$. So $v'$ satisfies $\psi$, and so does $v$, since $p$ does not occur in $\psi$. The case $\varphi[\bot/p]$ is the same with $v'(p) = 0$.
2. Each step removes one variable that is not in $\psi$, and it adds no variable. It keeps $\models \varphi \to \varphi'$ and $\models \varphi' \to \psi$. After the last step we have $\chi$ with its variables among $q_1, \dots, q_m$, and $\models \varphi \to \chi$ and $\models \chi \to \psi$ by the transitivity of $\models$.
3. Then $\chi$ has no variables, so it has the same value under each assignment. If the value is $0$, then $\varphi$ is unsatisfiable, and $\chi$ is equivalent to $\bot$. If it is $1$, then $\psi$ is a tautology, and $\chi$ is equivalent to $\top$.
:::

::: solution exr:psc-rows
1. Write $\Delta_v = \{p_1^v, \dots, p_n^v\}$. Chapter 3 reads $\neg \psi$ as $\psi \to \bot$ and $\leftrightarrow$ with $\to$ and $\wedge$, so the cases below cover all formulas. For a variable, $p_i^v \in \Delta_v$. For $\bot$, $\bot^v = \neg \bot$, derived by ${\to}\mathrm{I}$ from $[\bot]^1$. For $\psi \wedge \chi$: if both are true, ${\wedge}\mathrm{I}$; if $\psi$ is false, assume $[\psi \wedge \chi]^1$, apply ${\wedge}\mathrm{E}$ and ${\to}\mathrm{E}$ with $\neg \psi$, and ${\to}\mathrm{I}^1$. For $\psi \vee \chi$: if one is true, ${\vee}\mathrm{I}$; if both are false, ${\vee}\mathrm{E}$ on $[\psi \vee \chi]^1$ gives $\bot$ in both cases, and ${\to}\mathrm{I}^1$. For $\psi \to \chi$: if $\chi$ is true, use ${\to}\mathrm{I}$ with no discharged leaf. If $\psi$ is false, from $[\psi]^1$ and $\neg \psi$ derive $\bot$ and $\chi$ by ${\bot}\mathrm{E}$, then ${\to}\mathrm{I}^1$. If $\psi$ is true and $\chi$ false, assume $[\psi \to \chi]^1$, derive $\chi$ and then $\bot$, and apply ${\to}\mathrm{I}^1$.
2. For a tautology $\varphi^v = \varphi$ for each $v$. Let $v$ and $v'$ differ only at $p_n$. Part 1 gives $\Delta \cup \{p_n\} \vdash \varphi$ and $\Delta \cup \{\neg p_n\} \vdash \varphi$, where $\Delta = \{p_1^v, \dots, p_{n - 1}^v\}$. With ${\vee}\mathrm{E}$ on $p_n \vee \neg p_n$ and cut, $\Delta \vdash \varphi$. Repeat for $p_{n - 1}, \dots, p_1$ to get $\vdash \varphi$.
3. One for each of the $2^n$ assignments to $p_1, \dots, p_n$.
:::

::: solution exr:psc-craig
1. A $v$ that satisfies $\gamma$, $p$ and $\gamma'$ satisfies both sets, so it satisfies $p \leftrightarrow p'$, and so $p'$.
2. The formula $\gamma \wedge p$ has the variables $p, q_1, \dots, q_m$, and $\gamma' \to p'$ has $p', q_1, \dots, q_m$. @exr:psc-interpolation gives $\chi$ in $q_1, \dots, q_m$ with $\models (\gamma \wedge p) \to \chi$ and $\models \chi \to (\gamma' \to p')$. Substitute $p$ for $p'$ in the second (@prop:plf-substitution); $\chi$ does not change, so $\models \chi \to (\gamma \to p)$. The two give $\gamma \models p \to \chi$ and $\gamma \models \chi \to p$, so $\Gamma \models p \leftrightarrow \chi$.
3. $\chi = q_1 \wedge q_2$ for the first set. The second says that exactly one of $p$ and $q_1$ is true, so $\chi = \neg q_1$.
:::

::: solution exr:psc-de-bruijn-erdos
1. Take the variables $p_{u, c}$ for $u \in V$ and $c \leq k$, and the formulas of @exr:psc-three-colors with $k$ colors. A finite subset is satisfiable by the hypothesis. With @thm:psc-lindenbaum-zorn in place of Lindenbaum's lemma, the proof of completeness holds for this set of variables (@sec:psc-zorn). The proof of @thm:psc-compactness uses only completeness, soundness and @prop:pnd-finite-assumptions, so it holds too. So the set is satisfiable, and a satisfying assignment is a coloring.
2. Let $G$ have the vertices $\mathbb{N}$ and an edge between any two vertices. A finite subgraph with $n$ vertices has a coloring with $n$ colors. A coloring of $G$ with $k$ colors would give two of the vertices $0, \dots, k$ the same color, and they are joined by an edge.
3. This is the contrapositive of part 1 for this graph. For $k = 2$, take the three corners of a triangle with sides of length $1$. Each two of them are joined, so three colors are needed.
:::

::: solution exr:psc-post
1. $\varphi^\circ$ has no variables, so its value is the same under each assignment. That value is $\overline{v}(\varphi)$, since $\top$ and $\bot$ have the values $1$ and $0$ that $v$ gives to the variables they replace. So the value is $0$.
2. $\neg \varphi^\circ$ is a tautology, so $\vdash \neg \varphi^\circ$ by @cor:psc-strong-completeness. In the new system $\varphi^\circ$ is a leaf with no assumption, and ${\to}\mathrm{E}$ gives $\bot$. Then ${\bot}\mathrm{E}$ derives each formula.
:::

::: solution exr:psc-compute-branch
1. In the order $r$, $q$, $p$ the search finds the same assignment $p = 0$, $q = 1$, $r = 1$, after $12$ nodes. In the order $p$, $q$, $r$ it needed $6$. The formulas $p \vee q$ and $\neg p$ contain $p$, the last variable, so they cut no node before depth $3$.
2. In the order $p_1, \dots, p_n$ the search visits $31$, $511$, $8191$ and $131071$ nodes, that is, $2^{n + 1} - 1$. Each formula contains $p_n$, so no node above depth $n$ is cut. The search tries $0$ before $1$, and the only satisfying assignment, with all values $1$, is the last leaf. In the order $p_n, \dots, p_1$ it visits $9$, $17$, $25$ and $33$ nodes, that is, $2n + 1$. The node $p_n = 0$ is cut at once by the formula $p_n$. After that, at each depth the value $0$ is cut by one formula $p_n \to p_i$, and the value $1$ goes on.
:::
