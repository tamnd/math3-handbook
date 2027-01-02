---
title: Exercises
---

::: exercise exr:swhc-rp-complement {level=1}
Let $\gamma = \gamma^1_n$ over $\mathbb{R}P^n$, and let $\gamma^\perp$ be its complement in $\varepsilon^{n+1}$. Show that $w(\gamma^\perp) = 1 + a + a^2 + \cdots + a^n$. Deduce that each section of $\gamma^\perp$ has a zero.
:::

::: exercise exr:swhc-sphere {level=1}
(a) Show that $TS^n \oplus \varepsilon^1$ is trivial, and that $w(TS^n) = 1$.

(b) Show that $w(S^m \times S^n) = 1$.

(c) Show that $S^1 \times S^2$ is parallelizable, although $S^2$ is not.
:::

::: exercise exr:swhc-line-sum {level=1}
(a) Let $L$ and $L'$ be line bundles over a base $X$ such that $L \oplus L'$ is trivial. Show that $L \cong L'$.

(b) Show by an example that $L \oplus L$ need not be trivial.
:::

::: exercise exr:swhc-klein {level=1}
(a) G9 shows that the Klein bottle $K$ bounds (@ex:cobd-klein). What are its Stiefel-Whitney numbers?

(b) Compute the numbers $w_1^2[\mathbb{R}P^2]$ and $w_2[\mathbb{R}P^2]$. Deduce that $\mathbb{R}P^2$ and $K$ are not cobordant.

(c) Find the numbers of $\mathbb{R}P^2 \sqcup \mathbb{R}P^2$, and find a manifold that it bounds.
:::

::: exercise exr:swhc-exterior {level=1}
Let $E$ be a bundle of rank $k$ over a base, and let $1 \leq j \leq k$. Show that $w_1(\Lambda^j E) = \binom{k-1}{j-1} w_1(E)$. Deduce that $\Lambda^2 E$ is orientable for each bundle $E$ of rank $3$.
:::

::: exercise exr:swhc-rp10 {level=2 compute=true}
Compute $w(T\mathbb{R}P^{10})$ and $\bar w(\mathbb{R}P^{10})$ by hand. Which is the largest $N$ for which @prop:swhc-dual-classes rules out an immersion of $\mathbb{R}P^{10}$ in $\mathbb{R}^N$? Check the answer with the package `examples/G11/swclasses`.
:::

::: exercise exr:swhc-tensor-rank2 {level=2}
Let $E$ be a bundle of rank $2$ and $L$ a line bundle over a paracompact Hausdorff space, and let $u = w_1(L)$.

(a) Show that $w_1(E \otimes L) = w_1(E)$ and $w_2(E \otimes L) = w_2(E) + w_1(E) \, u + u^2$.

(b) Check the formula for $E = \varepsilon^2$ and $L = \gamma^1_2$ over $\mathbb{R}P^2$.

(c) Check that the formula gives $w(E \otimes L \otimes L) = w(E)$, and explain why this must hold.
:::

::: exercise exr:swhc-rp-orientable {level=2}
(a) Let $n \geq 1$. Show that $\mathbb{R}P^n$ is orientable exactly if $n$ is odd.

(b) Let $m, n \geq 1$. Show that $\mathbb{R}P^m \times \mathbb{R}P^n$ is orientable exactly if $m$ and $n$ are both odd.

(c) Let $n \geq 2$. Show that $w_1(\mathbb{R}P^n) = w_2(\mathbb{R}P^n) = 0$ exactly if $n \equiv 3$ modulo $4$.
:::

::: exercise exr:swhc-product-bounds {level=2}
Let $M$ and $N$ be closed manifolds.

(a) Let $M = \partial W$ for a compact manifold $W$. Show that $W \times N$ is a compact manifold with the boundary $M \times N$.

(b) Deduce that $[M] [N] = [M \times N]$ is a well defined product $\mathfrak{N}_m \times \mathfrak{N}_n \to \mathfrak{N}_{m+n}$.

(c) Show that $\mathbb{R}P^3 \times \mathbb{R}P^2$ bounds. Check with @eq:swhc-product-classes that all its numbers are $0$.
:::

::: exercise exr:swhc-three-lines {level=2}
Over $(\mathbb{R}P^\infty)^3$ let $E = \mathrm{pr}_1^* \gamma \oplus \mathrm{pr}_2^* \gamma \oplus \mathrm{pr}_3^* \gamma$.

