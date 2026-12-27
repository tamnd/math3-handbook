---
title: The Selmer group and its obstruction
---

The descent of @alg:tdsc-rank ends with two bounds, $f \leq r \leq s$. The lower bound comes from points found, and the upper bound from coverings that pass every local test. This section names the set behind the upper bound and the gap between the bounds.

## The Selmer group

Throughout, $E$ is @eq:tdsc-full-two with integer roots, and $S$ is the set of primes that divide $(e_1 - e_2)(e_1 - e_3)(e_2 - e_3)$, as in @sec:tdsc-candidates.

::: definition def:tdsc-selmer (The 2-Selmer group)
The **Selmer group** $S^{(2)}(E/\mathbb{Q})$ is the set of pairs $(d_1, d_2)$ of squarefree integers whose covering $C_{d_1, d_2}$ is locally soluble.
:::

Three facts make $S^{(2)}(E/\mathbb{Q})$ computable. First, it is a group. By @prop:tdsc-covering-point over $\mathbb{Q}_p$, a pair lies in $S^{(2)}(E/\mathbb{Q})$ exactly when it lies in the image of $\delta$ on $E(\mathbb{R})$ and on every $E(\mathbb{Q}_p)$. Each image is a group, since the proof of @thm:tdsc-descent-hom works over $\mathbb{R}$ and $\mathbb{Q}_p$. Second, it is finite, since by @thm:tdsc-image-finite over $\mathbb{Q}_p$ its pairs are among the candidates. Third, only the primes of $S \cup \{2\}$ need a test, by the facts cited in @sec:tdsc-local. So @alg:tdsc-grid computes $S^{(2)}(E/\mathbb{Q})$ exactly.

Write $|S^{(2)}(E/\mathbb{Q})| = 2^{s + 2}$. The number $s$ is the *Selmer rank*, the upper bound of @alg:tdsc-rank. For $E_6$ the Selmer group is the set of eight pairs of @prop:tdsc-n6, and $s = 1$.

## The Tate-Shafarevich group

A rational point on $C_{d_1, d_2}$ is a point over $\mathbb{R}$ and over every $\mathbb{Q}_p$. So $\delta(E(\mathbb{Q}))$ lies inside $S^{(2)}(E/\mathbb{Q})$, and the quotient measures the coverings that pass every test but have no rational point.

::: definition def:tdsc-sha (The 2-part of the Tate-Shafarevich group)
The quotient $S^{(2)}(E/\mathbb{Q})/\delta(E(\mathbb{Q}))$ is written Ш$[2]$. It is the 2-torsion of the **Tate-Shafarevich group** Ш of $E$.
:::

The full group Ш is defined through Galois cohomology, for every curve and every $n$, and T16 builds it. This chapter needs only Ш$[2]$, and for curves of the form @eq:tdsc-full-two the definition above agrees with the general one [@silverman2009, Chapter X].

::: theorem thm:tdsc-selmer-sequence (The Selmer sequence)
Let $E$ be @eq:tdsc-full-two with integer roots and rank $r$. The maps $\delta$ and the quotient map give an exact sequence

$0 \to E(\mathbb{Q})/2E(\mathbb{Q}) \to S^{(2)}(E/\mathbb{Q}) \to$ Ш$[2]$ $\to 0$,

and $|S^{(2)}(E/\mathbb{Q})|$ is $2^{r + 2}$ times the order of Ш$[2]$. A pair of $S^{(2)}(E/\mathbb{Q})$ maps to a nontrivial element of Ш$[2]$ exactly when its covering is locally soluble and has no rational point.
:::

::: proof
The image of $\delta$ lies in $S^{(2)}(E/\mathbb{Q})$, as shown above. By @thm:tdsc-descent-hom the kernel of $\delta$ is $2E(\mathbb{Q})$, so $\delta$ induces an injection of $E(\mathbb{Q})/2E(\mathbb{Q})$. The quotient map onto Ш$[2]$ is onto, and its kernel is $\delta(E(\mathbb{Q}))$ by @def:tdsc-sha. So the sequence is exact.

Counting shows that $|S^{(2)}(E/\mathbb{Q})|$ is $|E(\mathbb{Q})/2E(\mathbb{Q})|$ times the order of Ш$[2]$, and $|E(\mathbb{Q})/2E(\mathbb{Q})| = 2^{r+2}$ by @thm:tdsc-rank-formula. A pair of $S^{(2)}(E/\mathbb{Q})$ maps to the identity of Ш$[2]$ exactly when it lies in $\delta(E(\mathbb{Q}))$. By @prop:tdsc-covering-point this happens exactly when its covering has a rational point.
:::

