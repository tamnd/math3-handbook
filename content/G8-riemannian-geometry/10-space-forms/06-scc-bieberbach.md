---
title: Bieberbach's first theorem
---

A **flat Riemannian manifold** is a Riemannian manifold with $K = 0$. If it is complete and connected, then it is $\mathbb{R}^n/\Gamma$ for a group $\Gamma$ of maps $g(x) = Ax + a$ with $A \in O(n)$. We call $A$ the *rotation part* of $g$ and $a = g(0)$ its *translation part*. The flat tori have groups of translations. Are there groups without any translation?

Call $\Gamma$ *discrete* if for each $r$ only finitely many $g \in \Gamma$ have $|g(0)| \le r$. This holds for the deck group of a space form, because its action is free and the points of an orbit do not accumulate. But a discrete group may have elements with fixed points. The quotient $\mathbb{R}^n/\Gamma$ is compact exactly if there is a number $d$ such that each point of $\mathbb{R}^n$ is at most $d$ away from the orbit of $0$. The following is **Bieberbach's first theorem**.

::: theorem thm:scc-bieberbach (Bieberbach)
Let $\Gamma$ be a discrete group of isometries of $\mathbb{R}^n$ with compact quotient. Then the translations in $\Gamma$ form a normal subgroup $L \cong \mathbb{Z}^n$ of finite index, and $L$ contains $n$ linearly independent translations.
:::

*Plan:* if two rotation parts are close to $1$, then the commutator is much closer. Commutators of commutators come so near to the identity that they are the identity, since the group is discrete. This shows that small rotation parts commute, and then that they are $1$ (@fig:scc-bieberbach).