(a) Compute $w(E)$.

(b) Show that $w_2(E)$ is not a product $u v$ of two classes $u, v$ of degree $1$.

(c) Deduce that $E$ is not isomorphic to $L \oplus L' \oplus \varepsilon^1$ for any line bundles $L$ and $L'$.
:::

::: exercise exr:swhc-lean {level=2 lean=true}
The computations of Section 2.5 use the rule $(1 + a)^{2^r} = 1 + a^{2^r}$ in a commutative ring in which $2 = 0$. Prove it in Lean.

```lean
import Mathlib.Algebra.CharP.Lemmas

theorem one_add_pow_two_pow {R : Type*} [CommRing R] [CharP R 2] (a : R) (r : ℕ) :
    (1 + a) ^ 2 ^ r = 1 + a ^ 2 ^ r := by
  sorry
```
:::

::: exercise exr:swhc-gr-tangent {level=2 compute=true}
Let $N \geq 3$, and let $\gamma$ be the tautological bundle over $\operatorname{Gr}_2(\mathbb{R}^N)$, with the classes $w_1, w_2$.

(a) Use @exr:clsp-tangent-gr to show that $T\operatorname{Gr}_2(\mathbb{R}^N) \oplus \operatorname{Hom}(\gamma, \gamma) \cong N \gamma$.

(b) Show that $w(\operatorname{Hom}(\gamma, \gamma)) = 1 + w_1^2$. Deduce that $w(T\operatorname{Gr}_2(\mathbb{R}^N)) = (1 + w_1 + w_2)^N (1 + w_1^2)^{-1}$, and find $w_1$ and $w_2$ of the tangent bundle.

(c) Let $N = 4$. Use the relations $v_3 = v_4 = 0$ of Section 2.9 to show that $w(T\operatorname{Gr}_2(\mathbb{R}^4)) = 1 + w_1^2$. Check this with a program that computes in the ring of @eq:swhc-gr2-map.
:::

::: exercise exr:swhc-immersion {level=3}
Let $n \geq 1$, and let $2^s$ be the least power of $2$ with $2^s > n$.

(a) Show that $\bar w(\mathbb{R}P^n) = (1 + a)^{2^s - n - 1}$, and that its top degree is $2^s - n - 1$. Deduce that the last column of the table in Section 2.9 is $\mathbb{R}^{2^s - 2}$ for every $n$.

(b) Show that if $\mathbb{R}P^n$ immerses in $\mathbb{R}^{n+1}$, then $n + 1$ or $n + 2$ is a power of $2$.
:::

::: exercise exr:swhc-sphere-bundle {level=3}
Let $M$ be a closed manifold of dimension $n$, and let $E$ be a smooth bundle of rank $k \geq 1$ over $M$ with a smooth metric. Let $D(E)$ and $S(E)$ be the vectors of length at most $1$ and exactly $1$, with the map $p \colon S(E) \to M$.

(a) Show that $D(E)$ is a compact manifold with the boundary $S(E)$. Deduce that all Stiefel-Whitney numbers of $S(E)$ are $0$.

(b) Show that $TS(E) \oplus \varepsilon^1 \cong p^*(TM \oplus E)$, so that $w(S(E)) = p^*(w(M) \, w(E))$.

(c) Let $M = S^2$ and $E = TS^2$, so that $S(E) \cong \mathbb{R}P^3$ by @ex:cobd-rp3. Compare (b) with @prop:swhc-projective.
:::

::: exercise exr:swhc-flags-rank2 {level=3}
Let $E$ be a bundle of rank $2$ with a metric over a base $X$.

(a) Show that $(L_1, L_2) \mapsto L_1$ is a homeomorphism $\operatorname{Fl}(E) \to P(E)$ over $X$, under which $\ell_1$ is $\ell_E$ and $\ell_2$ is its complement in $\pi^* E$.

(b) Show that $x_1 + x_2 = \pi^* w_1(E)$ and $x_1 x_2 = \pi^* w_2(E)$ in $H^*(P(E))$.

(c) Deduce the relation of @prop:swhc-relation for $E$ from (b), without the uniqueness in @thm:swhc-leray-hirsch.

(d) Let $E = \gamma_{\mathbb{R}}$ over $\mathbb{C}P^1$, so that $P(E) = \mathbb{R}P^3$ as in @lem:swhc-test-bundle. Compute $x_1$ and $x_2$.
:::

