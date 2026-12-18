---
title: "λ-definable functions"
---

Church proposed in 1936 that the functions computable by an effective method are the functions that λ-terms compute on numerals. This section makes the claim exact and proves that these functions are the partial recursive functions of Chapter 4. For a tuple $n = (n_1, \dots, n_k)$ we write $F c_n$ for $F c_{n_1} \cdots c_{n_k}$.

::: definition def:lcalc-definable (λ-definable function)
A partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ is **λ-definable** when there is a closed term $F$ such that for every $n \in \mathbb{N}^k$:

1. if $f(n) = m$, then $F c_n =_\beta c_m$;
2. if $f(n)$ is undefined, then $F c_n$ has no β-normal form.
:::

By @thm:lcalc-unique-normal-form, the first condition gives $F c_n \twoheadrightarrow_\beta c_m$, and by @thm:lcalc-standardization normal order finds $c_m$. So the reduction of $F c_n$ in normal order is the computation of $f(n)$: it ends with $c_m$ when $f(n) = m$, and it runs for ever when $f(n)$ is undefined, as a register program does. The terms of @sec:lcalc-numerals show that $\mathsf{succ}$, addition, multiplication, the predecessor and the factorial are λ-definable.

::: proposition prop:lcalc-recursive-definable (Recursive functions are λ-definable)
Every partial recursive function is λ-definable.
:::

::: proof
*Step 1: the primitive recursive functions.* We prove, by induction on @def:prec-primitive-recursive, that each primitive recursive $f$ has a closed term $F$ with $F c_n =_\beta c_{f(n)}$ for all $n$. The zero function is $\lambda x.\, c_0$, the successor is $\mathsf{succ}$, and $\operatorname{proj}^k_i$ is $\lambda x_1 \cdots x_k.\, x_i$. For a composition $g \circ (f_1, \dots, f_l)$, take $\lambda x.\, G (F_1 x) \cdots (F_l x)$, with $x$ standing for $x_1, \dots, x_k$. For $h$ given by $h(x, 0) = f(x)$ and $h(x, y + 1) = g(x, y, h(x, y))$, iterate on pairs, as for the predecessor:
$$ H = \lambda x y.\, \mathsf{snd}\, \bigl( y\, (\lambda p.\, \mathsf{pair}\, (\mathsf{succ}\, (\mathsf{fst}\, p))\, (G x (\mathsf{fst}\, p) (\mathsf{snd}\, p)))\, (\mathsf{pair}\, c_0 (F x)) \bigr). $$
By induction on $y$, the iteration applied $y$ times is β-equal to $\mathsf{pair}\, c_y\, c_{h(x, y)}$, so $H c_x c_y =_\beta c_{h(x, y)}$.

*Step 2: one search.* Let $f$ be partial recursive. By @prop:murec-one-mu there are primitive recursive $g$ and $u$ with $f(x) \simeq u(\mu s \, [\, g(x, s) = 0 \,])$. Let $G$ and $U$ be terms for them from step 1, and let
$$ Q_x = \lambda h s.\, \mathsf{if}\, (\mathsf{iszero}\, (G x s))\, (U s)\, (h\, (\mathsf{succ}\, s)), \qquad F = \lambda x.\, \Theta\, Q_x\, c_0, $$ {#eq:lcalc-search}
with $\Theta$ of @prop:lcalc-y-combinator. By @prop:lcalc-y-combinator, $\Theta Q_x S =_\beta \mathsf{if}\, (\mathsf{iszero}\, (G x S))\, (U S)\, (\Theta Q_x (\mathsf{succ}\, S))$. If $s_0$ is the least $s$ with $g(x, s) = 0$, then by induction on $s \le s_0$, $F c_x =_\beta \Theta Q_x c_s$, and so $F c_x =_\beta U c_{s_0} =_\beta c_{f(x)}$.

If there is no such $s$, take the normal-order reduction of $F c_x$. In outline: normal order reduces the head of a term first. From $\Theta Q_x S$, with $S =_\beta c_s$, it unfolds $\Theta$ and $\mathsf{if}$, and then reduces the test $G x S$ at the head, until it is an abstraction. By @thm:lcalc-standardization this happens, since $G x S$ has the normal form $c_{g(x, s)}$, and $g(x, s) \ne 0$. So the test selects its second branch, and normal order comes to $\Theta Q_x S'$ with $S' = \mathsf{succ}\, S =_\beta c_{s + 1}$. So the normal-order reduction never ends, and by @thm:lcalc-standardization $F c_x$ has no normal form.
:::

The term of @eq:lcalc-search is a search loop, written as recursion: try $s$, and if the test fails, call yourself on $s + 1$. It is the minimization of Chapter 4, and as there, one search is enough.

::: theorem thm:lcalc-equivalence (λ-definable equals partial recursive)
A partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ is λ-definable if and only if it is partial recursive. So the λ-definable functions are the computable functions of Chapter 1.
:::

::: proof
One direction is @prop:lcalc-recursive-definable. For the other, let $F$ define $f$. Code terms in de Bruijn form by numbers with the sequence code of @prop:prec-coding: an index $i$ by $\operatorname{code}(0, i)$, an abstraction by $\operatorname{code}(1, \ulcorner M \urcorner)$, and an application by $\operatorname{code}(2, \ulcorner M \urcorner, \ulcorner N \urcorner)$. The parts of a term have smaller codes than the term. So the functions on codes that @alg:lcalc-reduce uses are primitive recursive, by course-of-values recursion (@prop:prec-course-of-values): the shift and the substitution of `inst`, the normal-order step, the test for a normal form, and the map from $n$ to $\ulcorner c_n \urcorner$. The proof is a longer version of @thm:murec-step-primitive, and we leave out the details.

Let $r(n, s)$ be the code of the term reached from $F c_n$ after $s$ normal-order steps, or of the normal form if it comes sooner. It is primitive recursive, by primitive recursion on $s$. Let $\operatorname{val}(z)$ be the number $m$ when $z = \ulcorner c_m \urcorner$, found by a bounded search, and $0$ otherwise. Then
$$ f(n) \simeq \operatorname{val}\bigl( r(n, \mu s \, [\, r(n, s) \text{ is in normal form} \,]) \bigr). $$
If $f(n) = m$, normal order reaches $c_m$, and the search stops there. If $f(n)$ is undefined, $F c_n$ has no normal form, and the search never stops. By @thm:murec-equivalence these functions are the computable ones.
:::

The theorem completes @fig:lcalc-opening. Church and Kleene proved it in 1936, and Turing proved in 1937 that the λ-definable functions are the functions computed by his machines [@kleene1936a; @turing1937a]. Three models that came from different questions gave the same class, which is the evidence for the Church-Turing thesis that Chapter 4 describes.

The proof also gives a universal term. The step and the test of the proof are λ-definable, so there is a term $E$ with $E\, c_{\ulcorner M \urcorner} =_\beta c_{\ulcorner N \urcorner}$ when $M$ has the normal form $N$: an interpreter of the calculus, written in the calculus. Chapter 6 builds the universal program in the same way.

::: check chk:lcalc-equivalence
1. Give a closed term that λ-defines the empty function of one argument.
2. Why does @def:lcalc-definable ask for no normal form where $f$ is undefined, and not merely for no numeral?
3. Write the term $H$ of step 1 for $h(x, 0) = x$ and $h(x, y + 1) = h(x, y) + 1$, and say which function it defines.
:::
