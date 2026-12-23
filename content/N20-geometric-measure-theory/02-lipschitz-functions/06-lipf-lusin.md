---
title: Lipschitz functions are nearly continuously differentiable
---

A Lipschitz map can have a dense set of corners. Yet we can remove a set of small measure so that a map of class $C^1$ remains. So many statements on Lipschitz maps follow from the statements on smooth maps, with a countable number of exceptions of small measure.

The plan has three steps. The derivative is a measurable function, so it is continuous on a large compact set. The convergence of the difference quotients is uniform on a large compact set. Then Whitney's theorem extends the map.

## Lusin's theorem for measures

N6 has theorems of this kind for one real function (@thm:mfn-lusin and @prop:rmk-lusin). We need compact sets inside a given set, and maps. Chapter 4 uses the lemma for measures that live on surfaces.

::: lemma lem:lipf-lusin-measure (Lusin's theorem on a set of finite measure)
Let $\mu$ be a Borel measure on $\mathbb{R}^n$ that is finite on compact sets. Let $A \subseteq \mathbb{R}^n$ be a Borel set with $\mu(A) < \infty$, let $h \colon A \to \mathbb{R}^k$ be a Borel map, and let $\varepsilon > 0$. There is a compact set $K \subseteq A$ with $\mu(A \setminus K) < \varepsilon$ such that the restriction of $h$ to $K$ is continuous.
:::

::: proof
For $j \ge 1$ divide $\mathbb{R}^k$ into the half-open cubes of side $2^{-j}$ with corners at the points of $2^{-j} \mathbb{Z}^k$. Let $h_j(x)$ be the lower corner of the cube that contains $h(x)$. Then $|h_j - h| \le \sqrt k \, 2^{-j}$, and $h_j$ has countably many values. So $A$ is the union of countably many disjoint Borel sets $A_{j,1}, A_{j,2}, \dots$ on which $h_j$ is constant.

Since $\mu(A) < \infty$, there is a number $m$ such that the sets $A_{j,i}$ with $i > m$ have a union of measure less than $2^{-j-1} \varepsilon$. By @thm:rmk-regular the measure $\mu$ is inner regular on Borel sets. So for $i \le m$ there are compact sets $K_{j,i} \subseteq A_{j,i}$ with $\mu(A_{j,i} \setminus K_{j,i}) < \frac1m 2^{-j-1} \varepsilon$. Let $K_j$ be their union. It is compact with $\mu(A \setminus K_j) < 2^{-j} \varepsilon$. The sets $K_{j,1}, \dots, K_{j,m}$ are compact and disjoint, so they have positive distances, and $h_j$ is continuous on $K_j$.

The set $K = \bigcap_j K_j$ is compact, and $\mu(A \setminus K) < \sum_j 2^{-j} \varepsilon = \varepsilon$. On $K$ the continuous functions $h_j$ converge uniformly to $h$, so $h$ is continuous on $K$.
:::

If $A$ and $h$ are only measurable for the completion of $\mu$, the lemma still holds. There is a Borel set $A' \subseteq A$ with $\mu(A \setminus A') = 0$ on which $h$ is a Borel map.

## The approximation

::: theorem thm:lipf-lusin (Approximation of Lipschitz maps by C^1 maps)
Let $f \colon \mathbb{R}^n \to \mathbb{R}^N$ be Lipschitz and $\varepsilon > 0$. There is a map $g \colon \mathbb{R}^n \to \mathbb{R}^N$ of class $C^1$ such that the set of the points $x$ where $f(x) \ne g(x)$, or where $f$ is not differentiable, or where $Df(x) \ne Dg(x)$, has a measure less than $\varepsilon$.
:::

This is the **Lusin approximation** of a Lipschitz map.

