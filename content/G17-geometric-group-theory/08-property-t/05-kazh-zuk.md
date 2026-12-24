---
title: A criterion with a finite graph
---

How can we prove that an infinite group has property (T)? In this section a finite computation is enough: the eigenvalues of a graph whose vertices are the generators.

## The link graph

Let $G$ be a group and $S$ a finite symmetric set of generators with $1 \notin S$. The *link graph* $L(S)$ has the vertex set $S$, and an edge joins $s$ and $t$ if $s^{-1}t \in S$. Since $S$ is symmetric, this does not depend on the order of $s$ and $t$. An edge means that $1$, $s$, $t$ are the corners of a triangle in the Cayley graph. So $L(S)$ is a picture of the triangles at the vertex $1$. Let $n(s)$ be the number of the edges at $s$. The vertices can have different numbers $n(s)$, so we define the averaging operator by
$$ (Af)(s) = \frac{1}{n(s)} \sum_{t \,\text{next to}\, s} f(t) \qquad (f \colon S \to \mathbb{C}) . $$
With the weighted inner product $\langle f, h \rangle_n = \sum_s n(s) f(s)\overline{h(s)}$ we have
$$ \langle (1 - A)f, f \rangle_n = \sum_s n(s)|f(s)|^2 - \sum_{(s,t)} f(t)\overline{f(s)} = \sum_{\{s, t\}} |f(s) - f(t)|^2 , $$ {#eq:kazh-link-energy}
where $(s, t)$ goes over the ordered pairs of neighbours and $\{s, t\}$ over the edges. So $1 - A$ is self-adjoint for this inner product, and its eigenvalues are $\geq 0$. If $L(S)$ is connected, then the eigenvalue $0$ belongs only to the constant functions. In this case let $\lambda_1$ be the least positive eigenvalue.

::: theorem thm:kazh-zuk (A spectral criterion)
Let $S$ be a finite symmetric set that generates $G$, with $1 \notin S$. Suppose that $L(S)$ has at least one edge and is connected, and that $\lambda_1 > \frac12$. Then $G$ has property (T), and $(S, \varepsilon)$ is a Kazhdan pair for
$$ \varepsilon = \sqrt{2\Big( 2 - \frac{1}{\lambda_1} \Big)} . $$ {#eq:kazh-zuk-constant}
:::

This is **Żuk's criterion**. With the number $\frac{2}{\sqrt3}(2 - \frac{1}{\lambda_1})$, which is smaller, it is in [@zuk2003]. The form with @eq:kazh-zuk-constant is in [@bekka2008, Theorem 5.6.1]. The proof needs a lemma that we use again in Section 8.8. It turns an inequality for *all* vectors into a gap in the spectrum.

::: lemma lem:kazh-gap (From an inequality to a gap)
Let $T$ be a bounded self-adjoint operator on $\mathcal{H}$ with $\langle Tv, v \rangle \geq 0$ for all $v$, and let $c > 0$. If $\|Tv\|^2 \geq c\,\langle Tv, v \rangle$ for all $v$, then
$$ \langle Tv, v \rangle \geq c\,\|v\|^2 \qquad \text{for all } v \perp \ker T . $$
:::

::: proof
Let $R$ be the positive square root of $T$ (@prop:gelf-square-root). Then $\|Rv\|^2 = \langle Tv, v \rangle$, so $\ker R = \ker T$. For a vector $v = Ru$ we have
$$ \langle Tv, v \rangle = \langle TRu, Ru \rangle = \langle Tu, R^2u \rangle = \|Tu\|^2 \geq c\,\langle Tu, u \rangle = c\,\|Ru\|^2 = c\,\|v\|^2 . $$
The vectors $Ru$ are dense in the complement of $\ker R$ (@prop:sptr-kernel-range), and both sides are continuous in $v$.
:::

::: proof
(of @thm:kazh-zuk) Let $\pi$ be a unitary representation of $G$ on $\mathcal{H}$. Let $N = \sum_s n(s)$.

*Step 1: functions with values in $\mathcal{H}$.* For $f \colon S \to \mathcal{H}$ let $m = \frac1N \sum_s n(s)f(s)$ be the weighted mean. Then
$$ \sum_{\{s,t\}} \|f(s) - f(t)\|^2 \geq \lambda_1 \sum_s n(s)\|f(s) - m\|^2 = \lambda_1 \Big( \sum_s n(s)\|f(s)\|^2 - N\|m\|^2 \Big) . $$ {#eq:kazh-poincare}
For functions to $\mathbb{C}$ this holds by @eq:kazh-link-energy, since $f - m$ is orthogonal to the constants, and there $1 - A \geq \lambda_1$. In general take an orthonormal basis of the finite-dimensional span of the values of $f$, and add the inequalities for the coordinates.

*Step 2: the orbit of a vector.* Let $v \in \mathcal{H}$ and $f(s) = \pi(s)v$. The mean is $m = Mv$ for the operator $M = \frac1N \sum_s n(s)\pi(s)$. For $u \in S$ we count the ordered pairs $(s, t)$ of neighbours with $s^{-1}t = u$. They belong to the $s \in S$ with $su \in S$. Put $r = s^{-1}$. These are the $r \in S$ with $u^{-1}r \in S$, the neighbours of $u$. So there are $n(u)$ pairs. The map $r \mapsto u^{-1}r$ sends the neighbours of $u$ to the neighbours of $u^{-1}$, so $n(u^{-1}) = n(u)$, and $M$ is self-adjoint. For each such pair $\|\pi(s)v - \pi(t)v\| = \|v - \pi(u)v\|$. An edge has two ordered pairs, so
$$ \sum_{\{s,t\}} \|\pi(s)v - \pi(t)v\|^2 = \frac12 \sum_{u \in S} n(u)\|v - \pi(u)v\|^2 = N\big( \|v\|^2 - \langle Mv, v \rangle \big) . $$ {#eq:kazh-zuk-count}
The operator $T = 1 - M$ is self-adjoint, and by @eq:kazh-zuk-count $\langle Tv, v \rangle \geq 0$. Now $\|v\|^2 - \|Mv\|^2 = 2\langle Tv, v \rangle - \|Tv\|^2$. We put all this into @eq:kazh-poincare and divide by $N$:
$$ \langle Tv, v \rangle \geq \lambda_1 \big( 2\langle Tv, v \rangle - \|Tv\|^2 \big) , \qquad \text{so} \qquad \|Tv\|^2 \geq c\,\langle Tv, v \rangle \quad \text{with } c = 2 - \frac{1}{\lambda_1} . $$

*Step 3: the pair.* Here $c > 0$, since $\lambda_1 > \frac12$. By @eq:kazh-zuk-count
$$ \langle Tv, v \rangle = \frac{1}{2N} \sum_{s \in S} n(s)\|\pi(s)v - v\|^2 \leq \frac12 \max_{s \in S} \|\pi(s)v - v\|^2 . $$
All $n(s)$ are positive and $S$ generates $G$, so $\ker T$ is the space of the fixed vectors. If it is $0$, then by @lem:kazh-gap $\langle Tv, v \rangle \geq c\|v\|^2$ for all $v$. Hence some $s \in S$ moves $v$ by at least $\sqrt{2c}\,\|v\|$.
:::

The number $\lambda_1$ has to be more than $\frac12$ and not only positive. Step 2 compares a sum over the neighbours of $1$ with a sum over pairs of neighbours, and at $\lambda_1 = \frac12$ the gain and the loss are equal.

::: example ex:kazh-zuk-first (Two tests of the constant)
*A finite group.* Let $G$ have $m \geq 3$ elements and let $S = G \setminus \{ 1 \}$. Then $L(S)$ is the complete graph with $m - 1$ vertices, and $\lambda_1 = \frac{m - 1}{m - 2}$. We get $\varepsilon^2 = 2\big( 2 - \frac{m-2}{m-1} \big) = \frac{2m}{m - 1}$. This is the best possible number of @prop:kazh-finite. So the formula @eq:kazh-zuk-constant cannot be improved for all graphs at the same time.

*The integers.* Let $G = \mathbb{Z}$ and $S = \{ -2, -1, 1, 2 \}$. The link graph is the path $-2, -1, 1, 2$, and its $\lambda_1$ is exactly $\frac12$. The group does not have property (T). So the condition $\lambda_1 > \frac12$ cannot be replaced by $\lambda_1 \geq \frac12$ [@bekka2008, Remark 5.6.2].
:::

## Relations of length three

For a group with a presentation we do not know at once which products of generators are generators. Some generators can even be equal in the group. So we now define a graph from the relations alone, with formal letters.

Let $X$ be a finite set, and let $R$ be a finite list of words $xyz$ of length $3$ in the letters $X \sqcup X^{-1}$ that are cyclically reduced: no two letters that follow each other in the cyclic order $x, y, z, x$ are inverse. Let $L(X, R)$ be the graph with the $2|X|$ vertices $X \sqcup X^{-1}$ in which each word $xyz$ of the list gives three edges:
$$ \{ x^{-1}, y \} , \qquad \{ y^{-1}, z \} , \qquad \{ z^{-1}, x \} . $$
Two vertices can have several edges between them, and the sums over neighbours count each edge. This is the graph that Chapter 9 finds at the vertex of a complex of triangles.

::: corollary cor:kazh-triangular (Presentations with relations of length three)
Let $G = \langle X \mid R \rangle$ with $X$ and $R$ as above. If $L(X, R)$ is connected and its $\lambda_1$ is more than $\frac12$, then $(X, \varepsilon)$ is a Kazhdan pair of $G$ for the number $\varepsilon$ of @eq:kazh-zuk-constant.
:::

::: proof
Let $n(a)$ be the number of the edges at the vertex $a$. A letter $a$ at some place of a relation gives one edge at $a$, to the inverse of the letter before it, and one edge at $a^{-1}$, to the letter after it. So $n(a)$ and $n(a^{-1})$ both count the places of the letters $a$ and $a^{-1}$ in the list. Let $\pi$ be a unitary representation of $G$. Put $f(a) = \pi(a)v$ and $M = \frac1N \sum_a n(a)\pi(a)$ with $N = \sum_a n(a)$. The edge between $x^{-1}$ and $y$ of the relation $xyz$ gives
$$ \|\pi(x^{-1})v - \pi(y)v\| = \|v - \pi(xy)v\| = \|v - \pi(z^{-1})v\| = \|\pi(z)v - v\| . $$
In the same way the other two edges give the letters $x$ and $y$. So the sum over all edges is the sum of $\|\pi(a)v - v\|^2$ over all places of letters, and this is $\frac12\sum_a n(a)\|\pi(a)v - v\|^2$, with $a$ in $X \sqcup X^{-1}$. This is @eq:kazh-zuk-count. The other steps of the proof of @thm:kazh-zuk do not change.
:::

## A group with seven generators

::: example ex:kazh-seven (The plane with seven points)
Let $G$ have the generators $x_0, \dots, x_6$ and the seven relations $x_ix_{i+1}x_{i+3} = 1$, with the indices mod $7$. The relation number $i$ gives the edges
$$ \{ x_i^{-1}, x_{i+1} \} , \qquad \{ x_{i+1}^{-1}, x_{i+3} \} , \qquad \{ x_{i+3}^{-1}, x_i \} . $$
So $x_j^{-1}$ is joined to $x_{j+1}$, $x_{j+2}$ and $x_{j+4}$, once each (@fig:kazh-heawood). Call $x_0, \dots, x_6$ points and call the three neighbours of $x_j^{-1}$ a line. The differences of two of the numbers $1, 2, 4$ are $1, \dots, 6$ mod $7$, each once. So any two lines have exactly one common point: this is the projective plane with seven points.

Let $B$ be the $7 \times 7$ matrix with the entry $1$ for a point on a line and $0$ elsewhere. By the last remark $BB^{\mathsf T}$ has the entries $3$ on the diagonal and $1$ elsewhere. Its eigenvalues are $9$, once, and $2$, six times. All vertices of the graph have three neighbours, so $A$ is $\frac13$ of the matrix with the blocks $B$ and $B^{\mathsf T}$ beside the diagonal. Its eigenvalues are the square roots of the eigenvalues of $\frac19BB^{\mathsf T}$, with both signs: $\pm 1$ and $\pm\frac{\sqrt2}{3}$. The graph is connected, and
$$ \lambda_1 = 1 - \frac{\sqrt2}{3} = 0.5286 > \frac12 , \qquad \varepsilon = \sqrt{2\Big( 2 - \frac{1}{\lambda_1} \Big)} = 0.4652 . $$
So $G$ has property (T). By @ex:catz-seven it is infinite. This is our first infinite group with the property.

@cor:kazh-abelian says that the abelianization is finite. In $\mathbb{Z}^7$ the relations span the rows of a circulant matrix with the determinant $24$, and $G/[G, G] \cong (\mathbb{Z}/2)^3 \times \mathbb{Z}/3$.
:::

::: figure fig:kazh-heawood {fig=g17-kazh-heawood width=0.8}
The link graph of the seven generators: seven points $x_j$ (filled), seven lines $x_j^{-1}$ (circles), three edges at each vertex. The three thick edges come from the relation $x_0x_1x_3 = 1$.
:::

The margin is small: $0.5286$ against $0.5$. But a small margin is enough, and the proof covers all representations of an infinite group. For this group the number $0.4652$ is even the largest $\varepsilon$ for the seven generators [@bekka2008, Example 5.7.10]. The formula of Żuk's paper gives $0.1249$.

In the same way each finite projective plane, in which every line has $q + 1$ points, gives a graph with $\lambda_1 = 1 - \frac{\sqrt q}{q + 1}$ (@exr:kazh-plane). This is more than $\frac12$ for all $q \geq 2$, and it goes to $1$. Whether a group belongs to the graph depends on a choice of triples as above.

::: algorithm alg:kazh-link (Link graph and constant)
Input: the number $k$ of the generators and a list of relations $xyz$ in the letters $\pm1, \dots, \pm k$. Output: $\lambda_1$, and $\varepsilon$ if $\lambda_1 > \frac12$.

1. For each relation add $1$ to the entries of a symmetric $2k \times 2k$ matrix $W$ at the places $(-x, y)$, $(-y, z)$, $(-z, x)$, and at the transposed places.
2. Let $n(a)$ be the sum of the row $a$ of $W$. Stop if the graph is not connected.
3. Let $C$ be the symmetric matrix with the entries $W_{ab}/\sqrt{n(a)n(b)}$. It has the same eigenvalues as $A$.
4. Compute the eigenvalues of $C$ with Jacobi rotations. Let $\mu$ be the second largest one, and return $\lambda_1 = 1 - \mu$.
5. If $\lambda_1 > \frac12$, return $\varepsilon = \sqrt{2(2 - 1/\lambda_1)}$.
:::

The program finds $\lambda_1 = 0.528595$ for the seven generators, equal to $1 - \frac{\sqrt2}{3}$ up to $10^{-10}$. The first step is short.

```go file=examples/G17/property_t/link.go region=link
```

The criterion does not apply to $SL(3, \mathbb{Z})$: a group for which it works also fixes a point in each action on a larger class of spaces, and $SL(3, \mathbb{Z})$ does not [@bekka2008, Remark 5.6.2]. For this group we need another idea.

::: check chk:kazh-zuk
1. Compute $L(S)$ for $G = \mathbb{Z}$ and $S = \{ -1, 1 \}$. Which hypothesis of @thm:kazh-zuk fails?
2. For which $\lambda_1$ is $\varepsilon = 1$ in @eq:kazh-zuk-constant?
3. Find the letters and the edges that the relation $aab = 1$ gives. What does this relation say about the group?
:::
