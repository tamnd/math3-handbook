---
title: "All operations that a few define"
---

In this chapter an *operation* of arity $n \geq 1$ on a set $A$ is a map $A^n \to A$. On $\{0, 1\}$ the operations are the Boolean functions of F2. We start from a few of them and ask which other operations they define.

## Conjunction and negation

F2 proves that $\{\neg, \wedge, \vee\}$ is functionally complete (@thm:bool-functional-completeness). So each Boolean function is a composition of these three operations and of variables. Since $x \vee y = \neg(\neg x \wedge \neg y)$, the two operations $\wedge$ and $\neg$ already define $\vee$. So $\wedge$ and $\neg$ define every operation on $\{0, 1\}$. For example, $x \wedge \neg x$ is the constant $0$ in one variable.

## Conjunction and disjunction

Now take only $\wedge$ and $\vee$. Order $\{0, 1\}^n$ coordinatewise: $a \leq b$ when $a_i \leq b_i$ for each $i$. An operation $f$ is *monotone* when $a \leq b$ gives $f(a) \leq f(b)$. Each variable is monotone, and the meet and the join of two monotone operations are monotone. So each operation that $\wedge$ and $\vee$ define is monotone. It also sends $(0, \dots, 0)$ to $0$ and $(1, \dots, 1)$ to $1$, since $0 \wedge 0 = 0 \vee 0 = 0$ and $1 \wedge 1 = 1 \vee 1 = 1$.

@exr:jns-lattice-two-clone proves the converse. So $\wedge$ and $\vee$ define exactly the [[monotone-boolean-function|monotone Boolean functions]] $f$ with $f(0, \dots, 0) = 0$ and $f(1, \dots, 1) = 1$.

## Conjunction by itself

With $\wedge$ by itself we get the operations $x_{i_1} \wedge \dots \wedge x_{i_r}$. In $n$ variables there are exactly $2^n - 1$ of them, one for each nonempty set of variables. @ex:cln-and proves this.

## Three variables

@fig:cln-opening compares the three sets in three variables. Conjunction by itself defines $7$ ternary operations. With disjunction it defines $18$, by @exr:jns-lattice-two-clone (3). With negation it defines all $2^{2^3} = 256$.

## What the three sets share

Each of the three sets contains the variables. In a function of $x_1, \dots, x_n$, the variable $x_i$ is the operation $(a_1, \dots, a_n) \mapsto a_i$, a projection. Each set is also closed under composition: we may put operations of the set into the places of an operation of the set. @sec:cln-clones calls the sets with these two properties clones.

The three sets share two more things. First, relations describe them. The monotone operations are those that preserve the order $\leq$, in a sense that @sec:cln-polymorphisms makes exact. Second, each set is the set of the term operations of an algebra: of $(\{0, 1\}, \wedge)$, of the lattice $\mathbf{2}$, and of $(\{0, 1\}, \wedge, \neg)$. So the chapter looks at clones from three sides: generators, relations and identities.

::: check chk:cln-opening

1. Is $x \oplus y$ monotone? Can $\wedge$ and $\vee$ define it?
2. List the seven ternary operations that $\wedge$ defines.
:::
