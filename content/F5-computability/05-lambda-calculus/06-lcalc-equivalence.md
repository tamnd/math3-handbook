---
title: "λ-definable functions"
---

This section proves that the functions that λ-terms compute on numerals are the partial recursive functions. For a tuple $n = (n_1, \dots, n_k)$ we write $F c_n$ for $F c_{n_1} \cdots c_{n_k}$.

::: definition def:lcalc-definable (λ-definable function)
A partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ is **λ-definable** when there is a closed term $F$ such that for every $n \in \mathbb{N}^k$:

1. if $f(n) = m$, then $F c_n =_\beta c_m$;
2. if $f(n)$ is undefined, then $F c_n$ has no β-normal form.
:::

::: lean def:lcalc-definable
:::

The *head redex* of $\lambda x_1 \cdots x_j.\, (\lambda u.\, M) N R_1 \cdots R_l$ is $(\lambda u.\, M) N$. It is the leftmost outermost redex, and a step on another redex leaves it a head redex.

::: lemma lem:lcalc-head (Head steps) {lean="none: the proof is long and is left to a later pass"}
If $P \twoheadrightarrow_\beta \lambda x y.\, y$, then normal order takes $P A B$ to $B$.
:::

::: proof
Take a standard reduction from $P$ to $\lambda x y.\, y$. Each step contracts the head redex while there is one: otherwise that redex would stay to the end, and $\lambda x y.\, y$ has no redex. A term $\lambda x_1 \cdots x_j.\, z R_1 \cdots R_l$ reduces only to terms of the same shape. So head steps take $P$ to $\lambda x y.\, y$.

We show that if head steps take $P$ to $\lambda x_1 \cdots x_j.\, x_j$, then head steps take $P A_1 \cdots A_j$ to $A_j$, by induction on the number of steps and $j$. With no steps, $j$ head steps give $A_j$. If $P$ is not an abstraction, its head redex is that of $P A_1 \cdots A_j$. If $P = \lambda x_1.\, P_1$, then $P A_1 \cdots A_j$ steps to $P_1[A_1/x_1]\, A_2 \cdots A_j$. Each head step of $P_1$ gives a head step of $P_1[A_1/x_1]$ by @prop:lcalc-substitution, so induction applies. Normal order takes head steps, which proves the lemma.
:::

::: proposition prop:lcalc-recursive-definable (Recursive functions are λ-definable) {lean="none: the proof needs the arithmetic on numerals and the predecessor, which this library has not stated yet"}
Every partial recursive function is λ-definable.
:::

::: proof
*Step 1: the primitive recursive functions.* We prove, by induction on @def:prec-primitive-recursive, that each primitive recursive $f$ has a closed term $F$ with $F c_n =_\beta c_{f(n)}$ for all $n$. The zero function is $\lambda x.\, c_0$, the successor is $\mathsf{succ}$, and $\operatorname{proj}^k_i$ is $\lambda x_1 \cdots x_k.\, x_i$. For a composition $g \circ (f_1, \dots, f_l)$, take $\lambda x.\, G (F_1 x) \cdots (F_l x)$, with $x$ standing for $x_1, \dots, x_k$. For $h$ given by $h(x, 0) = f(x)$ and $h(x, y + 1) = g(x, y, h(x, y))$, iterate on pairs, as for the predecessor:
$$ H = \lambda x y.\, \mathsf{snd}\, \bigl( y\, (\lambda p.\, \mathsf{pair}\, (\mathsf{succ}\, (\mathsf{fst}\, p))\, (G x (\mathsf{fst}\, p) (\mathsf{snd}\, p)))\, (\mathsf{pair}\, c_0 (F x)) \bigr). $$
By induction on $y$, the iteration applied $y$ times is β-equal to $\mathsf{pair}\, c_y\, c_{h(x, y)}$, so $H c_x c_y =_\beta c_{h(x, y)}$. With no $x$ and $h(0) = a$, put $c_a$ for $F x$.

