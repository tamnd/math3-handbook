---
title: Shirshov's theorem
---

A finitely generated PI-algebra whose short words are algebraic has finite dimension. The proof is a statement about words: an infinite set of words contains a word that either repeats or can be rearranged.

## Words

Let $X$ be a finite set of letters with a total order. A word is a finite sequence of letters, and $\lvert w \rvert$ is the length of $w$. The empty word has length $0$. We write $uv$ for the word $u$ followed by $v$. A word $u$ is a factor of $w$ if $w = w' u w''$ for some words $w'$ and $w''$. So a factor is a block of consecutive letters of $w$. The words form a basis of the free algebra $k\langle X \rangle$ (A6, @def:talg-free-algebra).

For words $u \neq v$ of the same length, $u < v$ in the lexicographic order if $u$ has the smaller letter at the first place where $u$ and $v$ differ. The degree-lexicographic order compares two words by length first: $u < v$ if $\lvert u \rvert < \lvert v \rvert$, or if $\lvert u \rvert = \lvert v \rvert$ and $u$ comes first in the lexicographic order.

::: lemma lem:plyi-deglex (The degree-lexicographic order) {lean="none: Mathlib has List.Lex but not this order on words"}
Let $X$ be a finite ordered set of letters.

1. The degree-lexicographic order is a total order on the words, and every nonempty set of words has a least element.
2. If $u < v$, then $w u w' < w v w'$ for all words $w$ and $w'$.
:::

::: proof
1. Two distinct words of the same length differ at a first place, so the order is total. It is transitive. Let $u < v < v''$ have the same length, and let $u, v$ first differ at the place $p$ and $v, v''$ at the place $p'$. Then $u$ and $v''$ first differ at the smaller of $p$ and $p'$, and $u$ has the smaller letter there. Let $\mathcal{N}$ be a nonempty set of words, and let $l$ be the least length of its members. There are at most $\lvert X \rvert^l$ words of length $l$, so the members of length $l$ form a finite set. Its least member is the least element of $\mathcal{N}$.

2. If $\lvert u \rvert < \lvert v \rvert$, then $\lvert w u w' \rvert < \lvert w v w' \rvert$. If $\lvert u \rvert = \lvert v \rvert$, then $wuw'$ and $wvw'$ have the same length. They first differ inside the copy of $u$ and $v$, at the place where $u$ and $v$ first differ.
:::

The next definition is the property that a multilinear identity can use.

::: definition def:plyi-divisible (Divisible word) {lean="none: Mathlib has no divisible words"}
Let $m \geq 1$. A word $w$ is *$m$-divisible* if $w = w' u_1 u_2 \cdots u_m w''$ with nonempty words $u_1, \dots, u_m$ such that
$$ u_{\sigma(1)} u_{\sigma(2)} \cdots u_{\sigma(m)} < u_1 u_2 \cdots u_m \quad \text{for every } \sigma \in S_m \text{ with } \sigma \neq \mathrm{id} . $$
:::

Both sides of the inequality have the same length, so this is a comparison in the lexicographic order. Belov and Kharitonov define the notion by a chain $u_1 \succ \dots \succ u_m$ in an order of their own, and they note that some authors take the rearrangement property as the definition [@belovkharitonov2012].

::: example ex:plyi-divisible (A $3$-divisible word)
Order the letters $a < b < c$, and let $w = cbbaab$. Cut it into $u_1 = cb$, $u_2 = ba$ and $u_3 = ab$. Here $u_1 > u_2 > u_3$, and all three have length $2$. Let $\sigma \neq \mathrm{id}$. Either the first block is $u_2$ or $u_3$, and the word begins with $b$ or $a$. Or the first block is $u_1$ and the second is $u_3$. In both cases the word is smaller than $w$. So $w$ is $3$-divisible (@fig:plyi-divisible).
:::

::: figure fig:plyi-divisible {fig=a18-plyi-divisible width=0.6}
The word $cbbaab = cb \cdot ba \cdot ab$ and the five other orders of its blocks, from the largest to the smallest. In each row the first letter that differs from the top row is shaded. That letter is smaller in each row, so $cbbaab$ is $3$-divisible.
:::

## Infinite words

