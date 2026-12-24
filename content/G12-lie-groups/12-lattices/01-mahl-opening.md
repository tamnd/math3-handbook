---
title: A random lattice
---

The word *lattice* has two meanings in this chapter. A *lattice in* $\mathbb{R}^n$ is the set $\Lambda = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_n$ of all integer combinations of a basis of $\mathbb{R}^n$. A *lattice in a Lie group* is a discrete subgroup with a property that Section 12.2 defines. The lattices in $\mathbb{R}^n$ are the first examples for the second meaning, with the group $\mathbb{R}^n$.

If $g$ is the matrix with the columns $v_1, \dots, v_n$, then $\Lambda = g\mathbb{Z}^n$. The box $\{ \sum_i x_iv_i : 0 \le x_i < 1 \}$ is a *cell* of $\Lambda$, and its volume is $|\det g|$. The number does not depend on the basis. Two bases of $\Lambda$ differ by an integer matrix with an integer inverse, whose determinant is $\pm 1$. We call $|\det g|$ the *covolume* of $\Lambda$. From now on the covolume is $1$, unless we say something else.

There is one easy case of a random position. Keep $\Lambda$ fixed and move it by a random vector.

::: example ex:mahl-shift (A random shift)
Let $\Lambda = g\mathbb{Z}^n$ with $\det g = 1$, let $C$ be its cell, and let $B$ be a Borel set of volume $A$. Choose a point $x$ of $C$ at random, with the uniform law. The mean number of points of $x + \Lambda$ in $B$ is
$$ \int_C \sum_{v \in \Lambda} \mathbf{1}_B(x + v) \, dx = \sum_{v \in \Lambda} \int_{C + v} \mathbf{1}_B(y) \, dy = \int_{\mathbb{R}^n} \mathbf{1}_B(y) \, dy = A , $$ {#eq:mahl-shift}
because the translates $C + v$ of the cell cover $\mathbb{R}^n$ without overlap. A sum over $\Lambda$ and an integral over a cell became one integral over $\mathbb{R}^n$. This step is called *unfolding*, and the whole chapter uses it.
:::

Our question is harder. The point $0$ stays in its place, and the shape of the lattice is random. The set of all lattices of covolume $1$ has a group that acts on it: $h \in SL(n, \mathbb{R})$ sends $\Lambda$ to $h\Lambda$. The action is transitive, because $g\mathbb{Z}^n$ is the image of $\mathbb{Z}^n$. If one vector of the basis is replaced by its negative, the determinant changes its sign, so we can take $\det g = 1$. The stabilizer of $\mathbb{Z}^n$ is $SL(n, \mathbb{Z})$. So the set of the lattices is the quotient $SL(n, \mathbb{R})/SL(n, \mathbb{Z})$, and a uniform law should be a probability measure on it that is invariant under $SL(n, \mathbb{R})$. Chapter 5 says when there is an invariant measure. The new question is whether its total mass is finite.

Suppose that there is such a law on the lattices of the plane. For a function $f \ge 0$ on $\mathbb{R}^2$ let $E(f)$ be the mean of $\sum_{v \in \Lambda,\, v \ne 0} f(v)$. The law is invariant, so $E(f \circ h) = E(f)$ for each $h \in SL(2, \mathbb{R})$. Hence $E(f)$ is the integral of $f$ for a measure on $\mathbb{R}^2 \setminus \{0\}$ that $SL(2, \mathbb{R})$ leaves invariant. The area is such a measure, and by @thm:lhaa-quotient-measure there is no other one except its multiples. So we expect $E(f) = c\int f$. In a large disk the number of the lattice points is near the area, and this suggests that $c = 1$.

This argument has a gap: $E(f)$ could be infinite. Section 12.6 gives a proof without the gap. It also counts the *primitive vectors* of $\Lambda$, those that are not $mw$ with $w \in \Lambda$ and $m \ge 2$. Their mean number in a region of area $A$ is $6A/\pi^2 \approx 0.6079A$.

::: check chk:mahl-opening
1. Show that $(2, 0)$, $(1, \frac12)$ is a basis of a lattice of covolume $1$. Does the lattice contain $(0, 1)$? Is it a primitive vector?
2. Why does the mean number of points in $B$ contain no information on the shape of $B$?
3. What goes wrong in dimension $1$?
:::
