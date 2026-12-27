---
title: Strongly minimal sets
---

The smallest infinite definable sets are those of rank $1$ and degree $1$. Each definable subset of such a set is finite or cofinite. This section shows that they carry an exchange property like that of vector spaces.

::: definition def:morr-strongly-minimal (Minimal and strongly minimal sets)
Let $\mathfrak{M}$ be a structure, and let $\varphi(x, a)$ be a formula with parameters $a$ in $M$ that defines an infinite set $D \subseteq M^n$.

1. $D$ is a **minimal definable set** in $\mathfrak{M}$ if each definable subset of $D$ is finite or cofinite in $D$.
2. $D$ is a **strongly minimal set**, and $\varphi(x, a)$ is a *strongly minimal formula*, if $\varphi(\mathfrak{N}, a)$ is minimal in $\mathfrak{N}$ for each elementary extension $\mathfrak{N}$ of $\mathfrak{M}$.
3. A theory $T$ with infinite models is *strongly minimal* if it is complete and the formula $x = x$ in one variable is strongly minimal in its models.
:::

::: proposition prop:morr-sm-tests (Tests for strongly minimal sets)
Let $\varphi(x, a)$ define an infinite set in $\mathfrak{M}$. These are equivalent.

1. $\varphi(x, a)$ is strongly minimal.
2. $\operatorname{MR}(\varphi(x, a)) = 1$ and $\operatorname{MD}(\varphi(x, a)) = 1$.
3. For each $\mathcal{L}$-formula $\psi(x, y)$ there is a $k \in \mathbb{N}$ with this property. For each elementary extension $\mathfrak{N}$ of $\mathfrak{M}$ and each $b$ in $N$, one of the formulas $\varphi(x, a) \wedge \psi(x, b)$ and $\varphi(x, a) \wedge \neg \psi(x, b)$ has at most $k$ solutions in $\mathfrak{N}$.
4. Let $\mathfrak{N}$ be an elementary extension of $\mathfrak{M}$ and $A \subseteq N$ a set that contains $a$. Then all solutions of $\varphi(x, a)$ in $\mathfrak{N}$ that are not algebraic over $A$ have the same type over $A$.
:::

::: proof
*1 implies 4.* Let $\psi$ be over $A$. The solutions of $\varphi$ that satisfy $\psi$, or those that do not, form a finite set over $A$. So the solutions that are not algebraic over $A$ lie on the same side.

*4 implies 3.* Suppose that $\psi(x, y)$ has no such $k$. Then for each $k$ some elementary extension contains a $b_k$ such that both formulas have more than $k$ solutions. The existence of such an element is a first-order property of $a$. So by @prop:mtyp-realize some elementary extension $\mathfrak{N}$ contains a $b$ for which both formulas have infinitely many solutions. Let $A$ consist of $a$ and $b$. The formulas $\varphi(x, a) \wedge \psi(x, b)$ and "$x \notin F$", for the finite sets $F$ that are definable over $A$, form a partial type. So a further extension has a solution $c$ that is not algebraic over $A$, and in the same way a solution $c'$ of $\varphi \wedge \neg \psi$. This contradicts 4.

*3 implies 2.* In an $\aleph_0$-saturated extension $\varphi(\mathfrak{N}, a)$ has no two disjoint infinite definable subsets, and the infinite sets are those of rank at least $1$.

*2 implies 1.* Let $\mathfrak{N}$ be an elementary extension of $\mathfrak{M}$, and $\mathfrak{N}'$ an $\aleph_0$-saturated elementary extension of $\mathfrak{N}$. For $b$ in $N$ the formulas $\varphi(x, a) \wedge \psi(x, b)$ and $\varphi(x, a) \wedge \neg \psi(x, b)$ do not both have rank $1$ in $\mathfrak{N}'$. So one of them has finitely many solutions in $\mathfrak{N}'$, and then in $\mathfrak{N}$.
:::

By test 3 the formula $\varphi(x, a) \wedge \psi(x, b)$ has infinitely many solutions if and only if it has more than $k$. So "infinitely many" is expressed by a formula in $b$. Test 4 needs only automorphisms.

::: example ex:morr-sm-examples (Four strongly minimal theories)
In each case let $c, c'$ be elements of a model $\mathfrak{N}$ that are not algebraic over $A$.

1. *Infinite sets.* The transposition of $c$ and $c'$ is an automorphism that fixes $A$, since $c, c' \notin A$.
2. *Vector spaces.* Let $V$ be an infinite vector space over a field $K$, in the language with $+$, $0$ and a function for each scalar. The elements of the span $W$ of $A$ are values of terms, so $c, c' \notin W$. Extend a basis of $W$ by $c$ to a basis of $V$, and in the same way by $c'$. Both times the number of the remaining basis vectors is $\dim(V/W) - 1$, or $\dim(V/W)$ if this is infinite. So some linear automorphism of $V$ fixes $W$ and maps $c$ to $c'$.
3. *Algebraically closed fields.* This is @cor:acfm-line, applied to each model.
4. *The integers with successor.* Let $\mathfrak{N} \equiv (\mathbb{Z}, S)$. Then $S$ is a bijection of $N$ without finite cycles, so $N$ is a union of chains $\{S^k(u) : k \in \mathbb{Z}\}$. If $c$ were in the chain of some $u \in A$, then $\{c\}$ would be definable over $A$. So the chains of $c$ and $c'$ do not meet $A$. If they are different, exchange them by $S^k(c) \leftrightarrow S^k(c')$. If they are equal, shift this chain. All other chains stay fixed.

