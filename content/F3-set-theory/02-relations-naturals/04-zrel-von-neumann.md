---
title: Transitive sets and the von Neumann naturals
---

F1, Chapter 11, showed that all of arithmetic follows from a Peano system, a set with a start and a successor function that obey three axioms (@def:peano-system). It also said that set theory builds one from the axiom of infinity. This section builds it. The start is $\emptyset$, and the successor is the operation $S$ of Section 1.5.

## The successor and the first naturals

::: definition def:zrel-successor (Successor)
The *successor* of a set $x$ is the set $S(x) = x \cup \{x\}$.
:::

::: lean def:zrel-successor
:::

$S(x)$ is a set by pairing and union. Its elements are the elements of $x$ and $x$ itself. Starting from $\emptyset$, we name the sets that $S$ gives:
$$ 0 = \emptyset, \quad 1 = S(0) = \{0\}, \quad 2 = S(1) = \{0, 1\}, \quad 3 = S(2) = \{0, 1, 2\}, \quad 4 = S(3) = \{0, 1, 2, 3\} . $$
These are the sets of @fig:zrel-opening. In each case the number $n$ is a set with $n$ elements, and its elements are the numbers before it. So $n + 1 = S(n) = n \cup \{n\}$ adds one element, $n$ itself. This choice is due to von Neumann, and Chapter 3 extends it to all ordinals.

The sets $0, 1, 2, \dots$ have a property that most sets lack. Each element of $3$ is also a subset of $3$: $0 = \emptyset \subseteq 3$, $1 = \{0\} \subseteq 3$ and $2 = \{0, 1\} \subseteq 3$.

## Transitive sets

::: definition def:zrel-transitive (Transitive set)
A set $x$ is a **transitive set** if each element of an element of $x$ is an element of $x$: if $z \in y$ and $y \in x$, then $z \in x$.
:::

::: lean def:zrel-transitive
:::

The name comes from the relation $\in$: on the elements of a transitive set, $z \in y \in x$ gives $z \in x$, a weak form of the transitivity of F1 (@def:transitive). Two other forms of the definition are useful. A set $x$ is transitive if and only if each element of $x$ is a subset of $x$, and if and only if $\bigcup x \subseteq x$. Both say again that the elements of the elements of $x$ are in $x$.

In the membership pictures of Chapter 1, a set is transitive when no arrow comes into it from outside: if $z \in y$ and $y$ is in the set, then $z$ is in the set too. @fig:zrel-transitive shows one set of each kind.

::: figure fig:zrel-transitive {fig=f3-zrel-transitive width=0.9}
Membership arrows: an arrow from $u$ to $v$ means $u \in v$. Left: the set $3 = \{0, 1, 2\}$ with all the arrows among its elements. Each arrow starts inside the box, so $3$ is transitive. Right: the set $y = \{1, \{1\}\}$. Its element $1 = \{0\}$ has the element $0$, which is not in $y$, so an arrow comes in from outside and $y$ is not transitive.
:::

::: example ex:zrel-transitive-sets (Transitive or not)
1. $\emptyset$ is transitive: it has no elements, so the condition holds.
2. $\{\emptyset\}$ and $\{\emptyset, \{\emptyset\}\}$ are transitive, by a check of each element.
3. $\{\{\emptyset\}\}$ is not transitive: $\emptyset \in \{\emptyset\} \in \{\{\emptyset\}\}$, but $\emptyset \notin \{\{\emptyset\}\}$.
4. $\{\emptyset, \{\{\emptyset\}\}\}$ is not transitive, since its element $\{\{\emptyset\}\}$ has the element $\{\emptyset\}$, which is missing.
:::

The successor keeps this property. If $x$ is transitive and $z \in y \in S(x)$, then $y \in x$ or $y = x$. In the first case $z \in x$ since $x$ is transitive, and in the second case $z \in x$ directly. Both times $z \in x \subseteq S(x)$. So $S(x)$ is transitive.

## The set of natural numbers

The naturals $0, 1, 2, \dots$ are the sets that we reach from $\emptyset$ with $S$. To collect them in one set we use the inductive sets of Section 1.5 (@def:zfc-inductive): sets that contain $\emptyset$ and are closed under $S$. The axiom of infinity says that there is one. An inductive set contains all the naturals, and it can contain other sets too. The naturals are the sets that are in every inductive set.

