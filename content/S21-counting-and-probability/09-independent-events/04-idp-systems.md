---
title: "Systems of parts"
---

A machine is made of parts, and each part can fail. Engineers ask: if we know how reliable each part is, how reliable is the machine? When the parts fail independently, the product rule answers the question. This section treats the two simplest ways to join parts.

## Series and parallel

In a series system the parts form a chain, and the system works only when every part works. In a parallel system the parts are copies of each other, and the system works when at least one part works.

@fig:idp-systems shows the two ways. A chain of lamps where one broken lamp breaks the chain is in series. The two engines of an aircraft that can fly on one engine are in parallel.

::: figure fig:idp-systems {fig=s21-idp-systems width=0.9}
Left: three parts in series. A signal passes from left to right only when all three parts work. Right: three parts in parallel. A signal passes when at least one part works.
:::

::: theorem thm:idp-systems (Series and parallel)
Let the parts of a system work independently, and let part $i$ work with probability $p_i$, for $i = 1, \ldots, n$.

1. A series system works with probability $p_1 p_2 \cdots p_n$.
2. A parallel system works with probability $1 - (1 - p_1)(1 - p_2) \cdots (1 - p_n)$.
:::

::: proof
1. The series system works exactly when all parts work. By independence, this has probability $p_1 p_2 \cdots p_n$.
2. The parallel system fails exactly when all parts fail. The failures are independent too (@thm:idp-complement for two parts, and @exr:idp-mutual-n for $n$ parts), so all parts fail with probability $(1 - p_1) \cdots (1 - p_n)$. Take the complement.
:::

A series system is weaker than its weakest part, and a parallel system is stronger than its strongest part.

::: example ex:idp-chain (A long chain)
A machine has 10 parts in series, and each works with probability 0.99. The machine works with probability $0.99^{10} \approx 0.904$. One machine in about ten fails, although each part fails only once in a hundred times. With 100 such parts the machine works with probability $0.99^{100} \approx 0.366$.
:::

::: example ex:idp-pumps (A spare pump)
A pump works with probability 0.9. A second pump in parallel gives
$$ 1 - 0.1 \cdot 0.1 = 0.99. $$
The chance of failure falls from 0.1 to 0.01. A third pump gives $1 - 0.001 = 0.999$. Each spare divides the chance of failure by 10.
:::

## Mixed systems

Larger systems join blocks in series and in parallel. Find the probability for each block first, and then join the blocks.

::: example ex:idp-mixed (A pump and two valves)
Water flows through a pump, which works with probability 0.9, and then through two valves in parallel, each working with probability 0.8. The valve block works with probability $1 - 0.2^2 = 0.96$. The pump and the valve block are in series, so the system works with probability
$$ 0.9 \cdot 0.96 = 0.864. $$
A spare pump would help more than a third valve: two pumps and two valves give $0.99 \cdot 0.96 \approx 0.950$, while one pump and three valves give $0.9 \cdot 0.992 \approx 0.893$.
:::

::: pitfall pit:idp-common-cause (A common cause)
The formulas need independent failures. Two pumps that share one power line, or two engines that take fuel from one tank, can fail together. Then the product $0.1 \cdot 0.1$ is far too small. Engineers call this a common-cause failure. Before you multiply, ask whether one event can make several parts fail at once.
:::

::: check chk:idp-systems
1. Four parts in series each work with probability 0.95. Find the probability that the system works.
2. Two parts in parallel work with probabilities 0.7 and 0.6. Find the probability that the system works.
3. How many parts of probability 0.5 must be put in parallel to get a system that works with probability at least 0.99?
:::
