---
title: Exercises
---

::: exercise exr:tur-small {level=1 compute=true}
Compute $t_r(n)$ for $2 \le r \le 4$ and $1 \le n \le 8$. Check your table with `TuranEdges` in `examples/D3/extremal`.
:::

::: exercise exr:tur-saturated {level=1}
Let $n \ge r$. Show that adding any edge to $T_r(n)$ creates a $K_{r+1}$.
:::

::: exercise exr:tur-path-caro-wei {level=1 compute=true}
Compute the Caro-Wei bound of the path $P_n$ with $n \ge 2$ vertices, and compare it with $\alpha(P_n)$. Check the bound with `CaroWeiBound` for $n = 8$.
:::

::: exercise exr:tur-triangle-count {level=2}
Let $n$ be even. Add one edge to $K_{n/2, n/2}$. Show that the new graph has exactly $n/2$ triangles, and compare with @prop:tur-triangle-count.
:::

::: exercise exr:tur-path-p4 {level=2}
Find $\operatorname{ex}(n, P_4)$ for the path $P_4$ with four vertices and $n \ge 3$. Describe the extremal graphs.
:::

::: exercise exr:tur-mantel-cs {level=2}
Let $G$ have no triangle and $n^2/4$ edges, with $n$ even. Use the equality cases of @eq:tur-cs-degrees and of $\deg u + \deg v \le n$ to show that $G$ is $\frac{n}{2}$-regular and that $G = K_{n/2, n/2}$.
:::

::: exercise exr:tur-caro-wei-equality {level=2}
Show that equality holds in @thm:tur-caro-wei if and only if $G$ is a union of complete graphs with no common vertices.
:::

::: exercise exr:tur-turan-unique {level=3}
Prove @thm:tur-turan-unique by induction on $n$. Follow the equality cases in the proof of @thm:tur-turan.
:::

::: exercise exr:tur-motzkin-straus {level=3}
Prove the upper bound of @thm:tur-motzkin-straus. Take a maximum point $x$ of $f$ on $\Delta$ with the fewest nonzero entries. Show that its support is a clique, by moving weight between two vertices of the support that are not adjacent. Then use Cauchy-Schwarz on the support.
:::

::: exercise exr:tur-odd-girth {level=3}
Let $k \ge 2$, and let $G$ be a graph on $n$ vertices with no odd cycle of length less than $2k + 1$. Show that $\delta(G) > \frac{2n}{2k + 1}$ forces $G$ to be bipartite. Show that the blow-up of $C_{2k+1}$ makes the bound sharp.
:::

::: exercise exr:tur-polarity {level=3}
Prove part 1 of @thm:tur-polarity. Show that the vectors $z$ with $x \cdot z = 0$ form $p + 1$ points, and count the absolute points by counting the solutions of $x_1^2 + x_2^2 + x_3^2 = 0$. You may use that this equation has $p^2$ solutions in $\mathbb{F}_p^3$.
:::

::: exercise exr:tur-reiman {level=3}
Let $G$ have $n$ vertices, $m$ edges and no $C_4$. Show that $\sum_v \binom{\deg v}{2} \le \binom{n}{2}$, and deduce $m \le \frac{n}{4}\left(1 + \sqrt{4n - 3}\right)$. Compare with $\operatorname{ER}_p$.
:::

::: exercise exr:tur-erdos-stone-paper {level=4}
Read Erdős and Stone [@erdosstone1946]. State the size of the parts that their proof finds as a function of $n$, and explain why it grows.
:::

::: exercise exr:tur-andrasfai-paper {level=4}
Read Andrásfai, Erdős and Sós [@andrasfai1974]. State their theorem for $K_{r+1}$, and describe the graphs that show the bound is sharp.
:::

::: exercise exr:tur-motzkin-straus-paper {level=4}
Read Motzkin and Straus [@motzkin1965]. Compare their proof with the one of @exr:tur-motzkin-straus, and find what they say about the points where the maximum is reached.
:::

::: exercise exr:tur-kst-paper {level=4}
Read Kővári, Sós and Turán [@kovari1954]. State their bound on the number of 1s in an $m \times n$ matrix of 0s and 1s with no $s \times t$ block of 1s, and derive @thm:tur-kst from it.
:::