An infinite word is a sequence $\omega = \omega_1 \omega_2 \omega_3 \cdots$ of letters. We write $\omega[i, j) = \omega_i \omega_{i+1} \cdots \omega_{j-1}$ for $i \leq j$. The finite factors of $\omega$ are these words. The complexity $P(n)$ of $\omega$ is the number of distinct factors of length $n$ of $\omega$. So $P(0) = 1$, and $P(n) \leq \lvert X \rvert^n$.

::: definition def:plyi-recurrent (Uniformly recurrent word, periodic word) {lean="none: Mathlib has no infinite words of this kind"}
Let $\omega$ be an infinite word. It is a **uniformly recurrent word** if each finite factor $u$ of $\omega$ has an integer $L(u)$ with this property: every factor of $\omega$ of length $L(u)$ contains $u$. It is periodic with period $u$ if $\omega = u u u \cdots$ for a nonempty word $u$.
:::

A periodic word is uniformly recurrent. If $\omega = uuu\cdots$ and $v$ is a factor of $u^j$, then every factor of length $(j + 1) \lvert u \rvert$ contains a copy of $u^j$, so it contains $v$.

::: example ex:plyi-fibonacci (The Fibonacci word)
Let $a < b$, and put $f_1 = b$, $f_2 = ba$ and $f_{j+1} = f_j f_{j-1}$. So $f_3 = bab$, $f_4 = babba$ and $f_5 = babbabab$. Each $f_j$ is a prefix of $f_{j+1}$, so the $f_j$ are the prefixes of one infinite word $\omega = babbababbabba \cdots$, the Fibonacci word.

We show that $\omega$ is uniformly recurrent. Let $\tau$ replace each letter $b$ by $ba$ and each letter $a$ by $b$. Then $\tau(f_1) = f_2$, $\tau(f_2) = f_3$, and $\tau(f_{j+1}) = \tau(f_j) \tau(f_{j-1}) = f_{j+1} f_j = f_{j+2}$ by induction. So $\tau$ sends each prefix $f_j$ of $\omega$ to the prefix $f_{j+1}$, and $\tau(\omega) = \omega$. Hence $\omega = \tau^j(\omega)$ for every $j \geq 1$. This writes $\omega$ as a sequence of blocks $\tau^j(b) = f_{j+1}$ and $\tau^j(a) = f_j$.

Let $u$ be a finite factor of $\omega$. It lies in some prefix $f_j$. Both kinds of block begin with $f_j$, so each block contains $u$. Each block has length at most $\lvert f_{j+1} \rvert$. A factor of length $2 \lvert f_{j+1} \rvert$ of $\omega$ contains a whole block, so it contains $u$. So $L(u) = 2 \lvert f_{j+1} \rvert$ works.

For $u = bb$ we may take $j = 4$, and the proof gives $L(bb) = 2 \lvert f_5 \rvert = 16$. The true least value is smaller. In the first $5000$ letters, every factor of length $6$ contains $bb$, and $6$ is the least such length. We computed this with the function `Window` of `examples/A18/identities`. @fig:plyi-recurrent shows the start of $\omega$.
:::

::: figure fig:plyi-recurrent {fig=a18-plyi-recurrent width=0.97}
The first $26$ letters of the Fibonacci word. The factor $bb$ starts at the letters $3$, $8$, $11$, $16$, $21$ and $24$; these places are shaded. Each window of six letters holds a full copy of $bb$, for example the windows that start at the fifth and at the thirteenth letter.
:::

::: lemma lem:plyi-recurrent (Uniformly recurrent words exist) {lean="none: Mathlib has no uniformly recurrent words"}
Let $X$ be a finite set of letters, and let $Z$ be an infinite set of words over $X$ that contains every factor of each of its members. Then there is a uniformly recurrent infinite word $\omega$ whose finite factors all lie in $Z$.
:::

::: proof
Call a set of words closed if it contains every factor of each of its members. A closed set $Y$ contains the empty word. If $Y$ is infinite, then it contains words of every length. Indeed, there are only finitely many words of each length, so $Y$ has arbitrarily long members, and their prefixes lie in $Y$.

