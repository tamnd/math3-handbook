---
title: "Fixed points and recursion"
---

A recursive definition names the function it defines on the right, and a λ-term has no names. The way out is to read the definition as an equation: the factorial is a fixed point of the map that sends $f$ to $\lambda n.\, \text{if } n = 0 \text{ then } 1 \text{ else } n \cdot f(n - 1)$.

::: theorem thm:lcalc-fixed-point (Fixed point theorem)
For every term $F$ there is a term $X$ with $F X =_\beta X$. One such $X$ is $\mathsf{Y} F$, where
$$ \mathsf{Y} = \lambda f.\, (\lambda x.\, f (x x))(\lambda x.\, f (x x)). $$ {#eq:lcalc-y}
:::

::: proof
Let $W = \lambda x.\, F (x x)$. Then $\mathsf{Y} F \to_\beta W W \to_\beta F (W W)$, and $F (\mathsf{Y} F) \to_\beta F (W W)$. So $\mathsf{Y} F$ and $F (\mathsf{Y} F)$ have the common reduct $F (W W)$, and $F (\mathsf{Y} F) =_\beta \mathsf{Y} F$.
:::

The term $W W$ is $\Omega$ with an $F$ put in: each copy leaves one more $F$ in front. A closed term $Z$ with $Z F =_\beta F (Z F)$ for every $F$ is a **fixed point combinator**. $\mathsf{Y}$ is Curry's.

::: proposition prop:lcalc-y-combinator (Two fixed point combinators)
1. $\mathsf{Y}$ is a fixed point combinator, but $\mathsf{Y} g$ does not reduce to $g (\mathsf{Y} g)$ for a variable $g$.
2. Turing's term $\Theta = A A$, where $A = \lambda x f.\, f (x x f)$, is a fixed point combinator with $\Theta F \twoheadrightarrow_\beta F (\Theta F)$, in $2$ steps.
:::

::: proof
1. Let $V = \lambda x.\, f (x x)$, so that $\mathsf{Y} = \lambda f.\, V V$, and let $W = V[g/f]$. By induction on the length of a reduction, every reduct of $\mathsf{Y} g$ is $(\lambda f.\, f^k (V V))\, g$ or $g^k (W W)$ for some $k \ge 0$. None of these is $g (\mathsf{Y} g)$.
2. $\Theta F = A A F \to_\beta (\lambda f.\, f (A A f)) F \to_\beta F (A A F) = F (\Theta F)$.
:::

@fig:lcalc-y draws both. With $\Theta$ the unfolding is a reduction, which a program can follow; with $\mathsf{Y}$ the two sides only meet in a third term.

::: figure fig:lcalc-y {fig=f5-lcalc-y width=1.0}
Left: $\mathsf{Y} g$ and $g (\mathsf{Y} g)$ do not reduce to each other, but both reach $g (W W)$, with $W = \lambda x.\, g (x x)$: in $2$ steps and in $1$. Right: Turing's $\Theta g$ reaches $g (\Theta g)$ in $2$ steps, so the unfolding is a reduction.
:::

## Recursion

A recursive definition is now a fixed point. For the factorial, let
$$ \mathsf{F} = \lambda f n.\, \mathsf{if}\, (\mathsf{iszero}\, n)\, c_1\, (\mathsf{mult}\, n\, (f\, (\mathsf{pred}\, n))), \qquad \mathsf{fact} = \mathsf{Y}\, \mathsf{F}. $$ {#eq:lcalc-fact}
Then $\mathsf{fact} =_\beta \mathsf{F}\, \mathsf{fact}$, so $\mathsf{fact}\, c_0 =_\beta c_1$, and for $n \ge 1$
$$ \mathsf{fact}\, c_n =_\beta \mathsf{if}\, (\mathsf{iszero}\, c_n)\, c_1\, (\mathsf{mult}\, c_n\, (\mathsf{fact}\, (\mathsf{pred}\, c_n))) =_\beta \mathsf{mult}\, c_n\, (\mathsf{fact}\, c_{n - 1}). $$
By induction on $n$, $\mathsf{fact}\, c_n =_\beta c_{n!}$, and by @thm:lcalc-unique-normal-form, $\mathsf{fact}\, c_n \twoheadrightarrow_\beta c_{n!}$. @fig:lcalc-factorial counts the steps.

The Ackermann-Péter function (@def:prec-ackermann) even has a term with no fixed point: $\mathsf{ack} = \lambda m.\, m\, (\lambda f n.\, n f (f c_1))\, \mathsf{succ}$ iterates the iteration (@exr:lcalc-ackermann).

::: figure fig:lcalc-factorial {fig=f5-lcalc-factorial width=1.0}
The normal-order steps from $\mathsf{fact}\, c_n$ to $c_{n!}$, on a logarithmic scale, for $n \le 6$, from $12$ to $666\,652$. The dashed line is $n!$: the steps grow a little faster, since $c_{n!}$ writes out $n!$ applications of $f$.
:::

Normal order is needed here: applicative order unfolds $W W \to_\beta \mathsf{F} (W W)$ for ever. Languages that evaluate arguments first wrap the recursive call in a $\lambda$.

::: check chk:lcalc-fixed-points
1. Find a term $X$ with $X =_\beta X\, a$, using $\Theta$.
2. Why is $\mathsf{Y}\, \mathsf{I}$, with $\mathsf{I} = \lambda x.\, x$, a term with no normal form?
:::
