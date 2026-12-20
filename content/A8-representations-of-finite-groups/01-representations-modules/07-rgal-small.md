---
title: Small groups by hand
---

We now find all the irreducible representations of a few small groups over $\mathbb{C}$, up to equivalence.

## Abelian groups

By @thm:rgal-abelian-degree-one, an irreducible representation of $C_n = \langle g \rangle$ is a line on which $g$ acts by a number $\lambda$ with $\lambda^n = 1$. So $\lambda = \zeta^m$ for one $m = 0, \dots, n - 1$, and these $n$ representations are pairwise inequivalent. The group $C_2 \times C_2 = \{1, a, b, ab\}$ has the four irreducible representations with $a \mapsto \pm 1$ and $b \mapsto \pm 1$.

## The group $S_3$

Let $V$ be an irreducible representation of $S_3$. If $\dim V = 1$, then $V$ is trivial or the sign, by @prop:rgal-sign-standard. Now let $\dim V \ge 2$, and write $s = s_1$, so that $rs = sr^{-1}$. Let $v$ be an eigenvector of $\rho(r)$, with $\rho(r)v = \lambda v$ and $\lambda^3 = 1$, and put $w = \rho(s)v$. Then
$$ \rho(r)w = \rho(rs)v = \rho(sr^{-1})v = \lambda^{-1}w, \qquad \rho(s)w = \rho(s^2)v = v. $$
So the span $U$ of $v$ and $w$ is a subrepresentation, and $U = V$ since $V$ is irreducible. As $\dim V \ge 2$, the vectors $v$ and $w$ are a basis. If $\lambda = 1$, then $r$ acts as $I$ and $s$ swaps $v$ and $w$, so the line of $v + w$ is a subrepresentation, which is impossible. So $\lambda$ is $\omega$ or $\omega^2$, and
$$ r \mapsto \begin{pmatrix} \lambda & 0 \\ 0 & \lambda^{-1} \end{pmatrix}, \qquad s \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}. $$
Swapping $v$ and $w$ turns $\lambda = \omega$ into $\lambda = \omega^2$, so there is one such representation up to equivalence. The plane of the triangle is irreducible of degree $2$ (@prop:rgal-s3-irreducible), so it is this representation. Thus $S_3$ has exactly three irreducible representations, of degrees $1$, $1$ and $2$.

## The group $D_4$

The same argument works for $D_4$, with $r$ of order $4$ and $srs^{-1} = r^{-1}$. @exr:rgal-linear-d4-q8 finds four linear characters, given by $r \mapsto \pm 1$ and $s \mapsto \pm 1$. For an irreducible $V$ of degree at least $2$, an eigenvector $v$ of $\rho(r)$ with eigenvalue $\lambda$, $\lambda^4 = 1$, and $w = \rho(s)v$ span $V$. If $\lambda = \pm 1$, then $\lambda^{-1} = \lambda$, so $r$ acts as the scalar $\lambda$ and the line of $v + w$ is a subrepresentation. So $\lambda = \pm i$, and both choices give one representation of degree $2$, the square of @sec:rgal-examples. The square is irreducible over $\mathbb{C}$: an invariant line is an eigenline of $s = \operatorname{diag}(1, -1)$, so it is the line of $e_1$ or of $e_2$, and $r$ maps each of these lines to the other. The vector $v = (1, -i)$ is an eigenvector of $r$ with eigenvalue $i$, and $sv = (1, i)$, so the square is the case $\lambda = i$. So $D_4$ has four irreducible representations of degree $1$ and one of degree $2$.

## Is the list complete?

For $S_3$ and $D_4$ the argument started from an arbitrary irreducible representation, so the lists are complete. In general we need a better test. Note that $1^2 + 1^2 + 2^2 = 6 = |S_3|$ and $4 \cdot 1^2 + 2^2 = 8 = |D_4|$. Chapter 3 proves that this always happens over $\mathbb{C}$, and that the number of irreducible representations is the number of conjugacy classes.

## A line without a complement

Over $\mathbb{C}$ every representation of these groups is a direct sum of irreducible ones, as Chapter 2 proves. Over $\mathbb{F}_2$ this fails for $C_2 = \{1, g\}$. The matrix
$$ A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} $$
has $A^2 = I$ over $\mathbb{F}_2$, so $g \mapsto A$ is a representation on $\mathbb{F}_2^2$. The line of $e_1$ is a subrepresentation. The other two lines are those of $e_2$ and $e_1 + e_2$, and $A$ swaps them (@fig:rgal-triangular). So no line is a complement of the line of $e_1$, and $\mathbb{F}_2^2$ is not a direct sum of irreducible representations. This is the $\mathbb{F}_2[C_2]$-module of A6, @prop:ssm-f2-c2. Chapter 2 shows that it fails because $2$, the characteristic, divides $|C_2|$.

::: figure fig:rgal-triangular {fig=a8-rgal-triangular width=0.95}
The matrix $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ acting on the four points of $\mathbb{F}_2^2$. It fixes $00$ and $10$ and swaps $01$ and $11$. The line $\{00, 10\}$ is invariant, and the other two lines $\{00, 01\}$ and $\{00, 11\}$ are swapped, so neither is an invariant complement.
:::

::: check chk:rgal-small
1. List the irreducible representations of $C_4$ over $\mathbb{C}$, and say which are faithful.
2. In the representation of $S_3$ above with $\lambda = \omega$, find the matrix of $s r$.
3. Find the subrepresentations of the representation $g \mapsto A$ over $\mathbb{F}_2$.
:::
