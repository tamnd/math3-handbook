---
title: "The lower bound: climbing with large names"
---

In Chapter 4 $\mathsf{PA}(X)$ climbs to $\varepsilon_0$ along the ordinals that it has reached: from $\alpha$ to $\omega^\alpha$, one jump at a time (@thm:gent-lower). The theory $\mathsf{ID}_1$ makes the same jumps, but it begins at the name $\Omega + 1$. Each jump gives a new name above $\Omega$, and $\psi$ brings it down to a countable ordinal.

## The theorem

All *notations* are now those of @def:impd-notation, as codes, and $<$ is their order. $\mathsf{PRA}$ defines the order, the sum and the function $K$, and $\mathsf{ID}_1$ contains $\mathsf{PA}$. A formula $F(x)$ of $\mathsf{ID}_1$ may have more free variables. *Transfinite induction up to $t$ for $F$* is the formula
$$ \forall x \, \bigl( \forall y < x \; F(y) \rightarrow F(x) \bigr) \rightarrow \forall y < t \; F(y) , $$ {#eq:impd-ti}
where $x$ and $y$ stand for notations.

::: theorem thm:impd-lower (Well-ordering proof in $\mathsf{ID}_1$) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
For each notation $t < \Omega$ and each formula $F(x)$ of its language, $\mathsf{ID}_1$ proves transfinite induction up to $t$ for $F$. So the proof-theoretic ordinal of $\mathsf{ID}_1$ is at least $\psi(\varepsilon_{\Omega + 1})$.
:::

The proof uses some facts about notations. $\mathsf{PRA}$ proves them by induction on the size, from the rules of @def:impd-notation. We read $\omega^e$ as $e$ if $e$ is $\Omega$ or $\psi(c)$.

1. The order is linear, and @lem:gent-blocks holds for sums and powers of $\omega$. If $c \ge a$, then $c = a + d$, and all terms of $d$ are terms of $c$.
2. $K(a + b) \subseteq K(a) \cup K(b)$, $K(\omega^a) = K(a)$, and $K(0) = K(\Omega) = \emptyset$.
3. If $a < \Omega$, then all members of $K(a)$ are at most $a$. And $a$ is built from them and $0$ with sums and powers of $\omega$.

## The set of the accessible notations

Let $W$ be the accessible part of the notations below $\Omega$. Its operator is the positive formula "$x$ is a notation below $\Omega$, and $P(y)$ for all notations $y < x$". By @eq:impd-id-closed and the first part of @ex:impd-id1-uses
$$ a \in W \quad \Longleftrightarrow \quad a < \Omega \text{ and } b \in W \text{ for all } b < a . $$ {#eq:impd-w-fixed}
So $W$ is closed downward: if $a \in W$ and $b < a$, then $b \in W$. The least-set schema @eq:impd-id-least gives *induction on $W$*. If $F(a)$ follows for each $a \in W$ from $F(b)$ for all $b < a$, then $F$ holds on $W$. To see this, use the schema for the formula $a \in W \rightarrow F(a)$.

::: lemma lem:impd-w-closed (Sums and powers) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
$\mathsf{ID}_1$ proves: if $a, b \in W$, then $a + b \in W$ and $\omega^a \in W$.
:::

::: proof
*Sums.* Fix $a \in W$. We show $a + b \in W$ by induction on $b \in W$. Let $c < a + b$. Then $c < a$, or $c = a + d$ with $d < b$. In both cases $c \in W$, by @eq:impd-w-fixed or by the hypothesis. So $a + b \in W$.

*Powers.* We use induction on $a \in W$. Let $c < \omega^a$. If $c = 0$, then $c \in W$, since nothing is below it. If not, then $c < \omega^{d} \cdot n$ for some $d < a$ and some number $n$. By the hypothesis $\omega^{d} \in W$. By the first part and ordinary induction on $n$ we have $\omega^{d} \cdot n \in W$, and so $c \in W$.
:::

## Names above $\Omega$

A notation above $\Omega$ is not in $W$. But we can say that it is built from members of $W$. Let
$$ M = \{ a : K(a) \subseteq W \} . $$ {#eq:impd-m}
By fact 2 $0$ and $\Omega$ are in $M$, and $M$ is closed under sums and powers of $\omega$. If $a \in M$ and $\omega^d$ is a term of $a$, then $d \in M$, since $K(d) \subseteq K(a)$. Moreover, a notation $a < \Omega$ is in $M$ if and only if it is in $W$. This follows from fact 3: if $a \in W$, then the members of $K(a)$ are in $W$, since $W$ is closed downward. If $K(a) \subseteq W$, then $a \in W$ by @lem:impd-w-closed.

We call $F$ *progressive on $M$* if $F(a)$ holds for each $a \in M$ such that $F(b)$ holds for all $b < a$ in $M$. Let $\Omega_0 = \Omega + 1$ and $\Omega_{n + 1} = \omega^{\Omega_n}$. All $\Omega_n$ are in $M$, since $K(\Omega_n) = \emptyset$.

::: lemma lem:impd-m-induction (Induction on $M$) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
For each number $n$ and each formula $F$, $\mathsf{ID}_1$ proves: if $F$ is progressive on $M$, then $F(a)$ holds for all $a < \Omega_n$ in $M$.
:::

::: proof
We use induction on $n$, outside of the theory. Let $F$ be progressive on $M$.

*$n = 0$.* The members of $M$ below $\Omega$ are the members of $W$. So $F$ holds for them by induction on $W$, and then for $\Omega$, since $F$ is progressive.

*From $n$ to $n + 1$.* As in @eq:gent-jump, but only on $M$, let $F'(\xi)$ be the formula: for each $a \in M$, if $F$ holds in $M$ below $a$, then it holds in $M$ below $a + \omega^\xi$. We show that $F'$ is progressive on $M$. Let $\xi \in M$, let $F'(\xi')$ hold for all $\xi' < \xi$ in $M$, and let $F$ hold in $M$ below $a \in M$. Take $c \in M$ with $c < a + \omega^\xi$. If $c < a$, we are done. If $c = a$, then $F(c)$ holds since $F$ is progressive. If not, then $c = a + d$ with $0 \ne d < \omega^\xi$. Let $\omega^{\xi'}$ be the first term of $d$, and let $k$ be larger than the number of its terms. Then $\xi' < \xi$ and $d < \omega^{\xi'} \cdot k$. Since $\omega^{\xi'}$ is a term of $c \in M$, we have $\xi' \in M$. So we may use $F'(\xi')$ for $a$, then for $a + \omega^{\xi'}$, and so on. By ordinary induction on $k$, $F$ holds in $M$ below $a + \omega^{\xi'} \cdot k$. This gives $F(c)$.

