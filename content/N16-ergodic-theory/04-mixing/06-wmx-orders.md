---
title: Mixing of higher order
---

Szemerédi's theorem asks for points $x, T^n x, T^{2n} x, \dots$ in one set, so for several times at once. In a weakly mixing system we find the averages of such products. The tool controls the mean of a sequence of vectors by its differences.

::: lemma lem:wmx-van-der-corput (Van der Corput)
Let $H$ be a Hilbert space and $(u_n)_{n \ge 0}$ a sequence in $H$ with $\lVert u_n \rVert \le C$. For $h \ge 0$ let $\gamma_h$ be the upper limit of $\big\lvert \frac1N \sum_{n<N} \langle u_{n+h}, u_n \rangle \big\rvert$ as $N \to \infty$. If $\frac1L \sum_{h<L} \gamma_h \to 0$ as $L \to \infty$, then $\big\lVert \frac1N \sum_{n<N} u_n \big\rVert \to 0$ as $N \to \infty$.
:::

This is the **van der Corput difference lemma**.

::: proof
Fix $L \ge 1$ and let $v_n = \frac1L \sum_{h<L} u_{n+h}$. If a sum of $N$ consecutive terms $u_n$ is moved by $h$ places, it changes by at most $2hC$. So $\frac1N \sum_{n<N} u_n$ and $\frac1N \sum_{n<N} v_n$ differ by at most $2LC / N$. By the convexity of the square of the norm,
$$ \Big\lVert \frac1N \sum_{n<N} v_n \Big\rVert^2 \le \frac1N \sum_{n<N} \lVert v_n \rVert^2 = \frac{1}{L^2} \sum_{h, h' < L} \frac1N \sum_{n<N} \langle u_{n+h}, u_{n+h'} \rangle . $$
Let $h \ge h'$. Up to an error of at most $2 h' C^2 / N$ the inner mean is $\frac1N \sum_{n<N} \langle u_{n+h-h'}, u_n \rangle$, and the upper limit of its modulus is $\gamma_{h-h'}$. For $h < h'$ take complex conjugates. For each $h'$ a difference $\lvert h - h' \rvert = j$ occurs at most twice, so
$$ \limsup_{N \to \infty} \Big\lVert \frac1N \sum_{n<N} u_n \Big\rVert^2 \le \frac{1}{L^2} \sum_{h, h' < L} \gamma_{\lvert h - h' \rvert} \le \frac{2}{L} \sum_{j<L} \gamma_j . $$ {#eq:wmx-vdc}
The left side does not depend on $L$. Let $L \to \infty$.
:::

::: theorem thm:wmx-multiple (Averages along several powers)
Let $T$ be weakly mixing, invertible or not, let $k \ge 1$, and let $f_1, \dots, f_k$ be bounded measurable functions. Then in $L^2(\mu)$
$$ \frac1N \sum_{n=0}^{N-1} (f_1 \circ T^n)(f_2 \circ T^{2n}) \cdots (f_k \circ T^{kn}) \to \int f_1 \, d\mu \int f_2 \, d\mu \cdots \int f_k \, d\mu . $$ {#eq:wmx-multiple}
:::

::: proof
We use induction on $k$. The case $k = 1$ is @thm:bkh-von-neumann, since $T$ is ergodic. Let $k \ge 2$.

*Reduction.* Let $a_j = \int f_j \, d\mu$ and $g_j = f_j - a_j$. Replacing the factors one after the other gives
$$ \prod_{j=1}^{k} f_j \circ T^{jn} - \prod_{j=1}^{k} a_j = \sum_{i=1}^{k} \Big( \prod_{j<i} a_j \Big) \, (g_i \circ T^{in}) \prod_{j>i} f_j \circ T^{jn} . $$
Each term on the right is a product of the same form, and its factor $i$ has the integral $0$. So it is enough to show that the means in @eq:wmx-multiple tend to $0$ if $\int f_i \, d\mu = 0$ for some $i$.

*Differences.* Let $u_n = \prod_j f_j \circ T^{jn}$. These functions are bounded by $\prod_j \lVert f_j \rVert_\infty$. For $h \ge 0$ let $F_j = (f_j \circ T^{jh}) \, \overline{f_j}$. Then $\langle u_{n+h}, u_n \rangle$ is the integral of $\prod_j F_j \circ T^{jn}$. This function is $\big( F_1 \prod_{j \ge 2} F_j \circ T^{(j-1)n} \big) \circ T^n$, and $T^n$ keeps $\mu$, so
$$ \langle u_{n+h}, u_n \rangle = \int F_1 \, (F_2 \circ T^n) (F_3 \circ T^{2n}) \cdots (F_k \circ T^{(k-1)n}) \, d\mu . $$ {#eq:wmx-differences}
Now there are $k - 1$ factors that depend on $n$. The induction hypothesis for $F_2, \dots, F_k$, with an inner product with $\overline{F_1}$, gives $\frac1N \sum_{n<N} \langle u_{n+h}, u_n \rangle \to \prod_{j} \int F_j \, d\mu$, so $\gamma_h = \prod_{j} \lvert \langle U^{jh} f_j, f_j \rangle \rvert$.

*Conclusion.* Let $b_m = \lvert \langle U^m f_i, f_i \rangle \rvert$. Then $\gamma_h \le C' b_{ih}$ with the constant $C' = \prod_{j \ne i} \lVert f_j \rVert_\infty^2$. By @eq:wmx-weak-functions and $\int f_i \, d\mu = 0$ the means of $b_m$ tend to $0$. The numbers $ih$ with $h < L$ are among the $m < iL$, so the mean of $b_{ih}$ over $h < L$ is at most $i$ times the mean of $b_m$ over $m < iL$, and it tends to $0$. So @lem:wmx-van-der-corput gives $\frac1N \sum_{n<N} u_n \to 0$.
:::

Take $f_1 = \dots = f_k = 1_A$ and the inner product with $1_A$. In a weakly mixing system
$$ \frac1N \sum_{n=0}^{N-1} \mu(A \cap T^{-n}A \cap \dots \cap T^{-kn}A) \to \mu(A)^{k+1} . $$ {#eq:wmx-szemeredi}
So if $\mu(A) > 0$, then some point of $A$ comes back to $A$ after $n, 2n, \dots, kn$ steps, for some $n \ge 1$. Chapter 11 proves this for all systems and derives Szemerédi's theorem from it. For @eq:wmx-multiple ergodic systems are not enough. For $R_\alpha$, $f_1 = e_2$ and $f_2 = e_{-1}$ each term is $e_{2}(x + n\alpha) e_{-1}(x + 2n\alpha) = e_1(x)$, so the limit is $e_1$ and not $0$.

::: definition def:wmx-order-k (Mixing of order k)
Let $k \ge 2$. A system is **mixing of order k** if $\mu(A_1 \cap T^{-n_2}A_2 \cap \dots \cap T^{-n_k}A_k) \to \mu(A_1) \cdots \mu(A_k)$ for all $A_1, \dots, A_k \in \mathcal{B}$ as all the gaps $n_2, n_3 - n_2, \dots, n_k - n_{k-1}$ tend to infinity.
:::

Order $2$ is mixing. The doubling map and the Bernoulli shifts are mixing of each order (@exr:wmx-doubling-orders). Nobody knows a mixing system that is not mixing of order $3$. A preprint of OpenAI, dated September 23, 2026, claims that each mixing system is mixing of every order [@openai2026ai]. It is not refereed at the time of writing, and this chapter does not use it.

::: check chk:wmx-orders
1. Let $H = \mathbb{C}$ and $u_n = e^{2 \pi i n^2 \alpha}$ with irrational $\alpha$. Find $\gamma_h$ for $h \ge 1$. What does @lem:wmx-van-der-corput say about $n^2 \alpha \bmod 1$?
2. Write @eq:wmx-differences for $k = 2$ and check it.
:::
