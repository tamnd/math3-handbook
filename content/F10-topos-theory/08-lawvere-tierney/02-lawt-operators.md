---
title: Local truth
---

In this chapter $\mathcal{E}$ is a topos with the subobject classifier $\top \colon 1 \to \Omega$. For a subobject $A$ of $X$ we write $\chi_A \colon X \to \Omega$ for its classifying map (@def:etop-classifier), and $\wedge, \vee, \Rightarrow \colon \Omega \times \Omega \to \Omega$ and $\bot \colon 1 \to \Omega$ for the maps of @prop:etop-internal-heyting. A map $T \to \Omega$ is a *truth value at the stage* $T$. We write $\top_T = \top \, !_T$ for the truth value "true" at $T$.

Two facts about classifying maps are used again and again. First, for $f \colon Y \to X$ we have $\chi_A f = \chi_{f^{-1} A}$, since a pullback of a pullback is a pullback. Second, a map $g \colon T \to X$ factors through $A$ exactly when $\chi_A g = \top_T$. In particular, two maps $\phi, \psi \colon X \to \Omega$ are equal when $\phi g = \top_T$ and $\psi g = \top_T$ hold for the same maps $g \colon T \to X$. To see this, take for $g$ the mono of $\phi^{-1}(\top)$, and then the mono of $\psi^{-1}(\top)$. The result is $\phi^{-1}(\top) = \psi^{-1}(\top)$.

## Operators and closures

::: definition def:lawt-topology (Lawvere-Tierney topology) {lean="none: this chapter has no Lean ties"}
A **Lawvere-Tierney topology** on $\mathcal{E}$, or an *operator* for short, is a map $j \colon \Omega \to \Omega$ with
$$ j \top = \top , \qquad j j = j , \qquad j \circ \wedge = \wedge \circ (j \times j) . $$
For a subobject $A$ of $X$, the *closure* $\overline{A}$ of $A$ for $j$ is the subobject of $X$ with $\chi_{\overline{A}} = j \chi_A$. The subobject $A$ is a **dense subobject** of $X$ if $\overline{A} = X$, and a **closed subobject** if $\overline{A} = A$.

A **universal closure operator** on $\mathcal{E}$ gives each subobject $A$ of each object $X$ a subobject $\overline{A}$ of $X$ such that, for all $A, B \in \operatorname{Sub}(X)$ and each map $f \colon Y \to X$:
$$ A \le \overline{A} , \qquad \overline{\overline{A}} = \overline{A} , \qquad \overline{A \wedge B} = \overline{A} \wedge \overline{B} , \qquad f^{-1} (\overline{A}) = \overline{f^{-1} A} . $$
:::

The third rule of a closure operator makes it monotone: if $A \le B$, then $A = A \wedge B$, so $\overline{A} = \overline{A} \wedge \overline{B} \le \overline{B}$. The fourth rule, *stability*, says that the closure commutes with each change of stage. A dense subobject is one that is "true almost everywhere" in the sense of $j$, as the interval without its middle point in Section 8.1.

Each topos has these two operators. The identity $1_\Omega$ has $\overline{A} = A$: each subobject is closed, and only $X$ is dense in $X$. The map $\top \, !_\Omega$ has $\overline{A} = X$: each subobject is dense, and only $X$ is closed in $X$. In the trivial topos, where $0 \cong 1$, the two operators are the same map.

## Three forms of one notion

The closure of the subobject $\top \colon 1 \rightarrowtail \Omega$ is the subobject $J$ of $\Omega$ with $\chi_J = j \chi_\top = j$, since $\chi_\top = 1_\Omega$. For a truth value $p \colon T \to \Omega$ we write $p \in J$ when $p$ factors through $J$, that is, when $j p = \top_T$. These are the *dense truth values*. If $p = \chi_P$, then $j p = \chi_{\overline{P}}$, so $p \in J$ exactly when $P$ is dense in $T$. @fig:lawt-three-forms shows the three forms and the maps between them.

::: figure fig:lawt-three-forms {fig=f10-lawt-three-forms width=0.9}
The three forms of a Lawvere-Tierney topology and the maps of @thm:lawt-closure. An operator $j$ gives the closure with $\chi_{\overline{A}} = j \chi_A$. A closure gives $J$, the closure of $\top$ in $\Omega$. A subobject $J$ gives back $j = \chi_J$. The program checks on the presheaves on the chain $0 < 1 < 2$ that each of the $8$ operators passes the round trip through the closure of subpresheaves of $\Omega$ and back.
:::

::: theorem thm:lawt-closure (Operators, closures and dense truth values) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a topos. These maps are bijections between the three sets below.

1. The operators $j$ on $\mathcal{E}$.
2. The universal closure operators on $\mathcal{E}$.
3. The subobjects $J$ of $\Omega$ such that, for each object $T$ and all $p, q \colon T \to \Omega$:
   (D1) $\top_T \in J$; (D2) $\wedge(p, q) \in J$ exactly when $p \in J$ and $q \in J$; (D3) if $\chi_J \, p \in J$, then $p \in J$.

