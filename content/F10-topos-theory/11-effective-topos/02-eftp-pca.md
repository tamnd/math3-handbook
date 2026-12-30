---
title: Partial combinatory algebras
---

A program takes an input and runs. It may stop with an output, or it may run forever. We model programs and their data by one set $\mathbb{A}$ with a partial operation, application. For $a, b \in \mathbb{A}$, the result $a \, b$ is the output of the program $a$ on the input $b$, if there is one.

## Expressions and their values

Let $\mathbb{A}$ be a set with a partial map $\mathbb{A} \times \mathbb{A} \to \mathbb{A}$, $(a, b) \mapsto a \, b$, defined on a subset of $\mathbb{A} \times \mathbb{A}$. *Expressions* over $\mathbb{A}$ are built from variables and elements of $\mathbb{A}$ by application. We write $e_1 e_2 e_3$ for $(e_1 e_2) e_3$. A closed expression, one with no variables, has a value or has none, by recursion. An element $a$ has the value $a$. The expression $e e'$ has a value when $e$ has a value $a$, $e'$ has a value $b$, and $a \, b$ is defined; its value is then $a \, b$.

We use three signs. We write $e \downarrow$ when $e$ has a value. We write $e \simeq e'$ when $e \downarrow$ holds exactly when $e' \downarrow$ holds, and the two values are equal when they exist. An equation $e = e'$ means that both sides have values and the values are equal. So an expression with no value is equal to nothing, but $e \simeq e$ holds for each $e$. If $e \simeq e_1$ and $e' \simeq e_1'$, then $e e' \simeq e_1 e_1'$, from the recursion.

::: definition def:eftp-pca (Partial combinatory algebra) {lean="none: this chapter has no Lean ties"}
A **partial combinatory algebra** is a set $\mathbb{A}$ with a partial application and two elements $\mathsf{k}, \mathsf{s} \in \mathbb{A}$ such that for all $a, b, c \in \mathbb{A}$:
$$ \mathsf{k} \, a \, b = a , \qquad \mathsf{s} \, a \, b \downarrow , \qquad \mathsf{s} \, a \, b \, c \simeq a \, c \, (b \, c) . $$
It is *nontrivial* if $\mathsf{k} \ne \mathsf{s}$. It is *total* if $a \, b$ is defined for all $a, b$.
:::

The first equation includes the claim $\mathsf{k} \, a \, b \downarrow$, so $\mathsf{k} \, a \downarrow$ as well. Put $\mathsf{i} = \mathsf{s} \, \mathsf{k} \, \mathsf{k}$. Then $\mathsf{i} \, a \simeq \mathsf{k} \, a \, (\mathsf{k} \, a) = a$ for each $a$. We define the *truth values* $\mathsf{tt} = \mathsf{k}$ and $\mathsf{ff} = \mathsf{k} \, \mathsf{i}$. Then $\mathsf{tt} \, a \, b = a$ and $\mathsf{ff} \, a \, b = \mathsf{i} \, b = b$.

::: lemma lem:eftp-nontrivial (Three forms of nontriviality) {lean="none: this chapter has no Lean ties"}
For a partial combinatory algebra $\mathbb{A}$ these conditions are equivalent.

1. $\mathsf{k} \ne \mathsf{s}$.
2. $\mathbb{A}$ has at least two elements.
3. $\mathsf{tt} \ne \mathsf{ff}$.
:::

::: proof
Condition 1 gives condition 2 at once. Assume condition 2, and assume $\mathsf{k} = \mathsf{k} \, \mathsf{i}$. Then for all $a, b$ we get $a = \mathsf{k} \, a \, b = \mathsf{k} \, \mathsf{i} \, a \, b = \mathsf{i} \, b = b$, against condition 2. So condition 3 holds.

