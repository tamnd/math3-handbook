---
title: Enveloping algebras as Hopf algebras
---

## Enveloping algebras as Hopf algebras {#sec:rphf-a9-link link=A9}

This section links the chapter to A9, and the rest of the book does not depend on it.

Let $L$ be a Lie algebra over a field $K$. If $V$ and $W$ are modules over $L$, then $x \in L$ acts on $V \otimes W$ by $x (v \otimes w) = xv \otimes w + v \otimes xw$, and on $V^*$ by $(xf)(v) = -f(xv)$ (@prop:lalg-new-modules). This is the pattern of @thm:rphf-bialgebra and @prop:rphf-dual with a primitive $x$. The algebra behind it is the [[universal-enveloping-algebra|universal enveloping algebra]] $U(L)$, since its modules are the $L$-modules (@prop:pbw-modules).

::: proposition prop:rphf-enveloping (The Hopf algebra of a Lie algebra)
Let $L$ be a Lie algebra over a field $K$, of any dimension.

1. The algebra $U(L)$ has exactly one structure of a Hopf algebra in which each $x \in L$ is primitive. It has $\varepsilon(x) = 0$ and $S(x) = -x$ for $x \in L$, and it is cocommutative. The tensor product and the dual of its modules are those of $L$-modules.
2. If $K$ has characteristic 0, then the primitive elements of $U(L)$ are the elements of $L$.
:::

::: proof
*Part 1.* Put $\Delta(x) = x \otimes 1 + 1 \otimes x$ for $x \in L$. The elements $x \otimes 1$ and $1 \otimes y$ commute, so
$$ \Delta(x) \Delta(y) - \Delta(y) \Delta(x) = [x, y] \otimes 1 + 1 \otimes [x, y] = \Delta([x, y]) . $$
By @thm:pbw-universal this map extends to exactly one homomorphism of algebras $\Delta \colon U(L) \to U(L) \otimes U(L)$, and $x \mapsto 0$ extends to $\varepsilon \colon U(L) \to K$. The laws of a coalgebra are equations between homomorphisms of algebras, so it is enough to check them for $x \in L$. Both sides of the coassociative law are $x \otimes 1 \otimes 1 + 1 \otimes x \otimes 1 + 1 \otimes 1 \otimes x$ there. The counit laws and the cocommutative law hold for the same reason. By @prop:pbw-products there is a linear map $S$ with $S(1) = 1$, $S(uv) = S(v) S(u)$ and $S(x) = -x$. For $x \in L$ we have $S(x) 1 + S(1) x = 0 = \varepsilon(x) 1$, so by @lem:hpfm-generators $S$ is an antipode. The counit and the antipode are determined by $\Delta$. On $V \otimes W$ and on $V^*$ the element $x$ acts by $\Delta(x)$ and $S(x)$, and these are the formulas in front of the proposition. Since $L$ generates $U(L)$, this proves the last claim.

*Part 2.* Let $(x_i)_{i \in I}$ be a basis of $L$ with a total order on $I$. For a family $a = (a_i)$ of natural numbers, almost all 0, let $x^{(a)}$ be the product of the elements $x_i^{a_i} / a_i!$ in the order of $I$. By @thm:pbw-theorem these elements are a basis of $U(L)$. In $\Delta(x_i)^n = (x_i \otimes 1 + 1 \otimes x_i)^n$ the two terms commute. So the binomial theorem gives $\Delta(x_i^n / n!) = \sum_{j + k = n} x_i^j / j! \otimes x_i^k / k!$. The product over all $i$ in order is
$$ \Delta(x^{(a)}) = \sum_{b + c = a} x^{(b)} \otimes x^{(c)} . $$ {#eq:rphf-divided}
Let $u = \sum_a k_a x^{(a)}$ be primitive. For $b \ne 0$ and $c \neq 0$ the coefficient of $x^{(b)} \otimes x^{(c)}$ in $\Delta(u)$ is $k_{b + c}$, and in $u \otimes 1 + 1 \otimes u$ it is 0. So $k_a = 0$ if the sum of the $a_i$ is at least 2. The coefficient of $1 \otimes 1$ gives $k_0 = 2 k_0$, so $k_0 = 0$. Hence $u$ is a combination of the $x_i$.
:::

So in characteristic 0 the Hopf algebra $U(L)$ remembers the Lie algebra $L$ with its bracket $xy - yx$, as the group algebra $K[G]$ remembers $G$ as its group-like elements. In characteristic $p > 0$ part 2 fails if $L \ne 0$. For $x \in L$ the element $x^p$ is primitive too, since the binomial coefficients between the ends are divisible by $p$. If $x \neq 0$, then $x^p$ is not in $L$, by @thm:pbw-theorem for a basis of $L$ that contains $x$.
