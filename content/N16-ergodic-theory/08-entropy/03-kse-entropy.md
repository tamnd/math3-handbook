---
title: The entropy of a map
---

Let $(X, \mathcal{B}, \mu, T)$ be a system and $\xi$ a partition. The set $T^{-1}A$ consists of the points that will be in $A$ after one step. So the cell of $x$ in $T^{-j}\xi = \{ T^{-j}A : A \in \xi \}$ says where $T^j x$ lies. We write
$$ \xi_m^n = T^{-m}\xi \vee T^{-(m + 1)}\xi \vee \dots \vee T^{-n}\xi . $$ {#eq:kse-join}
The cell of $x$ in $\xi_0^{n-1}$ tells the first $n$ symbols of $x$: the cells of $x, Tx, \dots, T^{n-1}x$. So $H(\xi_0^{n-1})$ is the information of $n$ steps. @fig:kse-cat-partition shows three joins.

::: figure fig:kse-cat-partition {fig=n16-kse-cat-partition width=1.0 panels=3}
The cat map of the torus, and the partition $\xi$ into four squares. From left to right: $\xi$, $\xi \vee T^{-1}\xi$ and $\xi \vee T^{-1}\xi \vee T^{-2}\xi$. The colors show the four cells of $\xi$ at the last time: the cell of $x$, of $Tx$ and of $T^2x$.
:::

Often $H(\xi_0^{n-1})$ grows like a multiple of $n$. The multiple is the information per step. The σ-algebra that all $T^{-j}\xi$ with $j \ge 1$ generate is the past of $\xi$, and we write $\xi_1^\infty$ for it. The information per step should be what $\xi$ adds to the past.

The word "past" fits the map $\sigma^{-1}$ on the two-sided sequences. For the shift $\sigma$ and the partition by the symbol $x_0$, the σ-algebra $\xi_1^\infty$ knows the symbols $x_1, x_2, \dots$, which come later.

::: proposition prop:kse-rate (The information per step)
Let $H(\xi) < \infty$.

1. The numbers $\frac1n H(\xi_0^{n-1})$ converge to their infimum, which we call $h_\mu(T, \xi)$.
2. The numbers $H(\xi \mid \xi_1^n)$ decrease to $H(\xi \mid \xi_1^\infty)$, and $H(\xi \mid \xi_1^\infty) = h_\mu(T, \xi)$.
3. If $H(\eta) < \infty$, then $h_\mu(T, \xi) \le h_\mu(T, \eta) + H(\xi \mid \eta)$.
:::

::: proof
Write $a_n = H(\xi_0^{n-1})$. For part 1, $\xi_0^{m+n-1} = \xi_0^{m-1} \vee T^{-m} \xi_0^{n-1}$, so $a_{m+n} \le a_m + a_n$ by @eq:kse-subadditive and part 6 of @thm:kse-entropy-rules. Fekete's lemma (@lem:bkh-fekete) gives the limit.

For part 2 let $b_0 = H(\xi)$ and $b_n = H(\xi \mid \xi_1^n)$. By part 7 of @thm:kse-entropy-rules the numbers $b_n$ decrease to $H(\xi \mid \xi_1^\infty)$. The chain rule @eq:kse-chain gives
$$ a_n = H(\xi_1^{n-1}) + H(\xi \mid \xi_1^{n-1}) = a_{n-1} + b_{n-1} , \qquad \text{so} \qquad a_n = b_0 + b_1 + \dots + b_{n-1} . $$ {#eq:kse-increments}
So $\frac{a_n}{n}$ is the mean of the first $n$ numbers $b_j$, and it has the same limit as $b_n$.

For part 3, part 3 of @thm:kse-entropy-rules and the chain rule give $H(\xi_0^{n-1}) \le H(\eta_0^{n-1}) + H(\xi_0^{n-1} \mid \eta_0^{n-1})$. By the chain rule and part 4 the last term is at most $\sum_{j < n} H(T^{-j}\xi \mid T^{-j}\eta) = n H(\xi \mid \eta)$. Divide by $n$.
:::

Since $b_n$ decreases, $b_{n-1} \le \frac{a_n}{n}$. So the conditional entropy is the better bound for the same number of symbols.

::: example ex:kse-rate (The rate of a Markov shift)
Take the [[markov-shift|Markov shift]] of @ex:mps-markov with the rows $(0.9, 0.1)$ and $(0.5, 0.5)$, and the partition by $x_0$. One symbol has $H(\frac56, \frac16) = 0.6500$ bits. Two symbols have $1.2075$ bits, so $b_1 = 0.5575$ bits. @cor:kse-markov shows that all later $b_n$ have this value. The means $\frac{a_n}{n} = 0.5575 + \frac{0.0925}{n}$ need $n = 93$ to come within $0.001$ bits (@fig:kse-rate).
:::

::: figure fig:kse-rate {fig=n16-kse-rate width=0.8}
The Markov shift of @ex:kse-rate. The means $\frac1n H(\xi_0^{n-1})$ come down slowly, and the conditional entropies $H(\xi \mid \xi_1^{n-1})$ have the limit from $n = 2$ on.
:::

::: definition def:kse-entropy (Entropy of a system)
The **entropy of a system** $(X, \mathcal{B}, \mu, T)$ is
$$ h_\mu(T) = \sup_\xi h_\mu(T, \xi) , $$
where $\xi$ runs over the finite partitions of $X$. It is also called the Kolmogorov-Sinai entropy. The value $\infty$ is possible.
:::

The supremum over the countable partitions of finite entropy has the same value. Indeed, let $\xi = \{ A_1, A_2, \dots \}$, and let $\xi^{(k)}$ have the cells $A_1, \dots, A_k$ and the union of the other cells. The σ-algebras $\sigma(\xi^{(k)})$ increase and generate $\sigma(\xi)$. So $H(\xi \mid \xi^{(k)}) \to 0$ by parts 5 and 7 of @thm:kse-entropy-rules, and $h_\mu(T, \xi) \le h_\mu(T, \xi^{(k)}) + H(\xi \mid \xi^{(k)})$.

::: proposition prop:kse-invariant (Factors and isomorphic systems)
Let $(Y, \mathcal{C}, \nu, S)$ be a [[factor-of-system|factor]] of $(X, \mathcal{B}, \mu, T)$. Then $h_\nu(S) \le h_\mu(T)$. Isomorphic systems have the same entropy.
:::

::: proof
Let $\varphi : X \to Y$ be the factor map, and let $\eta$ be a finite partition of $Y$. Then $\xi = \varphi^{-1}\eta$ is a partition of $X$. Up to null sets $T^{-j}\varphi^{-1}B = \varphi^{-1}S^{-j}B$, so $\xi_0^{n-1} = \varphi^{-1}(\eta_0^{n-1})$. Since $\varphi$ carries $\mu$ to $\nu$, both joins have the same entropy, and $h_\nu(S, \eta) = h_\mu(T, \xi) \le h_\mu(T)$. Isomorphic systems are factors of each other.
:::

The converse holds for two-sided Bernoulli shifts with finitely many symbols. This is the theorem of Ornstein in Chapter 9. It fails for one-sided shifts: the weights $(\frac14, \frac14, \frac14, \frac14)$ and $(\frac12, \frac18, \frac18, \frac18, \frac18)$ both give $2$ bits, but a point has $4$ preimages in the first shift and $5$ in the second.

::: check chk:kse-entropy
1. What is the entropy of the identity map?
2. For a system, $H(\xi_0^{0}) = 1$ and $H(\xi_0^{1}) = 1.4$ bits. What are the best upper bounds for $h_\mu(T, \xi)$ from $a_1$, from $a_2$, and from $b_1$?
3. Let $\xi$ and all its preimages $T^{-j}\xi$ be independent. What is $h_\mu(T, \xi)$?
:::
