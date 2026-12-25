---
title: Notes
---

## History

William Feller studied recurrent events in 1949. These are events with i.i.d. whole gaps, such as the visits of a chain to a state [@feller1949]. David Blackwell proved in 1948 the theorem on the renewals in a window for non-arithmetic laws [@blackwell1948]. Walter Smith's survey of 1958 shows how far the theory had come ten years later [@smith1958].

The theory of queues grew beside it. David Kendall looked at a queue at the departures in 1951, so that a process without the Markov property gave a Markov chain [@kendall1951]. His paper of 1953 applies the method to queues with many servers [@kendall1953], and F. G. Foster's paper on such chains is from the same year [@foster1953]. John Little proved $L = \lambda W$ in 1961 [@little1961]. Felix Pollaczek and Aleksandr Khinchine gave their names to the formula for the mean length.

## Where it goes

The chapter on chains in continuous time uses exponential gaps, for which the age does not matter. General state spaces come later in this volume. A chain there may never return to a point, so the cutting into cycles needs a new idea, and the central limit theorem comes back in a larger form. The volume on queueing networks starts from Little's law and from the queue of Section 7.7.

## Further reading

The second volume of William Feller's book (1971) has a long treatment of renewal theory with many examples [@feller1971]. Rick Durrett (2019) proves the renewal theorem by a coupling, together with the key theorem [@durrett2019]. Sean Meyn and Richard Tweedie (2009) treat the central limit theorem for chains on general state spaces [@meyn2009].

## Lean

Mathlib has the strong law as `ProbabilityTheory.strong_law_ae_real`, and @exr:renw-lean-slln uses it to get the renewal times. We know of no renewal function, Blackwell theorem or regenerative process in Mathlib [@mathlib2026].
