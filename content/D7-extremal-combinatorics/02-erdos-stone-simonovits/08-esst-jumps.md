---
title: Jumps
---

The Turán density of a graph is one of the numbers $0, \frac{1}{2}, \frac{2}{3}, \frac{3}{4}, \dots$ by @eq:esst-chromatic. No graph has a density in the open interval from $0$ to $\frac{1}{2}$. Is there such a gap for hypergraphs?

::: corollary cor:esst-jump (The first gap)
Let $k \ge 2$, and let $\mathcal{H}$ be a $k$-uniform hypergraph with at least one edge. Then either $\pi(\mathcal{H}) = 0$ or $\pi(\mathcal{H}) \ge \frac{k!}{k^k}$. The first case holds exactly when $\mathcal{H}$ is $k$-partite.
:::

::: proof
If $\mathcal{H}$ is $k$-partite, then $\pi(\mathcal{H}) = 0$ by @cor:esst-partite-zero. If it is not, then no [[complete-partite-hypergraph|complete k-partite hypergraph]] contains $\mathcal{H}$, since each hypergraph contained in a $k$-partite one is $k$-partite. The hypergraph $K^{(k)}(a)$ has $n = ka$ vertices and $a^k$ edges, so
$$ \pi(\mathcal{H}) \ge \lim_{a \to \infty} \frac{a^k}{\binom{ka}{k}} = \frac{k!}{k^k} . $$
:::

For $k = 2$ this is $\frac{1}{2}$. For $k = 3$ it is $\frac{6}{27} = \frac{2}{9} \approx 0.222$, and for $k = 4$ it is $\frac{24}{256} = \frac{3}{32}$. The bound $\frac{2}{9}$ is met: the 3-uniform hypergraph with the edges $123$, $124$, $345$ has Turán density $\frac{2}{9}$ by a theorem of Frankl and Füredi [@franklfuredi1983], which we state without proof.

## Dense parts of sparse hypergraphs

The gap has a stronger form. A hypergraph with a small positive density contains large parts that are much denser than the whole. Erdős asked for which densities this is so.

::: definition def:esst-jump (Jump)
Let $k \ge 2$ and $0 \le \alpha < 1$. The number $\alpha$ is a **jump** for $k$ if there is a $c > 0$ with the following property. For every $\varepsilon > 0$ and every integer $m \ge k$ there is an $n_0$ such that every $k$-uniform hypergraph on $n \ge n_0$ vertices with density at least $\alpha + \varepsilon$ has a set of $m$ vertices on which its density is at least $\alpha + c$.
:::

The point is that $c$ does not depend on $\varepsilon$ or on $m$. The density above $\alpha$ can be as small as we like, and some subset of any fixed size is denser by a fixed amount.

::: proposition prop:esst-jump-zero (The numbers below $k!/k^k$ are jumps)
Let $k \ge 2$. Every $\alpha$ with $0 \le \alpha < \frac{k!}{k^k}$ is a jump for $k$, with $c = \frac{k!}{k^k} - \alpha$.
:::

::: proof
Let $\varepsilon > 0$ and $m \ge k$. A hypergraph $\mathcal{G}$ with density at least $\alpha + \varepsilon$ has at least $\varepsilon \binom{n}{k}$ edges, which is at least $\varepsilon n^k/(2 \, k!)$ for large $n$. By @cor:esst-partite-zero, $\mathcal{G}$ contains $K^{(k)}(m)$ when $n$ is large in terms of $k$, $m$ and $\varepsilon$.

Let $b(m)$ be the largest number of edges of a $k$-partite hypergraph on $m$ vertices. A $k$-partite hypergraph stays $k$-partite when a vertex is removed. So the proof of @prop:esst-density-exists shows that $b(m)/\binom{m}{k}$ does not increase with $m$. For $m = ka$ it is $a^k/\binom{ka}{k}$, by the inequality between the geometric and the arithmetic mean of the class sizes, so its limit is $\frac{k!}{k^k}$. So $b(m) \ge \frac{k!}{k^k} \binom{m}{k}$ for every $m$. A complete $k$-partite hypergraph with $b(m)$ edges on $m$ vertices has classes of size at most $m$, so $K^{(k)}(m)$ contains it. Its $m$ vertices span a part of $\mathcal{G}$ with density at least $\frac{k!}{k^k} = \alpha + c$.
:::

