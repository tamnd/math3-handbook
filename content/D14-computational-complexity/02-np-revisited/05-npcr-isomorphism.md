---
title: Are all NP-complete sets the same set?
---

Formulas and graphs look different. But a reduction from $\mathrm{SAT}$ to $\mathrm{CLIQUE}$ and one from $\mathrm{CLIQUE}$ to $\mathrm{SAT}$ say that each question on one side is a question on the other side. Is there more? Could $\mathrm{CLIQUE}$ be $\mathrm{SAT}$ with other names for the words?

::: definition def:npcr-isomorphic (Isomorphic sets) {lean="none: Mathlib has no functions computable in polynomial time on words"}
Two sets $A, B \subseteq \{0, 1\}^*$ are [[polynomially-isomorphic-sets|**isomorphic in polynomial time**]] if there is a bijection $h : \{0, 1\}^* \to \{0, 1\}^*$ such that $x \in A$ exactly if $h(x) \in B$, and both $h$ and $h^{-1}$ can be computed in polynomial time.
:::

Two injections in opposite directions give a bijection, by the Schröder-Bernstein theorem (@thm:schroeder-bernstein). This suggests a plan: make the two reductions injective, and join them as in that theorem. L. Berman and J. Hartmanis carried it out in 1977 [@bermanhartmanis1977]. The computation of the bijection needs care, since the proof in F1 follows a chain that can be infinite.

## Padding that can be undone

A reduction can map many words to one. We repair this by writing the word $x$ itself into the result, at a place where it does no harm and can be found again.

::: definition def:npcr-paddable (Paddable set) {lean="none: Mathlib has no functions computable in polynomial time on words"}
A set $A$ is a [[paddable-set|**paddable set**]] if there are functions $\mathrm{pad} : \{0, 1\}^* \times \{0, 1\}^* \to \{0, 1\}^*$ and $\mathrm{dec} : \{0, 1\}^* \to \{0, 1\}^*$, both computable in polynomial time, such that for all words $x$ and $y$

1. $\mathrm{pad}(x, y) \in A$ exactly if $x \in A$;
2. $|\mathrm{pad}(x, y)| > |x| + |y|$;
3. $\mathrm{dec}(\mathrm{pad}(x, y)) = y$.
:::

::: proposition prop:npcr-sat-paddable (Known problems are paddable) {lean="none: the functions are tested in the program of this section"}
$\mathrm{SAT}$, $\mathrm{3SAT}$ and $\mathrm{CLIQUE}$ are paddable sets.
:::

::: proof
We use codes in which the code of a list is longer than the codes of its parts together. So Property 2 holds if we only add something. A word $x$ that is not a code is not in the set. We replace it by a fixed kind of object that is longer than $x$ and gives the answer no.

*$\mathrm{SAT}$.* Let $x$ be the code of a formula $\varphi$. Take new variables $u, v_1, \dots, v_{|y|}$ whose numbers are larger than all numbers in $\varphi$. Behind $\varphi$ write the clause $(u)$ twice. This is a marker. Then, for each letter of $y$, write the clause $(v_i)$ if $y_i = 1$ and $(\neg v_i)$ if $y_i = 0$. The new clauses have no variable in common with $\varphi$ and can be satisfied. So the new formula is satisfiable exactly if $\varphi$ is. To decode, look for the last clause that is written twice, one copy directly after the other. The clauses behind it are all different, so this is the marker, and the signs behind it are $y$. If there is no marker, let $\mathrm{dec}$ give the empty word. If $x$ is not a code, use the formula $(x_1) \wedge (\neg x_1) \wedge (x_1) \wedge \dots$ with $|x| + 2$ clauses in the place of $\varphi$.