An operator $j$ goes to the closure with $\chi_{\overline{A}} = j \chi_A$. A closure goes to $J = \overline{\{\top\}}$, the closure of $\top \colon 1 \rightarrowtail \Omega$. A subobject $J$ goes to $\chi_J$. The composite of the three maps, from any of the three sets back to itself, is the identity.
:::

::: proof
*From an operator to a closure.* Let $j$ be an operator, and let $\overline{A}$ be classified by $j \chi_A$. For $f \colon Y \to X$,
$$ \chi_{f^{-1} \overline{A}} = j \chi_A f = j \chi_{f^{-1} A} = \chi_{\overline{f^{-1} A}} , $$
which is stability. For $A, B \in \operatorname{Sub}(X)$, @prop:etop-internal-heyting gives
$$ \chi_{\overline{A \wedge B}} = j \circ \wedge (\chi_A, \chi_B) = \wedge (j \chi_A, j \chi_B) = \chi_{\overline{A} \wedge \overline{B}} . $$
Next, $\chi_{\overline{\overline{A}}} = j j \chi_A = j \chi_A$. Last, let $m \colon A \rightarrowtail X$ be the mono. Then $\chi_A m = \top_A$, so $\chi_{\overline{A}} m = j \top \, !_A = \top_A$, and $m$ factors through $\overline{A}$. So $A \le \overline{A}$.

*From a closure to an operator.* Let $A \mapsto \overline{A}$ be a universal closure operator, let $J = \overline{\{\top\}}$, and let $j = \chi_J$. Since $A = \chi_A^{-1}(\top)$, stability gives
$$ \overline{A} = \chi_A^{-1} (\overline{\{\top\}}) = \chi_A^{-1} (J) , \qquad \text{so} \qquad \chi_{\overline{A}} = \chi_J \chi_A = j \chi_A . \tag{$\ast$} $$
We check the three rules for $j$. First, $\top^{-1}(J) = \overline{\top^{-1} \{\top\}} = \overline{1} = 1$, by stability and $1 \le \overline{1}$. So $j \top = \chi_1 = \top$. Second, by $(\ast)$ with $A = J$, we get $j j = \chi_J \chi_J = \chi_{\overline{J}} = \chi_J = j$, since $\overline{J} = \overline{\overline{\{\top\}}} = J$. Third, in $\Omega \times \Omega$ let $P_i$ be the subobject classified by the projection $\pi_i$, for $i = 1, 2$. Then $\wedge = \wedge(\pi_1, \pi_2)$ classifies $P_1 \wedge P_2$, and $(\ast)$ gives
$$ j \circ \wedge = \chi_{\overline{P_1 \wedge P_2}} = \chi_{\overline{P_1} \wedge \overline{P_2}} = \wedge (j \pi_1, j \pi_2) = \wedge \circ (j \times j) . $$

*The first two sets.* Start with an operator $j$. Its closure gives $J = \overline{\{\top\}}$ with $\chi_J = j \chi_\top = j$, so we come back to $j$. Start with a closure. By $(\ast)$ the operator $\chi_J$ gives back the same closure. So the maps between the first two sets are inverse bijections.

*The third set.* Subobjects $J$ of $\Omega$ and maps $j \colon \Omega \to \Omega$ correspond by $J \mapsto \chi_J$, with the inverse $j \mapsto j^{-1}(\top)$. Fix $J$ and $j = \chi_J$. Then $p \in J$ means $j p = \top_T$. We show that $j$ is an operator exactly when $J$ satisfies (D1), (D2) and (D3).

Let $j$ be an operator. (D1): $j \top_T = j \top \, !_T = \top_T$. (D2): $j \circ \wedge(p, q) = \wedge(j p, j q)$, and $\wedge(a, b) = \top_T$ holds exactly when $a = \top_T$ and $b = \top_T$, since $\wedge$ classifies the subobject $(\top, \top) \colon 1 \rightarrowtail \Omega \times \Omega$. (D3): $j (j p) = j p$, so $j p \in J$ gives $p \in J$.

Conversely, let $J$ satisfy (D1), (D2) and (D3). Taking $T = 1$ in (D1) gives $j \top = \top$. For the third rule, let $g = (p, q) \colon T \to \Omega \times \Omega$. Then $j \circ \wedge \circ g = \top_T$ means $\wedge(p, q) \in J$, and $\wedge \circ (j \times j) \circ g = \top_T$ means $j p = \top_T$ and $j q = \top_T$. By (D2) the two conditions hold for the same $g$, so the two maps are equal. For the second rule, let $p \colon T \to \Omega$. If $j j p = \top_T$, then $p \in J$ by (D3), so $j p = \top_T$. If $j p = \top_T$, then $j j p = j \top_T = \top_T$ by (D1). So $j j = j$.
:::