*A minimal set.* Let $\mathcal{M}$ be the set of infinite closed subsets of $Z$. It contains $Z$. Let $\mathcal{C}$ be a nonempty subset of $\mathcal{M}$ that is totally ordered by inclusion, and let $Y_\infty$ be the intersection of its members. It is closed. Fix $n \geq 0$. For $Y \in \mathcal{C}$, the set $Y^{(n)}$ of members of length $n$ is a nonempty subset of the finite set of words of length $n$. These sets are totally ordered by inclusion, and there are only finitely many of them. So one of them is contained in all the others, and it lies in $Y_\infty$. So $Y_\infty$ has a word of each length $n$, and $Y_\infty \in \mathcal{M}$. By Zorn's lemma (A2, @thm:fld-zorn), applied to $\mathcal{M}$ ordered by reverse inclusion, $\mathcal{M}$ has a member $W_0$ that contains no other member of $\mathcal{M}$.

*Every word of $W_0$ comes back.* Let $u \in W_0$, and let $W_u$ be the set of words of $W_0$ that do not contain $u$ as a factor. It is closed, and $W_u \neq W_0$, since $u \notin W_u$. If $W_u$ were infinite, it would be a member of $\mathcal{M}$ inside $W_0$ and different from $W_0$. So $W_u$ is finite. Let $L(u)$ be $1$ more than the largest length of a word in $W_u$, or $0$ if $W_u$ is empty. Then every word of $W_0$ of length at least $L(u)$ contains $u$.

*Extension to the right.* Let $w \in W_0$. Choose $z \in W_0$ with $\lvert z \rvert \geq L(w) + 1$. The prefix of $z$ of length $L(w)$ lies in $W_0$, so it contains $w$. So $w$ ends at a place of $z$ before the last letter, and $wx$ is a factor of $z$ for the next letter $x$ of $z$. So $wx \in W_0$.

*The word.* Let $w_0$ be the empty word. If $w_i \in W_0$ is defined, let $w_{i+1} = w_i x$ for the least letter $x$ with $w_i x \in W_0$. The $w_i$ are the prefixes of an infinite word $\omega$. Every finite factor $u$ of $\omega$ is a factor of some $w_i$, so it lies in $W_0 \subseteq Z$. A factor of $\omega$ of length $L(u)$ lies in $W_0$, so it contains $u$. So $\omega$ is uniformly recurrent.
:::

The finite alphabet is necessary. Let $X$ be infinite, and let $Z$ consist of the empty word and the words of length $1$. Then $Z$ is infinite and closed, but no infinite word has all its factors in $Z$.

::: lemma lem:plyi-periodic (Low complexity forces a period) {lean="none: Mathlib has Function.Periodic but no complexity of words"}
Let $X$ be a finite set of letters, and let $\omega$ be a uniformly recurrent infinite word over $X$. Suppose that $P(n) \leq n$ for some $n \geq 1$. Then $\omega$ is periodic with a period $u$ of length at most $n$.
:::

::: proof
*A unique extension.* Each factor $v$ of length $j$ extends to a factor $vx$ of length $j + 1$, since $\omega$ is infinite. So removing the last letter maps the factors of length $j + 1$ onto those of length $j$, and $P(j + 1) \geq P(j)$. If $P(j) < P(j + 1)$ for all $j < n$, then $P(n) \geq P(0) + n = n + 1$. So there is $j$ with $0 \leq j \leq n - 1$ and $P(j) = P(j + 1)$. For this $j$ the map is a bijection. So each factor $v$ of length $j$ has exactly one letter $x$ such that $vx$ is a factor. Hence $\omega[s, s + j) = \omega[t, t + j)$ implies $\omega_{s+j} = \omega_{t+j}$. Then also $\omega[s+1, s+j+1) = \omega[t+1, t+j+1)$, and by induction $\omega_{s+l} = \omega_{t+l}$ for all $l \geq 0$.

*A period from some place on.* The $P(j) + 1$ factors $\omega[s, s + j)$ with $1 \leq s \leq P(j) + 1$ take at most $P(j)$ values. So two of them agree, at places $i < i'$. Put $p = i' - i$. Then $1 \leq p \leq P(j) \leq P(n) \leq n$, and $\omega_s = \omega_{s+p}$ for all $s \geq i$.