::: proof
Let $D$ be the set of the points where $f$ is differentiable. By @thm:lipf-rademacher and @lem:lipf-borel it is a Borel set whose complement has measure $0$, and $Df$ is a Borel map on $D$. For $j \in \mathbb{N}$ and $x \in D$ let
$$ \eta_j(x) = \sup \Big\{ \frac{|f(x + v) - f(x) - Df(x) v|}{|v|} : 0 < |v| \le \tfrac1j \Big\} . $$ {#eq:lipf-lusin-remainder}
The quotient is continuous in $v$, so vectors $v$ with rational coordinates give the same supremum. Hence $\eta_j$ is a Borel function. By the definition of the derivative $\eta_j \to 0$ on $D$.

*A compact set in each shell.* Let $A_i = \{x \in D : i - 1 \le |x| < i\}$ for $i \ge 1$. These sets are disjoint and bounded, and their union is $D$. By Egorov's theorem (@thm:mfn-egorov) there is a measurable set $A_i' \subseteq A_i$ with $|A_i \setminus A_i'| < 2^{-i-1} \varepsilon$ on which $\eta_j \to 0$ uniformly. We may take a Borel set, since we can leave out a null set. By @lem:lipf-lusin-measure there is a compact set $K_i \subseteq A_i'$ with $|A_i' \setminus K_i| < 2^{-i-1} \varepsilon$ on which $Df$ is continuous. Let
$$ F = \bigcup_{i=1}^{\infty} K_i , \qquad |\mathbb{R}^n \setminus F| \le \sum_{i=1}^{\infty} |A_i \setminus K_i| < \sum_{i=1}^{\infty} 2^{-i} \varepsilon = \varepsilon . $$

*The condition of Whitney.* A bounded set meets only finitely many of the sets $K_i$. So $F$ is closed, and it is not empty, because its complement has finite measure. The sets $K_i$ are disjoint and compact. So each point of $K_i$ has a neighborhood that meets no other $K_l$, and $Df$ is continuous on $F$. A compact set $K \subseteq F$ meets only finitely many $K_i$, so $\eta_j \to 0$ uniformly on $K$. For $a, b \in K$ with $0 < |b - a| \le \frac1j$
$$ \frac{|f(b) - f(a) - Df(a)(b - a)|}{|b - a|} \le \eta_j(a) . $$
So $\rho_K(t) \to 0$ for $t \to 0$ in each coordinate, with $L = Df$. By @thm:lipf-whitney there is a map $g$ of class $C^1$ with $g = f$ and $Dg = Df$ on $F$. The bad set lies in $\mathbb{R}^n \setminus F$.
:::

The proof does not use the Lipschitz constant. It works for every continuous map that is differentiable at almost every point. By @thm:lipf-stepanov it is enough that $f$ is continuous and that its difference quotients are bounded near almost every point.

::: example ex:lipf-lusin (Rounding a corner)
Let $f(x) = |x|$ on the line and $0 < \delta \le 1$. Let
$$ g(x) = \frac{x^2 + \delta^2}{2\delta} \text{ for } |x| < \delta , \qquad g(x) = |x| \text{ for } |x| \ge \delta . $$
At $x = \pm\delta$ the values and the derivatives fit, so $g \in C^1(\mathbb{R})$. We have $g(x) - f(x) = \frac{(\delta - |x|)^2}{2\delta} > 0$ for $|x| < \delta$. So $\{f \ne g\} = (-\delta, \delta)$ has the measure $2\delta$.

A function $g$ of class $C^1$ cannot be equal to $f$ almost everywhere. Two continuous functions that are equal almost everywhere are equal everywhere, and $f$ has a corner. So the number $\varepsilon$ in the theorem cannot be $0$.
:::

::: figure fig:lipf-lusin {fig=n20-lipf-lusin width=0.9}
A Lipschitz function with five corners (thin) and a function of class $C^1$ (thick). They are equal outside the five marked intervals, where a parabola rounds the corner as in @ex:lipf-lusin.
:::

For the function of @ex:lipf-sum with its dense corners, rounding every corner one by one needs care, since the intervals overlap. The theorem does the work: outside an open set of measure $\varepsilon$ that contains all rational numbers of $[0, 1]$, the function agrees with a function of class $C^1$.

What we lose is a rate. The theorem says nothing on the size of $\nabla^2 g$ or on how the complement of $F$ looks. If the complement has small measure, it can still be dense.

::: check chk:lipf-lusin
1. Why does the proof use shells and not one compact set for all of $\mathbb{R}^n$?
2. The set $\{f \ne g\}$ is open. Can it be empty for a function $f$ that is not of class $C^1$?
3. Let $g$ be as in the theorem for $f$ and $\varepsilon$, with $N = 1$. Is $g$ Lipschitz near each point? Must it be Lipschitz on $\mathbb{R}^n$ by the theorem as stated?
:::
