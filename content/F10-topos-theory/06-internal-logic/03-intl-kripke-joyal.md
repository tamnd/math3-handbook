---
title: Truth at a stage
---

Section 6.1 read a formula on an open set $U$, with a function on $U$ in place of the variable. In a topos, the role of $U$ is played by any object, and the role of the function by an arrow out of it. This section proves the rules of Section 6.1 in this generality, and then for sites and for presheaves.

::: definition def:intl-forcing (Forcing) {lean="none: this chapter has no Lean ties"}
Let $\vec{x} . \phi$ be a formula in context with $X = [\![ \vec{x} ]\!]$. Let $U$ be an object, the *stage*, and $a \colon U \to X$ an arrow, a *generalized element* of $X$. Then $U$ *forces* $\phi(a)$, written $U \Vdash \phi(a)$, if $a$ factors through $[\![ \vec{x} . \phi ]\!] \rightarrowtail X$, that is, if $a^{-1} [\![ \vec{x} . \phi ]\!] = U$.
:::

For $U = X$ and $a = 1_X$ the definition says that $\phi$ is valid. The relation $\Vdash$ with the clauses of @thm:intl-kripke-joyal below is the **Kripke-Joyal semantics** of the topos. In $\mathsf{Sh}(\mathbb{R})$ with $U$ a representable sheaf $\mathsf{y}(U)$, an arrow $\mathsf{y}(U) \to C_{\mathbb{R}}$ is a function $f \in C_{\mathbb{R}}(U)$ by the Yoneda lemma, and this is the reading of Section 6.1.

::: proposition prop:intl-local (Truth is stable and local) {lean="none: this chapter has no Lean ties"}
Let $\vec{x} . \phi$ be a formula in context with $X = [\![ \vec{x} ]\!]$, and $a \colon U \to X$.

1. If $U \Vdash \phi(a)$ and $p \colon V \to U$, then $V \Vdash \phi(a p)$.
2. Let $p_i \colon V_i \to U$ for $i = 1, \dots, n$, with $[p_1, \dots, p_n] \colon V_1 + \dots + V_n \to U$ an epi. If $V_i \Vdash \phi(a p_i)$ for each $i$, then $U \Vdash \phi(a)$.
:::

::: proof
*1.* If $a$ factors through $[\![ \phi ]\!]$, so does $a p$.

*2.* Let $m \colon M \rightarrowtail U$ be $a^{-1} [\![ \phi ]\!]$. Each $a p_i$ factors through $[\![ \phi ]\!]$, so each $p_i$ factors through $m$. Then $[p_1, \dots, p_n] = m h$ for some $h$, and $m$ is an epi. A mono that is an epi is an isomorphism (@prop:etop-balanced). So $a$ factors through $[\![ \phi ]\!]$.
:::

For $n = 0$ the sum is $0$, and part 2 says that the stage $0$ forces each formula. For $n = 1$ it says that truth can be checked after an epi $V \twoheadrightarrow U$.

## The clauses

::: theorem thm:intl-kripke-joyal (Kripke-Joyal clauses) {lean="none: this chapter has no Lean ties"}
Let $\phi$ and $\psi$ be formulas in context $\vec{x}$, with $X = [\![ \vec{x} ]\!]$, and let $a \colon U \to X$.

