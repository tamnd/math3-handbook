---
title: Exercises
---

::: exercise exr:wmet-two-five {level=1}
List the elements of the ball of radius $2$ about $0$ in $\mathbb{Z}$ with the generators $2$ and $5$. Is $1$ in it?
:::

::: exercise exr:wmet-plane-sphere {level=1}
Show that $\mathbb{Z}^2$ has $4n$ elements of length $n \ge 1$ for the generators $(1, 0)$ and $(0, 1)$. How many has it if you add the generator $(1, 1)$? Draw the ball of radius $2$ for both cases.
:::

::: exercise exr:wmet-six {level=1}
Draw the simple Cayley graph of $\mathbb{Z}/2 \times \mathbb{Z}/3$ for the generators $(1, 0), (0, 1)$, and for the one generator $(1, 1)$.
:::

::: exercise exr:wmet-loop-eight {level=1}
Find a reduced word of length $8$ in $x$ and $y$ that is $1$ in $\mathbb{Z}^2$ and has area $4$ in $\langle x, y \mid [x, y] \rangle$.
:::

::: exercise exr:wmet-triangle-tree {level=2}
Let $G = \mathbb{Z}/2 * \mathbb{Z}/3$, with generators $c$ of order $2$ and $u$ of order $3$. Show that the simple Cayley graph for $S = \{ c, u \}$ consists of disjoint triangles, one for each coset $g\langle u \rangle$, joined by single edges. Show that it becomes a tree if you shrink each triangle to a point.
:::

::: exercise exr:wmet-more-isometries {level=2}
Find an isometry of $\mathbb{Z}$ with the word metric of $\{ 1 \}$ that fixes $0$ and is not the identity. Deduce that not each isometry of a word metric is a left multiplication. Which isometries of $\mathbb{Z}$ are there in all?
:::

::: exercise exr:wmet-heisenberg-plane {level=2}
In $H(\mathbb{Z})$ show that $\langle x \rangle$ is undistorted, and that $\langle x, z \rangle \cong \mathbb{Z}^2$ is distorted.
:::

::: exercise exr:wmet-rationals {level=2}
Show that the group $\mathbb{Q}$ with addition is not residually finite, but that it is Hopfian. Why does this not contradict @thm:wmet-malcev?
:::

::: exercise exr:wmet-finite-dehn {level=3}
Let $G$ be a finite group. Show that the Dehn function of each finite presentation of $G$ satisfies $\delta(n) \le Cn$ for a constant $C$ and all $n$.
:::

::: exercise exr:wmet-extension {level=3}
Let $N$ be a normal subgroup of $G$ such that $N$ and $G/N$ are finitely presented. Show that $G$ is finitely presented. Deduce with @thm:wmet-finite-index and @lem:wmet-finitely-many: if a subgroup of finite index in $G$ is finitely presented, then so is $G$.
:::

::: exercise exr:wmet-simple-group {level=3}
Show that a finitely presented simple group has a solvable word problem.
:::

::: exercise exr:wmet-automorphisms {level=4 source=baumslag1963}
Let $G$ be finitely generated and residually finite. Show that its group $\operatorname{Aut}(G)$ of automorphisms is residually finite.
:::

::: exercise exr:wmet-heisenberg-spheres {level=2 compute=true}
Compute the number of elements of length $0, 1, \dots, 9$ in $H(\mathbb{Z})$ for the generators $x, y$, and for the generators $x, y, z$. How do the two lists compare?
:::

::: exercise exr:wmet-lean-heisenberg {level=2 lean=true}
Write the matrices $X$ and $Y$ of @sec:wmet-dehn in Lean, and prove that $X^nY^m = Z^{nm}Y^mX^n$ for all natural numbers $n$ and $m$. Conclude that $X^nY^mX^{-n}Y^{-m} = Z^{nm}$.
:::

## Talk about it

1. A friend says: "The Cayley graph is only a picture of the multiplication table." Which facts of this chapter can you see in the graph, but hardly in the table?
2. A map of a city with distances along the streets is a metric space with a word metric in mind. What plays the role of the generators? What is lost if some streets are one-way?
3. To show that a word is $1$ you can give a proof, a list of relators. To show that it is not $1$ you can give a finite quotient. Which of the two is easier to check for another person?
