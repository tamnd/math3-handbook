---
title: What comes next
---

The upper nilradical leads to an old question of Köthe. Semiprime rings lead to the theorem of Goldie in Chapter 4.

## Köthe's question

In 1930 G. Köthe asked a question about nil one-sided ideals [@kothe1930]. In the words of this chapter it is the following: if a ring has no nonzero nil ideal, must every nil left ideal of it be zero? An equivalent form asks whether every nil left ideal of a ring $R$ lies in $\operatorname{Nil}^*(R)$. A nil left ideal $L$ lies in the ideal $LR$, and the question is whether $LR$ is nil.

For a left Noetherian ring the answer is yes. By @thm:prsr-levitzki, every nil left ideal lies in $\operatorname{Nil}_*(R)$, which is a nil ideal. Levitzki presents his theorem as the solution of a problem of Köthe [@levitzki1950]. For algebras over an uncountable field the answer is also yes. Amitsur proved this in 1956 [@amitsur1956], and Chapter 12 gives a proof. For rings in general, and for algebras over countable fields, no refereed answer is known to us on 2026-12-29. Chapter 12 gives four equivalent forms of the question, and it reports preprints of 2026 that claim answers and were not refereed on that day.

## Rings of fractions for semiprime rings

Chapter 2 put a domain with the Ore condition inside a division ring. A semiprime ring need not be a domain, so the target changes: the next chapter puts a semiprime ring $R$ inside a semisimple ring. Goldie's theorem says that this works, with the regular elements as denominators, exactly when $R$ is semiprime and satisfies two finiteness conditions. One of them is a chain condition on left annihilators. Every semiprime left Noetherian ring satisfies them. If $R$ is prime, the ring of fractions is $M_n(D)$ for a division ring $D$. The proof uses @lem:prsr-utumi to find elements that are not nilpotent in a left ideal.

For a left Noetherian ring $R$, the ring $R/\operatorname{Nil}_*(R)$ is semiprime, and its minimal primes are the images of the $P_i$ of @thm:prsr-minimal-primes. Chapter 4 shows that its ring of fractions is a product of the rings of fractions of the prime rings $R/P_i$.