*Step 2: one search.* Let $f$ be partial recursive. By @prop:murec-one-mu there are primitive recursive $g$ and $u$ with $f(x) \simeq u(\mu s \, [\, g(x, s) = 0 \,])$. Let $G$ and $U$ be terms for them from step 1, and let
$$ Q_x = \lambda h s.\, \mathsf{if}\, (\mathsf{iszero}\, (G x s))\, (U s)\, (h\, (\mathsf{succ}\, s)), \qquad F = \lambda x.\, \Theta\, Q_x\, c_0, $$ {#eq:lcalc-search}
with $\Theta$ of @prop:lcalc-y-combinator. By @prop:lcalc-y-combinator, $\Theta Q_x S =_\beta \mathsf{if}\, (\mathsf{iszero}\, (G x S))\, (U S)\, (\Theta Q_x (\mathsf{succ}\, S))$. If $s_0$ is the least $s$ with $g(x, s) = 0$, then by induction on $s \le s_0$, $F c_x =_\beta \Theta Q_x c_s$, and so $F c_x =_\beta U c_{s_0} =_\beta c_{f(x)}$.

If there is no such $s$, follow normal order from $\Theta Q_x S$, with $S =_\beta c_s$. Its head steps unfold $\Theta$, $Q_x$, $\mathsf{if}$ and $\mathsf{iszero}$, and reach $P\, (U S)\, (\Theta Q_x (\mathsf{succ}\, S))$ with $P = G x S\, (\lambda z.\, \mathsf{false})\, \mathsf{true}$. As $g(x, s) \ne 0$, $P \twoheadrightarrow_\beta \mathsf{false}$ by part 3 of @thm:lcalc-unique-normal-form, so normal order goes on to $\Theta Q_x (\mathsf{succ}\, S)$ by @lem:lcalc-head. It never ends, so $F c_x$ has no normal form by @thm:lcalc-standardization.
:::

::: theorem thm:lcalc-equivalence (λ-definable equals partial recursive) {lean="none: the proof needs that recursive functions are lambda definable and a coding of terms, which this library has not stated yet"}
A partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ is λ-definable if and only if it is partial recursive. So the λ-definable functions are the computable functions of Chapter 1.
:::

::: proof
One direction is @prop:lcalc-recursive-definable. For the other, let $F$ define $f$. Code de Bruijn terms by the sequence code of @prop:prec-coding: an index $i$ by $\operatorname{code}(0, i)$, $\lambda M$ by $\operatorname{code}(1, \ulcorner M \urcorner)$ and $M N$ by $\operatorname{code}(2, \ulcorner M \urcorner, \ulcorner N \urcorner)$. Parts have smaller codes, so the normal-order step, the test for a normal form and $n \mapsto \ulcorner c_n \urcorner$ are primitive recursive by course-of-values recursion (@prop:prec-course-of-values). Under a binder, substitution raises the depth $k$ of the index it replaces. So it computes the list of the results for all $k \le \ulcorner M \urcorner$ at once, with $N$ as the fixed parameter. We leave out the details.

Let $r(n, s)$ be the code of the term reached from $F c_n$ after $s$ normal-order steps, or of the normal form if it comes sooner. It is primitive recursive, by primitive recursion on $s$. Let $\operatorname{val}(z)$ be the number $m$ when $z = \ulcorner c_m \urcorner$, found by a bounded search, and $0$ otherwise. Then
$$ f(n) \simeq \operatorname{val}\bigl( r(n, \mu s \, [\, r(n, s) \text{ is in normal form} \,]) \bigr). $$
If $f(n) = m$, normal order reaches $c_m$, and the search stops there. If $f(n)$ is undefined, $F c_n$ has no normal form, and the search never stops. By @thm:murec-equivalence these functions are the computable ones.
:::

The theorem completes @fig:lcalc-opening.

::: check chk:lcalc-equivalence
1. Give a closed term that λ-defines the empty function of one argument.
2. Write the term $H$ of step 1 for $h(x, 0) = x$ and $h(x, y + 1) = h(x, y) + 1$, and say which function it defines.
:::
