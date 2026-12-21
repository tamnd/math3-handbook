---
title: "Wiener's lemma"
---

This section sets up the question of the opening. It defines the algebra of the absolutely convergent Fourier series, computes one inverse in it by hand, and outlines how the rest of the chapter answers the question in general.

## The Wiener algebra

Let $c = (c_n)_{n \in \mathbb{Z}}$ be a sequence with $\sum_n |c_n| < \infty$. The series $f(t) = \sum_n c_n e^{i n t}$ converges uniformly on $\mathbb{R}$, since $|c_n e^{i n t}| = |c_n|$. So $f$ is continuous and has period $2 \pi$. Integrate term by term:
$$ \frac{1}{2 \pi} \int_0^{2 \pi} f(t) \, e^{-i k t} \, dt = c_k \qquad (k \in \mathbb{Z}) . $$
So $f$ determines its coefficients, which are its [[fourier-coefficient|Fourier coefficients]]. The **Wiener algebra** $W$ is the set of these functions $f$, with the norm $\lVert f \rVert_W = \sum_n |c_n|$. Since $|f(t)| \le \sum_n |c_n|$, the maximum norm satisfies $\lVert f \rVert_\infty \le \lVert f \rVert_W$.

Each [[trigonometric-polynomial|trigonometric polynomial]] lies in $W$. So does each continuous function with period $2 \pi$ that has a continuous derivative, but we do not need this. The function $f(t) = \sum_{n \ge 1} n^{-2} \cos (n t)$ lies in $W$, with $\lVert f \rVert_W = 2 \sum_{n \ge 1} \frac{1}{2 n^2} = \frac{\pi^2}{6}$.

## Products

Let $f = \sum_k a_k e^{i k t}$ and $g = \sum_m b_m e^{i m t}$ lie in $W$. The double series $\sum_{k, m} a_k b_m e^{i (k + m) t}$ converges absolutely, so we may group its terms by $n = k + m$:
$$ f(t) g(t) = \sum_n d_n e^{i n t} , \qquad d_n = \sum_k a_k b_{n - k} . $$ {#eq:gelf-product}
Here $\sum_n |d_n| \le \sum_n \sum_k |a_k| |b_{n - k}| = \sum_k |a_k| \sum_m |b_m|$. So $f g \in W$ and
$$ \lVert f g \rVert_W \le \lVert f \rVert_W \, \lVert g \rVert_W . $$
The sequence $d$ is the convolution of the sequences $a$ and $b$. So $W$ is closed under products, with a norm that respects them. This is the structure that Section 11.2 calls a Banach algebra.

## The lemma

If $f \in W$ has a zero, then $1/f$ is not even defined. If $f$ has no zero, then $1/f$ is continuous and has period $2 \pi$. The statement that $1/f$ then lies in $W$ is **Wiener's lemma**. It is not obvious: a continuous function with period $2 \pi$ need not lie in $W$, and the formula for the coefficients of $1/f$ gives no bound on their sum.

Wiener proved the lemma in 1932 [@wiener1932]. He showed first that $1/f$ agrees near each point with a function of $W$. Then he put these local pieces together with a partition of unity, and he had to control the norm $\lVert \cdot \rVert_W$ of each piece. Section 11.4 proves the lemma in a few lines, as @thm:gelf-wiener.

## An example

Let $f(t) = 2 + \cos t$, so $f$ has the coefficients $c_0 = 2$ and $c_{\pm 1} = \frac12$, and $1 \le f \le 3$. Put $z = e^{i t}$ and $r = 2 - \sqrt3 \approx 0.267949$. Since $r + 1/r = 4$,
$$ 2 + \cos t = \frac{z^2 + 4 z + 1}{2 z} = \frac{(z + r)(z + 1/r)}{2 z} . $$
Partial fractions, with $1/r - r = 2 \sqrt3$, give
$$ \frac{1}{2 + \cos t} = \frac{1}{\sqrt3} \Big( \frac{1}{1 + r z} - \frac{r}{z + r} \Big) . $$
On the circle $|z| = 1$ we have $|r z| < 1$ and $|r / z| < 1$, so both terms are geometric series:
$$ \frac{1}{1 + r z} = \sum_{n \ge 0} (-r)^n z^n , \qquad - \frac{r}{z + r} = - \frac{r / z}{1 + r / z} = \sum_{n \ge 1} (-r)^n z^{-n} . $$
Hence
$$ \frac{1}{2 + \cos t} = \frac{1}{\sqrt3} \sum_{n \in \mathbb{Z}} (-r)^{|n|} e^{i n t} . $$ {#eq:gelf-two-plus-cos}
The coefficients are $\frac{1}{\sqrt3} \approx 0.577350$, $-\frac{r}{\sqrt3} \approx -0.154701$, $\frac{r^2}{\sqrt3} \approx 0.041452$, and so on, with the ratio $-r$. This is the straight line of @fig:gelf-opening. Their sum of moduli is
$$ \Big\lVert \frac{1}{f} \Big\rVert_W = \frac{1}{\sqrt3} \Big( 1 + \frac{2 r}{1 - r} \Big) = \frac{1}{\sqrt3} \cdot \frac{1 + r}{1 - r} = 1 , $$
since $(1 + r)/(1 - r) = (3 - \sqrt3)/(\sqrt3 - 1) = \sqrt3$. The signs alternate, so this sum is the value of $1/f$ at $t = \pi$, its maximum.

The geometric decay comes from the zeros $-r$ and $-1/r$ of $z^2 + 4 z + 1$. They lie off the unit circle, at the distance $1 - r$ inside and $1/r - 1$ outside. A function with zeros closer to the circle would give a slower decay.

## The plan of the chapter

The computation used the special form of $f$. For a general $f \in W$ there are no partial fractions, and the coefficients of $1/f$ have no formula. Gelfand's proof uses only the algebra $W$ and its norm. Section 11.2 defines Banach algebras and extends the spectrum of Chapter 8 to them. Section 11.3 studies the characters, the nonzero linear maps $\varphi$ with $\varphi(a b) = \varphi(a) \varphi(b)$. Section 11.4 turns each element into a function on the space of the characters and proves Wiener's lemma. Sections 11.5 and 11.6 add an involution, and they apply the theory to normal operators on a Hilbert space.

::: check chk:gelf-examples
1. Find the coefficients of $\cos^2 t$ and its norm in $W$.
2. Find an $f \in W$ with $\lVert f \rVert_\infty < \lVert f \rVert_W$.
3. Use @eq:gelf-two-plus-cos to find $\frac{1}{2 \pi} \int_0^{2 \pi} \frac{dt}{2 + \cos t}$.
:::
