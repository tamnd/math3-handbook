---
title: What comes next
---

Every method of this chapter needs a proposal $q$ that we can write down, sample and evaluate. In one dimension, or for a sum of independent steps, the tilt or a shift gives such a $q$. In high dimensions the relative entropy $L$ of @sec:imps-sample-size grows with the dimension, and the sample size $e^L$ grows exponentially. For a posterior with many parameters, no fixed $q$ is close enough to $\pi$.

Two ideas remove the need for one good $q$. The first goes from an easy law to $\pi$ through a sequence of laws, each close to the next. Importance sampling moves the sample one step at a time, and resampling removes the points with small weights before the weights degenerate. The effective sample size of @sec:imps-ess decides when to resample. This is sequential Monte Carlo, the subject of Chapter 10.

The second idea gives up independent draws. A Markov chain with the invariant law $\pi$ needs only the ratios $\pi(y)/\pi(x)$, so the normalizing constant drops out, as it does in self-normalized importance sampling. Chapter 6 builds the theory of such chains on general state spaces, and Chapter 7 constructs them.
