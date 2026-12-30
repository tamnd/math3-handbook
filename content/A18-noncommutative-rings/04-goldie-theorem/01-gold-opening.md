---
title: Matrices over the integers inside matrices over the rationals
---

The ring $M_2(\mathbb{Z})$ is not Artinian, but it lies in the simple Artinian ring $M_2(\mathbb{Q})$, and every matrix over $\mathbb{Q}$ is a fraction with a matrix over $\mathbb{Z}$ as numerator. This chapter asks which rings behave in this way.

## Conventions of this chapter

As in the whole volume, a ring has an identity $1$, a ring homomorphism keeps it, and "module" means left module. A left ideal of $R$ is a submodule of $R$ as a left module over itself: an additive subgroup $L$ with $RL \subseteq L$. A right ideal is an additive subgroup $L$ with $LR \subseteq L$, and an ideal is a two-sided ideal. A property with a side has the side in its name. So "$R$ is left Goldie" is a property of $R$ as a left module over itself.

For a subset $X$ of a ring $R$ we write
$$ \begin{aligned} \ell(X) &= \{ r \in R : rx = 0 \text{ for all } x \in X \} , \\ r(X) &= \{ r \in R : xr = 0 \text{ for all } x \in X \} , \end{aligned} $$ {#eq:gold-annihilators}
and $\ell(a) = \ell(\{a\})$, $r(a) = r(\{a\})$ for $a \in R$. If $rx = 0$ for all $x \in X$, then $(sr)x = s(rx) = 0$, so $\ell(X)$ is a left ideal. In the same way $r(X)$ is a right ideal. An element $c \in R$ is *regular* when $\ell(c) = 0$ and $r(c) = 0$, that is, when $c$ is a zero divisor on neither side. A product of two regular elements is regular: if $x c d = 0$, then $x c = 0$ and then $x = 0$, and the right side is the same.

The zero module has some special roles. Its only submodule $0$ counts as essential in it (@def:gold-essential), it is not uniform (@def:gold-uniform), and its uniform dimension is $0$. The zero ring is semiprime, but its ring of fractions is the zero ring, which this volume does not call semisimple. So from @sec:gold-regular on, the theorems take $R \neq 0$.

## Regular matrices are invertible over the rationals

Let $R = M_2(\mathbb{Z})$ and $Q = M_2(\mathbb{Q})$. For a matrix $A$ with rows $(a, b)$ and $(c, d)$ let $\operatorname{adj} A$ be the matrix with rows $(d, -b)$ and $(-c, a)$. Then
$$ (\operatorname{adj} A) A = A (\operatorname{adj} A) = (\det A) I . $$ {#eq:gold-adjugate}

We claim that $A \in R$ is regular exactly when $\det A \neq 0$. If $\det A \neq 0$, then $A$ has the inverse $(\det A)^{-1} \operatorname{adj} A$ in $Q$. So $XA = 0$ gives $X = X A A^{-1} = 0$, and $AX = 0$ gives $X = 0$. If $\det A = 0$ and $A \neq 0$, then $\operatorname{adj} A$ is a nonzero matrix over $\mathbb{Z}$ with $(\operatorname{adj} A) A = 0$, by @eq:gold-adjugate, so $\ell(A) \neq 0$. If $A = 0$, then $\ell(A) = R \neq 0$.

Now let $B \in Q$, and let $n \geq 1$ be a common denominator of its four entries. Then $nB \in R$, and
$$ B = (nI)^{-1} (nB) . $$
So the inclusion $R \to Q$ has the three properties of @def:oreq-left-fractions for the set $C$ of regular elements of $R$. Each regular element is a unit of $Q$, each element of $Q$ is a left fraction, and the kernel is $0$. By @thm:oreq-localization, $C$ is a left denominator set, and $Q$ is its ring of left fractions. The ring $Q$ is simple and left Artinian by A6, @thm:artw-wedderburn. But $R$ is not left Artinian: the left ideals $M_2(2^k \mathbb{Z})$ for $k = 0, 1, 2, \ldots$ form a chain that goes down for ever. @fig:gold-opening shows the two inclusions side by side.

## A smaller ring with the same fractions

Let $\Lambda$ be the set of matrices in $R$ whose lower left entry is even. The lower left entry of a product of two such matrices is $2c a' + d \cdot 2c'$, which is even, so $\Lambda$ is a subring. For $B \in Q$ with $nB \in R$, the matrix $2nB$ lies in $\Lambda$, and $B = (2nI)^{-1} (2nB)$. The adjugate of a matrix in $\Lambda$ lies in $\Lambda$, so the argument above shows that the regular elements of $\Lambda$ are again the matrices with $\det \neq 0$. Thus $M_2(\mathbb{Q})$ is also the ring of left fractions of $\Lambda$. Two different rings can have the same ring of fractions.

## The question

Which rings $R$ have a semisimple ring of left fractions, with the set of all regular elements as denominators? Chapter 2 answered this for domains with a division ring as target: the answer was the Ore condition. A semisimple ring has zero divisors, and the ring $R$ may have them too. Goldie's theorem (@thm:gold-goldie) gives the answer: $R$ must be semiprime, and it must satisfy two finiteness conditions.

::: check chk:gold-opening

1. Write the matrix with rows $(1/2, 2/3)$ and $(0, 1/4)$ as $n^{-1} B$ with $B \in M_2(\mathbb{Z})$ and the least $n \geq 1$.
2. Is the matrix with rows $(2, 4)$ and $(1, 2)$ regular in $M_2(\mathbb{Z})$? Give a nonzero element of its left annihilator, or prove that there is none.
3. In $M_2(\mathbb{Z})$, find $\ell(E_{11})$ and $r(E_{11})$, where $E_{11}$ has $1$ in row $1$, column $1$ and $0$ in the other places.
:::
