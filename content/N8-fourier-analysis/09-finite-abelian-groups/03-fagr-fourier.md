---
title: The Fourier transform on G
---

The product $\chi\psi$ of two characters of $G$ is a character, and so is $\overline{\chi}$, with $\chi \overline{\chi} = \chi_0$. So the characters form an abelian group under multiplication, with $\chi_0$ in the place of zero.

::: definition def:fagr-dual-group (Dual group)
The **dual group of a finite abelian group** $G$ is the set $\hat G$ of the characters of $G$, with the multiplication $(\chi\psi)(x) = \chi(x)\psi(x)$.
:::

By @prop:fagr-cyclic-characters, $k \mapsto \chi_k$ is a bijective homomorphism from $\mathbb{Z}/N\mathbb{Z}$ to its [[finite-dual-group|dual group]]. Bijective homomorphisms are called isomorphisms, and $G \cong H$ means that there is one from $G$ to $H$. So the dual of $\mathbb{Z}/N\mathbb{Z}$ is a copy of $\mathbb{Z}/N\mathbb{Z}$. For a general group $G$ we first count the characters. The proof builds them, one element at a time.

::: theorem thm:fagr-dual-size (Number of characters)
Let $H$ be a subgroup of $G$. Every character of $H$ is the restriction of exactly $|G| / |H|$ characters of $G$. In particular,
$$ |\hat G| = |G| , $$ {#eq:fagr-dual-size}
and for each $x \ne 0$ in $G$ there is a character $\chi$ of $G$ with $\chi(x) \ne 1$.
:::

::: proof
If $H \ne G$, choose $a \in G$ outside $H$, and let $m$ be the least positive integer with $ma \in H$. Let $K$ be the set of all $h + ja$ with $h \in H$ and $j \in \mathbb{Z}$. This is a subgroup. Each element of $K$ is $h + ja$ for exactly one pair with $h \in H$ and $0 \le j < m$: subtract multiples of $ma$ to get such a pair, and if $h + ja = h' + j'a$ with $0 \le j' \le j < m$, then $(j - j')a \in H$, so $j = j'$ by the choice of $m$, and $h = h'$. So $|K| = m|H|$.

