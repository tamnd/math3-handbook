---
title: "The theorem of M. Riesz"
---

For $f \in L^2$ the transform $\frac12 (f + iHf)^{\wedge}$ is $\hat f$ on $(0, \infty)$ and $0$ on $(-\infty, 0)$. So $F = f + iHf$ has only positive frequencies. The square $F^2$ then has only positive frequencies too, since the transform of a product is a convolution. On such functions $H$ is multiplication by $-i$. For real $f$ we compare the real and the imaginary parts of $H(F^2) = -iF^2$ and obtain an identity for $(Hf)^2$.

## An identity for the square

::: lemma lem:hht-square (The square of a Hilbert transform) {lean="none: Mathlib has no Hilbert transform"}
Let $f \in L^2(\mathbb{R}) \cap L^\infty(\mathbb{R})$. Then $f \, Hf \in L^2(\mathbb{R})$, so $H(f \, Hf)$ is defined, and
$$ (Hf)^2 = f^2 + 2 H(f \, Hf) \qquad \text{almost everywhere.} $$ {#eq:hht-square}
In particular $(Hf)^2 \in L^2(\mathbb{R})$ and $Hf \in L^4(\mathbb{R})$.
:::

@exr:hht-square asks for the proof with the symbol, which also covers complex $f$. The product $f \, Hf$ is in $L^2$ because $f$ is bounded and $Hf \in L^2$. @fig:hht-square shows the three functions for a triangle.

For $f = \frac{1}{1 + x^2}$ we have $(Hf)^2 - f^2 = \frac{x^2 - 1}{(1 + x^2)^2}$. So the lemma gives a new pair: the transform of $\frac{x}{(1 + x^2)^2}$ is $\frac{x^2 - 1}{2 (1 + x^2)^2}$.

::: figure fig:hht-square {fig=n13-hht-square width=0.95}
Left: the triangle $f(x) = \max(0, 1 - |x|)$ and $Hf$. Right: $f \, Hf$ and its transform $H(f \, Hf)$. The dots are values of $\frac12 ((Hf)^2 - f^2)$, computed from the left picture. They lie on the curve of $H(f \, Hf)$.
:::

The identity turns a bound on $L^p$ into a bound on $L^{2p}$. Suppose that $\lVert Hg \rVert_p \le c \lVert g \rVert_p$. The norm of $(Hf)^2$ in $L^p$ is $\lVert Hf \rVert_{2p}^2$, and $\lVert f \, Hf \rVert_p \le \lVert f \rVert_{2p} \lVert Hf \rVert_{2p}$ by Hölder's inequality. So with $X = \lVert Hf \rVert_{2p} / \lVert f \rVert_{2p}$
$$ X^2 \le 1 + 2cX , \qquad \text{that is,} \qquad X \le c + \sqrt{c^2 + 1} . $$ {#eq:hht-doubling}
We start at $p = 2$ with $c = 1 = \cot \frac\pi4$. If $c = \cot \gamma$ with $0 < \gamma < \frac\pi2$, then $c + \sqrt{c^2 + 1} = \frac{\cos\gamma + 1}{\sin\gamma} = \cot \frac\gamma2$. So each step halves the angle.

## The bound

::: theorem thm:hht-riesz (M. Riesz) {lean="none: new; Mathlib has no bound for the Hilbert transform on Lp"}
Let $1 < p < \infty$. There is a constant $C$ with $\lVert Hf \rVert_p \le C \lVert f \rVert_p$ for all $f \in L^2(\mathbb{R}) \cap L^p(\mathbb{R})$. Let $N_p$ be the least such constant.

1. $N_p \le \cot \frac{\pi}{2p}$ for $p = 2, 4, 8, \dots$, $N_{p'} = N_p$, and $N_p \le \frac4\pi \max(p, p')$ for all $p$.
2. $H$ has exactly one extension from $L^2 \cap L^p$ to a bounded operator on $L^p(\mathbb{R})$. We call it $H$ again. It has the norm $N_p$, and the extensions for two exponents agree on functions that belong to both spaces.
3. $H^2 = -I$ on $L^p(\mathbb{R})$, and @eq:hht-transpose holds for $f \in L^p(\mathbb{R})$ and $g \in L^{p'}(\mathbb{R})$.
:::

This is **M. Riesz's theorem**.

::: proof
*Step 1: powers of $2$.* Let $c_p = \cot \frac{\pi}{2p}$. We show by induction for $p = 2, 4, 8, \dots$ that $\lVert Hf \rVert_p \le c_p \lVert f \rVert_p$ for all $f \in L^2 \cap L^\infty$. For $p = 2$ this holds with $c_2 = 1$. Suppose that it holds for $p$, and let $f \in L^2 \cap L^\infty$ with $f \ne 0$. Then $f \in L^p$, so $Hf \in L^p$. The function $f \, Hf$ is in $L^2$ and in $L^p$. To apply the bound to it we need bounded functions, so let $h_k = f \, Hf \, 1_{\{|Hf| \le k\}}$. Then $h_k \to f \, Hf$ in $L^2$ and in $L^p$, and $H h_k \to H(f \, Hf)$ in $L^2$. A subsequence converges almost everywhere, and Fatou's lemma gives $\lVert H(f \, Hf) \rVert_p \le c_p \lVert f \, Hf \rVert_p < \infty$. By @eq:hht-square $(Hf)^2$ is in $L^p$, so $\lVert Hf \rVert_{2p}$ is finite. Hence @eq:hht-doubling holds with $c = c_p$, and $X \le \cot \frac{\pi}{4p} = c_{2p}$.

*Step 2: $p \ge 2$.* Let $2^k \le p \le 2^{k+1}$ with $k \ge 1$. Step 1 gives the bounds at both ends on $S(\mathbb{R})$. By @thm:hip-riesz-thorin and @rem:hip-extension the bound holds at $p$ on $S(\mathbb{R})$, with a constant at most the larger one, $c_{2^{k+1}}$. As $\cot t \le \frac1t$ on $(0, \frac\pi2)$, $c_{2^{k+1}} \le \frac{2}{\pi} 2^{k+1} \le \frac4\pi p$. For $f \in L^2 \cap L^p$ there are $s_n \in S(\mathbb{R})$ that converge to $f$ in $L^2$ and in $L^p$. Then $H s_n \to Hf$ in $L^2$, and Fatou's lemma on a subsequence gives the bound for $f$. If $p$ is a power of $2$, no interpolation is needed. Step 1 gives the bound on $S(\mathbb{R})$ with the constant $c_p$, and the same limit gives it for $f$. So $N_p \le c_p$.

*Step 3: $1 < p < 2$.* Let $f \in L^2 \cap L^p$ and $g \in S(\mathbb{R})$. By @eq:hht-transpose and Hölder's inequality
$$ \Big| \int (Hf) \, g \, dx \Big| = \Big| \int f \, (Hg) \, dx \Big| \le N_{p'} \lVert f \rVert_p \lVert g \rVert_{p'} , $$
so $\lVert Hf \rVert_p \le N_{p'} \lVert f \rVert_p$ by @lem:hip-converse. Hence $N_p \le N_{p'}$, and @exr:hht-dual-norm gives equality.

*Step 4: the extension.* $L^2 \cap L^p$ is dense in $L^p$ and $L^p$ is complete, so @thm:cmpl-extension gives the extension. If $f \in L^p \cap L^r$, then the functions $s_n$ of Step 2 converge to $f$ in both norms. So a subsequence of $H s_n$ converges almost everywhere to both extensions, and they agree. Both sides of $H^2 f = -f$ are continuous on $L^p$ and agree on the dense subspace $S(\mathbb{R})$, because $Hs \in L^2 \cap L^p$ for $s \in S(\mathbb{R})$. @exr:hht-transpose is the last claim.
:::

::: example ex:hht-constants (The constants)
For $p = 2, 4, 8, 16$ the bounds $\cot \frac{\pi}{2p}$ are $1$, $2.4142$, $5.0273$ and $10.1532$. The step from $1$ to $2.4142$ is $1 + \sqrt2$. The bounds grow like $\frac2\pi p$. So they do not stay bounded for $p \to \infty$, in agreement with the block. The function $f = \frac{1}{1 + x^2}$ is far from this bound: $\int f^4 = \frac{5\pi}{16}$ and $\int (Hf)^4 = \frac{\pi}{16}$, so $\lVert Hf \rVert_4 = 5^{-1/4} \lVert f \rVert_4 = 0.6687 \, \lVert f \rVert_4$.
:::

::: remark rem:hht-best-constant (The best constants)
Pichorides proved that $N_p = \cot \frac{\pi}{2p}$ for all $p \ge 2$ and $N_p = \tan \frac{\pi}{2p}$ for $1 < p \le 2$ [@pichorides1972]. We state this without a full proof. @exr:hht-best-constants shows that no smaller constant is possible. So the bounds of part 1 for $p = 2, 4, 8, \dots$ are the exact norms. @fig:hht-constants shows $N_p$ against $\frac1p$.
:::

::: figure fig:hht-constants {fig=n13-hht-constants width=0.75}
The norm of $H$ on $L^p$ against $\frac1p$. The points for $p = 2, 4, 8$ come from the identity for the square, and the points for $p = \frac43, \frac87$ from duality. The curve is the best constant of Pichorides. It is symmetric about $\frac1p = \frac12$ and tends to $\infty$ at both ends.
:::

The size $\frac{4}{\pi} p$ of the bound for large $p$ gives a statement at $p = \infty$.

::: corollary cor:hht-exponential (Exponential integrability) {lean="none: Mathlib has no Hilbert transform"}
Let $f$ be bounded, and $0$ outside a set $E$ of finite measure. If $0 \le c \lVert f \rVert_\infty < \frac{\pi}{4e}$, then $e^{c |Hf|}$ is integrable over each bounded set.
:::

::: proof
Let $a = \lVert f \rVert_\infty$ and let $B$ be a bounded set. For $k \ge 2$, $\int |Hf|^k \, dx \le \big( \frac{4k}{\pi} \big)^k a^k |E|$. We expand the exponential function and use $k^k \le e^k k!$:
$$ \int_B e^{c|Hf|} \, dx \le |B| + c \int_B |Hf| \, dx + |E| \sum_{k \ge 2} \Big( \frac{4e \, c a}{\pi} \Big)^k . $$
The second term is finite because $Hf \in L^2$, and the series converges.
:::

For the block $e^{\pi |H1_{[0,1]}|} = \frac{|x|}{|x - 1|}$ near $1$, which is not integrable. So there is no such statement for all $c$. @sec:hht-stein-weiss shows that for indicator functions each $c < \pi$ is allowed.

::: check chk:hht-riesz
1. The bound at $p = 4$ is $1 + \sqrt 2$. Which bound do we get at $p = \frac43$ and at $p = 8$?
2. Why does @eq:hht-doubling need to know first that $\lVert Hf \rVert_{2p}$ is finite?
3. Let $f \in L^p(\mathbb{R})$ with $1 < p < \infty$. Show that $\lVert f \rVert_p \le N_p \lVert Hf \rVert_p$.
:::