1. $U \Vdash \top(a)$ always, and $U \Vdash \bot(a)$ if and only if $U \cong 0$.
2. $U \Vdash (\sigma = \tau)(a)$ if and only if $[\![ \sigma ]\!] a = [\![ \tau ]\!] a$. And $U \Vdash (\sigma \in \tau)(a)$ if and only if $([\![ \tau ]\!] a, [\![ \sigma ]\!] a)$ factors through $\in_B$.
3. $U \Vdash (\phi \wedge \psi)(a)$ if and only if $U \Vdash \phi(a)$ and $U \Vdash \psi(a)$.
4. $U \Vdash (\phi \vee \psi)(a)$ if and only if there are $p_1 \colon V_1 \to U$ and $p_2 \colon V_2 \to U$ with $[p_1, p_2]$ an epi, $V_1 \Vdash \phi(a p_1)$ and $V_2 \Vdash \psi(a p_2)$.
5. $U \Vdash (\phi \Rightarrow \psi)(a)$ if and only if for each $p \colon V \to U$ with $V \Vdash \phi(a p)$, also $V \Vdash \psi(a p)$.
6. $U \Vdash (\neg \phi)(a)$ if and only if each $p \colon V \to U$ with $V \Vdash \phi(a p)$ has $V \cong 0$.
7. Let $\phi$ be in context $\vec{x}, y \colon B$. Then $U \Vdash (\exists y \, \phi)(a)$ if and only if there are an epi $e \colon V \twoheadrightarrow U$ and an arrow $b \colon V \to B$ with $V \Vdash \phi(a e, b)$.
8. Let $\phi$ be in context $\vec{x}, y \colon B$. Then $U \Vdash (\forall y \, \phi)(a)$ if and only if $V \Vdash \phi(a p, b)$ for each $p \colon V \to U$ and each $b \colon V \to B$. This holds if and only if $U \times B \Vdash \phi(a \pi_1, \pi_2)$.
:::

::: proof
Write $A = [\![ \phi ]\!]$ and $C = [\![ \psi ]\!]$.

*1 to 3.* $[\![ \top ]\!] = X$. If $a$ factors through $0$, then $U$ has an arrow to $0$, so $U \cong 0$, as $0$ is strict (@prop:etop-exactness). Part 2 is the property of an equalizer and of an inverse image. A meet is a pullback, so $a$ factors through $A \wedge C$ exactly when it factors through both.

*4.* Let $U \Vdash (\phi \vee \psi)(a)$. The join $A \vee C$ is the image of $A + C \to X$. By part 3 of @lem:etop-epi-stable, its inverse image $U$ is the image of the pullback of $A + C \to X$ along $a$. Sums are stable (@prop:etop-exactness), so this pullback is $a^{-1} A + a^{-1} C \to U$. Take $V_1 = a^{-1} A$ and $V_2 = a^{-1} C$. Conversely, each $a p_i$ factors through $A$ or $C$, so through $A \vee C$, and part 2 of @prop:intl-local applies.

*5 and 6.* Let $a$ factor through $A \Rightarrow C$, and let $a p$ factor through $A$. Then $a p$ factors through $A \wedge (A \Rightarrow C) \leq C$. Conversely, take $V = a^{-1} A$ with its mono $p$. The hypothesis gives $a^{-1} A \leq a^{-1} C$. So $U = (a^{-1} A \Rightarrow a^{-1} C) = a^{-1} (A \Rightarrow C)$, as $a^{-1}$ keeps $\Rightarrow$ (@prop:etop-internal-heyting). Part 6 follows from part 5 and part 1.

*7.* Here $A \rightarrowtail X \times B$, and $[\![ \exists y \, \phi ]\!]$ is the image of $\pi A$, where $\pi A$ is the composite $A \to X$. Let $U \Vdash (\exists y \, \phi)(a)$. By part 3 of @lem:etop-epi-stable, $U$ is the image of the pullback $e \colon V \to U$ of $\pi A$ along $a$. So $e$ is an epi. The arrow $V \to A \to X \times B$ has the form $(a e, b)$, and it factors through $A$. Conversely, $a e$ factors through the image of $\pi A$, and part 2 of @prop:intl-local applies.