*The period from the start.* The prefix $y = \omega[1, i + p)$ is a factor of $\omega$. By uniform recurrence it occurs in the factor $\omega[i, i + L(y))$, so $\omega[s, s + i + p - 1) = y$ for some $s \geq i$. For $1 \leq l < i$ this gives $\omega_l = \omega_{s+l-1} = \omega_{s+l-1+p} = \omega_{l+p}$. The middle step uses $s + l - 1 \geq i$, and the last uses $l + p < i + p$. So $\omega_l = \omega_{l+p}$ for all $l \geq 1$, and $\omega = uuu\cdots$ with $u = \omega[1, 1 + p)$.
:::

Uniform recurrence is necessary. The word $abbb\cdots$ has $P(n) = 2 \leq n$ for $n \geq 2$, with the factors $b^n$ and $ab^{n-1}$. It is not periodic, since $a$ occurs once.

## The theorem

Let $A$ be a $k$-algebra with $1$, and let $y_1, \dots, y_q \in A$. For a word $w = x_{i_1} \cdots x_{i_l}$ over $X = \{x_1, \dots, x_q\}$ let $w(y) = y_{i_1} \cdots y_{i_l}$, and let the empty word give $1$. This is the value of $w$ under the homomorphism $k\langle X \rangle \to A$ with $x_i \mapsto y_i$ (A6, @thm:talg-universal). We order the letters by $x_1 < \dots < x_q$. An element $c \in A$ is algebraic over $k$ if $g(c) = 0$ for some nonzero $g \in k[t]$.

::: theorem thm:plyi-shirshov (Shirshov) {lean="none: Mathlib has no polynomial identities"}
Let $k$ be a field, and let $A$ be a $k$-algebra with $1$ that is generated as a $k$-algebra by $y_1, \dots, y_q$. Suppose that $A$ satisfies a polynomial identity of degree $d$. Suppose also that $w(y)$ is algebraic over $k$ for every word $w$ with $1 \leq \lvert w \rvert \leq d - 1$. Then $\dim_k A$ is finite.
:::

We call this result **Shirshov's theorem**. The plan of the proof:

1. Call a word reducible if its value is a combination of the values of smaller words; the other words span $A$.
2. Divisible words and high powers of short words are reducible, and so are all words that contain them.
3. If there were infinitely many irreducible words, they would contain the factors of a uniformly recurrent word $\omega$.
4. If $\omega$ has many factors, it contains a divisible word; if it has few, it is periodic and contains high powers. Both are impossible.

::: proof
If $A = 0$, there is nothing to prove. Let $A \neq 0$. By @prop:plyi-linearization, $A$ satisfies an identity
$$ h = x_1 x_2 \cdots x_m + \sum_{\sigma \neq \mathrm{id}} \alpha_\sigma \, x_{\sigma(1)} \cdots x_{\sigma(m)} $$
with $1 \leq m \leq d$. If $m = 1$, then $h = x_1$ and $A = 0$. So $m \geq 2$.

*Step 1.* Call a word $w$ reducible if $w(y)$ is a $k$-linear combination of values $v(y)$ of words $v < w$ in the degree-lexicographic order, and irreducible otherwise. Let $Z$ be the set of irreducible words. We show by induction along the order that every $w(y)$ lies in the span of the values of $Z$. If $w \in Z$, this is clear. Otherwise $w(y)$ is a combination of values $v(y)$ with $v < w$, and these lie in the span by induction. The induction is valid by @lem:plyi-deglex, part 1. The values of all words span $A$, since their span is a subalgebra that contains $1$ and the $y_i$. So the values of $Z$ span $A$, and it is enough to show that $Z$ is finite.

*Step 2.* If $w$ is reducible, then so is $w' w w''$ for all words $w'$ and $w''$. Indeed, from $w(y) = \sum_v \beta_v v(y)$ with $v < w$ we get $(w' w w'')(y) = \sum_v \beta_v (w' v w'')(y)$, and $w' v w'' < w' w w''$ by @lem:plyi-deglex, part 2. So $Z$ contains every factor of each of its members.

