---
title: A curve that fills a square
---

In 1878 Cantor proved that the interval $I$ and the square $I^2$ have equally many points [@cantor1878]: there is a bijection of $I$ onto $I^2$. This raised a question. Is the dimension of a space, the number of its coordinates, kept by continuous maps?

Peano answered with a surprise in 1890 [@peano1890b]. He gave a continuous map of $I$ onto $I^2$. Write $t \in I$ in base $3$ as $t = 0.t_1 t_2 t_3 \dots$, and let $k(d) = 2 - d$ for a digit $d$. Peano's curve can be written as $P(t) = (0.a_1 a_2 \dots, \, 0.b_1 b_2 \dots)$ in base $3$, with

$$ \begin{aligned} a_j &= k^{t_2 + t_4 + \dots + t_{2j-2}}(t_{2j-1}), \\ b_j &= k^{t_1 + t_3 + \dots + t_{2j-1}}(t_{2j}). \end{aligned} $$

Here $k^m$ is $k$ applied $m$ times, so $k^m(d)$ is $d$ for even $m$ and $2 - d$ for odd $m$. Peano checked that the value does not depend on the choice of the expansion of $t$, and that $P$ is continuous. The first $2n$ digits of $t$ fix the first $n$ digits of both coordinates. So $P$ maps each interval of length $9^{-n}$ of the ternary grid into one square of side $3^{-n}$. The program in `curves` checks for $n \le 4$ that the squares come in the order of @fig:pean-opening. We do not use Peano's curve beyond this section and two exercises. Section 1.2 builds a curve of the same kind, due to Hilbert, and proves its properties in full.

Let $n \ge 2$. A continuous map of $I$ onto a subset of $\mathbb{R}^n$ with nonempty interior is a **space-filling curve**. Peano's curve and Hilbert's curve are space-filling curves in $\mathbb{R}^2$. No space-filling curve is injective. For $I^2$ we prove this in @prop:pean-no-bijection, and @exr:pean-no-injection extends it. So Cantor's bijection cannot be continuous. A continuous map can raise the number of coordinates, but a continuous bijection cannot. This is the first hint that dimension is a topological notion of a finer kind than a count of coordinates.

The volume asks what the dimension of a space is, if it is not the number of its coordinates. Chapters 4 and 5 give three answers, one by covers and two by boundaries, and prove that they agree on separable metric spaces. This chapter prepares the ground. It finds all continuous images of $I$ (@thm:pean-hahn-mazurkiewicz) and proves the invariance of domain with a count of labels (@thm:pean-domain). Chapter 6 uses the KKM lemma of Section 1.6 to show that a square cannot be covered by small closed sets with no point in three of them.

## Conventions of the volume

A map is a continuous function. A compactum is a compact metric space. A continuum is a nonempty, compact, connected metric space, and it is nondegenerate when it has more than one point. We write $I = [0, 1]$, $I^n$ for the cube, $D^n$ for the closed unit ball of $\mathbb{R}^n$ and $S^{n-1}$ for its boundary sphere. The Cantor set is $C$, as in N3. The Hilbert cube is $Q = I^{\mathbb{N}}$ with the metric $d(s, t) = \sum_{n \ge 1} 2^{-n} \lvert s_n - t_n \rvert$. Its topology is the product topology, and the map $s \mapsto (s_n / n)_n$ is a homeomorphism of $Q$ onto the cube $H \subseteq \ell^2$ of @def:cpt-hilbert-cube.

::: check chk:pean-opening
1. Use the formula for $P$ to find the first ternary digits $a_1, b_1$ of $P(t)$ for $t = 0.12\dots$ in base $3$, and the square of side $\tfrac13$ that contains $P(t)$.
2. A bijection of $I$ onto $I^2$ is never continuous, by @prop:pean-no-bijection. Can its inverse, a bijection of $I^2$ onto $I$, be continuous?
:::