::: exercise exr:swhc-projective-ring {level=3}
Let $E$ be a bundle of rank $k \geq 1$ over a base $X$.

(a) Show that $b \mapsto \pi^* b$ and $t \mapsto x_E$ give an isomorphism of rings
$$ H^*(X)[t] / \big( t^k + w_1(E) \, t^{k-1} + \cdots + w_k(E) \big) \to H^*(P(E)) . $$

(b) Let $E = \gamma \oplus \varepsilon^1$ over $\mathbb{R}P^n$. Show that $H^*(P(E)) = \mathbb{Z}/2[a, x] / (a^{n+1}, x^2 + a x)$.

(c) Let $n = 1$ in (b). Show that $x^2 \neq 0$. Deduce that $P(E)$ is not homotopy equivalent to the torus $S^1 \times S^1$.
:::

::: exercise exr:swhc-dold {level=3 source=dold1956}
This exercise finds a closed $5$-manifold that does not bound. Let $Y = S^1 \times \mathbb{C}P^2$, with $S^1 \subseteq \mathbb{C}$, and let $\tau(t, z) = (-t, \bar{z})$, where $\bar{z}$ conjugates the coordinates. The *Dold manifold* is $P(1, 2) = Y / \tau$. Let $H$ be the tautological complex line bundle over $\mathbb{C}P^2$, seen as a real bundle of rank $2$.

(a) Show that $P(1, 2)$ is a closed smooth $5$-manifold, and that $[t, z] \mapsto [t]$ is a fibre bundle over $S^1 / \pm 1 \cong S^1$ with fibre $\mathbb{C}P^2$.

(b) Let $\xi$ be the quotient of $Y \times \mathbb{R}$ by $(y, r) \sim (\tau y, -r)$, and $\eta$ the quotient of $S^1 \times H$ by $(t, z, v) \sim (-t, \bar{z}, \bar{v})$. Show that they are bundles over $P(1, 2)$. Put $c = w_1(\xi)$ and $d = w_2(\eta)$.

(c) Show that $H^*(P(1, 2)) = \mathbb{Z}/2[c, d] / (c^2, d^3)$, with the basis $1, c, d, c d, d^2, c d^2$. Give a reason for $d^3 = 0$.

(d) Show that $w(\eta) = 1 + c + d$ and $TP(1, 2) \oplus \varepsilon^1 \oplus \xi \cong \varepsilon^1 \oplus 3 \eta$.

(e) Deduce that $w(P(1, 2)) = (1 + c)(1 + c + d)^3 = 1 + d + c d + d^2$, and that $w_2 w_3 [P(1, 2)] = 1$. So $\mathfrak{N}_5 \neq 0$.
:::

::: exercise exr:swhc-gr24 {level=3}
Show that @eq:swhc-gr2-map is an isomorphism for $N = 4$:
$$ H^*(\operatorname{Gr}_2(\mathbb{R}^4)) = \mathbb{Z}/2[w_1, w_2] / (w_1^3, \ w_1^4 + w_1^2 w_2 + w_2^2) . $$
*Hint:* pull $\gamma$ back to $\mathbb{R}P^1 \times \mathbb{R}P^1$ and to $\mathbb{R}P^2$ to show that $w_1^2$ and $w_2$ are independent. Then use @thm:pdual-pairing on the closed $4$-manifold $\operatorname{Gr}_2(\mathbb{R}^4)$.
:::

## Talk about it

- This chapter defines the classes by one relation in $H^*(P(E))$. Section 2.7 reads $w_1$ and $w_2$ from loops and from frames over cells. Which definition would you show first to a friend, and why?
- The classes cannot see that $TS^2$ is not trivial, since $w(TS^2) = 1$. What kind of invariant could see it? Think of the orientation and of integer coefficients.
- The table of Section 2.9 gives the same bound for all $n$ from $2^{s-1}$ to $2^s - 1$. Why is the bound weak directly below a power of $2$, and what does this say about the method?

*Project.* Draw Pascal's triangle modulo $2$ by hand down to row $17$, with a dark square for each odd entry. Compare it with @fig:swhc-pascal. Read off $w(T\mathbb{R}P^n)$ for $n \leq 16$ from the rows, and find the rows with only two dark squares. Then compute $\bar w(\mathbb{R}P^n)$ from the row $2^s - n - 1$, as in @exr:swhc-immersion, and compare with the table of Section 2.9.
