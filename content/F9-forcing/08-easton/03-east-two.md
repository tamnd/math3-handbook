---
title: Two cardinals and their order
---

Let GCH be true in $M$. We want an extension with the same cardinals in which $2^{\aleph_0} = \aleph_3$ and $2^{\aleph_1} = \aleph_5$. There is a poset for each of the two values, so we force two times. Which one comes first? It looks natural to begin with the smaller cardinal $\aleph_0$. Let us try.

## The reals first

*Step 1.* Let $\mathbb{P}_0 = \operatorname{Fn}(\omega_3 \times \omega, 2)$, and let $G_0$ be generic on $\mathbb{P}_0$ over $M$. By @thm:east-one with $\kappa = \aleph_0$ and $\lambda = \aleph_3$, the model $M[G_0]$ has the cardinals of $M$ and satisfies
$$ 2^{\aleph_0} = 2^{\aleph_1} = 2^{\aleph_2} = \aleph_3 , \qquad 2^{\aleph_3} = \aleph_4 , \qquad 2^{\aleph_4} = \aleph_5 . $$

*Step 2.* Now we want $\aleph_5$ subsets of $\omega_1$. In $M[G_0]$ we take the poset $\operatorname{Fn}(\omega_5 \times \omega_1, 2, \omega_1)$. Its conditions are countable, and there are $2^{\aleph_0} = \aleph_3$ countable sequences of 0 and 1. This is the situation of @ex:pcar-lost. The first row of the generic function runs through all sequences in $2^\omega \cap M[G_0]$. So it lists $\aleph_3$ reals in $\omega_1$ steps, and the cardinals $\aleph_2$ and $\aleph_3$ are lost.

In the other order nothing goes wrong. The next proposition says exactly what happens. In its statement and its proof $\omega_n$ is always the ordinal $\omega_n^M$.

::: proposition prop:east-order (The order of two steps)
Let GCH be true in $M$, let $\mathbb{P}_0 = \operatorname{Fn}(\omega_3 \times \omega, 2)$, and let $\mathbb{P}_1 = \operatorname{Fn}(\omega_5 \times \omega_1, 2, \omega_1)^M$.

1. *Reals first.* Let $G_0$ be generic on $\mathbb{P}_0$ over $M$, let $\mathbb{Q} = \operatorname{Fn}(\omega_5 \times \omega_1, 2, \omega_1)^{M[G_0]}$, and let $K$ be generic on $\mathbb{Q}$ over $M[G_0]$. Then the cardinals of $M[G_0][K]$ are the cardinals of $M$ except $\omega_2$ and $\omega_3$. In $M[G_0][K]$ the ordinal $\omega_4$ is the second uncountable cardinal, $\omega_5$ is the third one, and $2^{\aleph_0} = \aleph_1$ and $2^{\aleph_1} = \aleph_3$ are true.
2. *Subsets of $\omega_1$ first.* Let $H$ be generic on $\mathbb{P}_1$ over $M$, and let $G$ be generic on $\mathbb{P}_0$ over $M[H]$. Then $M$ and $M[H][G]$ have the same cardinals and cofinalities. In $M[H][G]$ we have $2^{\aleph_0} = \aleph_3$ and $2^{\aleph_1} = 2^{\aleph_2} = 2^{\aleph_3} = 2^{\aleph_4} = \aleph_5$.
:::

::: proof
*Part 1, the cardinals.* We work over the model $M[G_0]$. There $\mathbb{Q}$ is $\omega_1$-closed by @lem:pcar-fn-closed. So $\omega_1$ is preserved, and there are no new reals. Let $g_0 : \omega_1 \to 2$ be the first row of $\bigcup K$. Let $x \in 2^\omega \cap M[G_0]$. A condition is countable, so it can be extended to a condition that writes $x$ into the row $0$ at the places $\gamma + n$ for a limit ordinal $\gamma < \omega_1$. So each such $x$ is $(g_0(\gamma + n))_{n \in \omega}$ for some $\gamma$. This gives in $M[G_0][K]$ a map from a subset of $\omega_1$ onto $2^\omega \cap M[G_0]$. In $M[G_0]$ this set has the size $\omega_3$. So $\omega_2$ and $\omega_3$ have size $\aleph_1$ in $M[G_0][K]$ and are lost.

In $M[G_0]$ we have $2^{<\omega_1} = \aleph_3$. By @cor:pcar-fn the poset $\mathbb{Q}$ has the $\omega_4$-chain condition, and by @thm:pcar-cc all cardinals from $\omega_4$ on are preserved. So exactly $\omega_2$ and $\omega_3$ are lost.

*Part 1, the powers.* The reals of $M[G_0][K]$ are those of $M[G_0]$, and they have size $\aleph_1$ now. So $2^{\aleph_0} = \aleph_1$. The rows of $\bigcup K$ are different subsets of $\omega_1$, and there are $|\omega_5|$ of them. Now $\omega_5$ is the third uncountable cardinal, so $2^{\aleph_1} \ge \aleph_3$.

For the upper bound we compute in $M[G_0]$. Hausdorff's formula (@thm:cof-hausdorff) gives
$$ \aleph_5^{\aleph_0} = \aleph_5 \cdot \aleph_4 \cdot \aleph_3^{\aleph_0} = \aleph_5, \qquad \aleph_5^{\aleph_3} = \aleph_5 \cdot \aleph_4 \cdot \aleph_3^{\aleph_3} = \aleph_5 \cdot 2^{\aleph_3} = \aleph_5 , $$
since $\aleph_3^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = \aleph_3$. So $|\mathbb{Q}| \le \aleph_5$. We use @prop:pcar-power-bound with the cardinal $\omega_3$ of $M[G_0]$. In the extension $\mathcal{P}(\omega_3)$ has at most $|\omega_5|$ elements. There $\omega_3$ has size $\aleph_1$, and $|\omega_5| = \aleph_3$. So $2^{\aleph_1} \le \aleph_3$.

