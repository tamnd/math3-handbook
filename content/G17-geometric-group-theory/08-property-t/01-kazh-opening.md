---
title: Almost invariant, but not invariant
---

Let $\mathbb{Z}$ act on the Hilbert space $\ell^2(\mathbb{Z})$ by translations: $k$ sends $f$ to the function $\pi(k)f$ with $(\pi(k)f)(x) = f(x - k)$. A function that every translation fixes is constant. A constant function with $\sum |f(x)|^2 < \infty$ is $0$. So no function except $0$ is invariant.

But there are functions that are almost invariant. For $n \geq 1$ let $f_n$ have the value $\frac{1}{\sqrt n}$ at $0, 1, \dots, n - 1$ and the value $0$ elsewhere. Then $\|f_n\| = 1$. For $0 \leq k \leq n$ the functions $f_n$ and $\pi(k)f_n$ differ at $2k$ points (@fig:kazh-opening), so
$$ \| \pi(k)f_n - f_n \|^2 = \frac{2k}{n} . $$ {#eq:kazh-shift}
For each finite set of translations and each $\varepsilon > 0$ we find an $n$ such that all these translations move $f_n$ by less than $\varepsilon$.

::: figure fig:kazh-opening {fig=g17-kazh-opening width=0.9}
The function $f_{25}$ (filled dots) and its translate $\pi(2)f_{25}$ (circles). They differ at four points, two at each end, and $\| \pi(2)f_{25} - f_{25} \|^2 = \frac{4}{25}$.
:::

A finite group behaves differently. Let $G$ have $m$ elements, and suppose that each $g \in G$ moves a vector $v$ of length $1$ by less than $1$. The mean $\bar v = \frac1m \sum_g \pi(g)v$ is fixed by the group. Its distance from $v$ is less than $1$, so it is not $0$. Here an almost invariant vector has an invariant vector near it.

For which infinite groups does an almost invariant vector always have such a reason? The question is about all actions of the group on Hilbert spaces at the same time. So the property looks hard to check, and it is not evident that an infinite group can have it. Kazhdan defined it in 1967 and proved it for many groups of matrices, among them $SL(3, \mathbb{Z})$ [@kazhdan1967].

We will first derive what the property implies. An infinite group that has it is far from $\mathbb{Z}$ and far from all amenable groups. It is finitely generated, and it fixes a point whenever it acts on a Hilbert space or on a tree. Then we prove the property in three ways: from the eigenvalues of a finite graph, from the motion of measures on a torus, and from an equation in the group ring that a computer can find. Between them stands an application of 1973: the finite quotients of one infinite group give networks with few edges in which every set of vertices has a large boundary.

::: check chk:kazh-opening
1. For which $n$ does each of the translations by $1$, $2$ and $3$ move $f_n$ by less than $\frac{1}{10}$?
2. Let $\mathbb{Z}$ act on $\mathbb{C}$ such that $1$ acts as the multiplication by $i$. How far does $1$ move a number $v$? Which elements of $\mathbb{Z}$ fix it?
3. In the argument for a finite group, where do we use that the group is finite?
:::
