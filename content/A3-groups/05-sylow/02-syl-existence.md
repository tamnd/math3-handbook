---
title: Existence
---

To find a subgroup of order $p^k$, we let $G$ act on the subsets of $G$ with $p^k$ elements, by left multiplication. A subgroup $H$ of order $p^k$ is one of these subsets, and its stabilizer is $H$ itself. The proof runs the other way: it finds a subset whose stabilizer has order $p^k$. The count needs one fact about binomial coefficients modulo $p$.

## A binomial coefficient modulo p

Take $p = 3$ and look at Pascal's triangle modulo 3 (@fig:syl-pascal-mod-p). Many entries are multiples of 3. But in row $n = 3^k m$, with $3 \nmid m$, the entry $\binom{n}{3^k}$ is never a multiple of 3. For example, $\binom{6}{3} = 20 \equiv 2$, $\binom{12}{3} = 220 \equiv 1$, $\binom{15}{3} = 455 \equiv 2$ and $\binom{18}{9} = 48620 \equiv 2 \pmod 3$. Each time the remainder is the remainder of $m$.

::: figure fig:syl-pascal-mod-p {fig=a3-syl-pascal-mod-p width=0.75}
Rows 0 to 26 of Pascal's triangle, each entry shaded by its remainder modulo 3: white for 0, light for 1 and dark for 2. In row $n = 3^k m$, with $3 \nmid m$, the entry $\binom{n}{3^k}$ is ringed. It is congruent to $m$ modulo 3, so it is never white.
:::

For the proof we use polynomials in $x$ with integer coefficients. We write $f \equiv g \pmod p$ when each coefficient of $f - g$ is a multiple of $p$. If $f \equiv g$, then $fh \equiv gh$ for every such polynomial $h$, since each coefficient of $(f - g)h$ is a sum of products with a factor from $f - g$. So congruences of polynomials can be multiplied, as congruences of integers can.

::: lemma lem:syl-binomial-mod-p (A binomial coefficient modulo p)
Let $p$ be a prime, and let $k \geq 0$ and $m \geq 1$. Then
$$ \binom{p^k m}{p^k} \equiv m \pmod p . $$ {#eq:syl-binomial}
:::

::: proof
First, $p$ divides $\binom{p}{i}$ for $0 < i < p$. Indeed, $\binom{p}{i} \, i! \, (p - i)! = p!$, and $p$ divides the right side. The factors of $i!$ and $(p - i)!$ are less than $p$, so by Euclid's lemma (@thm:euclid-lemma) $p$ does not divide $i! \, (p - i)!$. So $p$ divides $\binom{p}{i}$. By the binomial theorem (@thm:binomial-theorem) this gives
$$ (1 + x)^p \equiv 1 + x^p \pmod p . $$
The same argument with $x^{p^{j}}$ in place of $x$ gives $(1 + x^{p^j})^p \equiv 1 + x^{p^{j+1}}$. By induction on $j$ we get $(1 + x)^{p^j} \equiv 1 + x^{p^j}$ for each $j$: raise the congruence for $j$ to the power $p$, and use the congruence above. Now raise the congruence for $j = k$ to the power $m$:
$$ (1 + x)^{p^k m} \equiv (1 + x^{p^k})^m \pmod p . $$
Compare the coefficients of $x^{p^k}$. On the left it is $\binom{p^k m}{p^k}$. On the right, $x^{p^k}$ appears only in the term $m \, x^{p^k}$, so the coefficient is $m$.
:::

::: lean lem:syl-binomial-mod-p
:::

When $p \nmid m$, the lemma says that $p$ does not divide $\binom{p^k m}{p^k}$. This is the only fact about numbers that the existence proof needs.

## The first theorem

::: theorem thm:syl-first (The first Sylow theorem)
Let $G$ be a finite group and $p$ a prime, with $|G| = p^k m$ and $p \nmid m$. Then $G$ has a subgroup of order $p^k$.
:::

::: proof
Let $X$ be the set of the subsets of $G$ with $p^k$ elements. For $g \in G$ and $A \in X$, the set $gA = \{ga : a \in A\}$ has $p^k$ elements, since $a \mapsto ga$ is one to one. The rule $g \cdot A = gA$ is an action of $G$ on $X$: $eA = A$ and $g(hA) = (gh)A$.

By @lem:syl-binomial-mod-p, $|X| = \binom{p^k m}{p^k} \equiv m \not\equiv 0 \pmod p$. The orbits partition $X$, so the sizes of the orbits add up to $|X|$. Hence some orbit has a size that is not a multiple of $p$. Pick $A$ in such an orbit, and let $H = G_A = \{g \in G : gA = A\}$ be its stabilizer. It is a subgroup (@prop:act-stabilizer-subgroup).

By the orbit-stabilizer theorem (@thm:act-orbit-stabilizer), $|G| = |G \cdot A| \cdot |H|$. Here $p^k$ divides $|G|$ and $p$ does not divide $|G \cdot A|$, so by Euclid's lemma $p^k$ divides $|H|$. In particular $|H| \geq p^k$.

On the other side, pick $a \in A$. For $h \in H$ we have $ha \in hA = A$, and $h \mapsto ha$ is one to one. So $|H| \leq |A| = p^k$. Hence $|H| = p^k$.
:::

::: lean thm:syl-first
:::

::: example ex:syl-first-s3 (The proof for S3 and p = 2)
Let $G = S_3$ and $p = 2$, so $p^k = 2$ and $m = 3$. The set $X$ of 2-element subsets of $S_3$ has $\binom{6}{2} = 15$ elements, and $15 \equiv 1 \equiv 3 \pmod 2$. Take $A = \{e, (1\ 2)\}$. Its stabilizer contains $(1\ 2)$, since $(1\ 2)A = A$, so it is $\{e, (1\ 2)\}$ and the orbit of $A$ has $6/2 = 3$ elements: the three left cosets of $\{e, (1\ 2)\}$. This orbit has odd size, as the proof requires. In the same way $\{e, (1\ 3)\}$ and $\{e, (2\ 3)\}$ give two more orbits of size 3. The set $\{e, r\}$ lies in an orbit of size 6, since only $e$ fixes it. So $15 = 3 + 3 + 3 + 6$, and three of the four orbits have odd size.
:::

The stabilizer $H$ of a set $A$ in the proof satisfies $HA = A$, so $A$ is a union of right cosets $Ha$. When $|H| = |A|$, the set $A$ is one right coset $Ha$, and then $gA = (gHg^{-1})(ga)$ is a right coset of the conjugate $gHg^{-1}$. So an orbit whose size is prime to $p$ consists of right cosets of Sylow $p$-subgroups, as in the example. The proof is due to [Helmut Wielandt]{.idx} [@wielandt1959]. The same argument with subsets of size $p^j$, for any $p^j$ that divides $|G|$, gives a subgroup of order $p^j$, as @exr:syl-wielandt-general shows.

The first theorem contains Cauchy's theorem. If $P$ is a Sylow $p$-subgroup with $k \geq 1$, pick $x \neq e$ in $P$. Its order is $p^j$ with $j \geq 1$, so $x^{p^{j-1}}$ has order $p$.

::: check chk:syl-existence
1. Find $\binom{20}{4}$ modulo 2 and $\binom{10}{5}$ modulo 5 with @lem:syl-binomial-mod-p.
2. In the proof for $G = S_3$ and $p = 3$, how many subsets does $X$ have, and what is the stabilizer of $A_3$?
3. Why is the stabilizer of $A$ a subgroup, and not only a subset?
:::
