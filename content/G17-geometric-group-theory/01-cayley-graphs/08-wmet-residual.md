---
title: Seeing a group through its finite quotients
---

An integer $k \ne 0$ is not $0$ modulo some $m$. So the finite quotients of $\mathbb{Z}$ together see each element. For which groups is this true, and what can you do with it?

::: definition def:wmet-residually-finite (Residually finite groups)
A group $G$ is a **residually finite group** if for each $g \ne 1$ in $G$ there is a homomorphism $\varphi$ from $G$ to a finite group with $\varphi(g) \ne 1$.
:::

By @lem:wmet-finitely-many this says that the subgroups of finite index in $G$ have the intersection $\{ 1 \}$. The property passes to subgroups, by restriction of $\varphi$. For finitely many elements $g_1, \dots, g_n \ne 1$ one homomorphism is enough: combine the $\varphi_i$ to a homomorphism into the product of the finite groups.

::: proposition prop:wmet-integer-matrices (Groups of integer matrices)
Each subgroup of $\mathrm{GL}(n, \mathbb{Z})$ is residually finite.
:::

::: proof
Let $A \ne I$ be in $\mathrm{GL}(n, \mathbb{Z})$. Choose an integer $m$ larger than the absolute values of all entries of $A - I$. Reduction modulo $m$ is a homomorphism to the finite group $\mathrm{GL}(n, \mathbb{Z}/m)$. Some entry of $A - I$ is not $0$, so it is not $0$ modulo $m$, and $A$ does not go to $I$.
:::

So $\mathbb{Z}^n$ and $H(\mathbb{Z})$ are residually finite. For $BS(1, 2)$ reduce the maps $u \mapsto 2^ku + d$ modulo a large odd prime. For $L_2$ let the street close to a circle with many lamps. Malcev proved that each finitely generated group of matrices over any field is residually finite [@malcev1940]. We do not prove this and do not use it. The group must be finitely generated, as @exr:wmet-rationals shows.

::: proposition prop:wmet-free-residual (Free groups)
Each free group $F(S)$ is residually finite.
:::

::: proof
Let $w = x_1 \cdots x_k$ be a reduced word with $k \ge 1$. We look for permutations $\sigma_s$ of $\{ 0, 1, \dots, k \}$, one for each $s \in S$, such that $w$ moves $k$ to $0$. The letter $x_i$ must send $i$ to $i - 1$. So for $x_i = s$ we ask for $\sigma_s(i) = i - 1$, and for $x_i = s^{-1}$ we ask for $\sigma_s(i - 1) = i$. These demands do not conflict. Two of them could give two values to $\sigma_s(i)$, or the same value $i$ to two points, only if $x_ix_{i+1}$ is $ss^{-1}$ or $s^{-1}s$, and $w$ is reduced. So each $\sigma_s$ is an injective map between two subsets of a finite set, and it extends to a permutation. By @thm:pres-universal the $\sigma_s$ give a homomorphism from $F(S)$ to a finite group, and $w$ does not go to $1$.
:::

## Two consequences

::: definition def:wmet-hopfian (Hopfian groups)
A group $G$ is a **Hopfian group** if each surjective homomorphism $G \to G$ is an isomorphism.
:::

::: theorem thm:wmet-malcev (Malcev's theorem)
Each finitely generated residually finite group is Hopfian.
:::

::: proof
Let $\varphi \colon G \to G$ be surjective with $\varphi(g) = 1$ for some $g \ne 1$. Choose a homomorphism $\psi$ to a finite group $Q$ with $\psi(g) \ne 1$. For $n \ge 0$ let $\psi_n = \psi \circ \varphi^n$. Since $\varphi^n$ is surjective, there is $g_n$ with $\varphi^n(g_n) = g$. Then $\psi_n(g_n) = \psi(g) \ne 1$, but $\psi_m(g_n) = 1$ for all $m > n$, since $\varphi^m(g_n) = \varphi^{m-n}(g) = 1$. So the homomorphisms $\psi_0, \psi_1, \dots$ are all different. But a homomorphism from $G$ to $Q$ is determined by the images of finitely many generators, so there are only finitely many. This is a contradiction.
:::

For example, if $n$ elements generate $F_n$, they are a basis: the homomorphism that sends the letters to them is surjective, so it is an isomorphism. Not every finitely generated group is Hopfian. Baumslag and Solitar found that $BS(2, 3)$ is not [@baumslagsolitar1962]. The map with $a \mapsto a^2$ and $t \mapsto t$ is a surjective homomorphism, since the image contains $a^2$ and $ta^2t^{-1} = a^3$. It sends $[tat^{-1}, a]$ to $[a^3, a^2] = 1$. Chapter 6 shows that this commutator is not $1$ in $BS(2, 3)$. So $BS(2, 3)$ is not residually finite.

::: theorem thm:wmet-mckinsey (Finite quotients solve the word problem)
Each finitely presented residually finite group has a solvable word problem.
:::

::: proof
Let $G = \langle S \mid R \rangle$ with $S$ and $R$ finite, and let $w$ be a word in $S$. Run two searches in turns, one step of each. The first lists all products of conjugates of elements $r^{\pm 1}$, and it stops if the reduced form of $w$ appears. The second runs through $m = 1, 2, \dots$ and through all families of permutations $\sigma_s \in S_m$ with $s \in S$. It checks if each relator goes to $1$, so that the family gives a homomorphism $G \to S_m$, and it stops if $w$ does not go to $1$. If $w = 1$ in $G$, only the first search stops. If $w \ne 1$, only the second stops: some finite quotient of $G$ sees $w$, and a finite group embeds in some $S_m$. So the search that stops tells the answer.
:::

This method goes back to McKinsey [@mckinsey1943]. It needs no bound for the Dehn function, but it also gives no estimate of the time. With @thm:pres-novikov-boone it shows that some finitely presented group is not residually finite.

::: check chk:wmet-residual
1. Find a finite quotient of $\mathbb{Z}^2$ in which $(6, 10)$ is not $0$.
2. Which permutations does the proof of @prop:wmet-free-residual give for $w = ab$?
3. Is $\mathbb{Z}^\infty = \bigoplus_{\mathbb{N}} \mathbb{Z}$ Hopfian?
:::
