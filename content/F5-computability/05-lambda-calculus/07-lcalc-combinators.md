---
title: "Combinators"
---

Bound variables are the hardest part of the calculus: renaming, capture and substitution under a $\lambda$. Schönfinkel showed in 1924 that they can be removed. Every function that a λ-term defines can be built from two fixed terms by application.

A **combinator** is a closed λ-term. Three of them have names:
$$ \mathsf{I} = \lambda x.\, x, \qquad \mathsf{K} = \lambda x y.\, x, \qquad \mathsf{S} = \lambda x y z.\, x z (y z). $$ {#eq:lcalc-ski}
$\mathsf{K}$ makes constant functions, and $\mathsf{S}$ applies two functions to the same argument and the first result to the second. Then $\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, x \twoheadrightarrow_\beta \mathsf{K} x (\mathsf{K} x) \twoheadrightarrow_\beta x$, so $\mathsf{I}$ is not needed. Note that $\mathsf{K}$ is the truth value $\mathsf{true}$ of @sec:lcalc-numerals.

*Combinatory logic* is the calculus whose terms are built from $\mathsf{S}$, $\mathsf{K}$ and variables by application, with no $\lambda$, and whose only steps are
$$ \mathsf{K}\, a\, b \to a, \qquad \mathsf{S}\, a\, b\, c \to a c (b c), $$ {#eq:lcalc-weak}
applied anywhere in a term. This is weak reduction. It needs no substitution and no renaming: a step rearranges the parts $a$, $b$, $c$ and copies $c$. A term of combinatory logic is a λ-term once $\mathsf{S}$ and $\mathsf{K}$ are read as @eq:lcalc-ski, and each weak step is then two or three β-steps.

::: theorem thm:lcalc-bracket (Bracket abstraction)
For a term $c$ of combinatory logic and a variable $x$, define $[x]\, c$ by
$$ [x]\, x = \mathsf{S}\, \mathsf{K}\, \mathsf{K}, \qquad [x]\, c = \mathsf{K}\, c \ \text{ if } x \text{ does not occur in } c, \qquad [x]\, (c\, d) = \mathsf{S}\, ([x]\, c)\, ([x]\, d) \ \text{ otherwise}. $$
Then $x$ does not occur in $[x]\, c$, and $([x]\, c)\, a$ reduces by weak steps to $c[a/x]$ for every term $a$.
:::

::: proof
By induction on $c$. For $c = x$: $\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, a \to \mathsf{K}\, a\, (\mathsf{K}\, a) \to a$. If $x$ does not occur in $c$: $\mathsf{K}\, c\, a \to c = c[a/x]$. For $c\, d$ containing $x$: $\mathsf{S}\, ([x]\, c)\, ([x]\, d)\, a \to ([x]\, c)\, a\, (([x]\, d)\, a)$, which reduces to $c[a/x]\, d[a/x] = (c\, d)[a/x]$ by the induction hypothesis. In each case no $x$ is left, since the rules only remove it.
:::

So $[x]$ does the work of $\lambda x$. A λ-term $M$ is translated into combinatory logic from the inside out: a variable stays, an application translates its parts, and $\lambda x.\, N$ becomes $[x]$ of the translation of $N$. A closed term becomes a term of $\mathsf{S}$ and $\mathsf{K}$ with no variables. Read as a λ-term, the translation is β-equal to $M$ (@exr:lcalc-bracket-beta). So every λ-definable function is defined by a term built from $\mathsf{S}$ and $\mathsf{K}$ by application: two combinators suffice for all computation.

::: algorithm alg:lcalc-ski (Translate into combinators)
Input: a λ-term $M$. Output: a term of combinatory logic with the same free variables.

1. if $M$ is a variable, return it
2. if $M = P N$, return the translation of $P$ applied to the translation of $N$
3. if $M = \lambda x.\, N$, translate $N$ to $c$, and return $[x]\, c$ by the three rules of @thm:lcalc-bracket, tried in order
:::

```go file=examples/F5/lambda/ski.go region=ski
// Bracket returns [x] c, a term with no x such that ([x] c) a reduces to
// c with a for x (thm:lcalc-bracket): [x] x = S K K, [x] c = K c when x
// does not occur in c, and [x] (c d) = S ([x] c) ([x] d).
func Bracket(x string, c *CL) *CL {
    switch {
    case c.Op == 'v' && c.Name == x:
        return CApp(CS, CK, CK)
    case !c.occurs(x):
        return CApp(CK, c)
    }
    return CApp(CS, Bracket(x, c.F), Bracket(x, c.A))
}
```

The translation is short to write and long to run. $\mathsf{K}$ itself becomes $\mathsf{S}\, (\mathsf{K}\, \mathsf{K})\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K})$, with $6$ letters, $c_0$ becomes $\mathsf{K}\, (\mathsf{S}\, \mathsf{K}\, \mathsf{K})$, with $4$, $c_1$ has $14$ letters, $c_2$ has $24$, $\mathsf{S}$ has $39$ and $\mathsf{succ}$ has $45$. The translation of $c_2$ applied to $f$ and $x$ takes $21$ weak steps to $f (f x)$, where the λ-term takes $2$. @fig:lcalc-ski draws it. A fourth rule, $[x]\, (c\, x) = c$ when $x$ does not occur in $c$, shortens the output, and the translation of $\mathsf{K}$ becomes $\mathsf{K}$.

::: figure fig:lcalc-ski {fig=f5-lcalc-ski width=1.0}
Left: $\mathsf{S}\, \mathsf{K}\, \mathsf{K}\, x$ reaches $x$ in $2$ weak steps. Right: the tree of the translation of $c_2 = \lambda f x.\, f (f x)$ into $\mathsf{S}$ and $\mathsf{K}$, with $24$ leaves. Applied to $f$ and $x$ it reaches $f (f x)$ in $21$ weak steps.
:::

Weak reduction is not β-reduction. It does not reduce inside a bracket: $\mathsf{S}\, \mathsf{K}$ is in weak normal form, but as a λ-term it reduces to $\lambda y z.\, z$. The two calculi agree on the functions they define on numerals, and differ in the equations between terms. Combinatory logic is the base of the machines that run some functional languages, which compile programs to combinators and reduce graphs of $\mathsf{S}$ and $\mathsf{K}$.

::: check chk:lcalc-combinators
1. Compute $[x]\, (y\, x)$ and $[x]\, (x\, y)$, and check each on an argument $a$.
2. Reduce $\mathsf{S}\, (\mathsf{K}\, a)\, (\mathsf{K}\, b)\, c$ by weak steps.
3. Why is the translation of a closed term free of variables?
:::