A jump gives a gap for Turán densities, also for families.

::: proposition prop:esst-jump-gap (A jump gives a gap)
Let $\alpha$ be a jump for $k$ with the constant $c$. Then no nonempty family $\mathcal{F}$ of $k$-uniform hypergraphs, each with at least one edge, has $\alpha < \pi(\mathcal{F}) < \alpha + c$.
:::

::: proof
Suppose that $\pi(\mathcal{F}) = \alpha + \varepsilon$ with $0 < \varepsilon < c$. Let $m \ge k$, and let $\mathcal{G}$ be an $\mathcal{F}$-free hypergraph on $n$ vertices with $\operatorname{ex}(n, \mathcal{F})$ edges. By @prop:esst-density-exists its density is at least $\pi(\mathcal{F}) = \alpha + \varepsilon$. For large $n$ it has a set of $m$ vertices with density at least $\alpha + c$. The part of $\mathcal{G}$ on this set is $\mathcal{F}$-free, so $\operatorname{ex}(m, \mathcal{F})/\binom{m}{k} \ge \alpha + c$. This holds for every $m \ge k$, so $\pi(\mathcal{F}) \ge \alpha + c$, a contradiction.
:::

## Which numbers are jumps?

For graphs every number in $[0, 1)$ is a jump. This follows from the theorem of Erdős and Stone, and it is @exr:esst-graph-jumps. Erdős conjectured that the same holds for every $k \ge 3$. This is false. We state three results without proof.

- Frankl and Rödl proved that for $k \ge 3$ and each integer $l > 2k$ the number $1 - \frac{1}{l^{k-1}}$ is not a jump for $k$ [@franklrodl1984]. For $k = 3$ and $l = 7$ this is $\frac{48}{49}$.
- Baber and Talbot proved that for $k = 3$ every number in $[0.2299, 0.2316)$ is a jump, and every number in $[0.2871, \frac{8}{27})$ [@babertalbot2011]. These are jumps above $\frac{2}{9}$. The number $0.2871$ is their upper bound for the density of $K_4^{(3)}$ minus an edge, which is at least $\frac{2}{7} \approx 0.2857$ by @exr:esst-minus-edge.
- Füredi, Pikhurko and Simonovits proved that the hypergraph with the edges $abc$, $ade$, $bde$, $cde$ has Turán density $\frac{4}{9}$ [@furedipikhurko2003].

It is open whether $\frac{2}{9}$ is a jump for $k = 3$. If it is, there is a second gap directly above $\frac{2}{9}$. @prop:esst-jump-zero says nothing about $\frac{2}{9}$ itself.

A preprint of Liu and Mubayi claims that $\frac{4}{9}$ is not a jump for $k = 3$ (arXiv 2605.13567, May 13, 2026) [@liumubayi2026]. The authors conjecture that it is the smallest number that is not a jump. The preprint is not refereed, and we use it nowhere.

@fig:esst-densities puts the known values on two lines. For $k = 2$ the picture is complete. For $k = 3$ it has a few points and one interval that is known to be empty.

::: figure fig:esst-densities {fig=d7-esst-densities width=1}
Turán densities of single hypergraphs in $[0, 1]$. Top, $k = 2$: the values $1 - \frac{1}{r}$, all of them up to $r = 12$. Bottom, $k = 3$: the proved values $0$, $\frac{2}{9}$, $\frac{4}{9}$ and $\frac{3}{4}$, and the interval from $\frac{5}{9}$ to $0.5617$ that contains $\pi(K_4^{(3)})$. The hatched parts are the first gaps, from $0$ to $\frac{1}{2}$ and from $0$ to $\frac{2}{9}$.
:::

::: pitfall pit:esst-gap-open (The gap ends at $2/9$, and what comes next is not known)
The proved gap for $k = 3$ is the open interval from $0$ to $\frac{2}{9}$. The number $\frac{2}{9}$ is a Turán density. That $\frac{2}{9}$ is a jump is a question and not a theorem.
:::

::: check chk:esst-jumps
1. What is the first gap for $k = 5$?
2. Can a family of 4-uniform hypergraphs have Turán density $0.09$? What do the proved results say about $0.1$?
3. In @def:esst-jump, what goes wrong if $c$ may depend on $m$?
:::
