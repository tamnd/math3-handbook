---
title: A table of spaces
---

Lynn Steen and Arthur Seebach collected 143 spaces in a book, each with a list of the properties it has and lacks [@steen1978]. Such a table answers questions like "is there a separable regular space that is not normal?" at a glance. @fig:sax-table is a small table of this kind, with fifteen spaces of this volume and the ten properties of Chapters 5 and 6.

::: figure fig:sax-table {fig=g1-sax-table width=1.0}
Fifteen spaces against ten properties: $T_0$, $T_1$, Hausdorff ($T_2$), regular (reg), normal (nor), first countable (1C), second countable (2C), separable (sep), Lindelöf (Lin) and compact (cpt). A filled square means that the space has the property, and an empty square means that it does not.
:::

Most entries follow from the results of the volume. We give the reasons for the rows that need more than a line.

- The spaces $\mathbb{R}$, $\mathbb{Q}$ and the Hilbert cube of @def:cpt-hilbert-cube are separable metric spaces. So they have each property of the table except compactness, which only the Hilbert cube has (@prop:cpt-hilbert-cube).
- An uncountable discrete space is a metric space with the metric that is $1$ for different points. It is not separable, since each subset is closed.
- The cofinite topology on $\mathbb{R}$ is not first countable. Let $B_1, B_2, \dots$ be neighbourhoods of $x$. Each misses only finitely many points, so some $y \ne x$ lies in all of them, and the neighbourhood $\mathbb{R} \setminus \{ y \}$ contains no $B_n$. Each infinite set is dense, and each subset is compact.
- The cocountable topology on $\mathbb{R}$ is not first countable by the remark after @thm:sax-sequence-lemma. It is a Lindelöf space: one nonempty open set of a cover misses countably many points, and countably many more sets cover them. It is not separable, since a countable set is closed. It is not compact: if $x_1, x_2, \dots$ are different points, the open sets $\mathbb{R} \setminus \{ x_n, x_{n+1}, \dots \}$ grow with $n$ and cover $\mathbb{R}$, and no finite number of them do.
- The line with two origins is second countable: two copies of a countable basis of $\mathbb{R}$, one for each copy of the line, give a countable basis.
- For $[0, \omega_1)$ and $[0, \omega_1]$, let $\gamma < \omega_1$ be the supremum of the countable ordinals in a countable set. The open set $(\gamma, \omega_1)$ is not empty and misses the countable set, so neither space is separable. @exr:sax-well-ordered-1c shows that $[0, \omega_1)$ is first countable and $[0, \omega_1]$ is not.
- The ordered square of @ex:tsp-ordered-square has uncountably many disjoint open sets $\{ s \} \times (0, 1)$, so it is not separable. It is compact: the proof of @exr:tcpt-omega-one-closed works with least upper bounds in place of least elements. By @thm:sax-compact-normal it is normal.

::: example ex:sax-table-reading (Reading the table)
A space that is separable, regular and not normal must fail the Lindelöf property, by @thm:sax-lindelof-normal. The table has two such spaces, the Sorgenfrey plane and the Moore plane. A space that is compact and not normal must fail to be a Hausdorff space, by @thm:sax-compact-normal, as the Sierpiński space and the cofinite line do.
:::

The figure program checks each row against the implications of @fig:sax-ladder before it draws the table. So no row of the table can break a theorem of this chapter. The table has gaps: none of its spaces is a Hausdorff space and not regular. The space of @ex:sax-k-line fills this gap, and @exr:sax-k-line-row asks you to find its row.

::: check chk:sax-table
1. Which spaces of the table are first countable and not second countable?
2. Find in the table a separable space with an uncountable closed discrete subset. Is it normal?
3. Which spaces of the table are compact Hausdorff spaces? Check that they are all normal.
:::
