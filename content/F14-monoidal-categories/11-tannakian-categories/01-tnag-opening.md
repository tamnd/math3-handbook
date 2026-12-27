---
title: A group for each algebra
---

A matrix with four entries $a, b, c, d$ lies in $\operatorname{SL}_2$ if $ad - bc = 1$. This makes sense for entries in any commutative ring. So which group is $\operatorname{SL}_2$?

Fix a field $K$. In this chapter an algebra over $K$ is associative with a unit, and $\mathsf{CAlg}_K$ is the category of commutative algebras over $K$ and their homomorphisms. For $R$ in $\mathsf{CAlg}_K$ let $\operatorname{SL}_2(R)$ be the group of the $2 \times 2$ matrices over $R$ with determinant 1. Put
$$ H = K[a, b, c, d] / (ad - bc - 1) . $$
A homomorphism of algebras $H \to R$ is a choice of four elements of $R$ for $a, b, c, d$ with $ad - bc = 1$. So
$$ \operatorname{SL}_2(R) = \operatorname{Hom}(H, R) $$ {#eq:tnag-sl2-points}
as sets, where Hom is taken in $\mathsf{CAlg}_K$. One algebra $H$ stores all the groups $\operatorname{SL}_2(R)$.

::: example ex:tnag-sl2 (The group law of $\operatorname{SL}_2$ inside its algebra)
The elements $a, b, c, d$ of $H$ are functions: $a(g)$ is the entry of the matrix $g$ in row 1 and column 1. The matrix product says $a(gh) = a(g) a(h) + b(g) c(h)$. We write this as an element of $H \otimes H$, with functions of $g$ on the left and functions of $h$ on the right. This gives the *coproduct*:
$$ \begin{aligned} \Delta(a) &= a \otimes a + b \otimes c , & \Delta(b) &= a \otimes b + b \otimes d , \\ \Delta(c) &= c \otimes a + d \otimes c , & \Delta(d) &= c \otimes b + d \otimes d . \end{aligned} $$ {#eq:tnag-sl2-coproduct}
These four elements are the entries of the product of two matrices of determinant 1 over the commutative algebra $H \otimes H$. So $\Delta(a) \Delta(d) - \Delta(b) \Delta(c) = 1$, and $\Delta$ is a homomorphism $H \to H \otimes H$. The unit matrix gives $\varepsilon(a) = \varepsilon(d) = 1$ and $\varepsilon(b) = \varepsilon(c) = 0$. The inverse matrix gives the antipode $S(a) = d$, $S(b) = -b$, $S(c) = -c$, $S(d) = a$. For example $\sum S(a_1) a_2 = S(a) a + S(b) c = da - bc = 1 = \varepsilon(a)$.
:::

So $H$ is a commutative Hopf algebra, and its three maps are the product, the neutral element and the inverse of the group.

## Why the points over the field are not enough

Take $K = \mathbb{F}_2$ and the category of $\mathbb{Z}$-graded spaces $V = \bigoplus_n V_n$ of finite dimension. A family of linear maps $\theta_V \colon V \to V$ that is natural and respects $\otimes$ is a number $t_n$ on each degree $n$, with $t_0 = 1$ and $t_{m + n} = t_m t_n$. So $t_n = t^n$ for one unit $t$. Over $\mathbb{F}_2$ the only unit is $1$. The group of these families is trivial, and the category is not the category of spaces.

Now let $\theta_V$ be an $R$-linear map of $V \otimes R$ for an algebra $R$. The same computation gives $t \in R^\times$. For a large $R$ the group $R^\times$ sees all degrees. The rule $R \mapsto R^\times$ is a group in the sense of this chapter. No finite group has this category, since it has infinitely many simple objects.

The groups that we need are given by polynomial equations, as $\operatorname{SL}_2$, or they are limits of such groups. For these limits people also say *pro-algebraic group*. The main theorem in @sec:tnag-main-theorem says that no other groups occur.

::: check chk:tnag-opening
1. Check $\sum S(b_1) b_2 = \varepsilon(b)$ in $H$.
2. How many elements has $\operatorname{SL}_2(\mathbb{F}_2)$? Which matrices $1 + eN$ lie in $\operatorname{SL}_2(\mathbb{F}_2[e])$, where $e^2 = 0$?
3. Find the families $\theta$ of this section for $K = \mathbb{F}_3$. On which $V$ is each of them the identity?
:::
