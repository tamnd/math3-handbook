---
title: "Two ends"
---

Groups with two ends look like the line. We prove that they contain $\mathbb{Z}$ with finite index. The idea is to push one half of the Cayley graph into itself (@fig:gend-two).

::: figure fig:gend-two {fig=g17-gend-two width=0.95}
A Cayley graph that is long in two directions. The set $A$ is the part to the right of the finite set $K$. The element $g$ moves $K$ into $A$, so $gA$ is a proper subset of $A$. The part $F = A \setminus gA$ is finite, and its translates $g^nF$ tile the group.
:::

::: theorem thm:gend-two (Groups with two ends)
Let $G$ be a finitely generated group. The following are equivalent.

1. $G$ has two ends.
2. $G$ has an infinite cyclic subgroup of finite index.
3. $G$ has a finite normal subgroup $N$ such that $G/N$ is isomorphic to $\mathbb{Z}$ or to $\mathbb{Z}/2 * \mathbb{Z}/2$.
:::

::: proof
*From 2 to 1.* By @prop:qiso-first the group $G$ is quasi-isometric to $\mathbb{Z}$, which has two ends. Use @thm:gend-invariant.

*From 3 to 1.* The group $G$ is quasi-isometric to $G/N$. If $c$ and $c'$ generate the two factors of $\mathbb{Z}/2 * \mathbb{Z}/2$, then each element is $(cc')^n$ or $(cc')^nc$ with $n \in \mathbb{Z}$. So $\langle cc' \rangle$ is infinite cyclic of index $2$, and $G/N$ has property 2 in both cases.

*Preparation for 1.* Let $X$ be a Cayley graph of $G$ with the two ends $\varepsilon^+$ and $\varepsilon^-$. We write $A^* = G \setminus A$ for a set $A \subseteq G$, and $A \sim B$ if $A$ and $B$ differ only in finitely many elements. We consider the sets $A$ with finitely many edges between $A$ and $A^*$. For such a set and an end $\varepsilon$ take a finite $K$ that contains all end points of these edges. Then $\varepsilon(K)$ lies in $A$ or in $A^*$, and we say that $\varepsilon$ lies in $A$ or in $A^*$. A larger $K$ gives the same answer. Suppose that $A$ and $B$ are two such sets that contain the same ends. Choose a finite $K$ that works for both, and let $\varepsilon^+(K) \neq \varepsilon^-(K)$. Then $X \setminus K$ has two infinite components and finitely many finite ones, and the infinite ones are disjoint from the symmetric difference of $A$ and $B$. So $A \sim B$.

Now choose a finite connected set $K$ with $1 \in K$ and $\varepsilon^+(K) \neq \varepsilon^-(K)$, and let $A = \varepsilon^+(K)$. Each edge that leaves $A$ ends in $K$, so there are finitely many. The elements $h$ with $h\varepsilon^+ = \varepsilon^+$ form a subgroup $H$ of index $1$ or $2$. For $h \in H$ the sets $hA$ and $A$ contain the same end $\varepsilon^+$, so $hA \sim A$.

*From 1 to 2.* We first find a $g \in H$ with $gA \subsetneq A$. The set $A \cap H$ is infinite. This is clear for $H = G$. Otherwise choose $x \in G \setminus H$. The infinitely many $y \in A$ with a distance of more than $|x|$ from $K$ lie in $H$, or $yx^{-1}$ does. Since $d(y, yx^{-1}) = |x|$, a shortest path from $y$ to $yx^{-1}$ avoids $K$, and so $yx^{-1} \in A$. So by @lem:gend-translates there is $g \in A \cap H$ with $gK \subseteq A$. Then $gA$ is the component of $X \setminus gK$ that belongs to $g\varepsilon^+ = \varepsilon^+$. The set $K \cup \varepsilon^-(K)$ is connected and disjoint from $gK$, so it lies in the component that belongs to $\varepsilon^-$. So $gA$ is disjoint from $K$. The set $gA \cup gK$ is connected, disjoint from $K$ and contains $gK \subseteq A$. So it lies in $A$, and $gA \subsetneq A$.

The set $F = A \setminus gA$ is finite and not empty. We have $\cdots \subsetneq g^2A \subsetneq gA \subsetneq A \subsetneq g^{-1}A \subsetneq \cdots$, so $g$ has infinite order. We claim that $\bigcap_{n \geq 0} g^nA$ is empty. Let $x$ lie in all $g^nA$ with $n \geq 0$, and let $y \in A^*$. A path from $x$ to $y$ contains for each $n \geq 0$ an edge that leaves $g^nA$. So one edge $e$ of the path leaves $g^nA$ for infinitely many $n$, and then $g^{-n}e$ leaves $A$. There are only finitely many such edges, so $g^{-n}e = g^{-m}e$ for infinitely many $n$ and a fixed $m$. But an element that keeps an edge permutes its two end points, and $G$ acts freely on the vertices. So at most two elements keep $e$, a contradiction. In the same way, a path from a point outside all $g^{-n}A$ to a point of $A$ shows that $\bigcup_{n \geq 0} g^{-n}A = G$. So for each $x \in G$ there is a largest $n \in \mathbb{Z}$ with $x \in g^nA$, and then $x \in g^nF$. So
$$ G = \bigcup_{n \in \mathbb{Z}} g^nF . $$ {#eq:gend-tiles}
$G$ is the union of the cosets $\langle g \rangle f$ with $f \in F$, and $\langle g \rangle$ has finite index.

*From 1 to 3.* For sets $P \sim Q$ let $[P : Q] = |P \setminus Q| - |Q \setminus P|$. If $P \sim Q \sim R$, then
$$ [P : Q] + [Q : R] = [P : R] , \qquad [Q : P] = -[P : Q] , \qquad [P^* : Q^*] = -[P : Q] , $$ {#eq:gend-index}
as you see by looking at the contribution of each point. Also $[hP : hQ] = [P : Q]$ for $h \in G$. For $h \in H$ let $\varphi(h) = [A : hA]$. Then $\varphi(hh') = [A : hA] + [hA : hh'A] = \varphi(h) + \varphi(h')$, so $\varphi \colon H \to \mathbb{Z}$ is a homomorphism, and $\varphi(g) = |F| > 0$. Let $N$ be its kernel. Then $H/N \cong \mathbb{Z}$. No power $g^n$ with $n \neq 0$ lies in $N$, so different elements of $N$ lie in different cosets of $\langle g \rangle$. There are finitely many cosets, so $N$ is finite. An element of finite order of $H$ lies in $N$, since $\mathbb{Z}$ has no element of finite order except $0$. So $N$ is the set of all elements of finite order of $H$. The subgroup $H$ is normal in $G$, so $N$ is normal in $G$. For $G = H$ we are done.

Let $G \neq H$ and $x \in G \setminus H$. Then $x$ exchanges the two ends, so $xA \sim A^*$. Let $h \in H$, $P = xA$ and $k = xhx^{-1} \in H$. We have $kP = xhA$, so $[P : kP] = \varphi(h)$. By @eq:gend-index and $P \sim A^*$ we get
$$ [P : kP] = [P : A^*] + [A^* : kA^*] + [kA^* : kP] = [A^* : kA^*] = -\varphi(k) . $$
So $\varphi(xhx^{-1}) = -\varphi(h)$. Let $\bar x$ be the image of $x$ in $G/N$, and let $t$ generate $H/N \cong \mathbb{Z}$. Then $\bar x t \bar x^{-1} = t^{-1}$. The element $\bar x^2$ lies in $H/N$, so it is a power $t^m$. It commutes with $\bar x$, so $t^m = \bar x t^m \bar x^{-1} = t^{-m}$ and $m = 0$. So $\bar x^2 = 1$, and $(t\bar x)^2 = t (\bar x t \bar x^{-1}) \bar x^2 = 1$. So there is a homomorphism from $\mathbb{Z}/2 * \mathbb{Z}/2$ to $G/N$ with $c \mapsto t\bar x$ and $c' \mapsto \bar x$. It sends $(cc')^n$ to $t^n$ and $(cc')^nc$ to $t^{n+1} \bar x$. These elements are different and are all of $G/N$, so it is an isomorphism.
:::

::: lean thm:gend-two
:::

The proof shows how to tell the two cases apart: $G/N \cong \mathbb{Z}$ exactly if $G$ fixes both ends.

::: example ex:gend-two (Three groups with two ends)
For $\mathbb{Z} \times \mathbb{Z}/2$ the subgroup $N$ is the factor $\mathbb{Z}/2$, and the quotient is $\mathbb{Z}$. The infinite dihedral group $D_\infty$ of @exr:qiso-dihedral is generated by the two reflections $x \mapsto -x$ and $x \mapsto 1 - x$. It is isomorphic to $\mathbb{Z}/2 * \mathbb{Z}/2$, and here $N$ is trivial. It has two ends but it is not isomorphic to $\mathbb{Z}$, and each reflection exchanges the ends. In $\langle a, t \mid a^3 = 1, tat^{-1} = a^{-1} \rangle$ the subgroup $N = \langle a \rangle$ has the quotient $\mathbb{Z}$. The group is not a product of $\mathbb{Z}/3$ and $\mathbb{Z}$, since its elements $a$ and $t$ do not commute.
:::

::: check chk:gend-two
1. Let $G = \mathbb{Z} \times \mathbb{Z}/2$ with $A = \{ (n, i) : n \geq 1 \}$. Compute $\varphi(h)$ for $h = (5, 1)$.
2. Which subgroup is $H$ for $G = D_\infty$, and what is $\varphi$ on it?
3. Can a group with two ends contain $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$? Can it contain $\mathbb{Z}^2$?
:::