By the hypothesis for $n$ and the formula $F'$, $F'(\xi)$ holds for all $\xi < \Omega_n$ in $M$. Since $\Omega_n \in M$ and $F'$ is progressive, also $F'(\Omega_n)$ holds. With $a = 0$ this says that $F$ holds in $M$ below $\omega^{\Omega_n} = \Omega_{n + 1}$.
:::

## The way down

::: lemma lem:impd-psi-w (Values of $\psi$ are accessible) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
Let $G(a)$ say: if $\psi(a)$ is a notation, then $\psi(a) \in W$. $\mathsf{ID}_1$ proves that $G$ is progressive on $M$.
:::

::: proof
Let $\psi(a)$ be a notation, and let $G(b)$ hold for all $b < a$ in $M$. By @eq:impd-w-fixed it is enough to show $c \in W$ for all $c < \psi(a)$. We use induction on the size of $c$.

If $c$ is not a single term $\psi(b)$, then the members of $K(c)$ are smaller in size than $c$. By fact 3 they are at most $c$, so they are below $\psi(a)$. By the hypothesis they are in $W$. So $c \in M$, and since $c < \Omega$, we have $c \in W$.

Let $c = \psi(b)$. Then $b < a$ by the rule for the order. Take a member $\psi(d)$ of $K(b)$. Since $\psi(b)$ is a notation, $d < b$. So $\psi(d) < \psi(b) < \psi(a)$, and $\psi(d)$ is smaller in size than $c$. By the hypothesis $\psi(d) \in W$. This holds for all members of $K(b)$, so $b \in M$. Now $G(b)$ gives $\psi(b) \in W$.
:::

::: proof {of=thm:impd-lower}
Let $n$ be a number. By @lem:impd-m-induction for $n + 1$ and @lem:impd-psi-w, $G(\Omega_n)$ holds. Since $K(\Omega_n) = \emptyset$, $\psi(\Omega_n)$ is a notation. So $\mathsf{ID}_1$ proves $\psi(\Omega_n) \in W$.

Let $t < \Omega$ be a notation. The members of $K(t)$ are finitely many terms $\psi(b)$. Each $b$ is below some $\Omega_n$, since the $\Omega_n$ have the limit $\varepsilon_{\Omega + 1}$. So there is one $n$ such that all members of $K(t)$ are below $\psi(\Omega_n)$. This is an epsilon number, so $t < \psi(\Omega_n)$ by fact 3. If the premise of @eq:impd-ti holds, then $F$ holds on $W$ by induction on $W$, and so for all $y < t$.

For the formula $X(x)$ this gives an order of the type $t$, by @thm:impd-notation. The supremum of all $t < \Omega$ is $\psi(\varepsilon_{\Omega + 1})$.
:::

How fast is the climb? By @eq:impd-base-omega $\Omega_1 = \Omega \cdot \omega$, $\Omega_2 = \Omega^\omega$ and $\Omega_3 = \Omega^{\Omega^\omega}$. With @thm:impd-psi-values, and with @exr:impd-psi-multiples for $\Omega_1$, we get the values in @fig:impd-lower: $\psi(\Omega_0) = \varepsilon_{\varphi_2(0) + 1}$, $\psi(\Omega_1) = \varphi_2(\omega)$ and $\psi(\Omega_2) = \varphi_\omega(0)$. So $\varepsilon_0$ and $\varphi_2(0)$ are passed at the first step. The ordinal $\Gamma_0 = \psi(\Omega^\Omega)$, the limit of Chapter 11, lies below $\psi(\Omega_3)$.

::: figure fig:impd-lower {fig=f13-impd-lower width=0.95}
The climb. In the upper row the jumps lead from $\Omega_0 = \Omega + 1$ to $\Omega_1, \Omega_2, \Omega_3$. The function $\psi$ brings each of them down to a member of $W$ in the lower row.
:::

Where is the proof impredicative? The formula $G$ speaks about $W$, and the proof uses the least-set schema for formulas of this kind. In the case $n = 0$ of @lem:impd-m-induction the set $W$ is used to prove something about $W$.

::: check chk:impd-lower

1. What is the smallest $n$ with $\varphi_3(0) < \psi(\Omega_n)$?
2. Where does the proof of @lem:impd-psi-w use that $\psi(b)$ is a notation, and not only an expression?
3. Why is $\Omega$ in $M$ but not in $W$?
:::
