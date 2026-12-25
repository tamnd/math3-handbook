---
title: Fourier series on a compact group
---

On the circle $f = \sum_m c_me^{imt}$ with $c_m = \int f(t)\,e^{-imt} \, \frac{dt}{2\pi}$. The term $c_me^{imt}$ is the convolution of $f$ with the character $e^{imt}$, and in this form the formula holds for each compact group.

For $f \in L^2(G)$ and $V \in \widehat G$ the Fourier coefficient is no number but a linear map,
$$ \hat f(V) = \int_G f(g)\,g^{-1}|_V \, dg \colon V \to V . $$ {#eq:pewe-fourier-coefficient}
Since $\operatorname{tr}\big( x^{-1}g|_V \big) = \chi_V(x^{-1}g)$, it gives the convolution with the character:
$$ (f * \chi_V)(g) = \int_G f(x)\,\chi_V(x^{-1}g) \, dx = \operatorname{tr}\big( \hat f(V)\,g|_V \big) . $$ {#eq:pewe-part}

::: theorem thm:pewe-plancherel (Fourier series and the norm) {lean="none: the proof needs the Peter-Weyl theorem, which this library has not stated yet"}
Let $G$ be a compact group.

1. The functions $\sqrt{d_V}\,\langle e_i, ge_j \rangle$, for all $V \in \widehat G$ and an orthonormal basis $(e_i)$ of each $V$, are a complete orthonormal system of $L^2(G)$. The set $\widehat G$ is finite or countable.
2. For each $V \in \widehat G$ the map $f \mapsto d_V \, f * \chi_V$ is the orthogonal projection of $L^2(G)$ onto $\mathcal{M}(V)$. For each $f \in L^2(G)$
$$ f = \sum_{V \in \widehat G} d_V \, f * \chi_V , $$ {#eq:pewe-series}
where the series converges in $L^2(G)$, in any order.
3. For $f, h \in L^2(G)$
$$ \lVert f \rVert^2 = \sum_{V \in \widehat G} d_V \operatorname{tr}\big( \hat f(V)^*\hat f(V) \big) , \qquad \widehat{f * h}(V) = \hat h(V)\,\hat f(V) . $$ {#eq:pewe-plancherel}
:::

::: proof
1\. The functions are orthonormal by @thm:pewe-orthogonality. A function that is orthogonal to all of them is orthogonal to $\mathcal{R}(G)$, which is dense by @thm:pewe-peter-weyl. So it is $0$. The space $C(G)$ is separable for the maximum norm (@cor:sw-separable), so $L^2(G)$ is separable, and an orthonormal system in it is at most countable.

2\. By @eq:pewe-character-convolution the map is the identity on $\mathcal{M}(V)$ and $0$ on $\mathcal{M}(V')$ for $V' \ne V$ in $\widehat G$. It is continuous, because $\lVert f * \chi_V \rVert \le \lVert f \rVert\,\lVert \chi_V \rVert$. The orthogonal projection onto $\mathcal{M}(V)$ has the same values on the dense sum $\mathcal{R}(G)$, so the two maps are equal. The series is the expansion of $f$ in the complete system of part 1 (@thm:hilb-parseval), with the finitely many terms of each block put together.

3\. Let $a_{ij}$ be the entries of $A = \hat f(V)$ in an orthonormal basis. Then $\operatorname{tr}(Ag|_V) = \sum_{i,j} a_{ij}\,\langle e_j, ge_i \rangle$. By orthogonality its squared norm is $\sum_{i,j} |a_{ij}|^2/d_V = \operatorname{tr}(A^*A)/d_V$. So $\lVert d_V \, f * \chi_V \rVert^2 = d_V\operatorname{tr}(A^*A)$, and the sum over $V$ is $\lVert f \rVert^2$. For the second formula put $g = xy$ in
$$ \int_G\int_G f(x)\,h(x^{-1}g)\,g^{-1}|_V \, dx \, dg = \int_G\int_G f(x)\,h(y)\,y^{-1}x^{-1}|_V \, dx \, dy = \hat h(V)\,\hat f(V) . $$
:::

The first formula of @eq:pewe-plancherel is the [Plancherel formula]{.idx} of a compact group. In the second the order of the factors is reversed. For a finite group with $N$ elements $L^2(G)$ has the dimension $N$, so part 1 gives $\sum_V d_V^2 = N$.

## Class functions

::: corollary cor:pewe-class-functions (Characters are a basis of the class functions) {lean="none: the proof needs the Peter-Weyl theorem, which this library has not stated yet"}
Let $f \in L^2(G)$ be a class function: for each $x \in G$ we have $f(xgx^{-1}) = f(g)$ for almost all $g$. Then in $L^2(G)$
$$ f = \sum_{V \in \widehat G} \langle \chi_V, f \rangle\,\chi_V , \qquad \lVert f \rVert^2 = \sum_{V \in \widehat G} |\langle \chi_V, f \rangle|^2 . $$ {#eq:pewe-class-series}
So the characters $\chi_V$ with $V \in \widehat G$ are a complete orthonormal system of the space of the class functions in $L^2(G)$.
:::

::: proof
The substitution $g \to x^{-1}gx$ gives $x\hat f(V)x^{-1} = \int f(g)\,(xgx^{-1})^{-1}|_V \, dg = \hat f(V)$. So $\hat f(V)$ is a scalar by Schur's lemma. Its trace is $\int f\,\overline{\chi_V} \, dg = \langle \chi_V, f \rangle$. Hence $d_V \, f * \chi_V = d_V\operatorname{tr}(\hat f(V)\,g|_V) = \langle \chi_V, f \rangle\,\chi_V$. Now use parts 1 and 2 of the theorem.
:::

::: example ex:pewe-angle (The angle of a rotation)
Let $f$ be the angle $\theta \in [0, \pi]$ of a rotation. This is a class function on $SO(3)$. With the density $(1 - \cos\theta)/\pi$ and $\chi_{2l} = 1 + 2\cos\theta + \dots + 2\cos l\theta$, its coefficients $c_l = \langle \chi_{2l}, f \rangle$ are integrals of $\theta$ times a cosine. In $(1 - \cos\theta)\chi_{2l} = \cos l\theta - \cos(l + 1)\theta$ all other terms cancel. For $l \ge 1$ we have $\int_0^\pi \theta\cos l\theta \, d\theta = ((-1)^l - 1)/l^2$. So
$$ c_0 = \frac\pi2 + \frac2\pi , \qquad c_l = -\frac{2}{\pi l^2} \; (l \text{ odd}) , \qquad c_l = \frac{2}{\pi(l + 1)^2} \; (l \ge 2 \text{ even}) . $$ {#eq:pewe-angle}
The coefficient $c_0$ is the mean angle, $2.2074$ radians or $126.48^\circ$. The norm formula is a check: $\sum_l c_l^2$ must be the mean of $\theta^2$, which is $\frac{\pi^2}3 + 2 = 5.2899$. The terms with $l \le 2$ give already $5.2830$.
:::

## Smooth functions

The convergence in $L^2(G)$ says nothing about single points. For smooth functions on a Lie group we get more.

::: proposition prop:pewe-smooth-series (Uniform convergence) {lean="none: the proof needs the Peter-Weyl theorem, which this library has not stated yet"}
Let $G$ be a compact Lie group and $f \in C^\infty(G)$. Then the series @eq:pewe-series converges uniformly to $f$: for each $\varepsilon > 0$ there is a finite set $F_0 \subseteq \widehat G$ such that $\lVert f - S_Ff \rVert_\infty \le \varepsilon$ for $S_Ff = \sum_{V \in F} d_V \, f * \chi_V$ and each finite $F \supseteq F_0$. The same holds for all derivatives $X_1 \cdots X_mf$ with left-invariant fields $X_1, \dots, X_m$.
:::

::: proof
*Step 1: derivatives.* A left-invariant field acts by $(Xf)(g) = \frac{d}{dt}f(g\exp tX)\big|_{t=0}$. The functions in $\mathcal{M}(V)$ are smooth, by @thm:gexp-continuous-smooth. As $\chi_V$ is a class function, $(f * \chi_V)(g) = (\chi_V * f)(g) = \int \chi_V(x)\,f(x^{-1}g) \, dx$. Under the integral $X$ acts on $f$, so $X(f * \chi_V) = (Xf) * \chi_V$. Therefore $XS_Ff = S_FXf$, and the same holds for a product of several fields.

*Step 2: a bound for the maximum.* Let $Y_1, \dots, Y_d$ be a basis of the left-invariant fields, $d = \dim G$. We claim that there is a constant $C$ with
$$ \lVert u \rVert_\infty \le C\sum_{m=0}^d \sum_{i_1, \dots, i_m} \lVert Y_{i_1} \cdots Y_{i_m}u \rVert \qquad \text{for all } u \in C^\infty(G) . $$ {#eq:pewe-sobolev}
Cover $G$ by finitely many charts, and take a [[smooth-partition-of-unity|smooth partition of unity]] $\psi_1, \dots, \psi_r$ whose functions have compact supports in the charts (@thm:pou-partition-exists). In coordinates $w = \psi_au$ is a smooth function of compact support on $\mathbb{R}^d$. So $w(x)$ is the integral of $\partial_1 \cdots \partial_dw$ over all $y$ with $y_i \le x_i$ for each $i$, and $|w(x)| \le \int_{\mathbb{R}^d} |\partial_1 \cdots \partial_dw| \, dy$.

In the chart each $\partial_i$ is a combination of $Y_1, \dots, Y_d$ with smooth coefficients. So $\partial_1 \cdots \partial_d(\psi_au)$ is a sum of terms $c\,Y_{i_1} \cdots Y_{i_m}u$ with $m \le d$ and smooth functions $c$ of compact support in the chart. There $dy$ is a smooth function times $dg$. So the integral is at most a constant times the sum of the integrals $\int |Y_{i_1} \cdots Y_{i_m}u| \, dg \le \lVert Y_{i_1} \cdots Y_{i_m}u \rVert$. Add the bounds for $\psi_1u, \dots, \psi_ru$.

*Step 3.* Take $u = f - S_Ff$. By Step 1 each term in @eq:pewe-sobolev is $\lVert h - S_Fh \rVert$ for one of finitely many smooth functions $h = Y_{i_1} \cdots Y_{i_m}f$. By @thm:pewe-plancherel these norms are as small as we like, if $F$ contains a suitable finite set. For the derivatives use $X_1 \cdots X_mf$ in place of $f$.
:::

::: check chk:pewe-plancherel
1. Write down $\hat f(V)$ for $f = \chi_U$ with $U \in \widehat G$.
2. What does $\lVert f \rVert^2 = \sum_V d_V\operatorname{tr}(\hat f(V)^*\hat f(V))$ say for $G = U(1)$?
3. Let $f \in C(G)$ with $\int_G f\,\varphi \, dg = 0$ for all $\varphi$ in all $\mathcal{M}(V)$ with $V$ nontrivial. What is $f$?
:::