Now assume condition 3, and assume $\mathsf{k} = \mathsf{s}$. For all $a, b, c$ the axioms give $a \, c = \mathsf{k} \, a \, b \, c = \mathsf{s} \, a \, b \, c \simeq a \, c \, (b \, c)$. Take $a = b = \mathsf{k}$. Then $\mathsf{k} \, c = \mathsf{k} \, c \, (\mathsf{k} \, c) = c$ for each $c$. So $a \, b = \mathsf{k} \, a \, b = a$ for all $a, b$, and then $b = \mathsf{i} \, b = \mathsf{i}$ for each $b$. So $\mathbb{A} = \{ \mathsf{i} \}$ and $\mathsf{tt} = \mathsf{ff}$, against condition 3. So condition 1 holds.
:::

## Abstraction

Let $x$ be a variable and $e$ an expression. We define an expression $\lambda^* x . \, e$ by recursion on $e$:

1. $\lambda^* x . \, x = \mathsf{s} \, \mathsf{k} \, \mathsf{k}$;
2. $\lambda^* x . \, c = \mathsf{k} \, c$, if $c$ is an element of $\mathbb{A}$ or a variable other than $x$;
3. $\lambda^* x . \, (e_1 e_2) = \mathsf{s} \, (\lambda^* x . \, e_1) \, (\lambda^* x . \, e_2)$.

For several variables, $\lambda^* x_1 \dots x_n . \, e$ is $\lambda^* x_1 . \, (\lambda^* x_2 \dots x_n . \, e)$. We write $e[a/x]$ for the result of putting $a$ in place of each $x$ in $e$. A short induction on $e$ shows that the variables of $\lambda^* x . \, e$ are those of $e$ other than $x$. It also shows, for a variable $y \ne x$ and an element $b$, that
$$ (\lambda^* x . \, e)[b/y] = \lambda^* x . \, (e[b/y]) \tag{1} $$
as expressions. In rule 2 with $c = y$, both sides of (1) are $\mathsf{k} \, b$.

::: proposition prop:eftp-combinatory-completeness (Combinatory completeness) {lean="none: this chapter has no Lean ties"}
Let $\mathbb{A}$ be a partial combinatory algebra, and let $e$ be an expression whose variables are among the distinct variables $x_1, \dots, x_n$, with $n \ge 1$. Then for all $a_1, \dots, a_n \in \mathbb{A}$:

1. $(\lambda^* x_1 \dots x_n . \, e) \, a_1 \dots a_j \downarrow$ for each $j < n$; for $j = 0$ this says that the abstraction itself has a value;
2. $(\lambda^* x_1 \dots x_n . \, e) \, a_1 \dots a_n \simeq e[a_1/x_1, \dots, a_n/x_n]$.
:::

::: proof
First let $n = 1$ and $x = x_1$, so $e$ has no variable but $x$, and let $a \in \mathbb{A}$. We prove by induction on $e$ that $\lambda^* x . \, e$ has a value $f$ with $f \, a \simeq e[a/x]$. If $e = x$, then $\mathsf{s} \, \mathsf{k} \, \mathsf{k} = \mathsf{i}$ has a value and $\mathsf{i} \, a = a$. If $e$ is an element $c$, then $\mathsf{k} \, c$ has a value and $\mathsf{k} \, c \, a = c$. If $e = e_1 e_2$, the induction gives values $f_1, f_2$ of $\lambda^* x . \, e_i$ with $f_i \, a \simeq e_i[a/x]$. The axiom gives $\mathsf{s} \, f_1 \, f_2 \downarrow$, and
$$ \mathsf{s} \, f_1 \, f_2 \, a \simeq f_1 \, a \, (f_2 \, a) \simeq e_1[a/x] \, e_2[a/x] , $$
which is the expression $e[a/x]$.

For $n > 1$, put $g = \lambda^* x_2 \dots x_n . \, e$. Its only variable is $x_1$, so by the case $n = 1$ the expression $\lambda^* x_1 . \, g$ has a value, and its application to $a_1$ is $\simeq g[a_1/x_1]$. By (1), $g[a_1/x_1] = \lambda^* x_2 \dots x_n . \, (e[a_1/x_1])$, which has $n - 1$ variables. The induction on $n$ gives both claims.
:::