@fig:tdsc-selmer-sequence draws the sequence. A nontrivial element of Ш$[2]$ is a covering that fails the Hasse principle. Legendre's theorem says that conics never do this, while curves of genus 1 can.

::: figure fig:tdsc-selmer-sequence {fig=t4-tdsc-selmer-sequence width=0.95}
The Selmer sequence as three boxes. The left box holds $\delta(E(\mathbb{Q}))$, a copy of $E(\mathbb{Q})/2E(\mathbb{Q})$, the pairs hit by rational points. The middle box holds the Selmer group, the pairs that pass every local test. The right box holds Ш$[2]$, the locally soluble coverings with no rational point, up to the left box. Under each box is its size for $E_{17}$.
:::

## The congruent numbers up to 50

The program of @alg:tdsc-rank runs on $E_n$ for all 31 squarefree $n \leq 50$. For 11 of them, $n = 1$, 2, 3, 10, 11, 19, 26, 33, 35, 42 and 43, the Selmer rank is 0. So these curves have rank 0, and these $n$ are not congruent.

For the other 20 numbers the Selmer rank is 1, except for $n = 17$, 34 and 41, where it is 2. With search bound $B = 100$ the program finds enough points for all but four of them, so $f = s$. The four gaps are $n = 17$, 23, 37 and 47, and they are of two kinds.

- For $n = 23$, 37 and 47 the points exist but lie beyond the bound. For $n = 23$ the pair $(1, 2)$ is hit by $x = 42025/289$, with $u = 205/17$. For $n = 37$ the pair $(-1, -1)$ is hit by $x = -1764/21025$, and for $n = 47$ the pair $(1, 2)$ by $x = 16851025/261121$.
- For $n = 17$ no search can succeed. Chapter 11 shows by Tunnell's theorem that 17 is not congruent, so $E_{17}$ has rank 0. Its Selmer group has 16 pairs, so Ш$[2]$ has order 4.

So for $n = 17$ the curve $E_{17}$ has twelve locally soluble coverings without rational points. Lind in 1940 and Reichardt in 1942 found independently an earlier curve of genus 1 with this failure, the quartic $2w^2 = u^4 - 17v^4$.

## Selmer's cubic

Selmer gave a plane cubic with the same failure [@selmer1951].

::: proposition prop:tdsc-selmer-cubic (Selmer's cubic)
The curve $3x^3 + 4y^3 + 5z^3 = 0$ in $\mathbb{P}^2$ has points over $\mathbb{R}$ and over $\mathbb{Q}_p$ for every prime $p$, but no point over $\mathbb{Q}$.
:::

The real points are easy to see in @fig:tdsc-selmer-cubic: every line $x = c$ meets the curve, since a real cubic in $y$ has a root. For $p$ not dividing 60, a count of points modulo $p$ in the style of Chapter 6 and Hensel lifting give a $p$-adic point. Direct checks handle 2, 3 and 5. The proof that there is no rational point is a descent on the cubic $x^3 + y^3 + 60z^3 = 0$, and it is beyond this chapter.

::: figure fig:tdsc-selmer-cubic {fig=t4-tdsc-selmer-cubic width=0.7}
The real points of Selmer's cubic $3x^3 + 4y^3 + 5 = 0$ in the plane $z = 1$. The curve is one branch, asymptotic to the line $3x^3 + 4y^3 = 0$, and it passes through no rational point.
:::

## Why the rank is hard

The descent bounds the rank from above by $s$, and the search from below by $f$. When $f = s$ the rank is known. When $f < s$, either a point is missing or Ш$[2]$ is nontrivial, and the descent cannot tell which. Finer descents, by 4 or 8, can split Ш$[2]$ further, but each may leave a new gap.

No algorithm is known that computes the rank of every elliptic curve over $\mathbb{Q}$. If Ш is finite for every curve, which is a conjecture, then searching and descending further in turn always ends. A preprint of OpenAI, dated December 19, 2026, claims that this group is finite for every elliptic curve over a number field [@openai2026dd]. It is not refereed at the time of writing, and this chapter does not use it. The conjecture of Birch and Swinnerton-Dyer in Chapter 12 predicts the rank and the order of Ш from the $L$-function of $E$.

::: check chk:tdsc-selmer
1. If $|S^{(2)}(E/\mathbb{Q})| = 32$ and a search finds a point $P$ with $\delta(P)$ outside $\delta(E(\mathbb{Q})_{\mathrm{tors}})$, what are the possible ranks?
2. Why is the image of $\delta$ always contained in the Selmer group?
3. Check that $3x^3 + 4y^3 + 5z^3 = 0$ has a real point with $z = 1$ and $x = 0$.
:::
