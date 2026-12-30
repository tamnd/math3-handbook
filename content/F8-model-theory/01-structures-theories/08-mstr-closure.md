---
title: Elements that a set determines
---

In a vector space the vectors $a$ and $b$ determine $a + b$. In the complex field the number 2 determines the pair $\{\sqrt{2}, -\sqrt{2}\}$, but it does not tell the two roots apart. This section makes two notions of these examples.

## Two closures

::: definition def:mstr-closure (Definable closure and algebraic closure)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure and $A \subseteq M$.

1. An element $b \in M$ is *definable over* $A$ if the set $\{b\}$ is definable over $A$. The set $\operatorname{dcl}(A)$ of these elements is the **definable closure** of $A$.
2. An element $b \in M$ is *algebraic over* $A$ if it lies in a finite set that is definable over $A$. The set $\operatorname{acl}(A)$ of these elements is the algebraic closure of $A$ in $\mathfrak{M}$. The full name of this notion is **algebraic closure in a structure**, since fields have another algebraic closure.
:::

::: lean def:mstr-closure
:::

So $b \in \operatorname{acl}(A)$ if and only if there are a formula $\varphi(x, a)$ over $A$ and a number $k$ such that $\varphi(x, a)$ has exactly $k$ solutions in $\mathfrak{M}$ and $b$ is one of them. For $k = 1$ we get $\operatorname{dcl}(A)$. To name the structure, we write $\operatorname{dcl}^{\mathfrak{M}}$ and $\operatorname{acl}^{\mathfrak{M}}$.

::: example ex:mstr-closure-z (The successor function on the integers)
Let $S(n) = n + 1$ and $\mathfrak{M} = (\mathbb{Z}, S)$. The number $n \geq 0$ is $S(S(\cdots S(0) \cdots))$ with $n$ letters $S$, and $-n$ is the only $x$ with $S(S(\cdots S(x) \cdots)) = 0$. So $\operatorname{dcl}(\{0\}) = \operatorname{acl}(\{0\}) = \mathbb{Z}$. But $\operatorname{acl}(\emptyset) = \emptyset$. Indeed, the shift by 1 is an automorphism, so a set that is definable without parameters is closed under both shifts. Such a set is empty or all of $\mathbb{Z}$, so it is not a finite set with an element.
:::

::: example ex:mstr-closure-field (A difference between the closures)
In $(\mathbb{C}, +, \cdot)$ the number $i$ is a solution of $x^2 + 1 = 0$, which has two solutions. So $i \in \operatorname{acl}(\emptyset)$. Complex conjugation is an automorphism that moves $i$. So $\{i\}$ is not definable without parameters, and $i \notin \operatorname{dcl}(\emptyset)$. Chapter 5 shows that in an algebraically closed field $\operatorname{acl}(A)$ is the algebraic closure, in the sense of fields, of the field that $A$ generates.
:::

::: pitfall pit:mstr-finite-acl (Finite structures)
In a finite structure $\operatorname{acl}(\emptyset) = M$, since $M$ is a finite set that $x = x$ defines. So the algebraic closure is useful only in infinite structures.
:::

## The rules

::: proposition prop:mstr-closure-rules (Rules for the closures)
Let $A, B \subseteq M$, and let $\operatorname{cl}$ be one of $\operatorname{dcl}$ and $\operatorname{acl}$ in $\mathfrak{M}$.

1. $A \subseteq \operatorname{dcl}(A) \subseteq \operatorname{acl}(A)$.
2. If $A \subseteq B$, then $\operatorname{cl}(A) \subseteq \operatorname{cl}(B)$.
3. If $b \in \operatorname{cl}(A)$, then $b \in \operatorname{cl}(A_0)$ for a finite set $A_0 \subseteq A$.
4. $\operatorname{cl}(\operatorname{cl}(A)) = \operatorname{cl}(A)$.
5. $\lvert \operatorname{acl}(A) \rvert \leq \lvert A \rvert + \lvert \mathcal{L} \rvert$.
:::

::: proof
1. The formula $x = a$ defines $\{a\}$. A set with one element is finite.

2. A formula over $A$ is a formula over $B$.

3. A formula contains only finitely many parameters. Let $A_0$ be the set of these.

4. Let $b \in \operatorname{cl}(\operatorname{cl}(A))$. There are a formula $\varphi(x, c)$ with $c = (c_1, \dots, c_m)$ in $\operatorname{cl}(A)$ and a number $k$ such that $\varphi(x, c)$ has exactly $k$ solutions, and $b$ is one of them. For each $i$ choose a formula $\psi_i(y_i)$ over $A$ that has $c_i$ among its finitely many solutions. If $\operatorname{cl} = \operatorname{dcl}$, let $k = 1$ and let $c_i$ be the only solution of $\psi_i$. Let $\delta(y)$ be an $\mathcal{L}$-formula that says that $\varphi(z, y)$ has exactly $k$ solutions $z$, and let $\chi(x)$ be the formula
   $$ \exists y_1 \cdots \exists y_m \, \bigl( \psi_1(y_1) \wedge \dots \wedge \psi_m(y_m) \wedge \delta(y) \wedge \varphi(x, y) \bigr) . $$
   It is a formula over $A$, and $b$ is a solution, with $y = c$. Only finitely many tuples $y$ satisfy all $\psi_i$, and each of them gives at most $k$ solutions $x$. So $\chi$ has finitely many solutions, and $b \in \operatorname{acl}(A)$. In the case of $\operatorname{dcl}$ the only possible $y$ is $c$, and $b$ is the only solution. The other inclusion is rule 1.

