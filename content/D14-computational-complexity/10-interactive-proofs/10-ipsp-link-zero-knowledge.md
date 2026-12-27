---
title: "Link: zero knowledge"
---

This section is for the readers of C9 Cryptography. The later chapters do not depend on it.

## What the verifier learns {#sec:ipsp-link-simulator link=C9}

So far we asked if a verifier can be fooled. Cryptography asks also what it learns. In @thm:ipsp-gni an honest verifier learns nothing new for non-isomorphic graphs: the answer is its own coin, and it knew the coin before.

C9 makes this exact. A pair of a prover and a verifier as in @def:zkpf-interactive-proof is *zero knowledge* if each verifier in polynomial time could have made the conversation without the prover (@def:zkpf-zero-knowledge). A machine that does this is called a simulator. The condition has to hold for verifiers that break the rules. In our protocol, such a verifier can send a third graph $H$ whose origin it does not know. Then the answer tells it something. An exercise of that chapter treats this case, for the version of the protocol in @prop:zkpf-non-isomorphism.

For two graphs that *are* isomorphic, the bijection is a certificate, but it gives the secret away. @thm:zkpf-graph-isomorphism has a protocol without this fault. The prover sends a random copy $H$ of the first graph. The verifier tosses a public coin, and the prover shows a bijection from $H$ to the graph that the coin selects. For a member one can produce such a conversation in the reverse order: first the coin, then the copy.

This gives a use for interaction even inside $\mathrm{NP}$, where @prop:ipsp-deterministic says that coins are not necessary to convince.

::: check chk:ipsp-link-zero-knowledge
1. An honest verifier in @thm:ipsp-gni can write the whole conversation for a member before it speaks to the prover. How?
2. Two graphs are isomorphic. The verifier selects its public coin before the prover sends $H$, and tells it. What goes wrong?
:::
