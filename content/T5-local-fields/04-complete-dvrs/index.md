---
title: Complete discrete valuation rings
---

We have $6^5 - 1 = 7775 = 5^2 \cdot 311$, and $6^{25} - 1$ has exactly three factors $5$. Each fifth power adds one factor. @fig:lcdv-opening shows the numbers $1$, $6$, $6^5$, $6^{25}$, $6^{125}$ in the discs around $1$ in $\mathbb{Z}_5$.

::: figure fig:lcdv-opening {fig=t5-lcdv-opening width=0.95}
The discs $1 + 5^n\mathbb{Z}_5$ for $n = 0, \dots, 5$, drawn as nested intervals. The number $6^{5^n}$ lies in the disc of level $n + 1$ and not in the next one, for $n = 0, 1, 2, 3$.
:::

Raising to the $p$-th power acts on the levels like a multiplication by $p$. This is what a logarithm would do: it turns the group of units near $1$ into an additive group. We construct this logarithm, and with it we find the structure of the group $K^\times$ for each local field of characteristic $0$. In characteristic $p$ there is no logarithm, and the group is different.

The second theme is the choice of digits. The usual digits $0, 1, \dots, p - 1$ of $\mathbb{Z}_p$ respect neither the sum nor the product. There is one better choice, which respects the product. If $K$ and its residue field have the same characteristic, we can choose digits that respect both, and then $K$ is a field of Laurent series.

## Goals

After this chapter you can:

- lift generators of a module modulo $\pi$ to generators of the module, and say why completeness is needed;
- compute the Teichmüller representative of an element of a finite field, and expand a number in these digits;
- find a field of representatives when $K$ and $k$ have the same characteristic;
- describe the unit groups $U_K^{(n)}$ and the action of the $p$-th power on them;
- compute $p$-adic logarithms and exponentials with a proved number of digits;
- write $K^\times$ as a product of known groups, in both characteristics;
- count the classes of $K^\times$ modulo $m$-th powers;
- list all local fields.

## Prerequisites

From Chapter 1 you need the [[valuation-ring|valuation ring]] $\mathcal{O}_K$ and its residue field $k$. From Chapter 2 you need series (@prop:lcmp-series), expansions in a [[uniformizer]] (@thm:lcmp-expansion) and the groups $U_K^{(n)}$ (@eq:lcmp-unit-groups). From Chapter 3 you need Newton's method (@prop:lhen-newton) and the roots of unity of order prime to $p$ (@prop:lhen-roots-of-unity). From A4 you need the structure of finitely generated modules over a principal ideal domain (@cor:snf-torsion-split).

In this chapter $K$ is a field that is complete for a discrete valuation, unless we say otherwise. We write $v_K$ for the normalized valuation, $\pi$ for a uniformizer and $k = \mathcal{O}_K/\pi\mathcal{O}_K$. If $k$ has characteristic $p > 0$, then $e_K = v_K(p)$ is the *absolute ramification index*. It is a positive integer if $K$ has characteristic $0$, and $\infty$ if $K$ has characteristic $p$. For $\mathbb{Q}_p$ it is $1$. As in Chapter 2, a local field has a finite residue field, and $q$ is the number of its elements.
