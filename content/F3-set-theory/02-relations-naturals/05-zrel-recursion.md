---
title: Induction and recursion on omega
---

F1 took induction as an axiom about $\mathbb{N}$. In ZF it is a theorem about $\omega$, and its proof is one line: $\omega$ is the least inductive set. From induction we get that $\omega$ with $\emptyset$ and $S$ is a Peano system, and then the recursion theorem of F1 holds for $\omega$.

## Induction

::: theorem thm:zrel-omega-induction (Induction on omega)
Let $A \subseteq \omega$. If $0 \in A$, and $S(n) \in A$ for each $n \in A$, then $A = \omega$.
:::

::: proof
The hypotheses say that $A$ is inductive. Each inductive set contains $\omega$, so $\omega \subseteq A$. With $A \subseteq \omega$ this gives $A = \omega$.
:::

::: lean thm:zrel-omega-induction
:::

In practice we prove a property $\varphi(n)$ for all $n \in \omega$. Separation gives the set $A = \{n \in \omega : \varphi(n)\}$, and the theorem applies to $A$. So the induction of F1 holds for each property that a formula of set theory can state. We used this form twice in the proof of @prop:zrel-nat-transitive.

::: example ex:zrel-zero-or-successor (Each natural other than 0 is a successor)
Let $A$ be the set of the $n \in \omega$ with $n = 0$ or $n = S(m)$ for some $m \in \omega$. Then $0 \in A$, and $S(n) \in A$ for each $n \in \omega$, so in particular for each $n \in A$. By @thm:zrel-omega-induction, $A = \omega$.
:::

## A Peano system

::: theorem thm:zrel-omega-peano (omega is a Peano system)
Let $s = \{(n, S(n)) : n \in \omega\}$. Then $s$ is a function from $\omega$ to $\omega$, and $(\omega, 0, s)$ is a Peano system.
:::

::: proof
The set $s$ is cut out of $\omega \times \omega$ by separation, since $S(n) \in \omega$ for each $n \in \omega$. Each $n$ has exactly one successor, so $s$ is a function from $\omega$ to $\omega$. We check the three axioms of @def:peano-system.

1. $s$ is injective. Let $S(m) = S(n)$ with $m, n \in \omega$. Since $m \in S(m) = n \cup \{n\}$, we get $m \in n$ or $m = n$. In the same way $n \in m$ or $n = m$. If $m \ne n$, then $m \in n$ and $n \in m$. Since $m$ is transitive (@prop:zrel-nat-transitive), $m \in n \in m$ gives $m \in m$, which @thm:zfc-no-self-member forbids. So $m = n$.
2. $0$ is not a value of $s$: $n \in S(n)$, so $S(n) \ne \emptyset$.
3. The induction axiom is @thm:zrel-omega-induction.
:::

::: lean thm:zrel-omega-peano
:::

The proof of injectivity used the axiom of foundation, through @thm:zfc-no-self-member. Without foundation we can still prove $n \notin n$ for each $n \in \omega$, by induction (@exr:zrel-no-self-member-nat). So ZF without foundation also proves the theorem.

## Recursion

The recursion theorem of F1 says that a function is fixed by its value at 0 and a rule for the next value. In ZF it reads as follows.

::: theorem thm:zrel-recursion (The recursion theorem in ZF)
Let $X$ be a set, $a \in X$ and $g \colon X \to X$. Then there is exactly one function $f \colon \omega \to X$ with
$$ f(0) = a \quad \text{and} \quad f(S(n)) = g(f(n)) \text{ for each } n \in \omega . $$
:::

::: proof
By @thm:zrel-omega-peano, $(\omega, 0, s)$ is a Peano system, so F1's @thm:recursion-theorem gives exactly one such $f$. Its proof is a proof in ZF. The closed sets of that proof are subsets of $\omega \times X$, so they are elements of the set $\mathcal{P}(\omega \times X)$. The set of the closed sets is cut out of $\mathcal{P}(\omega \times X)$ by separation, and their intersection is a set by @prop:zfc-intersection-set. Each other step is a step of logic or a use of the Peano axioms.
:::

::: lean thm:zrel-recursion
:::

F1's proof builds $f$ from above, as the least set of pairs that obeys the two rules. A second proof builds $f$ from below, as the union of its finite pieces. Call a function $h$ an *approximation* if its domain is $S(k)$ for some $k \in \omega$, if $h(0) = a$, and if $h(S(i)) = g(h(i))$ for each $i \in k$. So an approximation is a piece of $f$ on $\{0, 1, \dots, k\}$. @fig:zrel-recursion-approx shows the approximations for $a = 1$ and $g(x) = 2x$.

::: figure fig:zrel-recursion-approx {fig=f3-zrel-recursion-approx width=0.85}
The approximations to the function $f$ with $f(0) = 1$ and $f(S(n)) = 2 f(n)$. The approximation $f_k$ is the set of the pairs $(i, 2^i)$ with $i \le k$. Each row is a subset of the next row, and the union of all of them, the last row, is $f$.
:::

The second proof has three steps, and @exr:zrel-recursion-proof asks you to write them out.

1. For each $k \in \omega$ there is exactly one approximation $f_k$ with domain $S(k)$. Prove it by induction on $k$: $f_0 = \{(0, a)\}$, and $f_{S(k)} = f_k \cup \{(S(k), g(f_k(k)))\}$.
2. Two approximations agree where both are defined, so $f_j \subseteq f_k$ for $j \in k$.
3. The approximations are elements of $\mathcal{P}(\omega \times X)$, so they form a set $H$ by separation. The union $f = \bigcup H$ is a function with domain $\omega$, and it satisfies the two rules.

The second proof is the one that generalizes. In Chapter 4 the domain is an ordinal instead of $\omega$. There the step at a limit has no single previous value, and the union of the pieces is the only way forward.

## Recursion with a class function

Sometimes no set $X$ contains all the values in advance. The tower of Section 1.5 has $F(0) = \omega$ and $F(S(n)) = \mathcal{P}(F(n))$, and the rule $x \mapsto \mathcal{P}(x)$ is a class function on all sets. The second proof still works with one change. Each approximation is a set, since its domain is finite, and the formula "$h$ is an approximation with domain $S(k)$" defines exactly one $h$ for each $k$. Replacement gives the set $H$ of these approximations, and $\bigcup H$ is the function $F$. So @thm:zrel-recursion holds for class functions $g$, with replacement in place of the set $X$. This is the formula that Section 1.5 promised.

::: check chk:zrel-recursion
1. Prove by induction that $0 \in n$ for each $n \in \omega$ other than $0$.
2. Let $f(0) = 0$ and $f(S(n)) = S(S(f(n)))$. Write the approximations $f_0$, $f_1$, $f_2$ as sets of pairs.
3. Where does the proof of @thm:zrel-omega-peano use that $m$ is transitive?
:::
