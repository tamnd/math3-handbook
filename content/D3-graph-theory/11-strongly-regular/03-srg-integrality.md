---
title: The integrality condition
---

The multiplicities $f$ and $g$ count eigenvectors, so they are whole numbers. @eq:srg-multiplicities has a square root in it, and this gives a strong test for a parameter set.

::: theorem thm:srg-integrality (The integrality condition) {lean="none: rests on the multiplicities of the eigenvalues"}
Let $G$ be a connected strongly regular graph with the parameters $(n, k, a, c)$ and $k < n - 1$. Then one of these holds:

1. $f = g$, and the parameters are $(4c + 1, 2c, c - 1, c)$;
2. $\Delta$ is a perfect square, and $r$ and $s$ are integers.
:::

::: proof
Suppose $f \ne g$. By @eq:srg-multiplicities, $g - f = (2k + (n - 1)(a - c))/\sqrt\Delta$ is a nonzero integer, so $\sqrt\Delta$ is rational. The square root of an integer is rational only when the integer is a perfect square. So $\sqrt\Delta$ is an integer, and $r$ and $s$ are rational roots of @eq:srg-quadratic. A rational root of a monic polynomial with integer coefficients is an integer, so $r$ and $s$ are integers.

Suppose $f = g$. Then $2k + (n - 1)(a - c) = 0$, so $a - c = -2k/(n - 1)$. Since $0 < 2k < 2(n - 1)$, the integer $a - c$ lies strictly between $-2$ and $0$. So $a - c = -1$ and $n - 1 = 2k$. Now @eq:srg-relation reads $k(k - a - 1) = kc$, so $k = a + c + 1 = 2c$. Thus $a = c - 1$ and $n = 2k + 1 = 4c + 1$.
:::

::: definition def:srg-conference-graph (Conference graph)
A strongly regular graph with the parameters $(4c + 1, 2c, c - 1, c)$ for some $c \ge 1$ is a **conference graph**.
:::

::: lean def:srg-conference-graph
:::

The cycle $C_5$ is the conference graph with $c = 1$, and its eigenvalues $\frac12(-1 \pm \sqrt5)$ are irrational. @sec:srg-paley builds a conference graph for each prime $p$ with $p \equiv 1 \pmod 4$. All the other graphs in the table of @sec:srg-eigenvalues have integer eigenvalues, as the theorem says.

The condition rules out many parameter sets that pass @eq:srg-relation. Take $(17, 4, 0, 1)$. The relation holds, since $4 \cdot 3 = 12 \cdot 1$. But $\Delta = 1 + 12 = 13$ is not a square, and $f = g$ would need $k = 8$. So no graph has these parameters. A graph with $(17, 4, 0, 1)$ would be a 4-regular graph of girth 5 and diameter 2 on 17 vertices, and @sec:srg-moore shows why it fails.

## More conditions

Some parameter sets pass both tests and still have no graph. Two more conditions are in the books on the subject [@brouwer2012, Chapter 9]. We state them without proof.

::: theorem thm:srg-krein (The Krein conditions and the absolute bound) {lean="none: needs the Bose-Mesner algebra and its idempotents; the proof is long"}
Let $G$ be a strongly regular graph with the parameters $(n, k, a, c)$, with $0 < c < k < n - 1$, and with the eigenvalues $r^f$ and $s^g$. Then
$$ (r + 1)(k + r + 2rs) \le (k + r)(s + 1)^2 , \qquad (s + 1)(k + s + 2rs) \le (k + s)(r + 1)^2 , $$ {#eq:srg-krein}
and $n \le \frac12 f(f + 3)$ and $n \le \frac12 g(g + 3)$.
:::

The set $(28, 9, 0, 4)$ passes the relation, since $9 \cdot 8 = 18 \cdot 4$. Here $\Delta = 36$, so $r = 1$ and $s = -5$, with $f = 21$ and $g = 6$. These are whole numbers. The second Krein inequality reads $(-4)(-6) \le 4 \cdot 4$, that is $24 \le 16$, which is false.

The tests together give a procedure.

::: algorithm alg:srg-feasible (A test for a parameter set)
Input: four integers $(n, k, a, c)$.

1. if not $0 < c < k < n - 1$ and $0 \le a < k$, output no
2. if $k(k - a - 1) \ne (n - k - 1)c$, output no
3. let $t = 2k + (n - 1)(a - c)$; if $t \ne 0$, then output no unless $\Delta$ is a perfect square and $r$, $s$, $f$ and $g$ are integers
4. compute $r$, $s$, $f$ and $g$; output no if @eq:srg-krein fails or $n$ is above one of the two absolute bounds
5. output yes
:::

A set that passes is a [feasible parameter set]{.idx}. The test assumes $c > 0$, so that the graph is connected, and $c < k$, so that its complement is connected (@exr:srg-disconnected). The function `Feasible` in `examples/D3/srg` carries it out:

```go file=examples/D3/srg/srg.go region=feasible
if !(0 < c && c < k && k < n-1 && 0 <= a && a < k) {
    return false, "range"
}
if k*(k-a-1) != (n-k-1)*c {
    return false, "relation"
}
disc := (a-c)*(a-c) + 4*(k-c)
t := 2*k + (n-1)*(a-c) // (g - f) times the square root of disc
if t != 0 {            // not a conference graph: the eigenvalues must be integers
    d, square := isqrt(disc)
    if !square || (a-c+d)%2 != 0 {
        return false, "integrality"
    }
    r, s := (a-c+d)/2, (a-c-d)/2
    if (-k-(n-1)*s)%(r-s) != 0 || (k+(n-1)*r)%(r-s) != 0 {
        return false, "integrality"
    }
}
r, s, f, g := Eigen(p)
const eps = 1e-9
kf := float64(k)
if (r+1)*(kf+r+2*r*s) > (kf+r)*(s+1)*(s+1)+eps || (s+1)*(kf+s+2*r*s) > (kf+s)*(r+1)*(r+1)+eps {
    return false, "krein"
}
if float64(n) > f*(f+3)/2+eps || float64(n) > g*(g+3)/2+eps {
    return false, "absolute"
}
return true, ""
```

The integers $r$ and $s$ come from the integer square root, so step 3 uses no floating point. The Krein step uses floating point, with a small tolerance, since a conference graph has irrational eigenvalues. The tests list 56 feasible parameter sets with $n \le 50$. A feasible set need not have a graph, and the notes give two such sets.

::: check chk:srg-integrality
1. Show that $(21, 10, 4, 5)$ passes @eq:srg-relation, and decide whether it is a conference graph or has integer eigenvalues.
2. Show that $(15, 4, 1, 1)$ fails @alg:srg-feasible, and find the step at which it fails.
:::
