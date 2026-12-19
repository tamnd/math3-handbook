---
title: Structures
---

A language is a list of symbols. A structure gives the symbols a meaning. It has a set of objects for the variables to range over, and an element, a function or a relation for each symbol. This section defines structures and gives the examples that the rest of the chapter uses.

## Structures for a language

::: definition def:fol-structure (Structure)
Let $\mathcal{L}$ be a language. An $\mathcal{L}$-**structure** $\mathfrak{A}$ consists of:

1. a nonempty set $A$, the *universe* of $\mathfrak{A}$;
2. for each constant symbol $c$ of $\mathcal{L}$, an element $c^{\mathfrak{A}} \in A$;
3. for each $n$-ary function symbol $f$ of $\mathcal{L}$, a function $f^{\mathfrak{A}} \colon A^n \to A$;
4. for each $n$-ary relation symbol $R$ of $\mathcal{L}$, a relation $R^{\mathfrak{A}} \subseteq A^n$.

The element $c^{\mathfrak{A}}$, the function $f^{\mathfrak{A}}$ and the relation $R^{\mathfrak{A}}$ are the *interpretations* of $c$, $f$ and $R$ in $\mathfrak{A}$.
:::

::: lean def:fol-structure
:::

Here $A^n$ is the Cartesian product of $n$ copies of $A$ (@def:cartesian-product). A function $A^n \to A$ is a function as in @def:function, and $R^{\mathfrak{A}} \subseteq A^n$ is a relation of F1 (@def:relation) with $n$ places. We write structures with Fraktur letters $\mathfrak{A}$, $\mathfrak{B}$ and $\mathfrak{N}$, and their universes with the Latin letters $A$, $B$ and $N$. When the language is finite, we list the structure as a tuple, as in $\mathfrak{A} = (A, c^{\mathfrak{A}}, f^{\mathfrak{A}}, R^{\mathfrak{A}})$, and we often write the usual name of a function or relation in place of $f^{\mathfrak{A}}$ or $R^{\mathfrak{A}}$.

Two rules in the definition are choices. First, the universe is not empty. Each structure has an element, so the sentence $\exists x \, (x = x)$ will be true in each structure, and @lem:fol-prenex-rules needs this. Second, there is no interpretation for $=$. The equality symbol is a logical symbol, and in each structure it means equality of elements.

## Examples

::: example ex:fol-structures (Structures)
1. The *standard model of arithmetic* $\mathfrak{N} = (\mathbb{N}, 0, S, +, \cdot, <)$ is the $\mathcal{L}_{\mathrm{ar}}$-structure with universe $\mathbb{N}$, in which $0^{\mathfrak{N}}$ is the number $0$, $S^{\mathfrak{N}}(n) = n + 1$, and $+$, $\cdot$ and $<$ have their usual meaning.
2. For the language $\{0, 1, +, \cdot\}$, the structure $\mathbb{Z}_5$ has the universe $\{0, 1, 2, 3, 4\}$ of residues modulo $5$, with addition and multiplication modulo $5$, as in F1, Section 6.5 and Chapter 9. The structure $\mathbb{Z}_6$ is the same with the modulus $6$.
3. For the language $\{<\}$, the structures $(\mathbb{N}, <)$, $(\mathbb{Z}, <)$, $(\mathbb{Q}, <)$, $(\mathbb{R}, <)$ and $(\{0, 1, 2, 3\}, <)$ interpret $<$ as the usual order. The structure $(\{1, 2, \dots, 6\}, \mid)$ interprets $<$ as the relation "divides".
4. For the language $\{E\}$, a structure is a set $G$ with a relation $E^{\mathfrak{G}} \subseteq G^2$: a directed graph, with an edge from $a$ to $b$ when $(a, b) \in E^{\mathfrak{G}}$. The structure $\mathfrak{G}$ of @fig:fol-digraph-structure has the universe $\{a, b, c, d\}$ and the edges $(a, b)$, $(b, c)$, $(c, a)$ and $(d, a)$.
5. For the language $\{c, f, R\}$, the structure $\mathfrak{A}$ of @fig:fol-structure-tables has the universe $\{0, 1, 2, 3\}$, with $c^{\mathfrak{A}} = 0$, the function $f^{\mathfrak{A}}$ with $0 \mapsto 1$, $1 \mapsto 2$, $2 \mapsto 3$ and $3 \mapsto 1$, and
$$
R^{\mathfrak{A}} = \{(0, 1), (0, 3), (1, 2), (2, 2), (2, 3), (3, 1)\} .
$$
:::