*8.* The square with sides $a \times 1_B$, $a$ and the two projections is a pullback. By @lem:intl-beck-chevalley, $a^{-1} \forall_\pi A = \forall_{\pi'} (a \times 1_B)^{-1} A$. This is all of $U$ exactly when $\pi'^{-1}(U) = U \times B$ lies below $(a \times 1_B)^{-1} A$, that is, when $U \times B \Vdash \phi(a \pi_1, \pi_2)$. If this holds, then for $p$ and $b$, part 1 of @prop:intl-local along $(p, b) \colon V \to U \times B$ gives $V \Vdash \phi(a p, b)$. The converse is the case $V = U \times B$.
:::

The theorem has two kinds of clauses, as @fig:intl-clauses shows. The clauses for $\vee$ and $\exists$ allow a cover: the witness may exist only after an epi. The clauses for $\Rightarrow$, $\neg$ and $\forall$ look at all later stages $p \colon V \to U$.

::: figure fig:intl-clauses {fig=f10-intl-clauses width=0.95}
The clauses of @thm:intl-kripke-joyal in a table. Each row gives a connective or a quantifier, the condition at a stage $U$, and a small picture. In the rows for "or" and "there is", the stage is covered by later stages that carry a witness. In the rows for "implies", "not" and "for all", several later stages $V$ have arrows to $U$, and the condition looks at each of them. The program draws the table from a list of the eight clauses and checks that each row has one picture.
:::

## Sites and presheaves

Let $\mathcal{E} = \mathsf{Sh}(\mathcal{C}, J)$ and let $\mathbf{a}$ be sheafification. For an object $c$ and a sheaf $X$, the arrows $\mathbf{a} \mathsf{y}(c) \to X$ are the arrows $\mathsf{y}(c) \to X$, by @thm:shfs-sheafification, and these are the elements of $X(c)$, by the Yoneda lemma (@thm:yon-lemma). For $x \in X(c)$ write $c \Vdash \phi(x)$ when $\mathbf{a} \mathsf{y}(c)$ forces $\phi$ at the arrow of $x$. By the Yoneda lemma this says $x \in [\![ \phi ]\!](c)$.

::: corollary cor:intl-site-forcing (Forcing on a site) {lean="none: this chapter has no Lean ties"}
In $\mathsf{Sh}(\mathcal{C}, J)$, let $x \in X(c)$, and let $\phi$, $\psi$ be formulas in context $\vec{x}$ with $[\![ \vec{x} ]\!] = X$.

1. $c \Vdash \bot(x)$ if and only if the empty sieve covers $c$.
2. $c \Vdash (\phi \vee \psi)(x)$ if and only if the sieve of the $f \colon d \to c$ with $d \Vdash \phi(x \cdot f)$ or $d \Vdash \psi(x \cdot f)$ covers $c$.
3. $c \Vdash (\phi \Rightarrow \psi)(x)$ if and only if $d \Vdash \phi(x \cdot f)$ gives $d \Vdash \psi(x \cdot f)$ for each $f \colon d \to c$.
4. $c \Vdash (\exists y \colon B \, \phi)(x)$ if and only if the sieve of the $f \colon d \to c$ such that $d \Vdash \phi(x \cdot f, b)$ for some $b \in B(d)$ covers $c$.
5. $c \Vdash (\forall y \colon B \, \phi)(x)$ if and only if $d \Vdash \phi(x \cdot f, b)$ for each $f \colon d \to c$ and each $b \in B(d)$.

Conjunction and the atomic formulas are read at $c$ itself. For presheaves, where only the sieves that contain $1_c$ cover, $\bot$ holds at no stage, and $\vee$ and $\exists$ need $\phi$, $\psi$ or a witness at $c$ itself.
:::

::: proof
The operations of @def:intl-interpretation are determined by their properties: a Heyting algebra has one implication, and an adjoint is unique. So Chapter 3 computes them. By @prop:shfs-subsheaves, the least subsheaf of $X$ is the closure of $\varnothing$, with an element at $c$ exactly when the empty sieve covers $c$. The join of $A$ and $C$ is the closure of $A \cup C$, so $x$ lies in it when the sieve $\{ f : x \cdot f \in A \cup C \}$ covers $c$. The implication is the implication of presheaves (@prop:pshf-implication). By @prop:shfs-quantifiers, $\exists_\pi$ is the closure of the image, and $\forall_\pi$ is given by the formula for $\forall_\phi$ in the text before @prop:shfs-quantifiers. Meets and the atomic formulas are taken at each stage. For presheaves, a sieve on $c$ covers in the smallest topology exactly when it contains $1_c$ (@ex:gtop-extremes).
:::

Let $(W, \leq)$ be a poset of worlds, where $v \geq w$ means that $v$ is a later world. Take the category with an arrow $v \to w$ when $w \leq v$. A presheaf on it gives each world a set and each later world a map forward. For presheaves on this category the clauses of @cor:intl-site-forcing are the clauses of Kripke's semantics of intuitionistic logic, which F7 studies in @sec:cuho-kripke. The function `Forces` of the package `examples/F10/forcing` evaluates the clauses on a finite site.

```go file=examples/F10/forcing/formula.go region=clauses
// Forces reports whether the stage c forces phi, where env gives each free
// variable of phi an element at stage c.
func (M *Model) Forces(c int, env Env, phi *Formula) bool {
    C := M.C
    switch phi.Kind {
    case Top:
        return true
    case Bot: // the empty sieve covers c
        return M.J[c][0]
    case Eq:
        return env[phi.Args[0]].X == env[phi.Args[1]].X
    case Atom:
        xs := make([]int, len(phi.Args))
        for i, name := range phi.Args {
            xs[i] = env[name].X
        }
        return M.Rels[phi.Rel].In(c, xs)
    case And:
        return M.Forces(c, env, phi.L) && M.Forces(c, env, phi.R)
    case Or: // on a covering sieve, one of the two holds
        return M.covers(c, func(f int) bool {
            e := M.restrict(env, f)
            return M.Forces(C.Dom[f], e, phi.L) || M.Forces(C.Dom[f], e, phi.R)
        })
    case Imp: // at each later stage, L gives R
        for _, f := range C.Into(c) {
            e := M.restrict(env, f)
            if M.Forces(C.Dom[f], e, phi.L) && !M.Forces(C.Dom[f], e, phi.R) {
                return false
            }
        }
        return true
    case Exists: // on a covering sieve, a witness exists
        return M.covers(c, func(f int) bool {
            d := C.Dom[f]
            e := M.restrict(env, f)
            for b := 0; b < M.Sorts[phi.Sort].Size[d]; b++ {
                e[phi.Var] = Val{phi.Sort, b}
                if M.Forces(d, e, phi.L) {
                    return true
                }
            }
            return false
        })
    case Forall: // at each later stage, for each element
        for _, f := range C.Into(c) {
            d := C.Dom[f]
            e := M.restrict(env, f)
            for b := 0; b < M.Sorts[phi.Sort].Size[d]; b++ {
                e[phi.Var] = Val{phi.Sort, b}
                if !M.Forces(d, e, phi.L) {
                    return false
                }
            }
        }
        return true
    }
    panic(fmt.Sprintf("forcing: unknown kind %d", phi.Kind))
}
```

## Examples

::: example ex:intl-or-cover (A disjunction on a cover)
In $\mathsf{Sh}(\mathbb{R})$ let $C_{< 1}$ and $C_{> 0}$ be the subsheaves of $C_{\mathbb{R}}$ of the functions with values below $1$ and above $0$. Let $f \in C_{\mathbb{R}}(\mathbb{R})$ be $f(t) = t$. The formula $x \in C_{< 1} \vee x \in C_{> 0}$ holds at $\mathbb{R}$ for $f$, since $(-\infty, 1)$ and $(0, \infty)$ cover $\mathbb{R}$. Neither part holds at $\mathbb{R}$. @fig:intl-or draws the cover.
:::

::: figure fig:intl-or {fig=f10-intl-or width=0.85}
The function $t$ on the line, with the two open sets $(-\infty, 1)$, where it is below $1$, and $(0, \infty)$, where it is above $0$. Together they cover the line, so the disjunction holds on the whole line. The program checks that each sample point of the line lies in one of the two sets, and that neither condition holds on the whole line.
:::

::: example ex:intl-tree (An implication on a tree)
Take the poset with a root $r$ and two later stages $u$ and $v$. Let $P$ and $Q$ be subobjects of $1$ in presheaves on it, with $P$ and $Q$ true at $u$ only. Then $P \Rightarrow Q$ holds at $r$: at each stage at which $P$ holds, $Q$ holds. But $P$ fails at $r$ and $\neg P$ fails at $r$, since $P$ holds at the later stage $u$. @fig:intl-implies shows this tree with one more stage.
:::

::: figure fig:intl-implies {fig=f10-intl-implies width=0.8}
A tree of stages with the root at the bottom and later stages above. Each node lists the formulas among $P$ and $Q$ that hold there. The formula $P \Rightarrow Q$ holds at the root, since $Q$ holds at each node where $P$ holds, and $\neg P$ fails at the root. The program evaluates both formulas at each node by the clause for implication and checks that the sets of true nodes are closed upward.
:::

::: example ex:intl-square-roots (Square roots that exist only locally)
Let $X = \mathbb{C} \setminus \{ 0 \}$, and let $G = C(-, \mathbb{C}^\times)$ be the sheaf of continuous functions without zeros, a group under multiplication. The sentence $\forall x \colon G \, \exists y \colon G \; y y = x$ is valid in $\mathsf{Sh}(X)$.

Let $f \in G(V)$ and $t_0 \in V$. Let $W$ be the open set of the $t \in V$ with $\lvert f(t) - f(t_0) \rvert < \lvert f(t_0) \rvert$. On $W$ the value $f(t) / f(t_0)$ lies in the right half plane. Let $y(t) = \lambda \sqrt{f(t)/f(t_0)}$, with the principal square root and $\lambda^2 = f(t_0)$. Then $y y = f$ on $W$. These $W$ cover $V$, so part 4 of @cor:intl-site-forcing gives the claim.

But the global element $z \in G(X)$, the inclusion, has no square root on $X$. Suppose $y y = z$ on $X$, and let $h(s) = y(e^{i s}) e^{- i s / 2}$ for $s \in [0, 2 \pi]$. Then $h$ is continuous and $h(s)^2 = 1$, so $h$ is constant. But $h(2 \pi) = - y(1) = - h(0)$, and $h(0) \neq 0$. So the witness of "there is $y$" exists on a cover and not on $X$, as for the logarithm of @ex:shfs-exp.
:::

::: example ex:intl-loops (A loop, and a loop at each vertex)
For graphs, the stages are $V$ and $E$, and the arrows into $E$ are $1_E$, $s$ and $t$. Let $P$ be a graph, and let $L \subseteq P$ be the subgraph of the loops with their vertices.

1. "$\exists x \colon P \, \top$" holds at $V$ exactly when $P$ has a vertex, and at $E$ exactly when $P$ has an edge. It is valid exactly when $P$ has an edge.
2. "$\exists x \colon P \; x \in L$" is valid exactly when $P$ has a loop, that is, a global element $1 \to P$.
3. "$\forall x \colon P \; x \in L$" holds at $V$ when each vertex has a loop. At $E$ it asks more, as the clause looks along $s$ and $t$ too: each edge must be a loop, and each vertex must have one.

So the graph with one edge from $a$ to $b$ satisfies 1 and has no global element. The graph with the vertices $u$, $v$, a loop at each and an edge from $u$ to $v$ satisfies 3 at $V$ and not at $E$. The tests of the package check both graphs.
:::

::: example ex:intl-chain-double-negation (Double negation on a chain)
Let $n \geq 2$, and let the chain have the stages $0 < 1 < \dots < n - 1$, with an arrow $d \to c$ when $d \leq c$. Stage $n - 1$ is the first and $0$ the last. The presheaf $\mathsf{y}(0)$ has one element at stage $0$ and none elsewhere. So "$\exists x \colon \mathsf{y}(0) \, \top$" holds at $0$ only. Then $\neg \exists x \, \top$ holds at no stage, as each stage has the later stage $0$. Thus $\neg \neg \exists x \, \top$ holds at each stage, and is valid, while "there is $x$" is not. For $n = 4$ the package finds these sets of stages.
:::

::: pitfall
The clause for "or" does not say that $\phi$ or $\psi$ holds at $U$. On a site with a cover it asks for one of them on each piece, as in @ex:intl-or-cover. For presheaves the clause for "or" is the clause of sets. Even there "implies" and "not" look at all later stages, so $\phi \vee \neg \phi$ can fail.
:::

::: check chk:intl-kripke-joyal
1. Use part 7 of @thm:intl-kripke-joyal to show that the sentence $\exists x \colon X \, \top$ is valid exactly when $X \to 1$ is an epi.
2. In @ex:intl-tree, at which stages does $\neg \neg P$ hold?
3. In $\mathsf{Sh}(X)$ for a space $X$, let the sentence $\phi$ have the truth value $A$, an open set. Show that $\neg \phi$ has the truth value $\operatorname{int}(X \setminus A)$.
:::
