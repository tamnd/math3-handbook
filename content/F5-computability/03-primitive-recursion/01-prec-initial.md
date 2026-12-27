---
title: "Initial functions and composition"
---

A register program is a list of instructions, and its meaning is a run. There is another way to describe an algorithm: give a few functions that are computable at a glance, and a few rules that build new functions from old ones. Each rule turns an algorithm for the old functions into one for the new. A function belongs to the class when a finite list of rule applications produces it. Such a list is a program too, but it is a definition rather than a machine. It has no registers, no states and no time.

In this chapter every function is total, with arguments and values in $\mathbb{N}$, and has at least one argument. We write $x$ for a tuple $(x_1, \dots, x_k)$ of arguments, and $\max x$ for the largest of $x_1, \dots, x_k$.

::: definition def:prec-initial (Initial functions and composition)
The **initial functions** are:

1. the zero function $\operatorname{zero} \colon \mathbb{N} \to \mathbb{N}$, with $\operatorname{zero}(x) = 0$;
2. the successor $\operatorname{succ} \colon \mathbb{N} \to \mathbb{N}$, with $\operatorname{succ}(x) = x + 1$;
3. for $1 \le i \le k$, the projection $\operatorname{proj}^k_i \colon \mathbb{N}^k \to \mathbb{N}$, with $\operatorname{proj}^k_i(x_1, \dots, x_k) = x_i$.

Let $l, k \ge 1$, let $g \colon \mathbb{N}^l \to \mathbb{N}$, and let $f_1, \dots, f_l \colon \mathbb{N}^k \to \mathbb{N}$. The [[composition]] $g \circ (f_1, \dots, f_l)$ is the function $h \colon \mathbb{N}^k \to \mathbb{N}$ with
$$ h(x) = g(f_1(x), \dots, f_l(x)). $$
:::

::: lean def:prec-initial
:::

For $l = 1$ this is the composition $g \circ f_1$ of F1. Each initial function is computed by a register program of a few lines, and @prop:rgm-macro composes programs. So every function built from the initial functions by composition is computable.

## What composition does

The projections look idle, but with composition they move arguments around. Let $g \colon \mathbb{N}^2 \to \mathbb{N}$. Then
$$ \begin{gathered} g \circ (\operatorname{proj}^2_2, \operatorname{proj}^2_1)(x, y) = g(y, x), \quad g \circ (\operatorname{proj}^1_1, \operatorname{proj}^1_1)(x) = g(x, x), \\ g \circ (\operatorname{proj}^3_1, \operatorname{proj}^3_3)(x, y, z) = g(x, z). \end{gathered} $$
So we may swap arguments, repeat an argument, and add arguments that the function ignores. From now on we do this without writing the projections, and write for instance $h(x, y, z) = g(x, z)$.

The constants come from zero and the successor. The constant function $c$ of $k$ arguments is
$$ \underbrace{\operatorname{succ} \circ \cdots \circ \operatorname{succ}}_{c} \circ \operatorname{zero} \circ \operatorname{proj}^k_1 . $$
We write it as $c$ too.

Composition by itself does not get far. Every function built from the initial functions by composition is a constant $c$ or has the form $x_i + c$. The proof is by induction on the construction: the initial functions have these forms, and putting such functions into such a function gives such a function again. Addition $x + y$ is not of either form. The second rule, in @sec:prec-recursion, is a loop.

## Terms

A function of the class can be built in many ways, and the algorithm is the way, not the function. So we name the ways. A *term* is a finite tree: a leaf is $\operatorname{zero}$, $\operatorname{succ}$ or a projection $\operatorname{proj}^k_i$, and an inner node applies a rule to its children. Each term has an arity, the number of arguments of the function it denotes, and a node is well formed only when the arities of its children fit the rule. For composition the children $g, f_1, \dots, f_l$ must have the arities $l, k, \dots, k$.

The Go package stores a term as a struct with a kind and a list of children, built by the functions `Zero`, `Succ`, `Proj`, `Comp`, `Rec` and `Rec0`. The method `Arity` returns $-1$ when a term is not well formed. Terms are finite lists of symbols, so they can be numbered, as the programs of Chapter 1 were in @prop:rgm-numbering. @sec:prec-diagonal uses the numbering.

::: check chk:prec-initial
1. Write the function $(x, y, z) \mapsto y$ and the constant $2$ of two arguments as compositions of initial functions.
2. Let $h = \operatorname{succ} \circ (\operatorname{succ} \circ \operatorname{proj}^2_2)$. What is $h(5, 7)$?
3. Why is $(x, y) \mapsto x + y$ not built from the initial functions by composition only?
:::
