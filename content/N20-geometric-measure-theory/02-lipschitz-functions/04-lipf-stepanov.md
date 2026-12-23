---
title: Stepanov's theorem
---

A function can be Lipschitz near no point and still be differentiable at many points. Is there a version of Rademacher's theorem that looks at one point at a time?

Let $U \subseteq \mathbb{R}^n$ be open and let $f \colon U \to \mathbb{R}^N$ be any map. We do not assume that it is continuous or measurable. Let
$$ S = \Big\{ x \in U : \limsup_{y \to x} \frac{|f(y) - f(x)|}{|y - x|} < \infty \Big\} . $$ {#eq:lipf-stepanov-set}
If $f$ is differentiable at $x$, then $x \in S$. The theorem says that the converse is true up to a null set.

::: lemma lem:lipf-stepanov-set (The set S is a Borel set)
For $k \in \mathbb{N}$ let $S_k$ be the set of the points $x \in U$ with
$$ |f(y) - f(x)| \le k|y - x| \qquad \text{for all } y \in U \text{ with } |y - x| < \tfrac1k . $$ {#eq:lipf-stepanov-k}
Each $S_k$ is closed in $U$, and $S = \bigcup_k S_k$.
:::

::: proof
The second statement is the definition of the upper limit. Let $x_i \in S_k$ tend to $x \in U$. For large $i$ we have $|x - x_i| < \frac1k$, so $|f(x) - f(x_i)| \le k|x - x_i|$ and $f(x_i) \to f(x)$. Let $y \in U$ with $|y - x| < \frac1k$. Then $|y - x_i| < \frac1k$ for large $i$, and $|f(y) - f(x_i)| \le k|y - x_i|$. The limit $i \to \infty$ gives @eq:lipf-stepanov-k for $x$.
:::

We used no property of $f$ beyond @eq:lipf-stepanov-k. The set $S$ is a countable union of relatively closed sets even if $f$ is not measurable.

::: theorem thm:lipf-stepanov (Stepanov)
Let $U \subseteq \mathbb{R}^n$ be open and $f \colon U \to \mathbb{R}^N$ any map. Then $f$ is differentiable at almost every point of the set $S$ in @eq:lipf-stepanov-set.
:::

This is **Stepanov's theorem**. The proof is due to Malý [@maly1999]. Near a point of $S$ the graph of $f$ lies between the graphs of two Lipschitz functions that touch it at the point.

::: proof
The set $S$ of $f$ is contained in the set $S$ of each coordinate $f_i$. So we may assume $N = 1$.

Consider all pairs $(B, k)$ with $k \in \mathbb{N}$ and an open ball $B \subseteq U$ with a rational radius and a center with rational coordinates, such that $f$ is bounded on $B$. There are countably many pairs. For each pair let
$$ u(x) = \sup_{y \in B} \big( f(y) - k|x - y| \big) , \qquad v(x) = \inf_{y \in B} \big( f(y) + k|x - y| \big) , \qquad x \in B . $$ {#eq:lipf-envelopes}
Both are real, because $f$ is bounded on $B$. As in @thm:lipf-mcshane both have the constant $k$, and $y = x$ shows $v \le f \le u$ on $B$. By @thm:lipf-rademacher there is a null set $Z_{B, k} \subset B$ such that $u$ and $v$ are differentiable at each point of $B \setminus Z_{B, k}$. The union $Z$ of all these null sets is a null set.

Let $x \in S \setminus Z$. We have $x \in S_k$ for some $k$. Choose a ball $B$ as above that contains $x$ and has a diameter less than $\frac1k$. For $y \in B$ then $|f(y) - f(x)| \le k|y - x| \le 1$. So $f$ is bounded on $B$, and $(B, k)$ is one of the pairs. Moreover $f(y) - k|x - y| \le f(x)$ for all $y \in B$, so $u(x) = f(x)$. In the same way $v(x) = f(x)$.

The function $u - v \ge 0$ is $0$ at $x$ and differentiable there. So $D(u - v)(x) = 0$, and $u$ and $v$ have the same derivative $M$ at $x$. From $v \le f \le u$ on $B$ we get
$$ v(y) - v(x) - M(y - x) \le f(y) - f(x) - M(y - x) \le u(y) - u(x) - M(y - x) . $$
Both outer terms divided by $|y - x|$ tend to $0$ for $y \to x$. So $f$ is differentiable at $x$ with the derivative $M$.
:::

::: figure fig:lipf-stepanov {fig=n20-lipf-stepanov width=0.85}
A function $f$ with jumps on $B = (-1, 1)$. It is $\frac12 y^2$ or $-\frac12 y^2$, in turn, on intervals that shrink to $0$ (thick). The functions $u$ and $v$ of the proof for $k = 1$ (thin) enclose $f$ and touch it at $0$. So $f$ has the derivative $0$ there.
:::

::: example ex:lipf-wild (A function that is wild off a closed set)
Let $K \subset \mathbb{R}$ be closed, let $E \subset \mathbb{R}$ be a set such that both $E$ and its complement are dense, and let
$$ f(x) = d(x, K)^2 \text{ for } x \in E , \qquad f(x) = 0 \text{ for } x \notin E . $$
At $x \in K$ we have $|f(y) - f(x)| \le |y - x|^2$, so $f'(x) = 0$ and $x \in S$. If $x \notin K$, then near $x$ the function takes the value $0$ and values above a fixed positive number, both on dense sets. So $f$ is not continuous at $x$, and $x \notin S$. Hence $S = K$, and here $f$ is differentiable at every point of $S$. If $K$ is a fat Cantor set, then $K$ contains no interval and has positive measure. The theorem is not empty for this function, although no open interval has a point near which $f$ is Lipschitz.
:::

If $f$ is Lipschitz on compact subsets of $U$, then $S = U$, and we get @thm:lipf-rademacher back. A monotone function on the line is another case. It need not be Lipschitz, but its difference quotients are bounded near almost every point. So Stepanov's theorem gives Lebesgue's theorem that it has a derivative almost everywhere (@exr:lipf-monotone).

::: check chk:lipf-stepanov
1. Let $f = 1$ on the rational numbers and $f = 0$ elsewhere. What is $S$?
2. Is $0 \in S$ for $f(x) = \sqrt{|x|}$? For $f(x) = x \sin \frac1x$ with $f(0) = 0$? In which of the two cases is $f$ differentiable at $0$?
3. Why does the proof use only countably many balls $B$?
:::
