---
title: Notes
---

## History

Claude Shannon began this subject in 1948. The last part of his paper asks which rate is needed if we want the message back with a given fidelity only [@shannon1948]. He gives the rate of a white noise source for the squared error, and he compares the rate of a source with the capacity of a channel. Yury Polyanskiy and Yihong Wu say that he introduced rate distortion theory in 1959, and they name his paper of that year for the proof of the main theorem [@shannon1959; @polyanskiywu2025].

Stuart Lloyd found his method in 1957 at Bell Laboratories, and the paper came out in 1982 only [@lloyd1982]. Polyanskiy and Wu name V. Koshelev for the result that a fine grid with an ideal code loses about a quarter of a bit, in 1963. H. Gish and J. Pierce wrote on quantizers that are asymptotically efficient in 1968 [@gishpierce1968].

The iteration for $R(D)$ is from Richard Blahut's paper of 1972 [@blahut1972]. A short paper of I. Csiszár from 1974 is about the computation of rate distortion functions too [@csiszar1974].

## Where it goes

Chapter 12 has several senders or receivers, with codes that are again random tables. In C6 (Signal Processing) quantizers become parts of real programs for pictures and sound. The question of @prop:ratd-cover, how few balls cover all words, belongs to coding theory in D5.

## Other books

Cover and Thomas treat rate distortion theory in Chapter 10 [@coverthomas2006]. Polyanskiy and Wu do it in Chapters 24 to 27, with quantizers in Chapter 24 and separation in Chapter 26 [@polyanskiywu2025].

## Lean

Mathlib has the binary entropy as `Real.binEntropy` and the inequality `Real.add_one_le_exp` [@mathlib2026]. We found no rate distortion function there. @exr:ratd-lean proves the inequality of @lem:ratd-many-trials.