We use the norm $|X| = \max_{|v| = 1} |Xv|$ of a matrix. It does not change if we multiply by an orthogonal matrix. Write $[g, h] = ghg^{-1}h^{-1}$. For $g(x) = Ax + a$ and $h(x) = Bx + b$ the rotation part of $[g, h]$ is $C = [A, B]$. From $C - 1 = \big((A - 1)(B - 1) - (B - 1)(A - 1)\big)A^{-1}B^{-1}$ we get
$$ |C - 1| \le 2\,|A - 1|\,|B - 1| . $$ {#eq:scc-commutator}
The translation part $c$ satisfies $C(Ba + b) + c = Ab + a$, because $[g, h]hg = gh$. So
$$ c = (A - 1)b - (B - 1)a - (C - 1)(Ba + b) . $$ {#eq:scc-commutator-shift}

::: lemma lem:scc-frobenius (Commuting with a commutator)
Let $A, B \in O(n)$, let $A$ commute with $[A, B]$, and let $|B - 1| < \sqrt{2}$. Then $AB = BA$.
:::

::: proof
$[A, B] = A \cdot BA^{-1}B^{-1}$, so $A$ commutes with $A' = BAB^{-1}$. Let $V_\lambda \subseteq \mathbb{C}^n$ be the eigenspaces of $A$. They are orthogonal to each other, and $BV_\lambda$ are the eigenspaces of $A'$. Since $A$ commutes with $A'$, it maps $BV_\lambda$ to itself, so $BV_\lambda$ is the direct sum of the spaces $BV_\lambda \cap V_\mu$. Suppose that $BV_\lambda \cap V_\mu \ne 0$ with $\mu \ne \lambda$. Then there is a unit vector $v \in V_\lambda$ with $Bv \in V_\mu$. So $v \perp Bv$ and $|Bv - v| = \sqrt{2}$, a contradiction. Hence $BV_\lambda = V_\lambda$ for each $\lambda$, and $B$ commutes with $A$.
:::

::: proof (Proof of @thm:scc-bieberbach)
*Step 1. If $g, h \in \Gamma$ have $|A - 1| < \frac14$ and $|B - 1| < \frac14$, then $AB = BA$.* Let $h_0 = h$ and $h_{i+1} = [g, h_i]$, with the parts $B_i$ and $b_i$. By @eq:scc-commutator $|B_{i+1} - 1| \le \frac12|B_i - 1|$, so $|B_i - 1| \le 2^{-i-2}$. By @eq:scc-commutator-shift
$$ |b_{i+1}| \le \tfrac14|b_i| + |B_i - 1|\,|a| + |B_{i+1} - 1|\,(|a| + |b_i|) \le \tfrac12|b_i| + 2^{-i-1}|a| . $$
So $b_i \to 0$. Since $\Gamma$ is discrete, the $h_i$ are finitely many different elements. They converge to the identity, so $h_i = 1$ for some $i$, and $B_i = 1$. If $B_{i+1} = 1$ with $i \ge 1$, then $A$ commutes with $B_i = [A, B_{i-1}]$. By @lem:scc-frobenius it commutes with $B_{i-1}$, so $B_i = 1$. We go down to $B_1 = [A, B] = 1$.

*Step 2. Let $u$ be a unit vector, $\varepsilon > 0$ and $r > 0$. There is an $h \in \Gamma$ with $|B - 1| < \varepsilon$, $|b| > r$ and $\big|\frac{b}{|b|} - u\big| < \varepsilon$.* For each integer $j \ge 1$ there is an $h_j \in \Gamma$ with $|h_j(0) - ju| \le d$. The group $O(n)$ is compact, so the rotation parts $B_j$ converge for a subsequence. Fix a large $i$ in it, so that $|B_jB_i^{-1} - 1| < \varepsilon$ for all later $j$. The element $h = h_jh_i^{-1}$ has the translation part $b_j - B_jB_i^{-1}b_i$. Its distance from $ju$ is at most $d + |b_i|$. So for large $j$ it is long and has almost the direction $u$.

*Step 3. If $g \in \Gamma$ has $|A - 1| < \frac14$, then $A = 1$.* Suppose that $A \ne 1$. Let $W$ be the orthogonal complement of the kernel of $A - 1$. As $A$ is orthogonal, it maps $W$ to itself, and $A - 1$ is invertible on $W$. So there is a $\sigma > 0$ with $|(A - 1)^2w| \ge \sigma|w|$ for $w \in W$. Take a unit vector $w \in W$ and an $h$ as in Step 2 with $u = w$, $\varepsilon < \frac14$ and $\varepsilon < \sigma$. By Step 1 $C = [A, B] = 1$, so $[g, h]$ is the translation by $c = (A - 1)b - (B - 1)a$. If $\Gamma$ contains the translation by $x$, then its commutator with $g$ is the translation by $(A - 1)x$. So $\Gamma$ contains the translations by $(A - 1)^kc$ for all $k$. They tend to $0$, so $(A - 1)^kc = 0$ for some $k$. The matrix $A - 1$ is invertible on $W$ and zero on $W^\perp$, so $(A - 1)c = 0$. That is,
$$ (A - 1)^2b = (A - 1)(B - 1)a . $$
The right side has at most the length $\frac{1}{16}|a|$. On the left side $b = |b|(w + e)$ with $|e| < \varepsilon$, so the length is at least $|b|(\sigma - \frac{\varepsilon}{16}) \ge \frac{\sigma}{2}|b|$. This is a contradiction, because $|b|$ can be as large as we want.

*Step 4. The translations span $\mathbb{R}^n$.* Use Step 2 with $\varepsilon < \frac14$. By Step 3 the element $h$ is a translation, and its direction is as near to $u$ as we want. With $u$ near the $n$ vectors of an orthonormal basis we get $n$ independent translations $t_1, \dots, t_n$. The group $L$ of all translations in $\Gamma$ is the kernel of $g \mapsto A$, so it is normal. As a discrete subgroup of $\mathbb{R}^n$ it has only finitely many elements in the cell spanned by the $t_i$, so $\mathbb{Z}t_1 + \dots + \mathbb{Z}t_n$ has finite index $m$ in $L$. So $L$ lies between this group and its multiple by $\frac{1}{m}$, and $L \cong \mathbb{Z}^n$.

*Step 5. The index is finite.* If the rotation parts $A$, $A'$ of $g, g' \in \Gamma$ have $|A' - A| < \frac14$, then $|A'A^{-1} - 1| < \frac14$. By Step 3 $A' = A$. So different rotation parts have a distance of at least $\frac14$. In the compact set $O(n)$ there are only finitely many such matrices. Their group is isomorphic to $\Gamma/L$.
:::

The group $\Gamma/L$ of the rotation parts is the [[holonomy-group|holonomy group]] of a flat manifold $\mathbb{R}^n/\Gamma$: the parallel transports along the loops at a point are these matrices.

::: figure fig:scc-bieberbach {fig=g8-scc-bieberbach width=1.0}
(a) Step 1 for two rotations of $\mathbb{R}^3$ by $14°$ about orthogonal axes. The dots are $|B_i - 1|$ on a logarithmic scale. The line is the bound $2^{-i-2}$ of the proof. (b) Step 3 in the plane $W$, for a rotation $A$ by $14°$. The vectors $(A - 1)^kc$ belong to translations of $\Gamma$. They go to $0$, and this is impossible in a discrete group. The scale grows by the factor $4$ from arrow to arrow.
:::

::: corollary cor:scc-flat-cover (A torus as a cover)
Let $M$ be a compact connected flat Riemannian manifold. Then there is a flat torus $T$ and a finite group $G$ that acts freely on $T$ by isometries, with $M$ isometric to $T/G$. In particular $T \to M$ is a normal covering with finitely many sheets.
:::

::: proof
$M = \mathbb{R}^n/\Gamma$ by @thm:scc-killing-hopf, and $\Gamma$ is discrete with compact quotient. With $L$ from @thm:scc-bieberbach let $T = \mathbb{R}^n/L$ and $G = \Gamma/L$. Since $L$ is normal, $G$ acts on $T$, and $T/G = \mathbb{R}^n/\Gamma$. Let $gL$ fix the point of $x$. Then $g(x) = x + t$ with a $t \in L$, so $t^{-1}g$ fixes $x$. Since $\Gamma$ acts freely, $g = t \in L$.
:::

Two more theorems of Bieberbach are used without proof [@bieberbach1912]. The *second* says that in each dimension there are only finitely many discrete groups with compact quotient, if we count isomorphic groups once. The *third* says that an isomorphism between two such groups is $g \mapsto \psi g\psi^{-1}$ for an affine map $\psi(x) = Px + s$ with an invertible matrix $P$. So there are only finitely many compact flat manifolds of each dimension up to affine maps. The metric is not determined, as the flat tori show.

::: check chk:scc-bieberbach
1. The group of a screw motion $x \mapsto Ax + e_3$ of $\mathbb{R}^3$, with a rotation $A$ about the axis of $e_3$ by an angle $\theta$ that is not a rational multiple of $\pi$, contains no translation except $1$. Which hypothesis of @thm:scc-bieberbach fails?
2. Where does the proof use that $\Gamma$ is discrete? Give two places.
3. What is $L$ for the Klein bottle of @ex:chad-flat-manifolds, and what is its index?
:::
