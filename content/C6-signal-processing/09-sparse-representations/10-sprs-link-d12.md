---
title: NP-hard problems
---

We translate Section 9.6 into the language of D12.

## Sparse solutions and NP-hardness {#sec:sprs-d12-link link=D12}

Consider the decision problem *sparse solution*. The input is a matrix $B$ and a vector $y$ with integer entries, and a number $k$. The question is whether $Bx = y$ has a rational solution $x$ with $\lVert x \rVert_0 \le k$.

@prop:sprs-exact-cover is a [[polynomial-time-reduction|polynomial-time reduction]] (@def:npc-reduction) from exact cover by triples. The map sends a set $M$ of $3q$ elements and a list of triples to the matrix $B$ of zeros and ones, the vector $\mathbf{1}$ and the number $k = q$. It writes down $3q \cdot N$ entries, so it runs in polynomial time. The list has an exact cover if and only if the image has the answer yes.

Exact cover by triples is [[np-complete|NP-complete]] (@def:npc-complete). It contains the problem *3-dimensional matching*, in which each triple takes one element from each of three disjoint sets of $q$ elements. That problem is one of the $21$ in Karp's list [@karp1972], which D12 describes in @sec:ckl-karp. So *sparse solution* is [[np-hard|NP-hard]].

It is also in NP. A certificate is a set $S$ of $k$ columns. Gaussian elimination decides in polynomial time whether $B_S u = y$ has a solution, because the numbers in the elimination are quotients of minors and do not become too long. So the problem is NP-complete.

Natarajan proved the hardness in the form with an error: find the smallest $\lVert x \rVert_0$ with $\lVert Bx - y \rVert \le \varepsilon$ [@natarajan1995]. If P $\ne$ NP, no polynomial-time method solves the problem for all inputs. This does not contradict @thm:sprs-pursuit and @thm:sprs-basis-pursuit. They need a dictionary with a small coherence. For the matrix $B$ two triples with two common elements have columns with the product $\frac23$ after scaling, so $\frac12(1 + \frac1\mu) \le \frac54$.

::: check chk:sprs-link-d12
1. What is the image of the list $\{1,2,3\}, \{3,4,5\}, \{4,5,6\}$ under the reduction?
2. Why does the reduction show nothing for a fixed $k$, such as $k = 3$?
3. All triples of a list share at most one element in pairs, and two of them share exactly one. What is $\mu$ for the scaled matrix, and up to which $k$ do the theorems apply?
:::
