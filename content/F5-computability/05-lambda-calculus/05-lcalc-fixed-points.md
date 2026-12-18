---
title: "Fixed points and recursion"
---

A recursive definition such as $n! = \text{if } n = 0 \text{ then } 1 \text{ else } n \cdot (n - 1)!$ names the function it defines on the right. A λ-term has no names to refer to. The way out is to read the definition as an equation: the factorial is a fixed point of the map that sends a function $f$ to $\lambda n.\, \text{if } n = 0 \text{ then } 1 \text{ else } n \cdot f(n - 1)$. In the λ-calculus every term has a fixed point.

::: theorem thm:lcalc-fixed-point (Fixed point theorem)
For every term $F$ there is a term $X$ with $F X =_\beta X$. One such $X$ is $\mathsf{Y} F$, where
$$ \mathsf{Y} = \lambda f.\, (\lambda x.\, f (x x))(\lambda x.\, f (x x)). $$ {#eq:lcalc-y}
:::

::: proof
Let $W = \lambda x.\, F (x x)$. Then $\mathsf{Y} F \to_\beta W W \to_\beta F (W W)$, and $F (\mathsf{Y} F) \to_\beta F (W W)$. So $\mathsf{Y} F$ and $F (\mathsf{Y} F)$ have the common reduct $F (W W)$, and $F (\mathsf{Y} F) =_\beta \mathsf{Y} F$.
:::

The term $W W$ is $\Omega$ of @eq:lcalc-omega with an $F$ put in: each time it copies itself, it leaves one more $F$ in front. A closed term $Z$ with $Z F =_\beta F (Z F)$ for every $F$ is a **fixed point combinator**, and $\mathsf{Y}$ is the best known one. It is due to Curry.

::: proposition prop:lcalc-y-combinator (Two fixed point combinators)
1. $\mathsf{Y}$ is a fixed point combinator, but $\mathsf{Y} g$ does not reduce to $g (\mathsf{Y} g)$ for a variable $g$.
2. Turing's term $\Theta = A A$, where $A = \lambda x f.\, f (x x f)$, is a fixed point combinator with $\Theta F \twoheadrightarrow_\beta F (\Theta F)$, in $2$ steps.
:::

::: proof
1. Let $V = \lambda x.\, f (x x)$, so that $\mathsf{Y} = \lambda f.\, V V$, and let $W = V[g/f]$. By induction on the length of a reduction, every reduct of $\mathsf{Y} g$ is $(\lambda f.\, f^k (V V))\, g$ or $g^k (W W)$ for some $k \ge 0$. None of these is $g (\mathsf{Y} g)$, since $W W \ne \mathsf{Y} g$.
2. $\Theta F = A A F \to_\beta (\lambda f.\, f (A A f)) F \to_\beta F (A A F) = F (\Theta F)$.
:::

@fig:lcalc-y draws both. The difference matters to a program that reduces terms: with $\Theta$ the unfolding $\Theta F \twoheadrightarrow_\beta F (\Theta F)$ is a reduction, which a program can follow, while with $\mathsf{Y}$ the two sides only meet in a third term.

::: figure fig:lcalc-y {fig=f5-lcalc-y width=1.0}
Left: $\mathsf{Y} g$ and $g (\mathsf{Y} g)$ do not reduce to each other, but both reach $g (W W)$, with $W = \lambda x.\, g (x x)$: in $2$ steps and in $1$. Right: Turing's $\Theta g$ reaches $g (\Theta g)$ in $2$ steps, so the unfolding is a reduction.
:::

## Recursion

A recursive definition is now a fixed point. For the factorial, let
$$ \mathsf{F} = \lambda f n.\, \mathsf{if}\, (\mathsf{iszero}\, n)\, c_1\, (\mathsf{mult}\, n\, (f\, (\mathsf{pred}\, n))), \qquad \mathsf{fact} = \mathsf{Y}\, \mathsf{F}. $$ {#eq:lcalc-fact}
Then $\mathsf{fact} =_\beta \mathsf{F}\, \mathsf{fact}$, so $\mathsf{fact}\, c_0 =_\beta c_1$, and for $n \ge 1$
$$ \mathsf{fact}\, c_n =_\beta \mathsf{if}\, (\mathsf{iszero}\, c_n)\, c_1\, (\mathsf{mult}\, c_n\, (\mathsf{fact}\, (\mathsf{pred}\, c_n))) =_\beta \mathsf{mult}\, c_n\, (\mathsf{fact}\, c_{n - 1}). $$
By induction on $n$, $\mathsf{fact}\, c_n =_\beta c_{n!}$, and by @thm:lcalc-unique-normal-form, $\mathsf{fact}\, c_n \twoheadrightarrow_\beta c_{n!}$.

The same scheme defines any function by recursion on numerals. The Ackermann-Péter function of Chapter 3 (@def:prec-ackermann), which is not primitive recursive, has a short term with no fixed point at all: $\mathsf{ack} = \lambda m.\, m\, (\lambda f n.\, n f (f c_1))\, \mathsf{succ}$ iterates the iteration (@exr:lcalc-ackermann). It reduces $\mathsf{ack}\, c_3 c_3$ to $c_{61}$ in $3\,795$ steps.

::: figure fig:lcalc-factorial {fig=f5-lcalc-factorial width=1.0}
The number of normal-order steps from $\mathsf{fact}\, c_n$ to $c_{n!}$, on a logarithmic scale, for $n = 0, \dots, 6$: $12$, $45$, $248$, $1\,525$, $10\,384$, $78\,831$ and $666\,652$. The dashed line is $n!$. The steps grow a little faster than $n!$, since the product of unary numerals writes out all $n!$ applications of $f$.
:::

Normal order is needed here. Applicative order reduces the argument of a function first, and in $\mathsf{Y}\, \mathsf{F} \to_\beta W W$ it contracts $W W \to_\beta \mathsf{F} (W W)$, then the inner $W W$, and so on for ever. Programming languages that evaluate arguments first use a variant of $\Theta$ with the recursive call wrapped in a $\lambda$, so that it is not reduced until it is applied.

::: check chk:lcalc-fixed-points
1. Find a term $X$ with $X =_\beta X\, a$, using $\Theta$.
2. Write the term $\mathsf{F}$ for the function $n \mapsto 2^n$ by recursion, and check $\mathsf{Y}\, \mathsf{F}\, c_1 =_\beta c_2$.
3. Why is $\mathsf{Y}\, \mathsf{I}$, with $\mathsf{I} = \lambda x.\, x$, a term with no normal form?
:::