Let $\psi$ be a character of $H$. If a character $\chi$ of $K$ extends $\psi$, then $z = \chi(a)$ satisfies $z^m = \chi(ma) = \psi(ma)$, and $\chi(h + ja) = \psi(h) z^j$, so $z$ determines $\chi$. Conversely, let $z$ be one of the $m$ numbers with $z^m = \psi(ma)$; they have modulus $1$. Put $\chi(h + ja) = \psi(h) z^j$ for $h \in H$ and $0 \le j < m$. Add $h + ja$ and $h' + j'a$. If $j + j' < m$, then the value at the sum is $\psi(h + h') z^{j + j'}$, the product of the two values. If $j + j' \ge m$, then the sum is $(h + h' + ma) + (j + j' - m)a$, and its value $\psi(h + h') \psi(ma) z^{j + j' - m} = \psi(h) \psi(h') z^{j + j'}$ is again the product. So $\chi$ is a character of $K$, and $\psi$ has exactly $m = |K|/|H|$ extensions to $K$.

If $K \ne G$, repeat the step with $K$ in the place of $H$. The subgroups grow, so after finitely many steps they reach $G$. The numbers of extensions multiply, and their product is $|G|/|H|$. The subgroup $H = \{0\}$ has one character, and this gives @eq:fagr-dual-size.

Now let $x \ne 0$ have the order $m \ge 2$, and let $H = \{0, x, \dots, (m - 1)x\}$. The function $\psi(jx) = e^{2\pi i j/m}$ is a character of $H$ with $\psi(x) \ne 1$, and it extends to $G$.
:::

The functions $G \to \mathbb{C}$ form a vector space of dimension $|G|$. By @thm:fagr-orthogonality the characters are orthonormal in it, and by @eq:fagr-dual-size their number is the dimension. So the characters form an orthonormal basis of the functions on $G$. On the circle this step needed a limit; here it is a count.

## The transform and its inverse

::: definition def:fagr-fourier (Fourier transform on $G$)
The **Fourier transform on a finite abelian group** $G$ sends a function $f : G \to \mathbb{C}$ to the function $\hat f : \hat G \to \mathbb{C}$ with
$$ \hat f(\chi) = \langle \chi, f \rangle = \frac{1}{|G|} \sum_{x \in G} f(x) \, \overline{\chi(x)} . $$ {#eq:fagr-transform}
:::

On $G = \mathbb{Z}/N\mathbb{Z}$ we write $\hat f(k)$ for $\hat f(\chi_k)$. Then $\hat f(k) = \frac1N \sum_j f(j) e^{-2\pi i jk/N}$. In terms of A2's transform @eq:fagr-unitary of the vector of values, $\hat f(k) = \frac{1}{\sqrt N} X_k$. In terms of the plain sums $A_k$ of the algorithms, $\hat f(k) = \frac1N A_k$.

::: theorem thm:fagr-inversion (Fourier inversion)
For every function $f$ on $G$ and every $x \in G$
$$ f(x) = \sum_{\chi \in \hat G} \hat f(\chi) \, \chi(x) . $$ {#eq:fagr-inversion}
:::

::: proof
The characters form a basis, so $f = \sum_\psi c_\psi \psi$ with numbers $c_\psi$. Take the inner product with $\chi$: by orthogonality $\hat f(\chi) = \langle \chi, f \rangle = \sum_\psi c_\psi \langle \chi, \psi \rangle = c_\chi$.
:::

::: theorem thm:fagr-plancherel (Plancherel's identity)
For all functions $f, g$ on $G$
$$ \frac{1}{|G|} \sum_{x \in G} \overline{f(x)} \, g(x) = \sum_{\chi \in \hat G} \overline{\hat f(\chi)} \, \hat g(\chi) , \qquad \frac{1}{|G|} \sum_{x \in G} |f(x)|^2 = \sum_{\chi \in \hat G} |\hat f(\chi)|^2 . $$ {#eq:fagr-plancherel}
:::

::: proof
Expand $f$ and $g$ by @eq:fagr-inversion. The left side is $\langle f, g \rangle = \sum_{\chi, \psi} \overline{\hat f(\chi)} \hat g(\psi) \langle \chi, \psi \rangle$, and by orthogonality only the terms with $\psi = \chi$ remain. The second formula is the case $g = f$.
:::

::: example ex:fagr-four (Four points)
Let $f(j) = j + 1$ for $j = 0, 1, 2, 3$ on $\mathbb{Z}/4\mathbb{Z}$. Then $\hat f = \big( \frac52, \frac{-1 + i}{2}, -\frac12, \frac{-1 - i}{2} \big)$, half of the vector $X$ of Section 9.1. The mean of $|f|^2$ is $\frac{1 + 4 + 9 + 16}{4} = \frac{15}{2}$, and $\sum_k |\hat f(k)|^2 = \frac{25}{4} + \frac12 + \frac14 + \frac12 = \frac{15}{2}$. Inversion at $j = 1$ gives $\frac52 + \frac{-1 + i}{2} i + \frac12 + \frac{-1 - i}{2}(-i) = 3 - \frac12 - \frac12 = 2$.
:::

A point mass shows the two sides of the transform. Let $\delta_a$ be $1$ at $a$ and $0$ elsewhere. Then $\hat \delta_a(\chi) = \frac{1}{|G|} \overline{\chi(a)}$ has the same modulus at every $\chi$, and inversion gives the second form of orthogonality,
$$ \frac{1}{|G|} \sum_{\chi \in \hat G} \overline{\chi(a)} \, \chi(x) = \begin{cases} 1 & \text{if } x = a , \\ 0 & \text{otherwise.} \end{cases} $$ {#eq:fagr-dual-orthogonality}
Here the sum runs over the characters, at two fixed points.

## Convolution

::: definition def:fagr-convolution (Convolution on $G$)
The convolution of two functions $f, g$ on $G$ is
$$ (f * g)(x) = \frac{1}{|G|} \sum_{y \in G} f(x - y) \, g(y) . $$ {#eq:fagr-convolution}
:::

As on the circle (@thm:fser-convolution), it is a mean of translates of $f$ with the weights $g(y)$.

::: proposition prop:fagr-convolution (Convolution becomes a product)
Let $f, g$ be functions on $G$, let $a \in G$, and let $\chi \in \hat G$.

1. The transform of $x \mapsto f(x - a)$ at $\chi$ is $\overline{\chi(a)} \hat f(\chi)$.
2. $\widehat{f * g}(\chi) = \hat f(\chi) \, \hat g(\chi)$. So $f * g = g * f$.
3. $\widehat{fg}(\chi) = \sum_{\psi \in \hat G} \hat f(\psi) \, \hat g(\chi \overline{\psi})$.
:::

::: proof
1. Put $x = u + a$ in $\frac{1}{|G|} \sum_x f(x - a) \overline{\chi(x)}$. Since $\overline{\chi(u + a)} = \overline{\chi(u)} \, \overline{\chi(a)}$, the sum is $\overline{\chi(a)} \hat f(\chi)$.
2. The function $f * g$ is the mean over $y$ of the translates $f(\,\cdot - y)$ times $g(y)$. The transform is linear, so part 1 gives $\widehat{f * g}(\chi) = \frac{1}{|G|} \sum_y g(y) \overline{\chi(y)} \hat f(\chi) = \hat f(\chi) \hat g(\chi)$. The right side does not change when $f$ and $g$ are exchanged, and by inversion the transform determines the function.
3. By inversion $fg = \sum_\psi \hat f(\psi) \, \psi g$. The transform of $\psi g$ at $\chi$ is $\langle \chi, \psi g \rangle = \langle \chi \overline{\psi}, g \rangle = \hat g(\chi \overline{\psi})$.
:::

## The dual of the dual

An element $x \in G$ gives a function on $\hat G$, the evaluation $e_x(\chi) = \chi(x)$. It has modulus $1$, and $e_x(\chi\psi) = \chi(x)\psi(x) = e_x(\chi) e_x(\psi)$. So $e_x$ is a character of $\hat G$.

::: theorem thm:fagr-double-dual (The double dual)
The map $x \mapsto e_x$ is an isomorphism from $G$ to the dual group of $\hat G$.
:::

::: proof
It is a homomorphism, since $e_{x + y}(\chi) = \chi(x + y) = \chi(x)\chi(y) = e_x(\chi) e_y(\chi)$. If $e_x = e_y$, then $\chi(x - y) = 1$ for every $\chi$, and the last part of @thm:fagr-dual-size gives $x = y$. So the map is injective. By @eq:fagr-dual-size, used for $G$ and for $\hat G$, both groups have $|G|$ elements, so the map is bijective.
:::

If we transform twice and read the result on $G$, we get
$$ \hat{\hat f}(e_x) = \frac{1}{|\hat G|} \sum_{\chi \in \hat G} \hat f(\chi) \, \overline{\chi(x)} = \frac{1}{|G|} f(-x) , $$ {#eq:fagr-twice}
because $\overline{\chi(x)} = \chi(-x)$ and inversion holds at $-x$. For the plain sums on $\mathbb{Z}/N\mathbb{Z}$, each of the two transforms is larger by the factor $N$, so the double transform of $f$ is $N f(-j)$.

The isomorphism of @thm:fagr-double-dual comes with $G$; no choice is made. The groups $G$ and $\hat G$ are isomorphic too, but this is less direct. The structure theorem says that every finite abelian group is isomorphic to a product of cyclic groups $\mathbb{Z}/N_1\mathbb{Z} \times \dots \times \mathbb{Z}/N_r\mathbb{Z}$. We state it here; the volume A3 on groups proves it. With @prop:fagr-cyclic-characters and @prop:fagr-product it gives $\hat G \cong G$. The isomorphism depends on how $G$ is written as a product. None of the proofs above uses the structure theorem.

Chapter 10 replaces $G$ by the circle, the line and other groups with a topology. The counts of this section then have to be replaced by integrals and limits, and @thm:fagr-double-dual becomes a theorem of Pontryagin.

::: check chk:fagr-fourier
1. A subgroup $H$ of $G$ has $4$ elements and $|G| = 24$. How many characters of $G$ have the value $1$ on all of $H$?
2. What is $\hat \chi$ for a character $\chi$ of $G$?
3. Which function $g$ has $f * g = f$ for all $f$?
:::