::: definition def:zrel-omega (The set omega)
The set $\omega$ is the intersection of all inductive sets:
$$ \omega = \{x \in I : x \in J \text{ for each inductive set } J\} , $$
where $I$ is any inductive set. Its elements are the **von Neumann naturals**, or *natural numbers*.
:::

::: lean def:zrel-omega
:::

The set does not depend on $I$: for two inductive sets $I$ and $I'$, both versions are the set of the $x$ that are in every inductive set. @fig:zrel-omega-inductive shows the idea. Each inductive set holds the chain $0, 1, 2, \dots$ and perhaps more, and the part that they all share is the chain.

::: figure fig:zrel-omega-inductive {fig=f3-zrel-omega-inductive width=0.9}
Three inductive sets $I_1$, $I_2$ and $I_3$. Each one holds the chain $0, 1, 2, \dots$ and some other sets, in grey. The shaded strip, where all of them overlap, holds only the chain. The intersection of all inductive sets is $\omega$.
:::

We need two facts about $\omega$. First, $\omega$ is inductive. The set $\emptyset$ is in every inductive set, so $\emptyset \in \omega$. If $n \in \omega$, then $n$ is in every inductive set $J$, so $S(n) \in J$ for each $J$, and $S(n) \in \omega$. Second, $\omega \subseteq J$ for each inductive set $J$, by the definition. So $\omega$ is the least inductive set. The second fact is the principle of induction in disguise, and Section 2.5 states it as a theorem.

::: proposition prop:zrel-nat-transitive (The naturals are transitive)
Each natural number is a transitive set, and $\omega$ is a transitive set.
:::

::: proof
Let $T = \{n \in \omega : n \text{ is transitive}\}$. Then $0 = \emptyset \in T$, and if $n \in T$, then $S(n)$ is transitive, as shown above, so $S(n) \in T$. So $T$ is inductive, and $\omega \subseteq T$. So $T = \omega$, and each natural is transitive.

For $\omega$, let $U = \{n \in \omega : n \subseteq \omega\}$. Then $\emptyset \in U$. If $n \in U$, then $n \subseteq \omega$ and $n \in \omega$, so $S(n) = n \cup \{n\} \subseteq \omega$, and $S(n) \in U$. So $U$ is inductive and $U = \omega$. Each element of $\omega$ is a subset of $\omega$, so $\omega$ is transitive.
:::

::: lean prop:zrel-nat-transitive
:::

So each element of a natural number is a natural number. In Section 2.6 we prove that the elements of $n$ are exactly the natural numbers less than $n$.

## Naturals as codes

Each natural is hereditarily finite, so it has a code in the sense of Section 1.7. The successor adds the one element $n$, whose code is $c(n)$, so
$$ c(S(n)) = c(n) + 2^{c(n)} . $$
The codes of $0, 1, 2, 3, 4$ are $0$, $1$, $3$, $11$ and $2059$, and the code of $5$ is $2059 + 2^{2059}$, a number with 620 digits.

::: algorithm alg:zrel-nat (The natural n as a code)
1. let $c = 0$, the code of $\emptyset$
2. repeat $n$ times: set bit $c$ of $c$ to 1, which adds $2^c$
3. return $c$
:::

```go file=examples/F3/hfset/hfset.go region=nat
c := new(big.Int) // the code of 0 = ∅
for i := 0; i < n; i++ {
    pos := int(c.Int64()) // the code of i, a bit position
    c.SetBit(c, pos, 1)   // i ∪ {i}: add 2^code(i)
}
return c
```

The tests check that the code of $n + 1$ is $c(n) + 2^{c(n)}$ for $n \le 4$, and that the elements of $n$ decode to $0, \dots, n - 1$. They also check that the codes of $0$ to $3$ pass the test `Transitive`, while the code 2 of $\{\{\emptyset\}\}$ fails it.

::: check chk:zrel-von-neumann
1. Write $3$ with braces and $\emptyset$ only, and check that it has three elements.
2. Is $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$ transitive? Is it a natural number?
3. Show that $\bigcup S(n) = n$ for each natural $n$.
:::