This property is called **combinatory completeness**. We never use rule 2 for a composite expression without $x$. The reason is partiality. Let $\omega = \mathsf{s} \, \mathsf{i} \, \mathsf{i}$, so that $\omega \, a \simeq a \, a$. In some algebras $\omega \, \omega$ has no value. Then $\mathsf{k} \, (\omega \, \omega)$ has no value, while our $\lambda^* x . \, (\omega \, \omega) = \mathsf{s} \, (\mathsf{k} \, \omega) \, (\mathsf{k} \, \omega)$ has one. For the same reason, (1) and the proposition hold for elements $b$ and $a_i$, not for expressions. For instance, $(\lambda^* x . \, \mathsf{k}) \, (\omega \, \omega)$ has no value, but $\mathsf{k}[\omega \omega / x] = \mathsf{k}$ has one. So we put only elements in place of variables.

The package `examples/F10/realizers` computes with the terms built from $\mathsf{k}$ and $\mathsf{s}$, by the steps $\mathsf{k} \, a \, b \to a$ and $\mathsf{s} \, a \, b \, c \to a \, c \, (b \, c)$. It reduces in normal order, which finds the normal form of a term when there is one. By the Church-Rosser theorem a term has at most one normal form [@barendregt1984]. So the package computes in the algebra of the closed terms up to the equality that the steps generate. There application is total, and $\mathsf{k} \ne \mathsf{s}$. The normal forms by themselves are not a partial combinatory algebra: for some $a, b, c$ the term $\mathsf{s} \, a \, b \, c$ has a normal form and $a \, c$ has none. The package reports no value for $\omega \, \omega$, which has no normal form. The function `Abstract` follows the three rules; a closed term in normal form counts as an element.

```go file=examples/F10/realizers/realizers.go region=abstract
// Abstract returns <x>e by the three rules of the text: <x>x = s k k,
// <x>c = k c for a variable c other than x or an element c, and
// <x>(e e') = s (<x>e) (<x>e'). An element is a term without variables in
// normal form. It never uses k e for another e without x: that e may have
// no value.
func Abstract(x string, e *Term) *Term {
    switch {
    case e.Atom == x:
        return Ap(S, K, K)
    case e.Atom != "" || IsElement(e):
        return Ap(K, e)
    }
    return Ap(S, Abstract(x, e.L), Abstract(x, e.R))
}

// IsElement reports whether t has no variables and is in normal form.
func IsElement(t *Term) bool {
    if !closed(t) {
        return false
    }
    _, step := Step(t)
    return !step
}

func closed(t *Term) bool {
    if t.Atom != "" {
        return t.Atom == "k" || t.Atom == "s"
    }
    return closed(t.L) && closed(t.R)
}

// Lam abstracts the variables from the last to the first, so that
// Lam(e, "x", "y") is <x>(<y>e).
func Lam(e *Term, xs ...string) *Term {
    for i := len(xs) - 1; i >= 0; i-- {
        e = Abstract(xs[i], e)
    }
    return e
}
```

@fig:eftp-reduction shows two computations with the rules. The term $\mathsf{s} \, (\mathsf{k} \, f) \, (\mathsf{s} \, \mathsf{k} \, \mathsf{k})$ is $\lambda^* x . \, f x$, and applied to $x$ it reduces to $f x$.

::: figure fig:eftp-reduction {fig=f10-eftp-reduction width=0.85}
Two reductions by the rules of $\mathsf{k}$ and $\mathsf{s}$, each arrow marked with its rule. Left: $\mathsf{s} \, \mathsf{k} \, \mathsf{k} \, a$ reduces to $a$. Right: $(\lambda^* x . \, f x) \, x$, written with $\mathsf{k}$ and $\mathsf{s}$, reduces to $f x$ in four steps. The program reduces both terms in normal order and checks the results.
:::

## Programs