The proof gives more. Each operator is monotone, $j p \le j q$ when $p \le q$, since its closure is monotone. Each operator has $p \le j p$, since $A \le \overline{A}$. We also need closures in a subobject. Let $B$ be a subobject of $X$ and $A \le B$. The closure of $A$ in $B$ is $B \wedge \overline{A}$, where $\overline{A}$ is the closure in $X$, by stability along the mono $B \rightarrowtail X$. So if $A$ is dense in $B$ and $B$ is dense in $X$, then $B \le \overline{A}$ and $X = \overline{B} \le \overline{\overline{A}} = \overline{A}$, and $A$ is dense in $X$. If $A$ is closed in $B$ and $B$ is closed in $X$, then $\overline{A} \le \overline{B} = B$, so $\overline{A} = B \wedge \overline{A} = A$, and $A$ is closed in $X$.

## Examples

Each example below is a closure on the Heyting algebras $\operatorname{Sub}(X)$ that commutes with $f^{-1}$. By @thm:lawt-closure, it comes from exactly one operator $j = \chi_J$, with $J = \overline{\{\top\}}$. By @prop:etop-internal-heyting, $\chi_J$ is the same formula applied to $\chi_\top = 1_\Omega$.

::: example ex:lawt-not-not (The operator "not not")
Let $\overline{A} = \neg\neg A$ in $\operatorname{Sub}(X)$. In each Heyting algebra $a \le \neg\neg a$, since $a \wedge \neg a = 0$. The map $\neg$ reverses order, so $\neg\neg\neg a \le \neg a$, and $\neg a \le \neg\neg(\neg a)$; thus $\neg\neg\neg a = \neg a$ and $\neg\neg\neg\neg a = \neg\neg a$. For meets, $\neg\neg(a \wedge b) \le \neg\neg a \wedge \neg\neg b$ by monotony. For the other inequality, let $c = \neg(a \wedge b)$:

1. $a \wedge b \wedge c = 0$, so $b \wedge c \le \neg a$;
2. so $\neg\neg a \wedge b \wedge c \le \neg\neg a \wedge \neg a = 0$, and $\neg\neg a \wedge c \le \neg b$;
3. so $\neg\neg a \wedge \neg\neg b \wedge c \le \neg b \wedge \neg\neg b = 0$;
4. so $\neg\neg a \wedge \neg\neg b \le \neg c = \neg\neg(a \wedge b)$.

The map $f^{-1}$ keeps $\Rightarrow$ and $0$, so it keeps $\neg$, by @prop:etop-internal-heyting. So $\neg\neg$ is a universal closure operator, and its operator is $j = \neg\neg \colon \Omega \to \Omega$, where $\neg = {\Rightarrow} \circ (1_\Omega, \bot \, !_\Omega)$. A subobject $A$ is dense for it when $\neg A = 0$.
:::

::: example ex:lawt-u-or (The operators "u or" and "u implies")
Let $u$ be a subobject of $1$, and for each $X$ let $u_X = X \times u$, the subobject $!_X^{-1}(u)$ of $X$. Then $f^{-1}(u_X) = u_Y$ for each $f \colon Y \to X$. Let $\overline{A} = u_X \vee A$. Then $A \le \overline{A}$ and $\overline{\overline{A}} = \overline{A}$. A Heyting algebra is distributive (@def:pshf-heyting-algebra), so $u_X \vee (A \wedge B) = (u_X \vee A) \wedge (u_X \vee B)$. The map $f^{-1}$ keeps $\vee$. So $A \mapsto u_X \vee A$ is a universal closure operator. Its operator is $p \mapsto \vee(\chi_u \, !, p)$, which we write as $u \vee {-}$. A subobject $A$ is dense for it when $u_X \vee A = X$.

In the same way, $A \mapsto (u_X \Rightarrow A)$ gives the operator $u \Rightarrow {-}$. @exr:lawt-implies asks you to check its three rules. A subobject $A$ is dense for it when $u_X \le A$.
:::

For $u = 1$ we get $1 \vee {-} = \top \, !_\Omega$ and $1 \Rightarrow {-} = 1_\Omega$. For $u = 0$ we get $0 \vee {-} = 1_\Omega$ and $0 \Rightarrow {-} = \top \, !_\Omega$. In a Boolean topos, $\neg\neg = 1_\Omega$ (@thm:etop-boolean-forms), so "not not" gives nothing new there.

::: check chk:lawt-operators
Show that a subobject of $X$ that is both dense and closed is $X$ itself. Then take $\neg\neg$ on the sheaves on $\mathbb{R}$, where the subobjects of $1$ are the open sets of $\mathbb{R}$ (@ex:shfs-closed-spaces). Is $U = (0, 1) \setminus \{\tfrac12\}$ dense in $(0, 1)$? Is $U$ closed in $1$?
:::
