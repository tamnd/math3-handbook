---
title: Interior regularity
---

## Two derivatives

::: theorem thm:edq-interior (Interior regularity)
Let $L$ be uniformly elliptic with bounded coefficients, let $A$ be Lipschitz on $U$, and let $f \in L^2(U)$. Let $u \in H^1(U)$ be a weak solution of $Lu = f$ in $U$. Then $u \in H^2(V)$ for each open $V \Subset U$, and
$$ \lVert u \rVert_{H^2(V)} \le C \big( \lVert f \rVert_{L^2(U)} + \lVert u \rVert_{L^2(U)} \big) . $$ {#eq:edq-interior}
The constant $C$ depends only on $U$, $V$, $a_0$, the Lipschitz constant of $A$ and the bounds of the coefficients. The equation holds almost everywhere in $U$:
$$ -\sum_{i,j} a_{ij} \, \partial_{ij} u - \sum_{i,j} (\partial_i a_{ij}) \, \partial_j u + b \cdot \nabla u + cu = f . $$ {#eq:edq-pointwise}
:::

::: proof
*The lower terms.* Put $g = f - b \cdot \nabla u - cu$. Then $g \in L^2(U)$, and $u$ is a weak solution of $-\operatorname{div}(A \nabla u) = g$. Choose open sets $V \Subset W \Subset W' \Subset U$. In this proof $C$ depends only on the data listed in the theorem, and may change from line to line.

*The test function.* Let $\zeta \in C_c^\infty(W)$ with $0 \le \zeta \le 1$ and $\zeta = 1$ on $V$. Fix $k$, let $|h| > 0$ be small, and let $w = D_k^h u$. We test with
$$ v = -D_k^{-h} (\zeta^2 w) . $$
This is a sum of shifted functions of $H^1$ with compact support in $W$, so $v \in H_0^1(W)$. By rules 2 and 3 of @lem:edq-rules
$$ \int A \nabla u \cdot \nabla v \, dx = -\int A \nabla u \cdot D_k^{-h} \nabla (\zeta^2 w) \, dx = \int D_k^h (A \nabla u) \cdot \nabla (\zeta^2 w) \, dx . $$
By rule 1, $D_k^h (A \nabla u) = A^h \nabla w + (D_k^h A) \nabla u$. Here $A^h$ satisfies @eq:ewk-elliptic with the same constants, and $|D_k^h A| \le K$ for the Lipschitz constant $K$ of $A$. So the weak equation is
$$ \int \zeta^2 A^h \nabla w \cdot \nabla w \, dx = -\int 2 \zeta w \, A^h \nabla w \cdot \nabla \zeta \, dx - \int (D_k^h A) \nabla u \cdot \nabla (\zeta^2 w) \, dx + \int g v \, dx . $$ {#eq:edq-main}

*The bound.* Let $E = \int \zeta^2 |\nabla w|^2 \, dx$ and $F = \int_W (|\nabla u|^2 + g^2) \, dx$. The left side is at least $a_0 E$. By @eq:edq-easy the norms of $\zeta w$ and $w \nabla \zeta$ are at most $C \lVert \nabla u \rVert_{L^2(W)}$. So the first term on the right is at most $C \sqrt{E} \sqrt{F}$. Since $\nabla (\zeta^2 w) = \zeta^2 \nabla w + 2 \zeta w \nabla \zeta$ has a norm of at most $\sqrt E + C \sqrt F$, the second term is at most $C \sqrt F (\sqrt E + \sqrt F)$. By @eq:edq-easy again
$$ \lVert v \rVert \le \lVert \partial_k (\zeta^2 w) \rVert \le \sqrt E + C \sqrt F , $$
so the third term has the same bound. Together $a_0 E \le C \sqrt F (\sqrt E + \sqrt F) \le \frac{a_0}{2} E + C F$, that is, $E \le C F$.

*The limit.* We have shown $\lVert D_k^h \nabla u \rVert_{L^2(V)}^2 \le E \le CF$ for all small $h$. By part 2 of @prop:edq-quotients on the open set $V$ the derivatives $\partial_k \nabla u$ are in $L^2(V)$, with $\lVert D^2 u \rVert_{L^2(V)}^2 \le CF$.

*The norm of the gradient.* It remains to show $\lVert \nabla u \rVert_{L^2(W)} \le C ( \lVert f \rVert + \lVert u \rVert )$. Test $Lu = f$ with $\eta^2 u$, where $\eta \in C_c^\infty(W')$ and $\eta = 1$ on $W$. As in the proof of @prop:edq-caccioppoli all terms with $\nabla u$ on the right side are absorbed, also $\int |b| \, |\nabla u| \, \eta^2 |u| \, dx \le \frac{a_0}{4} \int \eta^2 |\nabla u|^2 \, dx + C \lVert u \rVert^2$.

*The equation.* The field $A \nabla u$ has weak derivatives in $L^2(V)$ by the product rule. (Approximate $\nabla u$ by smooth functions.) So for $\varphi \in C_c^\infty(V)$ the weak equation is $\int (-\operatorname{div}(A \nabla u) - g) \, \varphi \, dx = 0$, and this gives @eq:edq-pointwise.
:::

The step from $E \le C \sqrt F (\sqrt E + \sqrt F)$ to $E \le C F$ is worth a second look. The unknown second derivatives appear on both sides, but on the right only to the first power. This is where ellipticity enters. For the wave equation the quadratic form of $\nabla w$ has no sign, and the argument stops at once. It must stop, because solutions of the wave equation carry corners along forever.

## Repeat the step

::: theorem thm:edq-interior-smooth (Interior regularity of higher order)
Let $k \ge 0$ be an integer. Let $a_{ij}$, $b_i$ and $c$ be of class $C^{k+1}$ on $U$, and let $f \in H^k(V)$ for each open $V \Subset U$. Let $u \in H^1(U)$ be a weak solution of $Lu = f$ in $U$. Then $u \in H^{k+2}(V)$ for each open $V \Subset U$. If the coefficients and $f$ are in $C^\infty(U)$, then $u \in C^\infty(U)$ after a change on a null set.
:::

::: proof
*Induction.* For $k = 0$ apply @thm:edq-interior on sets $W \Subset U$; on $W$ the coefficients are bounded and Lipschitz. Let $k \ge 1$, and let the statement be true for $k - 1$, for all equations of this kind. Then $u \in H^{k+1}(V)$ for each $V \Subset U$. Fix an index $l$ and put $w = \partial_l u$. For $\varphi \in C_c^\infty(U)$ we test the equation with $-\partial_l \varphi$ and integrate by parts:
$$ \int_U A \nabla w \cdot \nabla \varphi \, dx = \int_U g \varphi \, dx , \qquad g = \partial_l (f - b \cdot \nabla u - cu) + \operatorname{div} \big( (\partial_l A) \nabla u \big) . $$ {#eq:edq-differentiated}
Here $\partial_l f \in H^{k-1}$. The function $b \cdot \nabla u + cu$ is in $H^k$, since $u \in H^{k+1}$, and so is $(\partial_l A) \nabla u$, since $\partial_l A$ is of class $C^k$. All this holds on each $V \Subset U$. So $g \in H^{k-1}(V)$, and $w$ is a weak solution of $-\operatorname{div}(A \nabla w) = g$. By the statement for $k - 1$, $w \in H^{k+1}(V)$. This holds for each $l$, so $u \in H^{k+2}(V)$.

*Smooth data.* Now $u \in H^k(B)$ for all $k$ and each ball $B \Subset U$. By part 3 of @thm:esm-embedding $u$ is equal almost everywhere to a function in $C^m(\bar B)$ for each $m$.
:::

This is **interior regularity**: inside $U$ the solution has two derivatives more than $f$, measured in $L^2$, as long as the coefficients permit it. The induction is also called bootstrapping (@fig:edq-bootstrap).

::: figure fig:edq-bootstrap {fig=n11-edq-bootstrap width=0.95}
The steps of the induction. (a) Each use of the theorem lifts $u$ from $H^{k+1}$ to $H^{k+2}$, as long as $f$ is in $H^k$ and the coefficients are smooth enough. (b) For the equation $-\Delta u = \lambda u$ the right side rises with the solution, so two derivatives are won in each step.
:::

The statement is local. Nothing is assumed about $\partial U$ or about the boundary values, and a bad point of $f$ spoils $u$ only near this point.

::: example ex:edq-eigenfunctions (Eigenfunctions are smooth inside)
Let $U$ be any bounded open set, with a boundary as rough as we like. Let $u \in H_0^1(U)$ be a weak solution of $-\Delta u = \lambda u$. Here $f = \lambda u$. Since $u \in H^1$, we get $u \in H^3(V)$, then $u \in H^5(V)$, and so on. So $u \in C^\infty(U)$. N9 needed an extra variable and Weyl's lemma for this step. The argument here works for every operator with smooth coefficients.
:::

For the Laplace operator Weyl's lemma (@thm:plp-weyl) says more: a locally integrable function that is harmonic in the sense of distributions is smooth. @thm:edq-interior-smooth asks for $u \in H^1(U)$, but it allows variable coefficients and a right side.

::: pitfall pit:edq-continuous-data (Continuous data are not enough)
One could hope that $u$ is of class $C^2$ if $f$ is continuous. This is false. In the plane there are a continuous $f$ and a weak solution of $-\Delta u = f$ whose second derivative $\partial_{12} u$ is not bounded. The scale $H^k$ gives two derivatives each time, the scale $C^k$ does not. Chapter 6 shows that Hölder spaces behave as well as $H^k$, and Chapter 7 shows the same for $L^p$ with $1 < p < \infty$.
:::

::: check chk:edq-interior
1. Let $f \in L^2(\mathbb{R}^3)$ and let $u$ be a weak solution of $-\Delta u = f$ in $\mathbb{R}^3$. Is $u$ continuous? Is it for $f \in L^2(\mathbb{R}^4)$?
2. Where does the proof of @thm:edq-interior use that $A$ is Lipschitz?
3. Let $f = 1$ in the left half of a disc and $f = 0$ in the right half. In which $H^k$ inside the disc is the solution of $-\Delta u = f$ certainly? Where is it smooth?
4. Why is $v = -D_k^{-h} (\zeta^2 D_k^h u)$ better than $v = -D_k^{-h} D_k^h u$?
:::