*$\mathrm{3SAT}$.* Use three new variables for each new clause. The marker is a clause $(u \vee u' \vee u'')$, written twice. A letter $1$ becomes a clause with three positive literals, and a letter $0$ a clause with three negated ones. In the place of a word $x$ that is not a code, take the eight clauses on three variables, repeated in this order $|x| + 1$ times.

*$\mathrm{CLIQUE}$.* One must take care of small $k$, because a new edge would be a clique with two vertices. So first add three vertices that are joined to each other and to all old vertices, and replace $k$ by $k + 3$. Then add a pair of vertices for each letter of a code of $y$, with an edge for $1$ and without for $0$. A clique with $k + 3 \geq 3$ vertices contains no vertex of such a pair. @exr:npcr-graph-padding gives the details, and it treats Hamiltonian paths too.
:::

::: example ex:npcr-pad (Padding a formula)
Let $\varphi = (x_1 \vee \neg x_2) \wedge (x_2)$ and $y = 101$. Then
$$ \mathrm{pad}(\varphi, 101) = (x_1 \vee \neg x_2) \wedge (x_2) \wedge (x_3) \wedge (x_3) \wedge (x_4) \wedge (\neg x_5) \wedge (x_6) . $$
The last clause that is written twice is $(x_3)$. Behind it we read the signs $1, 0, 1$. If $\varphi$ itself ends with a clause that is written twice, nothing goes wrong, since the marker comes later.
:::

The program below codes a formula as a list of clauses. A positive number is a variable, and a negative number is its negation.

```go file=examples/D14/npsets/pad.go region=pad
// Pad appends the word y to the formula f. The marker is a clause with one new variable, written
// twice. Then comes one clause with a new variable for each letter: v for 1, and -v for 0.
func Pad(f CNF, y []int) CNF {
    g := CNF{f.Vars + 1 + len(y), slices.Clone(f.Clauses)}
    mark := f.Vars + 1
    g.clause(mark)
    g.clause(mark)
    for i, a := range y {
        g.clause((2*a - 1) * (mark + 1 + i))
    }
    return g
}

// Unpad finds the last clause that is written twice, one after the other, and reads y behind it.
func Unpad(g CNF) []int {
    for i := len(g.Clauses) - 1; i > 0; i-- {
        if slices.Equal(g.Clauses[i], g.Clauses[i-1]) {
            var y []int
            for _, c := range g.Clauses[i+1:] {
                if len(c) > 0 && c[0] > 0 {
                    y = append(y, 1)
                } else {
                    y = append(y, 0)
                }
            }
            return y
        }
    }
    return nil
}
```

## The theorem of Berman and Hartmanis

::: theorem thm:npcr-berman-hartmanis (Berman and Hartmanis) {lean="none: Mathlib has no functions computable in polynomial time on words"}
Let $A$ and $B$ be paddable sets with $A \le_p B$ and $B \le_p A$. Then $A$ and $B$ are isomorphic in polynomial time. In particular, all paddable NP-complete sets are isomorphic in polynomial time.
:::

::: proof
*Good reductions.* Let $f_0$ be a reduction from $A$ to $B$. Define $f(x) = \mathrm{pad}_B(f_0(x), x)$. This is a reduction from $A$ to $B$ by Property 1, and $|f(x)| > |x|$ by Property 2. It is injective, since $\mathrm{dec}_B(f(x)) = x$. Its inverse can be computed too: given $z$, compute $x = \mathrm{dec}_B(z)$ and check if $f(x) = z$. If not, $z$ is not a value of $f$. In the same way we get a reduction $g$ from $B$ to $A$ with these properties.

*Chains.* Take two copies of $\{0, 1\}^*$, the left one for $A$ and the right one for $B$. From a word $x$ on the left go back as far as possible:
$$ x, \quad g^{-1}(x), \quad f^{-1}(g^{-1}(x)), \quad g^{-1}(f^{-1}(g^{-1}(x))), \quad \dots $$ {#eq:npcr-chain}
Each step back makes the word shorter, because $f$ and $g$ make words longer. So the chain stops after at most $|x|$ steps. It stops on the left if the last word is not a value of $g$, and on the right if the last word is not a value of $f$. This is the point at which the general proof of @thm:schroeder-bernstein could need infinitely many steps. Now let
$$ h(x) = f(x) \text{ if the chain stops on the left}, \qquad h(x) = g^{-1}(x) \text{ if it stops on the right.} $$ {#eq:npcr-zigzag}
In the second case $x$ is a value of $g$, since otherwise the chain stops at $x$ on the left.

*$h$ is a bijection.* Let $z$ be a word on the right, and go back from $z$. If its chain stops on the left, then $z = f(x)$ for some $x$, and the chain of $x$ is the rest of that chain, so $h(x) = z$. If it stops on the right, let $x = g(z)$. The chain of $x$ goes through $z$ and stops on the right, so $h(x) = z$. So $h$ is surjective, and this rule computes $h^{-1}$. If $h(x) = h(x') = z$, then the chains of $x$, $z$ and $x'$ stop on the same side. So both $x$ and $x'$ were found by the same rule, and $x = x'$ since $f$ and $g$ are injective.

*$h$ is a reduction.* If $h(x) = f(x)$, then $x \in A$ exactly if $h(x) \in B$, since $f$ is a reduction. If $h(x) = g^{-1}(x)$, let $z = h(x)$. Then $z \in B$ exactly if $g(z) = x \in A$.

*The time.* All words in the chain of $x$ have at most $|x|$ letters. So we compute at most $|x|$ inverses on words of length at most $|x|$, and then one value of $f$ or $g^{-1}$. This is polynomial, and $h^{-1}$ is similar.
:::

@fig:npcr-zigzag shows the chains.

::: figure fig:npcr-zigzag {fig=d14-npcr-zigzag width=0.85}
Three chains between two copies of the words, where the height of a dot is the length of the word. The arrows are the values of $f$ and $g$ and always go up. Thick arrows are the pairs that $h$ takes. The first chain starts on the left, so $h$ takes the arrows of $f$. The other two start on the right, so $h$ takes the arrows of $g$ backward.
:::

So $\mathrm{SAT}$, $\mathrm{3SAT}$ and $\mathrm{CLIQUE}$ are one set with three names. Berman and Hartmanis checked many other NP-complete problems, and all were paddable. They asked if this holds for all.

::: remark rem:npcr-conjecture (The isomorphism conjecture)
The [[berman-hartmanis-conjecture|**isomorphism conjecture of Berman and Hartmanis**]] says that all NP-complete sets are isomorphic to each other in polynomial time. It is open on 24 December 2026. It implies $\mathrm{P} \neq \mathrm{NP}$. For if $\mathrm{P} = \mathrm{NP}$, then the finite set $\{1\}$ is NP-complete: map each word of a set in $\mathrm{P}$ to $1$, and each other word to $0$. But a finite set is not isomorphic to the infinite set $\mathrm{SAT}$.
:::

Many researchers doubt the conjecture. If $f$ is an injective function that is easy to compute and hard to invert, then $f(\mathrm{SAT})$ is NP-complete, but it is not clear how to pad this set. The conjecture has a consequence that can be tested. A set that is isomorphic to $\mathrm{SAT}$ has many words, since $h$ makes words at most polynomially longer and $\mathrm{SAT}$ has exponentially many words of length at most $n$. So the conjecture predicts that no sparse set is NP-complete. This prediction is a theorem, if $\mathrm{P} \neq \mathrm{NP}$. We prove it next.

::: check chk:npcr-isomorphism
1. Decode $(x_1 \vee x_2) \wedge (x_1 \vee x_2) \wedge (x_5) \wedge (x_5) \wedge (\neg x_6) \wedge (x_7)$.
2. Let $f(x) = x0$ and $g(x) = x1$ for all words $x$. Find $h(1)$, $h(01)$ and $h(0)$.
3. Where does the proof use that $f$ and $g$ make words longer, and not only that they are injective?
:::