With abstraction we can write programs as in a programming language. Put
$$ \begin{aligned} \mathsf{p} &= \lambda^* x \, y \, z . \, z \, x \, y , & \mathsf{p}_0 &= \lambda^* u . \, u \, \mathsf{k} , & \mathsf{p}_1 &= \lambda^* u . \, u \, \mathsf{ff} , \\ \overline{0} &= \mathsf{i} , & \overline{n + 1} &= \mathsf{p} \, \mathsf{ff} \, \overline{n} , & \operatorname{succ} &= \lambda^* x . \, \mathsf{p} \, \mathsf{ff} \, x . \end{aligned} $$
The elements $\overline{n}$ are the *numerals*. For closed expressions $e_1, e_2$, put $\operatorname{case}(b, e_1, e_2) = b \, (\lambda^* d . \, e_1) \, (\lambda^* d . \, e_2) \, \mathsf{k}$, with a variable $d$ that occurs in neither. Finally put
$$ \begin{aligned} \mathsf{w} &= \lambda^* x \, f \, a . \, f \, (x \, x \, f) \, a , \qquad \mathsf{z} = \mathsf{w} \, \mathsf{w} , \\ \mathsf{r} &= \mathsf{z} \, \bigl( \lambda^* h \, a \, f \, n . \, \operatorname{case}(\mathsf{p}_0 \, n, \ a, \ f \, (\mathsf{p}_1 n) \, (h \, a \, f \, (\mathsf{p}_1 n))) \bigr) . \end{aligned} $$
Here $\operatorname{case}$ is applied to expressions with variables; the abstraction over $d$ is done first.

::: proposition prop:eftp-programs (Pairs, cases, numbers and recursion) {lean="none: this chapter has no Lean ties"}
In a partial combinatory algebra, for all $a, b, f \in \mathbb{A}$, all closed $e_1, e_2$ and all $n \in \mathbb{N}$:

1. $\mathsf{p} \, a \, b \downarrow$, $\ \mathsf{p}_0 (\mathsf{p} \, a \, b) = a$ and $\mathsf{p}_1 (\mathsf{p} \, a \, b) = b$;
2. $\operatorname{case}(\mathsf{tt}, e_1, e_2) \simeq e_1$ and $\operatorname{case}(\mathsf{ff}, e_1, e_2) \simeq e_2$;
3. $\operatorname{succ} \overline{n} = \overline{n + 1}$, $\ \mathsf{p}_0 \overline{0} = \mathsf{tt}$, $\ \mathsf{p}_0 \overline{n + 1} = \mathsf{ff}$ and $\mathsf{p}_1 \overline{n + 1} = \overline{n}$;
4. $\mathsf{z} \, f \downarrow$ and $\mathsf{z} \, f \, a \simeq f \, (\mathsf{z} \, f) \, a$;
5. $\mathsf{r} \, a \, f \downarrow$, $\ \mathsf{r} \, a \, f \, \overline{0} = a$ and $\mathsf{r} \, a \, f \, \overline{n + 1} \simeq f \, \overline{n} \, (\mathsf{r} \, a \, f \, \overline{n})$. If $f \, \overline{m} \, c \downarrow$ for all $m$ and $c$, then $\mathsf{r} \, a \, f \, \overline{n} \downarrow$ for each $n$.
:::

::: proof
We use @prop:eftp-combinatory-completeness throughout. Part 1: $\mathsf{p} \, a \, b$ has a value, and $\mathsf{p}_0 (\mathsf{p} \, a \, b) \simeq \mathsf{p} \, a \, b \, \mathsf{k} \simeq \mathsf{k} \, a \, b = a$. Also $\mathsf{p}_1 (\mathsf{p} \, a \, b) \simeq \mathsf{ff} \, a \, b = b$. Part 2: the two abstractions have values $g_1, g_2$, and $g_i \, \mathsf{k} \simeq e_i$. So $\mathsf{tt} \, g_1 \, g_2 \, \mathsf{k} \simeq g_1 \, \mathsf{k} \simeq e_1$ and $\mathsf{ff} \, g_1 \, g_2 \, \mathsf{k} \simeq g_2 \, \mathsf{k} \simeq e_2$. Part 3: $\mathsf{p}_0 \overline{0} = \mathsf{i} \, \mathsf{k} = \mathsf{k}$, and part 1 gives the rest.