Every $m$-divisible word is reducible. Let $w = w' u_1 \cdots u_m w''$ as in @def:plyi-divisible. The value of $h$ at $u_1(y), \dots, u_m(y)$ is $0$. Multiply it by $w'(y)$ on the left and by $w''(y)$ on the right:
$$ w(y) = - \sum_{\sigma \neq \mathrm{id}} \alpha_\sigma \, \bigl( w' u_{\sigma(1)} \cdots u_{\sigma(m)} w'' \bigr)(y) . $$
By @def:plyi-divisible and @lem:plyi-deglex, part 2, each word on the right is smaller than $w$.

Let $u$ be a word with $1 \leq \lvert u \rvert \leq m - 1$. By hypothesis there is a nonzero $g = \sum_{i=0}^{N} \gamma_i t^i$ in $k[t]$ with $\gamma_N \neq 0$ and $g(u(y)) = 0$. If $N = 0$, then $\gamma_0 1 = 0$ and $A = 0$. So $N \geq 1$, and $u(y)^N = - \gamma_N^{-1} \sum_{i < N} \gamma_i u(y)^i$. The words $u^i$ with $i < N$ are shorter than $u^N$, so $u^N$ is reducible.

*Step 3.* Suppose that $Z$ is infinite. By @lem:plyi-recurrent, there is a uniformly recurrent infinite word $\omega$ whose finite factors all lie in $Z$. Let $P$ be its complexity.

*Step 4, many factors.* Suppose that $P(m - 1) \geq m$. Choose $m$ distinct factors $v_1 > v_2 > \dots > v_m$ of $\omega$ of length $m - 1$. Each $v_t$ occurs in every factor of length $L(v_t)$. So we can choose places $i_1 < i_2 < \dots < i_m$ with $\omega[i_t, i_t + m - 1) = v_t$ and $i_{t+1} \geq i_t + m - 1$. Put $U_t = \omega[i_t, i_{t+1})$ for $t < m$ and $U_m = v_m$. Each $U_t$ begins with $v_t$, and $U_1 U_2 \cdots U_m = \omega[i_1, i_m + m - 1)$ is a factor of $\omega$.

We show that this word is $m$-divisible. Let $\sigma \neq \mathrm{id}$, and let $t$ be the first index with $\sigma(t) \neq t$. Then $\sigma$ maps $\{1, \dots, t - 1\}$ onto itself, so $\sigma(t) > t$. The words $U_{\sigma(1)} \cdots U_{\sigma(m)}$ and $U_1 \cdots U_m$ agree on the first $t - 1$ blocks. After them, the first begins with $v_{\sigma(t)}$ and the second with $v_t$. These are distinct words of length $m - 1$ with $v_{\sigma(t)} < v_t$. So the first word is smaller. Hence $Z$ contains an $m$-divisible word, against Step 2.

*Step 4, few factors.* Suppose that $P(m - 1) \leq m - 1$. Here $m - 1 \geq 1$, so @lem:plyi-periodic gives $\omega = uuu\cdots$ with $1 \leq \lvert u \rvert \leq m - 1$. Then $u^N$ is a factor of $\omega$ for every $N$, so it lies in $Z$. This is against Step 2.

Both cases are impossible, so $Z$ is finite, and $\dim_k A \leq \lvert Z \rvert$.
:::

In this proof the identity enters only through the divisible words, and algebraicity only through the powers. The proof gives no bound on $\lvert Z \rvert$, since it argues by contradiction through an infinite word. A close variant of this route is in [@belldrenskysharifi2013, Theorem 2.4], which follows a proof of G. Pirillo. It gets a uniformly recurrent word from König's lemma and a theorem of Furstenberg, and it also counts the factors of one length. Shirshov proved a stronger statement, the height theorem. In the form of [@belovkharitonov2012], it says this. In a finitely generated algebra with a suitable identity of degree $n$, the words that are not $n$-divisible have bounded height over the words of length at most $n - 1$. Bounded height $H$ means that each such word is a product of at most $H$ powers $u^e$ of words $u$ with $\lvert u \rvert \leq n - 1$.

::: check chk:plyi-shirshov

1. Order $a < b < c$. Is $abc$ $3$-divisible? Is $cba$?
2. Let $\omega = abab\cdots$. Find $P(n)$ for all $n \geq 0$ and the least $L(ab)$.
3. In the proof of @thm:plyi-shirshov, why may we not take $v_1, \dots, v_m$ of length $m$ instead of $m - 1$?
:::
