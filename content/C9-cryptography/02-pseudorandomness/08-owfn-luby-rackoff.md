---
title: Three rounds are enough
---

How many Feistel rounds hide the structure of the network, if each round function is as good as random? The one-round network fails at once, since it shows $R$ in the clear. Two rounds hide both halves. But look at two blocks with the same right half. In @ex:owfn-feistel the block $(3, 9)$ goes to $(7, 3)$. The block $(5, 9)$ goes to $(1, 5)$. The left halves of the results differ by $7 \oplus 1 = 6$, and $3 \oplus 5 = 6$ too. This is no accident.

::: proposition prop:owfn-two-rounds (One and two rounds fail)
Let $n \ge 1$, and compare a Feistel network on blocks of $2n$ bits with a uniform permutation of the blocks.

1. For one round there is an adversary with one query and advantage $1 - 2^{-n}$.
2. For two rounds there is an adversary with two queries and advantage
$$ 1 - \frac{2^n}{2^{2n} - 1} . $$ {#eq:owfn-two-rounds}

Both adversaries work for all round functions, also for uniform random ones. So no choice of round functions makes such a network a pseudorandom permutation.
:::

The proof is @exr:owfn-two-rounds. For blocks of 8 bits the second advantage is $239/255 = 0.937$. The program `TwoRounds` in `examples/C9/prng` asks these two queries, and in 20000 random networks it is right every time.

In two rounds, the first output half is $L \oplus f_1(R)$, and the xor of two such values shows $L \oplus L'$. A third round puts one more mask on this half. Is this enough? The theorem of Luby and Rackoff says yes.

::: theorem thm:owfn-luby-rackoff (Luby and Rackoff)
Let $F$ be a pseudorandom function with $F_k : \{0, 1\}^n \to \{0, 1\}^n$, where $n = n(\lambda)$ is a polynomial and $2^{-n(\lambda)}$ is negligible. Then the Feistel network with three rounds and the round functions $F_{k_1}, F_{k_2}, F_{k_3}$ for independent keys $k_1, k_2, k_3 \leftarrow \{0, 1\}^\lambda$ is a pseudorandom permutation of $\{0, 1\}^{2n}$, with the key $(k_1, k_2, k_3)$.

In exact form: let $\mathcal{D}$ be an adversary that asks at most $q \ge 1$ queries $(L, R)$ and no inverse queries. Then there is an adversary $\mathcal{B}$ against $F$ in the game of @def:owfn-prf, with at most $q$ queries, such that
$$ \mathrm{Adv}(\mathcal{D}) \le 3\, \mathrm{Adv}(\mathcal{B}) + \frac{q(q-1)}{2^n} + \frac{q(q-1)}{2^{2n+1}} . $$ {#eq:owfn-luby-rackoff}
$\mathcal{B}$ runs $\mathcal{D}$ one time and does $O(q)$ evaluations of $F$ and look-ups in tables of random words.
:::

::: proof
The plan:

1. replace the three keyed functions by three random functions;
2. show that the network with random functions looks like a random function on blocks, until a collision occurs in one of the two inner values;
3. bound the probability of a collision;
4. go from a random function on blocks to a random permutation.

We may assume that all queries of $\mathcal{D}$ are different. Let $W_0$ be the world of the network with the keys, $W_1$ the network with three independent random functions $f_1, f_2, f_3$, $W_2$ a random function on blocks, and $W_3$ a random permutation of the blocks. Let $\pi_i$ be the probability that $\mathcal{D}$ returns 1 in $W_i$.

*Step 1.* Let $T_j$, for $0 \le j \le 3$, be the network whose first $j$ round functions are random and whose other round functions are $F_{k_i}$ with independent keys. Then $T_0 = W_0$ and $T_3 = W_1$. $\mathcal{B}$ draws $J \in \{1, 2, 3\}$ uniformly and takes its own oracle as round function number $J$. It simulates random functions before $J$ by tables, draws keys for the rounds after $J$, and returns the bit of $\mathcal{D}$. With $F$ as oracle, $\mathcal{D}$ plays in $T_{J-1}$, and with a random function in $T_J$. The differences add up as in @thm:secd-hybrid, so $\lvert \pi_0 - \pi_1 \rvert = 3\, \mathrm{Adv}(\mathcal{B})$. Each query of $\mathcal{D}$ causes one query of $\mathcal{B}$.

*Step 2.* For the query $(L_i, R_i)$ of $\mathcal{D}$ the three rounds compute
$$ X_i = L_i \oplus f_1(R_i), \qquad Y_i = R_i \oplus f_2(X_i), \qquad Z_i = X_i \oplus f_3(Y_i), $$ {#eq:owfn-three-rounds}
and the answer is $(Y_i, Z_i)$, as in @fig:owfn-feistel. We describe $W_1$ and $W_2$ with the same random choices. At the start draw $f_1$. Draw uniform words $u_1, v_1, \ldots, u_q, v_q$ in $\{0, 1\}^n$, independent of each other and of $f_1$.

- In $W_2$ the answer to query $i$ is $(u_i, v_i)$. This is a random function on blocks, since the queries are different. $f_1$ is not used in the answers.
- In $W_1$ compute $X_i = L_i \oplus f_1(R_i)$. If $X_i$ is new, that is, different from $X_1, \ldots, X_{i-1}$, set $f_2(X_i) = R_i \oplus u_i$. Then $Y_i = u_i$. If $X_i$ is old, use the old value of $f_2$. In the same way, if $Y_i$ is new, set $f_3(Y_i) = X_i \oplus v_i$, so $Z_i = v_i$. If it is old, use the old value of $f_3$. The words $u_i$ and $v_i$ are uniform and independent of all that came before, so the values of $f_2$ and $f_3$ at new places are uniform and independent. This is the network with three random functions.

Let $B$ be the event in $W_2$ that $X_i = X_j$ or $u_i = u_j$ for some $i < j$, where $X_i = L_i \oplus f_1(R_i)$ is computed from the queries in $W_2$. As long as no such equality occurs, both worlds give the same answers, so $\mathcal{D}$ asks the same queries. So the first equality occurs in both worlds at the same time or in neither, and outside $B$ the outputs of $\mathcal{D}$ agree. By @lem:secd-difference, $\lvert \pi_1 - \pi_2 \rvert \le \Pr[B]$.

*Step 3.* In $W_2$ the answers are independent of $f_1$. So the queries, which depend on the answers and on the random choices of $\mathcal{D}$, are independent of $f_1$ as well. This is the reason to count collisions in $W_2$ and not in $W_1$. Fix all queries and a pair $i < j$. If $R_i = R_j$, then $L_i \ne L_j$ and $X_i \ne X_j$. If $R_i \ne R_j$, then $X_i = X_j$ means $f_1(R_i) \oplus f_1(R_j) = L_i \oplus L_j$, which has probability $2^{-n}$. And $u_i = u_j$ has probability $2^{-n}$. There are $q(q-1)/2$ pairs, so by the union bound
$$ \Pr[B] \le \frac{q(q-1)}{2} \cdot 2 \cdot 2^{-n} = \frac{q(q-1)}{2^n} . $$ {#eq:owfn-lr-bad}

*Step 4.* The blocks form a set with $2^{2n}$ elements, so $\lvert \pi_2 - \pi_3 \rvert \le q(q-1)/2^{2n+1}$ by @lem:owfn-switching. The three bounds add up to @eq:owfn-luby-rackoff.

If $\mathcal{D}$ is efficient, $q$ is at most a polynomial, and all three terms are negligible. By @prop:owfn-feistel the network is a bijection for each key, and its inverse is computed in polynomial time.
:::

::: figure fig:owfn-feistel {fig=c9-owfn-feistel width=0.95}
Three Feistel rounds without the exchanges of the halves: the two halves run on two rails, and each box adds its value to the other rail. The proof fails only if two queries have the same $X$, the input of $f_2$, or the same $Y$, the input of $f_3$.
:::

The bound counts the bits of half a block. For blocks of 128 bits, $n = 64$, and the middle term is about $2^{-24}$ for $q = 2^{20}$ queries. For $q = 2^{32}$ it is about 1, and the theorem says nothing. The theorem also needs pseudorandom round functions. The cipher DES is a Feistel network with 16 rounds, but its round functions all come from one key of 56 bits and are not independent pseudorandom functions, so the theorem says nothing about DES.

Three rounds do not give the strong form of @def:owfn-prp: with two queries and one inverse query an adversary finds the network (@exr:owfn-three-rounds). A fourth round with an independent key repairs this. Four rounds give a strong pseudorandom permutation, with a bound of the same order $q^2/2^n$. We state this without proof [@lubyrackoff1988].

The map of @fig:owfn-map is now nearly complete, and one arrow is still missing. A pseudorandom function gives a generator: let $G(k) = F_k(x_1) \,\|\, F_k(x_2) \,\|\, \cdots$ for fixed different inputs $x_1, x_2, \ldots$, until the output is longer than $k$. A distinguisher against $G$ is an adversary against $F$ that asks these inputs, with the same advantage, because a random function answers with uniform words. The table collects all steps and their exact price.

| From | To | Where | Price |
| --- | --- | --- | --- |
| one-way permutation | one more bit | @thm:owfn-goldreich-levin, @thm:owfn-prg-permutation | advantage $\varepsilon$ gives inversion with probability $\varepsilon/2$, with of order $n^2/\varepsilon^2$ runs of the adversary |
| one more bit | $\ell$ more bits | @prop:owfn-stretch | loss $\ell$ |
| generator | pseudorandom function | @thm:owfn-ggm | loss $qn$ |
| pseudorandom function | pseudorandom permutation | @thm:owfn-luby-rackoff | loss 3, and about $q^2/2^n$ added, for blocks of $2n$ bits |
| pseudorandom permutation | pseudorandom function | @lem:owfn-switching | at most $q^2/2^{n+1}$ added, for blocks of $n$ bits |
| pseudorandom function | generator | above | loss 1 |
| generator | one-way function | @exr:owfn-generator-one-way | loss 1, and $2^{-\lambda}$ added |
| one-way function | generator | @prop:owfn-hill | stated only |

So one-way functions, secure generators, pseudorandom functions and pseudorandom permutations are equivalent as assumptions: if one of them exists, all of them do. They are the base of all the cryptography with a shared key in Chapters 3 and 4. Signatures follow from one-way functions too: Chapter 8 starts with the scheme of Lamport, which needs only a one-way function.

The map is a statement about existence and not about speed. No cipher in use walks down a GGM tree. Practice takes a fast permutation such as AES, *assumes* that it is pseudorandom, and builds the rest with the short arrows. Public keys are not on the map. No construction of public-key encryption from an arbitrary one-way function is known, and Part II starts from special problems of number theory.

::: check chk:owfn-luby-rackoff
1. In the proof, why is $X_i \ne X_j$ certain when $R_i = R_j$?
2. For blocks of 256 bits and $q = 2^{40}$, how large is the middle term of @eq:owfn-luby-rackoff?
3. Somebody finds a proof that no one-way function exists. Which boxes of @fig:owfn-map become empty?
:::
