---
title: What is known
---

This section states results that the chapter does not prove. Each comes with the source in which we read it.

## Lower bounds

Randomness and approximation are both needed. By @prop:skch-deterministic-lower, a deterministic algorithm that estimates $F_0$ within a factor $1.1$ needs memory linear in $n$. Alon, Matias and Szegedy proved the same for the other moments: for every integer $k \ne 1$, a deterministic algorithm that estimates $F_k$ within relative error $0.1$ needs $\Omega(n)$ bits [@alonmatiasszegedy1999, Proposition 3.7]. An exact answer needs $\Omega(n)$ bits even with randomness, if it must be correct with probability at least $1 - \gamma$ for a fixed $\gamma < 1/2$ [@alonmatiasszegedy1999, Proposition 3.8].

For high moments, randomness and approximation together are not enough. For every fixed $k > 5$, a randomized algorithm that estimates $F_k$ within relative error $0.1$, with failure probability below a fixed $\gamma < 1/2$, needs $\Omega(n^{1-5/k})$ bits [@alonmatiasszegedy1999, Theorem 3.2]. The same paper shows that $F_\infty$ needs $\Omega(n)$ bits, even with an error up to $F_\infty/3$ [@alonmatiasszegedy1999, Proposition 3.1]. The proofs reduce from problems of communication between two players, as in @exr:skch-equality-reduction. So $F_0$, $F_1$ and $F_2$ differ from $F_k$ with $k > 5$: they have sketches of size polynomial in $\log n$ and $1/\varepsilon$.

## Distinct items in optimal space

The sketches of @sec:skch-distinct store $O(\varepsilon^{-2})$ hash values of $O(\log n)$ bits each. Kane, Nelson and Woodruff gave an algorithm that estimates $F_0$ within a factor $1 \pm \varepsilon$, with probability at least $2/3$, in $O(\varepsilon^{-2} + \log n)$ bits, and with $O(1)$ time for an update and a report [@kanenelsonwoodruff2010]. As of 2026-12-29, its space is optimal for a constant failure probability: it matches the lower bounds that the paper cites, up to a constant factor. The algorithm is much more involved than the sketches of this chapter.

## Sampling in place of hashing

Chakraborty, Vinodchandran and Meel found an estimator of $F_0$ that needs no hash function [@chakrabortyvinodchandranmeel2022]. It keeps a set $X$ of at most a fixed number of items and a sampling rate $p$, which starts at $1$. Each arriving item is first removed from $X$ and then put back with probability $p$. When $X$ is full, each of its items stays with probability $1/2$, and $p$ is halved. If $X$ is still full after this halving, the algorithm stops with the output "failure". The report is $|X|/p$. The proof needs only the tools of D15 Chapter 2. @exr:skch-cvm takes it in steps.

The analysis needed care. The authors note that an earlier version claimed, wrongly, that each item seen so far is in $X$ independently with the same probability $p$. The claim was not used in the proof. They also note that $|X|/p$ is not an unbiased estimator of $F_0$.

## Where the chapter goes next

The AMS sketch is a random linear map from $\mathbb{R}^n$ to $\mathbb{R}^{g\ell}$ whose output keeps $\|f\|_2$ up to a factor $1 \pm \varepsilon$. The chapter of this volume on dimension reduction and nearest neighbors studies random linear maps that keep the lengths of many vectors at once. The method is the same: a second moment for one vector, then concentration and a union bound. C5 Data Analysis, in its chapter on random projections, solves least squares problems on a random sketch. C26 Randomized Numerical Linear Algebra compresses whole matrices by random sketches, for low-rank approximation, least squares and trace estimation.

::: check chk:skch-known

1. Why is $F_0$ easier than $F_6$ for streaming algorithms?
2. Which result of this section says that @thm:skch-ams needs randomness?
3. Why does the estimator of Chakraborty, Vinodchandran and Meel need no hash function?
:::