Part 4: $\mathsf{w}$ has three variables, so $\mathsf{w} \, \mathsf{w} \downarrow$ and $\mathsf{w} \, \mathsf{w} \, f \downarrow$. Then $\mathsf{z} \, f \, a \simeq \mathsf{w} \, \mathsf{w} \, f \, a \simeq f \, (\mathsf{w} \, \mathsf{w} \, f) \, a \simeq f \, (\mathsf{z} \, f) \, a$.

Part 5: let $g$ be the element inside $\mathsf{r} = \mathsf{z} \, g$. By part 4, $\mathsf{r} \downarrow$ and $\mathsf{r} \, a \simeq g \, \mathsf{r} \, a$, which has a value since $g$ has four variables. So $\mathsf{r} \, a \, f \simeq g \, \mathsf{r} \, a \, f \downarrow$, and by (1)
$$ \mathsf{r} \, a \, f \, \overline{n} \simeq \operatorname{case}\bigl( \mathsf{p}_0 \overline{n}, \ a, \ f \, (\mathsf{p}_1 \overline{n}) \, (\mathsf{r} \, a \, f \, (\mathsf{p}_1 \overline{n})) \bigr) . $$
By parts 2 and 3 this is $a$ for $n = 0$ and $\simeq f \, \overline{m} \, (\mathsf{r} \, a \, f \, \overline{m})$ for $n = m + 1$. The last claim follows by induction on $n$.
:::

The case construction is lazy: the branch that is not chosen is never computed, because $\lambda^* d$ puts it under an abstraction, which always has a value. The fixed point $\mathsf{z}$ has the same care. The classical fixed point equation $\mathsf{z} \, f = f \, (\mathsf{z} \, f)$ would ask $f \, (\mathsf{z} \, f) \downarrow$; part 4 asks only for the equation after one more argument.

::: example ex:eftp-swap (Swap from k and s)
Let $\mathsf{sw} = \lambda^* u . \, \mathsf{p} \, (\mathsf{p}_1 u) \, (\mathsf{p}_0 u)$. The rules give
$$ \mathsf{sw} = \mathsf{s} \, \bigl( \mathsf{s} \, (\mathsf{k} \, \mathsf{p}) \, (\mathsf{s} \, (\mathsf{k} \, \mathsf{p}_1) \, \mathsf{i}) \bigr) \, \bigl( \mathsf{s} \, (\mathsf{k} \, \mathsf{p}_0) \, \mathsf{i} \bigr) . $$
For an element $c$, the axiom of $\mathsf{s}$ gives $\mathsf{s} \, (\mathsf{k} \, \mathsf{p}_0) \, \mathsf{i} \, c \simeq \mathsf{k} \, \mathsf{p}_0 \, c \, (\mathsf{i} \, c) \simeq \mathsf{p}_0 \, c$, and in the same way the first part applied to $c$ is $\simeq \mathsf{p} \, (\mathsf{p}_1 c)$. So $\mathsf{sw} \, c \simeq \mathsf{p} \, (\mathsf{p}_1 c) \, (\mathsf{p}_0 c)$, and $\mathsf{sw} \, (\mathsf{p} \, a \, b) = \mathsf{p} \, b \, a$ by part 1. The test `TestPairsCaseNumerals` of the package checks this.
:::

::: check chk:eftp-pca
Compute $\lambda^* x . \, x \, x$ and $\lambda^* x \, y . \, x$ with the three rules. Is $\lambda^* x \, y . \, x$ equal to $\mathsf{k}$ as a term? Do the two elements give the same results when applied to two arguments?
:::