*Part 2.* By @thm:east-one with $\kappa = \aleph_1$ and $\lambda = \aleph_5$, the model $M[H]$ has the cardinals and cofinalities of $M$. In it CH is true, and $2^{\aleph_n} = \aleph_5$ for $1 \le n \le 4$. The set $\operatorname{Fn}(\omega_3 \times \omega, 2)$ is the same in $M$ and in $M[H]$, since its elements are finite. It has the ccc in $M[H]$, as in each model of ZFC. So the second step preserves cardinals and cofinalities too. It gives $\aleph_3$ different reals, hence $2^{\aleph_0} \ge \aleph_3$.

We count the nice names again, now in $M[H]$. By Hausdorff's formula
$$ \aleph_3^{\aleph_0} = \aleph_3 \cdot \aleph_2 \cdot \aleph_1^{\aleph_0} = \aleph_3 \cdot 2^{\aleph_0} = \aleph_3, \qquad \aleph_3^{\aleph_n} \le (2^{\aleph_n})^{\aleph_n} = \aleph_5 \text{ for } 1 \le n \le 4 . $$
By @prop:pcar-power-bound the model $M[H][G]$ satisfies $2^{\aleph_0} \le \aleph_3$ and $2^{\aleph_n} \le \aleph_5$ for $1 \le n \le 4$. In the other direction, the $\aleph_5$ subsets of $\omega_1$ in $M[H]$ are still there, so $2^{\aleph_1} \ge \aleph_5$. The law of order gives the values for $n = 2, 3, 4$.
:::

::: figure fig:east-order {fig=f9-east-order width=0.95}
The two orders. Left: the reals come first, and then the poset of the new model removes $\aleph_2$ and $\aleph_3$. The cardinals $\aleph_4$ and $\aleph_5$ of $M$ get new numbers. Right: the subsets of $\omega_1$ come first, and all cardinals survive.
:::

The second step in the good order did not destroy the value $2^{\aleph_1} = \aleph_5$ of the first step. For this we had to count again, since a small poset can also add subsets of $\omega_1$. The count worked because $\mathbb{P}_0$ has only $\aleph_3$ elements.

::: example ex:east-powers (Other powers in the good model)
In $N = M[H][G]$ we have $2^{\aleph_0} = \aleph_3$ and $2^{\aleph_1} = \aleph_5$. These two values already fix many other powers. We compute in $N$.

- $\aleph_2^{\aleph_0} = \aleph_3$. The two bounds are $2^{\aleph_0} \le \aleph_2^{\aleph_0} \le \aleph_3^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$.
- $\aleph_4^{\aleph_1} = \aleph_5$. In the same way $2^{\aleph_1} \le \aleph_4^{\aleph_1} \le (2^{\aleph_1})^{\aleph_1} = 2^{\aleph_1}$.
- $\aleph_4^{\aleph_0} = \aleph_4$. Here $\aleph_4 > 2^{\aleph_0}$, and the bounds of the first item do not apply. Hausdorff's formula gives $\aleph_4^{\aleph_0} = \aleph_4 \cdot \aleph_3^{\aleph_0} = \aleph_4 \cdot \aleph_3$.
:::

## The poset of the old model

In the good order both posets come from $M$, since $\mathbb{P}_0$ is the same set in both models. So @thm:pcar-product applies. The filter $G \times H$ is generic on $\mathbb{P}_0 \times \mathbb{P}_1$ over $M$, and
$$ M[H][G] = M[G \times H] = M[G][H] . $$
We can therefore also force with $\mathbb{P}_0$ first, and then with $\mathbb{P}_1$. This gives the good model. So the order of the steps does no harm by itself. The harm in part 1 came from the choice of the second poset. The poset $\mathbb{Q}$ contains conditions with the new reals of $M[G_0]$, and $\mathbb{P}_1$ contains only conditions with reals of $M$.

But now $\mathbb{P}_1$ is a strange poset for the model $M[G]$. In $M$ it is $\omega_1$-closed. In $M[G]$ it is not. Let $c \in 2^\omega$ be a real in $M[G]$ that is not in $M$, and let $p_n$ be the condition with $p_n(0, k) = c(k)$ for $k < n$. Each $p_n$ is a finite function, so it is in $\mathbb{P}_1$. The sequence $(p_n)_{n \in \omega}$ is decreasing. A lower bound $q \in \mathbb{P}_1$ would be a function in $M$, and it would give $c \in M$. So there is no lower bound.

@thm:pcar-closed says that $\mathbb{P}_1$ adds no reals to $M$. Does it add reals to $M[G]$? We cannot use @thm:pcar-closed for $M[G]$. Part 2 of the proposition counts at most $\aleph_3$ reals in $M[G \times H]$, and this is no answer either: a new real could still be one of them. The answer is no, and it holds for a reason that has nothing to do with these two posets.

::: check chk:east-two
1. In the bad order, let the second poset be $\operatorname{Fn}(\omega_5 \times \omega_2, 2, \omega_2)$ of $M[G_0]$. Which cardinals are lost?
2. Find $2^{\aleph_2}$ in the bad model of part 1, where $\aleph_2$ is the cardinal $\omega_4^M$.
3. We want $2^{\aleph_0} = \aleph_2$, $2^{\aleph_1} = \aleph_4$ and $2^{\aleph_2} = \aleph_4$. Which steps do you need, and in which order?
4. Compute $\aleph_7^{\aleph_1}$ in $N$.
:::