5. There are at most $\lvert A \rvert + \lvert \mathcal{L} \rvert$ formulas over $A$. Of the sets that they define, take the finite ones. The union of all these finite sets has at most $(\lvert A \rvert + \lvert \mathcal{L} \rvert) \cdot \aleph_0 = \lvert A \rvert + \lvert \mathcal{L} \rvert$ elements.
:::

::: lean prop:mstr-closure-rules
:::

In the proof of rule 4 the part $\delta(y)$ is necessary. For another tuple $y$ in place of $c$, the formula $\varphi(x, y)$ could have infinitely many solutions.

Rule 3 is called *finite character*. It lets us compute closures with automorphisms: if an automorphism of $\mathfrak{M}$ fixes each element of $A$, it maps each set that is definable over $A$ onto itself (@thm:dfn-automorphism). For an infinite $A$ there can be too few such automorphisms, and then we go down to a finite part of $A$ first.

::: example ex:mstr-closure-geometry (Sets and vector spaces)
*An infinite set.* Here $\operatorname{acl}(A) = \operatorname{dcl}(A) = A$ for each $A$. Let $b \notin A$ and let $A_0 \subseteq A$ be finite. For each $c \in M \setminus A_0$ the map that exchanges $b$ and $c$ is an automorphism that fixes $A_0$. So a set that is definable over $A_0$ and contains $b$ contains the whole infinite set $M \setminus A_0$. Hence $b \notin \operatorname{acl}(A_0)$. By finite character $b \notin \operatorname{acl}(A)$.

*An infinite vector space $V$ over a field $K$.* Here $\operatorname{acl}(A) = \operatorname{dcl}(A) = \operatorname{span}(A)$. A linear combination of elements of $A$ is the value of a term, so $\operatorname{span}(A) \subseteq \operatorname{dcl}(A)$. Let $b \notin \operatorname{span}(A)$, let $A_0 \subseteq A$ be finite and $W = \operatorname{span}(A_0)$. Let $v \in V \setminus W$. Extend a basis of $W$ and the vector $b$ to a basis of $V$, and extend the same basis of $W$ and $v$ to a basis of $V$. Since $W$ has finite dimension, equally many vectors were added in the two cases. So there is an automorphism of $V$ that fixes $W$ and maps $b$ to $v$. Thus a set that is definable over $A_0$ and contains $b$ contains $V \setminus W$. This set is infinite: if $K$ is infinite, it contains $\lambda b$ for all $\lambda \neq 0$, and if $K$ is finite, $W$ is finite and $V$ is infinite. So $b \notin \operatorname{acl}(A_0)$, and $b \notin \operatorname{acl}(A)$ by finite character.
:::

@fig:mstr-closure shows the closure of two points in three structures.

::: figure fig:mstr-closure {fig=f8-mstr-closure width=0.95}
The algebraic closure of the two filled points $a$ and $b$. Left: in an infinite set it has no other point. Middle: in a vector space over $\mathbb{F}_3$, for linearly independent $a$ and $b$, it is the plane of the 9 vectors $\lambda a + \mu b$. Right: in $(\mathbb{Z}, S)$ it is the whole chain. The first two structures are infinite, and only some points are drawn.
:::

## Larger models

New points of an elementary extension never enter the closure of an old set.

::: proposition prop:mstr-closure-extension (Closures in an elementary extension)
Let $\mathfrak{M} \preccurlyeq \mathfrak{N}$ and $A \subseteq M$. Then
$$ \operatorname{dcl}^{\mathfrak{N}}(A) = \operatorname{dcl}^{\mathfrak{M}}(A) \qquad \text{and} \qquad \operatorname{acl}^{\mathfrak{N}}(A) = \operatorname{acl}^{\mathfrak{M}}(A) . $$
In particular each elementary substructure of $\mathfrak{N}$ that contains $A$ contains $\operatorname{acl}^{\mathfrak{N}}(A)$.
:::

::: proof
Let $\varphi(x, a)$ be a formula over $A$, and let $k \in \mathbb{N}$. "The formula $\varphi(x, a)$ has exactly $k$ solutions" is a sentence with parameters in $M$, so it is true in $\mathfrak{M}$ if and only if it is true in $\mathfrak{N}$. Suppose that it is true. Each solution in $\mathfrak{M}$ is a solution in $\mathfrak{N}$, because $\mathfrak{M} \preccurlyeq \mathfrak{N}$. Both sets of solutions have $k$ elements, so they are equal. Hence the finite sets that are definable over $A$ are the same in $\mathfrak{M}$ and in $\mathfrak{N}$. The union of all of them is the algebraic closure, and the union of those with one element is the definable closure.
:::

::: lean prop:mstr-closure-extension
:::

So the real algebraic numbers are in each elementary substructure of the real field, which was @ex:mstr-countable-reals: they lie in $\operatorname{dcl}(\emptyset)$.

::: remark rem:mstr-extend-dcl (Partial maps and the definable closure)
A partial elementary map $f \colon A \to N$ from $\mathfrak{M}$ to $\mathfrak{N}$ extends in exactly one way to a partial elementary map $\operatorname{dcl}(A) \to N$. If $b$ is the only solution of $\varphi(x, a)$, then $\varphi(x, f(a))$ has exactly one solution in $\mathfrak{N}$, and $b$ must go there. This map is partial elementary: a formula $\theta(b, a')$ is true if and only if $\exists x \, (\varphi(x, a) \wedge \theta(x, a'))$ is true, and $f$ keeps this. Several elements $b$ are treated in the same way.
:::

::: check chk:mstr-closure
1. What is $\operatorname{dcl}(\{2\})$ in the field $(\mathbb{Q}, +, \cdot)$?
2. Find $\operatorname{acl}(\{0, 5\})$ in the order $(\mathbb{Z}, <)$.
3. An automorphism of an infinite set fixes all points except possibly $b$. What does it do with $b$? Why does the example not use such maps?
:::
