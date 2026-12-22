---
title: Kernels and the weak bound
---

What must a kernel satisfy so that the bad parts do no harm? Let $b$ be a function on a cube $Q$ with center $z$ and with $\int b \, dy = 0$. Far from $Q$ we can subtract a constant from the kernel:
$$ \int_Q K(x, y) \, b(y) \, dy = \int_Q \big( K(x, y) - K(x, z) \big) \, b(y) \, dy . $$ {#eq:hcz-subtract}
So only the change of $K$ over the cube counts. For $K(x, y) = \frac{1}{\pi (x - y)}$ on the line, the kernel has the size $\frac{1}{|x|}$ far from $0$, but its change over $[-1, 1]$ has the size $\frac{1}{|x|^2}$. The second function is integrable far from the interval, and the first is not. @fig:hcz-cancellation shows this for one $b$.

::: figure fig:hcz-cancellation {fig=n13-hcz-cancellation width=0.95}
Left: the function $b$ with the values $1$ on $[-1, 0)$ and $-1$ on $[0, 1)$, and its Hilbert transform. Right, with logarithmic scales: $|Hb(x)|$ and, for the block $|b| = 1_{[-1, 1)}$ without cancellation, $|H|b|(x)|$. For large $x$ they behave like $\frac{1}{\pi x^2}$ and $\frac{2}{\pi x}$, so the slopes are $-2$ and $-1$.
:::

From now on a kernel is a Borel function $K$ on the set of the pairs $(x, y)$ in $\mathbb{R}^n \times \mathbb{R}^n$ with $x \ne y$ that is bounded on the set where $|x - y| \ge d$, for each $d > 0$. Then $\int |K(x, y) f(y)| \, dy < \infty$ if $f \in L^1$ is $0$ outside a compact set $E$ and $x \notin E$.

::: definition def:hcz-hormander (Hörmander's condition) {lean="none: Mathlib has no conditions on singular kernels"}
A kernel $K$ satisfies **Hörmander's condition** with the constant $A$ if
$$ \int_{|x - z| > 2|y - z|} |K(x, y) - K(x, z)| \, dx \le A \qquad \text{for all } y, z \in \mathbb{R}^n . $$ {#eq:hcz-hormander}
:::

For $K(x, y) = k(x - y)$ put $z = 0$ by a translation. Then the condition is $\int_{|x| > 2|y|} |k(x - y) - k(x)| \, dx \le A$ for all $y$. In most examples we check stronger bounds at each point.

::: definition def:hcz-kernel (Calderón-Zygmund kernel) {lean="none: Mathlib has no singular kernels; the Carleson project defines them"}
A kernel $K$ is a **Calderón-Zygmund kernel** with the constants $A$ and $\delta$, $0 < \delta \le 1$, if

1. $|K(x, y)| \le A \, |x - y|^{-n}$ for all $x \ne y$;
2. $|K(x, y) - K(x, z)| \le A \, \frac{|y - z|^\delta}{|x - z|^{n + \delta}}$ if $|x - z| > 2 |y - z|$;
3. $|K(x, y) - K(w, y)| \le A \, \frac{|x - w|^\delta}{|x - y|^{n + \delta}}$ if $|x - y| > 2 |x - w|$.
:::

By @prop:cvar-power-integrable, with $r = |y - z|$, condition 2 gives
$$ \int_{|x - z| > 2r} |K(x, y) - K(x, z)| \, dx \le A \, r^\delta \, \frac{n \omega_n}{\delta} (2r)^{-\delta} = \frac{n \omega_n}{2^\delta \delta} \, A . $$ {#eq:hcz-kernel-hormander}
So a Calderón-Zygmund kernel satisfies Hörmander's condition, and by condition 3 the kernel $K(y, x)$ does so too. A function $k \in C^1(\mathbb{R}^n \setminus \{0\})$ with $|k(x)| \le A |x|^{-n}$ and $|\nabla k(x)| \le A |x|^{-n-1}$ gives a Calderón-Zygmund kernel $k(x - y)$ with $\delta = 1$, by @exr:hcz-gradient.

::: definition def:hcz-operator (Operators with a kernel off the diagonal) {lean="none: Mathlib has no singular kernels; the Carleson project has a related definition"}
Let $T$ be a bounded linear operator on $L^2(\mathbb{R}^n)$, and let $K$ be a kernel. $T$ has the kernel $K$ off the diagonal if for each compact set $E$ and each $f \in L^2(\mathbb{R}^n)$ with $f = 0$ outside $E$,
$$ Tf(x) = \int K(x, y) f(y) \, dy \qquad \text{for almost every } x \notin E . $$ {#eq:hcz-off-diagonal}
If $K$ is a Calderón-Zygmund kernel with the constants $A$ and $\delta$, and $\lVert Tf \rVert_2 \le A \lVert f \rVert_2$ for all $f$, then $T$ is a **Calderón-Zygmund operator** with the constants $A$ and $\delta$.
:::

::: pitfall
The kernel does not determine $T$. The identity $I$ has the kernel $K = 0$ off the diagonal, and so has the multiplication by any bounded function. The bound on $L^2$ is a separate hypothesis, and it does not follow from conditions 1 to 3: see @ex:hcz-no-cancellation.
:::

## From $L^2$ to $L^1$

A weak bound on a dense set is enough to define $T$ on all of $L^1$. The space weak $L^1$ has no norm, so we prove this directly.

::: lemma lem:hcz-extension (Extension by a weak bound) {lean="none: new; Mathlib has no weak Lp spaces"}
Let $T$ be a linear map from $L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n)$ to the measurable functions, with $|\{|Tf| > \alpha\}| \le \frac{M}{\alpha} \lVert f \rVert_1$ for all $f$ and $\alpha > 0$. Then $T$ has exactly one linear extension to $L^1(\mathbb{R}^n)$ with this bound. If $f_i \to f$ in $L^1$, then $Tf_i \to Tf$ in measure.
:::

::: proof
Let $f \in L^1$. Choose $f_i \in L^1 \cap L^2$ with $\lVert f_i - f \rVert_1 \le 4^{-i}$, and let $h_i = f_{i+1} - f_i$, so $\lVert h_i \rVert_1 \le 2 \cdot 4^{-i}$. The set where $|Th_i| > 2^{-i}$ has measure at most $2M \cdot 2^{-i}$, and these numbers have a finite sum. By @prop:mct-borel-cantelli almost every $x$ lies in only finitely many of the sets. So $Tf = Tf_1 + \sum_i Th_i$ converges almost everywhere. Outside a set of measure at most $4M \cdot 2^{-i}$ we have $|Tf - Tf_i| \le \sum_{j \ge i} 2^{-j} = 2^{1-i}$, so $Tf_i \to Tf$ in measure.

Let $f_i'$ be another such sequence. Then $f_i - f_i' \to 0$ in $L^1$, so $T(f_i - f_i') \to 0$ in measure by the weak bound, and both sequences give the same $Tf$. So $Tf$ is well defined, it is linear in $f$, and it is the old $Tf$ for $f \in L^1 \cap L^2$. For $0 < s < 1$,
$$ |\{|Tf| > \alpha\}| \le |\{|Tf_i| > (1 - s) \alpha\}| + |\{|Tf - Tf_i| > s \alpha\}| . $$
For $i \to \infty$ and then $s \to 0$ this gives the bound with the constant $M$. The last claim follows from the bound for $T(f_i - f)$, and it shows that there is only one extension.
:::

::: theorem thm:hcz-weak (Bounds from one bound on $L^2$) {lean="none: new; the Carleson project has a weak bound for truncated operators, but Mathlib does not"}
Let $T$ be a linear operator on $L^2(\mathbb{R}^n)$ with $\lVert Tf \rVert_2 \le A \lVert f \rVert_2$, and with a kernel $K$ off the diagonal that satisfies Hörmander's condition with the same constant $A$.

1. For $f \in L^1 \cap L^2$ and $\alpha > 0$,
$$ |\{|Tf| > \alpha\}| \le \frac{C_n A}{\alpha} \lVert f \rVert_1 , \qquad C_n = 2^{n+2} + (2 \sqrt n)^n + 4 . $$ {#eq:hcz-weak}
So by @lem:hcz-extension, $T$ is defined on $L^1(\mathbb{R}^n)$, with the same bound.
2. For $1 < p < 2$ there is a constant $C(n, p)$ with $\lVert Tf \rVert_p \le C(n, p) \, A \, \lVert f \rVert_p$ for $f \in L^p(\mathbb{R}^n)$.
3. Suppose that $K(y, x)$ satisfies Hörmander's condition with the constant $A$ too. Then for each $p$ with $1 < p < \infty$,
$$ \lVert Tf \rVert_p \le C_n \, A \max(p, p') \, \lVert f \rVert_p \qquad (f \in L^2 \cap L^p) , $$ {#eq:hcz-weak-lp}
with a larger constant $C_n$. So $T$ has exactly one continuous extension to $L^p(\mathbb{R}^n)$.
:::

In part 2, $Tf$ is defined because $L^p \subseteq L^1 + L^2$: the extension to $L^1$ and the operator on $L^2$ agree on $L^1 \cap L^2$, so $T(f_1 + f_2) = Tf_1 + Tf_2$ does not depend on the choice of the parts. The extensions in parts 1 to 3 agree on $L^p \cap L^q$ for $1 \le p, q < \infty$. For $f$ in both spaces let $f_i = f$ where $|x| \le i$ and $|f(x)| \le i$, and $f_i = 0$ elsewhere. Then $f_i \in L^2$, and $f_i \to f$ in both norms. So $Tf_i$ tends in measure to both values of $Tf$. We write $Tf$ for all of them.

In part 1 the good part is treated with the bound on $L^2$. For the bad part we give up a set around the cubes, which is small, and outside this set we use @eq:hcz-subtract.

::: proof
We may divide $T$ and $K$ by $A$. So let $A = 1$.

*Part 1.* Let $f = g + b$ be the decomposition of @thm:hcz-decomposition at the height $\alpha$. Then $Tf = Tg + Tb$, and
$$ |\{|Tf| > \alpha\}| \le |\{|Tg| > \tfrac\alpha2\}| + |\{|Tb| > \tfrac\alpha2\}| . $$
For the good part the bound on $L^2$ gives
$$ |\{|Tg| > \tfrac\alpha2\}| \le \frac{4}{\alpha^2} \lVert Tg \rVert_2^2 \le \frac{4}{\alpha^2} \lVert g \rVert_2^2 \le \frac{2^{n+2}}{\alpha} \lVert f \rVert_1 . $$

*One bad part.* Let $z_k$ be the center of $Q_k$ and $\ell_k$ its side. Let $Q_k^*$ be the closed cube with the center $z_k$ and the side $2 \sqrt n \, \ell_k$. For $y \in Q_k$ and $x \notin Q_k^*$ we have $|y - z_k| \le \frac{\sqrt n}{2} \ell_k$ and $|x - z_k| > \sqrt n \, \ell_k$, so $|x - z_k| > 2 |y - z_k|$. Since $f \in L^2$, part 4 of @thm:hcz-decomposition shows that $b_k \in L^2$. Also $b_k = 0$ outside the closure of $Q_k$, which is compact and lies in $Q_k^*$. So @eq:hcz-off-diagonal holds for $b_k$ at almost every $x \notin Q_k^*$. We subtract $K(x, z_k) \int b_k \, dy = 0$ and use Tonelli's theorem:
$$ \int_{\mathbb{R}^n \setminus Q_k^*} |Tb_k| \, dx \le \int_{Q_k} |b_k(y)| \int_{|x - z_k| > 2|y - z_k|} |K(x, y) - K(x, z_k)| \, dx \, dy \le \lVert b_k \rVert_1 . $$ {#eq:hcz-bad-part}

*All bad parts.* By part 4 of @thm:hcz-decomposition the sum $b = \sum_k b_k$ converges in $L^2$. So $Tb = \sum_k Tb_k$ in $L^2$, and a subsequence of the partial sums converges to $Tb$ almost everywhere (@prop:lsp-riesz-subsequence). Hence $|Tb| \le \sum_k |Tb_k|$ almost everywhere. Let $G = \bigcup_k Q_k^*$. Then
$$ |G| \le (2 \sqrt n)^n \sum_k |Q_k| \le \frac{(2 \sqrt n)^n}{\alpha} \lVert f \rVert_1 , \qquad \int_{\mathbb{R}^n \setminus G} |Tb| \, dx \le \sum_k \lVert b_k \rVert_1 \le 2 \lVert f \rVert_1 . $$
So the part of $\{|Tb| > \frac\alpha2\}$ outside $G$ has measure at most $\frac4\alpha \lVert f \rVert_1$. The sum of the three bounds is part 1.

*Part 2.* $T$ is linear on $L^1 + L^2$. It is of weak type $(1, 1)$ with the constant $C_n$ and of type $(2, 2)$ with the constant $1$. Now @thm:hip-marcinkiewicz with $p_0 = q_0 = 1$ and $p_1 = q_1 = 2$ gives $\lVert Tf \rVert_p \le C(n, p) \lVert f \rVert_p$ with
$$ C(n, p) = 2 C_n \Big( \frac{p}{p - 1} + \frac{p}{2 - p} \Big)^{1/p} = 2 C_n \Big( \frac{p}{(p - 1)(2 - p)} \Big)^{1/p} . $$ {#eq:hcz-constant}
For $1 < p \le \frac32$ the last bracket is at most $\frac{3}{p - 1}$, so $C(n, p) \le \frac{6 C_n}{p - 1} \le 6 C_n \, p'$.

*Part 3.* The transpose $T'$ of $T$ is the operator on $L^2$ with
$$ \int (Tf) \, h \, dx = \int f \, (T'h) \, dx \qquad (f, h \in L^2) . $$ {#eq:hcz-transpose}
It is $T'h = \overline{T^{\mathsf a} \bar h}$ with the [[hilbert-adjoint|adjoint]] $T^{\mathsf a}$, so its norm on $L^2$ is at most $1$. Let $h \in L^2$ be $0$ outside a compact set $E$, and let $F$ be a compact set with $F \cap E = \emptyset$. For each $f \in L^2$ that is $0$ outside $F$ both sides of @eq:hcz-transpose are $\int_F f(y) \int_E K(x, y) h(x) \, dx \, dy$, because $K$ is bounded on $E \times F$ and Fubini's theorem applies. So $T'h(y) = \int K(x, y) h(x) \, dx$ for almost every $y \in F$. The complement of $E$ is a countable union of such sets $F$. Hence $T'$ has the kernel $K(y, x)$ off the diagonal, and parts 1 and 2 hold for $T'$.

Let $p \ge 3$, so $p' \le \frac32$. For $f \in L^2 \cap L^p$ and a simple function $h$ that is $0$ outside a set of finite measure,
$$ \Big| \int (Tf) \, h \, dx \Big| = \Big| \int f \, (T'h) \, dx \Big| \le \lVert f \rVert_p \lVert T'h \rVert_{p'} \le \frac{6 C_n}{p' - 1} \lVert f \rVert_p \lVert h \rVert_{p'} . $$
By @lem:hip-converse, $\lVert Tf \rVert_p \le 6 C_n (p - 1) \lVert f \rVert_p$. Since $L^2 \cap L^p$ is dense in $L^p$, the extension to $L^p$ exists and is unique (@thm:cmpl-extension).

For $\frac32 < p < 3$ we interpolate again. $T$ is linear on $L^{4/3} + L^4$ (cut $f$ at a height: both parts are in $L^2$ if $f$ is): on $L^{4/3} \cap L^4$, which lies in $L^2$, both definitions of $T$ are the operator on $L^2$. By the cases above, $T$ is of type $(\frac43, \frac43)$ and of type $(4, 4)$ with the constant $24 C_n$. So @thm:hip-marcinkiewicz gives the constant $2 \big( \frac{p}{p - 4/3} + \frac{p}{4 - p} \big)^{1/p} \cdot 24 C_n$. This is at most $2 \cdot 12 \cdot 24 C_n$ for these $p$.
:::

The constant in part 3 has the right size at both ends. For $H$ the block $1_{[0, 1]}$ shows that it must grow at least like $\frac{1}{p - 1}$ for $p \to 1$, because $|H 1_{[0, 1]}| \ge \frac{1}{\pi x}$ for $x > 1$ and $\big( \int_1^\infty x^{-p} dx \big)^{1/p} = (p - 1)^{-1/p}$. By duality it grows at least like $p$ for $p \to \infty$.

Later chapters often use the formula with the kernel for functions that are only in $L^p$ and have no compact support.

::: proposition prop:hcz-kernel-formula (The kernel for functions in $L^p$) {lean="none: new; Mathlib has no operators with singular kernels"}
Let $T$ be a Calderón-Zygmund operator with the kernel $K$. Let $1 \le p < \infty$ and let $f \in L^p(\mathbb{R}^n)$ be $0$ almost everywhere on an open set $U$. Then for almost every $x \in U$ the integral $\int K(x, y) f(y) \, dy$ converges absolutely and equals $Tf(x)$.
:::

::: proof
Let $f_i = f$ where $|x| \le i$ and $|f(x)| \le i$, and $f_i = 0$ elsewhere. The function $f_i$ is in $L^2$, and up to a null set it is $0$ outside the compact set $\{|x| \le i\} \setminus U$. By @eq:hcz-off-diagonal almost every $x \in U$ satisfies $Tf_i(x) = \int K(x, y) f_i(y) \, dy$ for all $i$. Let $x$ be such a point, and let $d > 0$ with $B_d(x) \subseteq U$. The function $y \mapsto |x - y|^{-n}$ on $\{|x - y| \ge d\}$ is bounded, and it is in $L^{p'}$. So $\int |K(x, y)| |f(y)| \, dy < \infty$ by Hölder's inequality, and dominated convergence gives $Tf_i(x) \to \int K(x, y) f(y) \, dy$. On the other hand $f_i \to f$ in $L^p$. So $Tf_i \to Tf$ in $L^p$ for $p > 1$ and in measure for $p = 1$, and a subsequence converges almost everywhere.
:::

::: check chk:hcz-weak
1. The proof of part 1 uses $\int b_k \, dx = 0$ once. Where? What would the sum over $k$ give without it?
2. Let $T$ be the multiplication by a bounded function $a$. Find $K$, and check part 1 of @thm:hcz-weak by hand.
3. Why does the proof start with $f \in L^1 \cap L^2$ and not with $f \in L^1$?
:::