The theory in example 2 is complete: infinite vector spaces over $K$ of the same size $\kappa > \lvert K \rvert$ are isomorphic, and @thm:mstr-vaught applies.
:::

::: example ex:morr-minimal-not-strongly (Minimal, but not strongly minimal)
Let $\mathfrak{M}$ have an equivalence relation $E$ with exactly one class of size $n$ for each $n \geq 1$. Suppose that $X \subseteq M$ is definable over a finite set $A$, and that $X$ and $M \setminus X$ are infinite. Each class is finite. So for each $m$ both $X$ and its complement contain elements whose class has more than $m$ elements. By @prop:mtyp-realize some countable elementary extension $\mathfrak{N}$ has elements $c$ and $c'$ in infinite classes such that $c$ satisfies the formula of $X$ and $c'$ does not.

All infinite classes of $\mathfrak{N}$ have size $\aleph_0$, and they do not meet $M$. So an automorphism of $\mathfrak{N}$ fixes $M$ and maps $c$ to $c'$, a contradiction. So $M$ is minimal.

But $M$ is not strongly minimal. In $\mathfrak{N}$ the class of $c$ is infinite, and so is its complement, since it contains the finite classes.
:::

## The exchange property

A tuple $c \in M^n$ is *algebraic over* $A$ if it lies in a finite subset of $M^n$ that is definable over $A$, or, what is the same, if each of its entries is in $\operatorname{acl}(A)$. We write $c \in \operatorname{acl}(A)$ in this case as well.

::: theorem thm:morr-exchange (Exchange)
Let $D$ be a minimal definable set in $\mathfrak{M}$, defined over $A \subseteq M$, and let $b, c \in D$. If $c \in \operatorname{acl}(A \cup b)$ and $c \notin \operatorname{acl}(A)$, then $b \in \operatorname{acl}(A \cup c)$.
:::

::: proof
There is a formula $\theta(x, y)$ over $A$ such that $\theta(c, b)$ holds and $\theta(x, b)$ has exactly $n$ solutions in $D$. We may assume that $\theta(x, y)$ implies $x, y \in D$, and that for each $y$ there are at most $n$ elements $x$ with $\theta(x, y)$: add these conditions to $\theta$.

Suppose that $b \notin \operatorname{acl}(A \cup c)$. The set $\{y \in D : \theta(c, y)\}$ is definable over $A \cup c$ and contains $b$, so it is infinite. Since $D$ is minimal, its complement in $D$ is finite, say with $m$ elements. Let $\chi(x)$ say that $x \in D$ and that exactly $m$ elements $y \in D$ do not satisfy $\theta(x, y)$. This formula is over $A$, and it holds at $c$. Since $c \notin \operatorname{acl}(A)$, it has infinitely many solutions.

Choose different solutions $c_0, \dots, c_n$ of $\chi$. All but at most $(n + 1) m$ elements $y \in D$ satisfy all of $\theta(c_0, y), \dots, \theta(c_n, y)$. The set $D$ is infinite, so there is such a $y$. But then $\theta(x, y)$ has at least $n + 1$ solutions, a contradiction.
:::

@fig:morr-exchange shows the theorem in two of the examples. In a vector space, let $c = \lambda a + \mu b$ be in the span of $a$ and $b$ and not in the span of $a$. Then $\mu \neq 0$, so $b = \mu^{-1}(c - \lambda a)$. In an infinite set without structure, $\operatorname{acl}(A) = A$.

::: figure fig:morr-exchange {fig=f8-morr-exchange width=0.95}
Left: vectors $a$, $b$ and $c = a + \frac{1}{2} b$. The vector $c$ is not on the line of $a$, so $b = 2c - 2a$ is in the span of $a$ and $c$. Right: a set without structure. Each set is closed, so an element that enters with $b$ is $b$. The left picture shows real scalars only.
:::

The theorem fails for larger sets. In $\mathbb{C}^2$ let $b = (s, t)$ and $c = (s, 0)$ with $s$ and $t$ algebraically independent. Then $c \in \operatorname{acl}(b)$ and $c \notin \operatorname{acl}(\emptyset)$, but $b \notin \operatorname{acl}(c)$.

::: check chk:morr-strongly-minimal

1. Is the union of two disjoint strongly minimal sets strongly minimal? Find its rank and degree.
2. Let $D$ be strongly minimal and $f \colon D \to D'$ a definable surjection with finite fibers. Show that $D'$ is strongly minimal.
3. In $(\mathbb{Z}, S)$ find $\operatorname{acl}(\{5\})$, and check the exchange property for $A = \emptyset$, $b = 5$ and $c = 9$.
:::