::: figure fig:fol-structure-tables {fig=f2-fol-structure-tables width=0.95}
The structure $\mathfrak{A}$ for the language $\{c, f, R\}$, given by tables. The constant $c^{\mathfrak{A}}$ is one element, and the function $f^{\mathfrak{A}}$ is a table with one row. The relation $R^{\mathfrak{A}}$ is a table with a $1$ in row $a$ and column $b$ when $(a, b) \in R^{\mathfrak{A}}$. The right part draws the same data as a picture: arrows for $R^{\mathfrak{A}}$, and dashed arrows for $f^{\mathfrak{A}}$.
:::

::: figure fig:fol-digraph-structure {fig=f2-fol-digraph-structure width=0.7}
The structure $\mathfrak{G}$ for the language $\{E\}$, with universe $\{a, b, c, d\}$ and four edges. A structure for one binary relation symbol is a directed graph, and a directed graph is a structure for $\{E\}$.
:::

A finite structure is a finite amount of data. If $A$ has $n$ elements, then a structure for $\{c, f, R\}$ with universe $A$ chooses one of $n$ elements for $c$, one of $n^n$ functions for $f$, and one of $2^{n^2}$ relations for $R$. So there are $n \cdot n^n \cdot 2^{n^2}$ of them, which is $67\,108\,864$ for $n = 4$. Many of these structures differ only in the names of the elements; @sec:fol-isomorphism counts them up to isomorphism.

## One set, many structures

A structure is more than its universe. The set $\{0, 1, 2, 3\}$ carries the order structure $(\{0, 1, 2, 3\}, <)$, the structure $\mathfrak{A}$ for $\{c, f, R\}$, and $2^{16}$ structures for $\{<\}$, one for each relation on it. And the same language has structures of many different kinds: the language of orders $\{<\}$ has $(\mathbb{Q}, <)$ and $(\{1, \dots, 6\}, \mid)$, and also each directed graph, read with $<$ in place of $E$. A sentence of the language speaks about each of these structures, and @sec:fol-satisfaction defines its truth in each one.

A structure for a language $\mathcal{L}'$ gives a structure for each smaller language $\mathcal{L} \subseteq \mathcal{L}'$: keep the universe and the interpretations of the symbols of $\mathcal{L}$, and forget the rest. This is the *reduct* of the structure to $\mathcal{L}$. For example, $(\mathbb{N}, <)$ is the reduct of $\mathfrak{N}$ to $\{<\}$. In the other direction, a structure can be expanded by interpretations of new symbols. Chapter 7 expands structures by new constant symbols, one for each element.

In the package examples/F2/fol the type `Structure` stores a finite structure with universe $\{0, 1, \dots, n - 1\}$. It has the size $n$ and maps from the function and relation symbols to Go functions on lists of elements, and a constant symbol is a function symbol with no arguments. The tests build $\mathbb{Z}_5$, the structure $\mathfrak{A}$, the graph $\mathfrak{G}$ and the order on four elements in this way.

::: check chk:fol-structures
1. In $\mathfrak{A}$, compute $f^{\mathfrak{A}}(f^{\mathfrak{A}}(c^{\mathfrak{A}}))$, and list the elements $b$ with $(b, 2) \in R^{\mathfrak{A}}$.
2. How many structures for the language $\{<\}$ have the universe $\{0, 1, 2\}$? How many of them interpret $<$ as a strict total order?
3. Is there a structure for $\{c, f, R\}$ with universe $\varnothing$? With one element?
:::
