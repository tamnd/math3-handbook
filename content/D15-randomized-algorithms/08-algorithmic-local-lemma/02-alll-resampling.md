---
title: What the resampling algorithm gives
---

This section recalls the local lemma and the algorithm of Moser and Tardos from D4 Chapter 5, and it applies them to the ring formula. It proves nothing new. It shows which numbers the old bounds give, so that the later sections can do better.

## The lemma on the ring

In the setting of @def:lll-resampling there are independent random variables $X_1, \dots, X_m$ and events $A_1, \dots, A_n$. The event $A_i$ is determined by the variables $X_v$ with $v \in S_i$, and $\Gamma(i)$ is the set of the $j \ne i$ with $S_j \cap S_i \ne \emptyset$. The event $A_j$ is near $A_i$ when $j \in \Gamma(i) \cup \{i\}$. For the ring formula the variables are $x_1, \dots, x_{16}$, the event $A_i$ is "$C_i$ is false", and $\Gamma(i) = \{i - 1, i + 1\}$, with the indices modulo $8$.

The symmetric lemma (@cor:lll-symmetric) needs $e p (d + 1) \le 1$. Here $p = 1/8$ and $d = 2$, and $3e/8 \approx 1.019 > 1$, so it fails. The general lemma (@thm:lll-general) with the weights $x_i = 1/3$ holds, as in @ex:lll-ring-weights:

$$
x_i \prod_{j \in \Gamma(i)} (1 - x_j) = \frac{1}{3} \cdot \frac{4}{9} = \frac{4}{27} \approx 0.148 \ge \frac{1}{8}.
$$

So $\mathbb{P}(\varphi \text{ is true}) \ge (2/3)^8 \approx 0.0390$. The true value $577/2048 \approx 0.2817$ is about $7$ times larger.

For formulas, @thm:lll-ksat asks for $e(d + 1) \le 2^k$ when each clause meets at most $d$ others. For $k = 3$ this allows only $d \le 1$, since $2e \approx 5.44 \le 8 < 3e \approx 8.15$. So the ring formula, with $d = 2$, is outside @thm:lll-ksat. For $k = 10$ it allows $d \le 375$, since $376 e \approx 1022.1 \le 1024 < 377 e \approx 1024.8$.

## The bound of Moser and Tardos

@thm:lll-moser-tardos bounds the mean number of resamplings by @eq:lll-moser-tardos. For the ring this is $8 \cdot (1/3)/(2/3) = 4$. The simulation of @sec:alll-opening gave $1.6541 \pm 0.0104$. The bound is true, but it is more than twice the mean.

The proof of @thm:lll-moser-tardos keeps the log $C(1), C(2), \dots$ of the resampled events. For each step $t$ it builds the witness tree $\tau(t)$ of @def:lll-witness-tree. By @lem:lll-witness-tree a fixed tree occurs with probability at most the product of the probabilities of its labels.

::: example ex:alll-ring-witness (The witness trees of the hand run)
The run of @ex:alll-ring-run has the log $C_1, C_2, C_5, C_5$.

1. The tree $\tau(4)$ has the root $C_5$. Step $3$ resampled $C_5$, which is near the root, so it becomes a child of the root. Steps $2$ and $1$ resampled $C_2$ and $C_1$, which are not near $C_5$. So $\tau(4)$ is a path of two vertices, and @lem:lll-witness-tree bounds its probability by $(1/8)^2 = 1/64$.
2. The tree $\tau(3)$ is the single vertex $C_5$, since $C_2$ and $C_1$ are not near $C_5$.
3. The tree $\tau(2)$ has the root $C_2$ with the child $C_1$, since $C_1$ shares $x_3$ with $C_2$.
4. The tree $\tau(1)$ is the single vertex $C_1$.

A tree with $s$ vertices has the bound $8^{-s}$. Long runs need large trees, and large trees are rare. This is the idea of the whole proof.
:::

## What the next sections do

The witness trees need a careful construction and a coupling with stacks of random values. @sec:alll-incompressible and @sec:alll-entropy give a shorter proof of a weaker form, by the method of Moser's first paper [@moser2009]. It needs about $2^{k-3}$ instead of $2^k/e$ as the bound on the number of neighbours of a clause, so it loses a factor of about $8/e \approx 2.94$. In exchange the proof is a count of bit strings, and the same count proves results where no local lemma applies (@exr:alll-squares).

::: check chk:alll-resampling

1. Suppose that the run of @ex:alll-ring-run had a step $5$ that resampled $C_4$. What is the witness tree $\tau(5)$, and what bound does @lem:lll-witness-tree give for it?
:::
