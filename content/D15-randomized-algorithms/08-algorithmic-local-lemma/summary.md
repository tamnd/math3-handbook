---
title: Summary
---

- A uniform string of $N$ bits has a code of length less than $N - c$ with probability less than $2^{-c}$, for every injective code (@lem:alll-incompressible).
- Moser's procedure Fix repairs a false clause and then the clauses near it. A call that returns keeps every true clause true (@alg:alll-fix, @prop:alll-fix-invariant).
- If each clause of a $k$-CNF formula shares a variable with at most $2^{k-3} - 1$ other clauses, then Fix makes $T$ calls with $\mathbb{P}(T \ge t) < 2^{m - t}$, so $\mathbb{E}\,T < m + 1$ (@thm:alll-entropy-compression). The record of a long run and the last values form a short code of the random bits.
- Shearer's numbers $q_I$ give the bound $\mathbb{P}(\text{no event}) \ge q_\emptyset$ when all $q_I \ge 0$ (@thm:alll-shearer). Under the same condition the resampling algorithm makes at most $\sum_i q_i/q_\emptyset$ resamplings in the mean (@thm:alll-kolipaka-szegedy).
- An instance is extremal when two events that share a variable never occur together (@def:alll-extremal). Then the set of the events that occur is an independent set, and it is $I$ with probability $q_I$.
- On an extremal instance, partial rejection sampling draws again the variables of all events that occur. It is a Las Vegas algorithm, and its output has the law $\mu(\,\cdot \mid \text{no event occurs})$ (@alg:alll-prs, @thm:alll-prs-extremal).
- The mean number of resampled events is exactly $\sum_i q_i/q_\emptyset$ (@thm:alll-prs-time).
- The sinks of a random orientation form an extremal instance (@prop:alll-sink-free-extremal). Sink popping returns a uniform sink-free orientation, and it resamples $Z_1/Z_0$ sinks in the mean (@alg:alll-sink-popping, @cor:alll-sink-free).
- Wilson's cycle popping is partial rejection sampling on the events "the arrows close the cycle $C$". This gives a second proof that its tree is uniform (@prop:alll-wilson-prs).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Gamma[C]$ | an event, or a set of events, together with its neighbours in a dependency graph, as $\Gamma[i]$ or $\Gamma[I]$ | @sec:alll-entropy |
| $\operatorname{code}(r)$ | the code word of a string of random bits under an encoding, as $\operatorname{code}(r)$ | @sec:alll-entropy |
| $q_I$ | the alternating sum of Shearer for a set $I$ of events, with $q_\emptyset$ for the empty set | @sec:alll-beyond |
| $p_c$ | the threshold $(d-1)^{d-1}/d^d$ for the maximum degree $d$ | @sec:alll-beyond |
| $\operatorname{occ}(\sigma)$ | the set of the events that occur at an assignment $\sigma$, as $\operatorname{occ}(\sigma)$ | @sec:alll-prs |
| $Z_0$, $Z_1$ | the numbers of orientations with no sink and with exactly one sink | @sec:alll-sink-free |
