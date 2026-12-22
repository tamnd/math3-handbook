---
title: The Calderón-Zygmund inequality
---

## Between one and two

We have a weak bound for $p = 1$ and a bound for $p = 2$. All exponents between them follow. The idea is one more cut: at each height $t$ the large values of $f$ go to $p = 1$ and the small ones to $p = 2$.

::: lemma lem:ecz-interpolation (Interpolation from a weak bound)
Let $S$ be a linear map from $L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$ to $L^2(\mathbb{R}^n)$ with
$$ \big| \{ |Sf| > t \} \big| \le \frac{C_1}{t} \lVert f \rVert_1 , \qquad \lVert Sf \rVert_2 \le C_2 \lVert f \rVert_2 \qquad \text{for all } f \text{ and } t > 0 . $$
Let $1 < p < 2$. Then
$$ \lVert Sf \rVert_p^p \le \Big( \frac{2 C_1 \, p}{p - 1} + \frac{4 C_2^2 \, p}{2 - p} \Big) \lVert f \rVert_p^p \qquad \text{for all } f \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n) . $$ {#eq:ecz-interpolation}
:::

::: proof
For $t > 0$ let $f = f_1 + f_2$ with $f_1 = f$ where $|f| > t$ and $f_1 = 0$ elsewhere. Both parts are in $L^1 \cap L^2$. Where $|Sf| > t$, one of $|S f_1|$ and $|S f_2|$ is above $\frac t2$. So
$$ \big| \{ |Sf| > t \} \big| \le \frac{2 C_1}{t} \int_{\{ |f| > t \}} |f| \, dx + \frac{4 C_2^2}{t^2} \int_{\{ |f| \le t \}} f^2 \, dx . $$
Multiply by $p t^{p-1}$ and integrate over $t > 0$. By @prop:fub-layer-cake for $|Sf|^p$ and a change of variables, the left side becomes $\lVert Sf \rVert_p^p$. On the right change the order of the integrals:
$$ \lVert Sf \rVert_p^p \le 2 C_1 p \int |f| \int_0^{|f(x)|} t^{p-2} \, dt \, dx + 4 C_2^2 \, p \int f^2 \int_{|f(x)|}^\infty t^{p-3} \, dt \, dx . $$
The inner integrals are $\frac{|f|^{p-1}}{p-1}$ and $\frac{|f|^{p-2}}{2-p}$, because $1 < p < 2$.
:::

The two integrals show why the end points are not included. At $p = 1$ the first one diverges at $t = 0$. At $p = 2$ the second one diverges at infinity, although the bound there is true.

## The other side of two

For $p > 2$ we use duality. The operator $T$ can be moved from one factor of an integral to the other. So a bound in $L^{p'}$ gives a bound in $L^p$ with the same constant. @fig:ecz-interpolation shows the whole way.

::: figure fig:ecz-interpolation {fig=n11-ecz-interpolation width=0.85}
The way through the exponents on the line of $\frac1p$. The point $\frac1p = \frac12$ is Plancherel's theorem, and $\frac1p = 1$ has only the weak bound (open circle). Interpolation gives the open interval between them. The reflection $\frac1p \mapsto 1 - \frac1p$ is duality. At $\frac1p = 0$ there is no bound.
:::

::: theorem thm:ecz-inequality (Calderón-Zygmund inequality)
Let $1 < p < \infty$. There is a constant $C$ that depends only on $n$ and $p$ with
$$ \lVert Tf \rVert_p \le C \lVert f \rVert_p \qquad \text{for all } f \in L^p(\mathbb{R}^n) \cap L^2(\mathbb{R}^n) . $$ {#eq:ecz-operator-lp}
So $T$ has a continuous extension to $L^p(\mathbb{R}^n)$. For all $u \in W^{2,p}(\mathbb{R}^n)$ the **Calderón-Zygmund inequality** holds:
$$ \lVert D^2 u \rVert_p \le C \, \lVert \Delta u \rVert_p . $$ {#eq:ecz-inequality}
:::

::: proof
*$1 < p < 2$.* For $f \in L^1 \cap L^2$ this is @lem:ecz-interpolation with @thm:ecz-weak-bound and @prop:ecz-operator. For $f \in L^p \cap L^2$ let $f_k = f$ on $B_k$ and $f_k = 0$ outside. Then $f_k \in L^1 \cap L^2$ and $f_k \to f$ in $L^p$ and in $L^2$. A subsequence of $T f_k$ converges to $Tf$ almost everywhere, and Fatou's lemma gives @eq:ecz-operator-lp.

*$p > 2$.* Let $f \in L^p \cap L^2$. For $g \in L^{p'} \cap L^2$
$$ \Big| \int (Tf) \, g \, dx \Big| = \Big| \int f \, (Tg) \, dx \Big| \le \lVert f \rVert_p \, \lVert Tg \rVert_{p'} \le C \lVert f \rVert_p \, \lVert g \rVert_{p'} . $$
So $g \mapsto \int (Tf) g \, dx$ extends to a functional on $L^{p'}(\mathbb{R}^n)$ with a norm of at most $C \lVert f \rVert_p$. By @thm:refl-lp-dual it is given by a function $h \in L^p$ with $\lVert h \rVert_p \le C \lVert f \rVert_p$. Since $\int (Tf - h) g \, dx = 0$ for all bounded $g$ with compact support, $Tf = h$ almost everywhere.

*The inequality for $u$.* Let $u \in C_c^\infty(\mathbb{R}^n)$. By @prop:ecz-operator $\partial_{ij} u = -T_{ij}(\Delta u)$. Sum over $i$ and $j$. By @prop:esb-local-approximation these functions are dense in $W^{2,p}(\mathbb{R}^n)$, and both sides of @eq:ecz-inequality are continuous in this space.
:::

The constant must grow at both ends, because of @prop:ecz-endpoint. For $n = 2$ and $T_{12}$ the least constant is known (@sec:ecz-computing).

::: example ex:ecz-disc (A bounded right side)
Let $n = 2$ and $u = \zeta \, xy \log r$ with $\zeta \in C_c^\infty(B_1)$ and $\zeta = 1$ on $B_{1/2}$. Then $\Delta u$ is bounded, so $\Delta u \in L^p$ for every $p$. The function $u$ is in $H^2(\mathbb{R}^2)$, so $\partial_{ij} u = -T_{ij}(\Delta u)$. By @eq:ecz-operator-lp all second derivatives are in $L^p$ for $2 \le p < \infty$, and so for every $p < \infty$, since $u$ has compact support. This fits with $\partial_{12} u = \log r + O(1)$, because
$$ \int_{B_{1/2}} |\log r|^p \, dx = 2\pi \int_{\log 2}^\infty s^p e^{-2s} \, ds < \infty . $$
For large $p$ the $p$-th root of the right side is close to $\frac{p}{2e}$, by Stirling's formula. So $\lVert \partial_{12} u \rVert_p$ grows like a multiple of $p$, and so must $C$.
:::

## Constant coefficients

Let $A_0$ be a constant symmetric matrix that satisfies @eq:ewk-elliptic with the constants $a_0$ and $a_1$. We write $A_0 : D^2 u = \sum_{i,j} (A_0)_{ij} \, \partial_{ij} u$. A linear change of variables turns this into the Laplacian. Let $R$ be the positive square root of $A_0$ and $v(x) = u(Rx)$. Then $D^2 v(x) = R \, D^2 u(Rx) \, R$, and the trace of this matrix is $(A_0 : D^2 u)(Rx)$. So @eq:ecz-inequality for $v$ gives
$$ \lVert D^2 u \rVert_p \le C_0 \, \lVert A_0 : D^2 u \rVert_p \qquad \text{for } u \in W^{2,p}(\mathbb{R}^n) , $$ {#eq:ecz-constant}
where $C_0$ depends only on $n$, $p$, $a_0$ and $a_1$. The factor $\det R$ from the change of variables is on both sides.

There is a half-space version. Let $\mathbb{R}^n_+ = \{ x_n > 0 \}$, and let $u \in W^{2,p}(\mathbb{R}^n_+)$ have trace $0$.

::: lemma lem:ecz-half-space (The half-space)
Let $1 < p < \infty$. Let $u \in W^{2,p}(\mathbb{R}^n_+)$ be $0$ outside a bounded set, with trace $0$ on $\{ x_n = 0 \}$. Then
$$ \lVert D^2 u \rVert_{L^p(\mathbb{R}^n_+)} \le C_0 \, \lVert A_0 : D^2 u \rVert_{L^p(\mathbb{R}^n_+)} , $$ {#eq:ecz-half-space}
where $C_0$ depends only on $n$, $p$, $a_0$ and $a_1$.
:::

::: proof
*The Laplacian.* Let $\tilde u(x', x_n) = u(x', x_n)$ for $x_n > 0$ and $\tilde u(x', x_n) = -u(x', -x_n)$ for $x_n < 0$. We show that $\tilde u \in W^{2,p}(\mathbb{R}^n)$ and that $\Delta \tilde u$ is the odd extension of $\Delta u$. Then @eq:ecz-inequality for $\tilde u$ gives the claim, and all norms on $\mathbb{R}^n$ are $2^{1/p}$ times the norms on $\mathbb{R}^n_+$.

If $w \in W^{1,p}(\mathbb{R}^n_+)$ has trace $0$, then its odd extension $\tilde w$ is in $W^{1,p}(\mathbb{R}^n)$. For $\varphi \in C_c^\infty(\mathbb{R}^n)$ integrate by parts on both sides of the plane with @cor:esb-green, on half-balls that contain the support of $\varphi$ in $\mathbb{R}^n_\pm$ and on its boundary. The integrals over the plane contain the trace of $w$, so they are $0$. The derivative $\partial_i \tilde w$ is the odd extension of $\partial_i w$ for $i < n$, and $\partial_n \tilde w$ is the even extension of $\partial_n w$. An even extension of a function in $W^{1,p}(\mathbb{R}^n_+)$ is always in $W^{1,p}(\mathbb{R}^n)$, because the two integrals over the plane cancel.

Use this for $w = u$. For $i < n$ the derivative $\partial_i u$ has trace $0$: the difference quotients $D_i^h u$ have trace $0$, and they converge to $\partial_i u$ in $W^{1,p}(\mathbb{R}^n_+)$. So its odd extension is in $W^{1,p}(\mathbb{R}^n)$. The even extension of $\partial_n u$ is there too. Hence $\tilde u \in W^{2,p}(\mathbb{R}^n)$. The second derivatives $\partial_{ii} \tilde u$ with $i < n$ are odd. The function $\partial_{nn} \tilde u$ is the derivative of an even function, so it is odd too.

*A general matrix.* Take the linear map $S$ from the proof of @lem:esc-half-decay with $S A_0 S^T = I$, which maps the half-space to itself. For $v$ with $u(x) = v(Sx)$ we have $D^2 u(x) = S^T D^2 v(Sx) \, S$ and $(A_0 : D^2 u)(x) = \Delta v(Sx)$. Now use the first part for $v$.
:::

::: check chk:ecz-inequality
1. Let $S$ satisfy the hypotheses of @lem:ecz-interpolation with $C_1 = C_2 = 1$. Which bound do you get for $p = \frac32$?
2. Prove $\lVert \Delta u \rVert_p \le C(n) \lVert D^2 u \rVert_p$. Which constant do you get for $p = 2$?
3. Let $\Delta u \in L^p$ for a $u \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$. Does $D^2 u \in L^p$ follow? Try harmonic polynomials.
4. Why does the proof of @lem:ecz-half-space fail for a function $u$ with the trace $1$ near $0$?
:::
