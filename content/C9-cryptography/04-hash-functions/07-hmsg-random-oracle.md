---
title: The random oracle model
---

Many schemes of the later chapters use a hash function in ways that collision resistance does not cover. A key is derived as $H(x)$ from a secret $x$, a message is signed through $H(m)$, a challenge is computed as the hash of a first message. The proofs of these schemes need more: the value $H(x)$ must look random to anybody who has not computed it. Bellare and Rogaway proposed to state this as a model [@bellarerogaway1993]. In the proof, the hash function is a random function that all parties may query. In practice, it is replaced by a real function such as SHA-256.

::: definition def:hmsg-random-oracle (Random oracle model)
Let $\ell$ be a polynomial. A random oracle with outputs of $\ell(\lambda)$ bits answers queries $x \in \{0,1\}^*$ as follows: a new query gets a uniform string $H(x) \in \{0,1\}^{\ell(\lambda)}$, independent of all earlier answers, and a repeated query gets the same answer again. In the **random oracle model** the algorithms of a scheme, the challenger and the adversary all have access to one random oracle $H$, and they learn values of $H$ only by queries. The probabilities of a game are also over the answers of $H$. A scheme is secure in the random oracle model if every efficient adversary, which makes at most polynomially many queries, has negligible advantage in its game.
:::

The challenger can run the oracle with a table that starts empty. For a query $x$ it looks for $x$ in the table. If $x$ is there, it returns the stored value; if not, it draws a uniform $y$, stores the pair $(x, y)$ and returns $y$. The answers then have exactly the law of the definition, and the table never holds more pairs than there were queries. This lazy table is what makes the model useful in proofs.

A random oracle has all the properties of Section 4.3. An adversary that makes $q$ queries sees $q$ independent uniform values on distinct inputs, so by @prop:hmsg-birthday-attack it finds a collision with probability at most $q(q-1)/2^{\ell+1}$. For a preimage of a given value, each query hits it with probability $2^{-\ell}$, so $q$ queries succeed with probability at most $q/2^{\ell}$.

## What a proof may do with the oracle

A proof in the model uses three facts about the oracle, and each one is false for a real function such as SHA-256.

1. A value that nobody has asked for is unknown. Until some party queries $x$, the value $H(x)$ is uniform and independent of everything in the game. An adversary that never asks for $x$ knows no more about $H(x)$ than about a coin it has never seen.
2. The reduction sees the queries. A reduction $\mathcal{B}$ that runs an adversary $\mathcal{A}$ answers the oracle queries of $\mathcal{A}$ itself, so it sees each string that $\mathcal{A}$ hashes. If $\mathcal{A}$ can only win after it has hashed a secret, $\mathcal{B}$ finds the secret in the list of queries. This is called observing the queries.
3. The reduction may choose the answers. $\mathcal{B}$ may answer a query with any value it likes, as long as the values it gives have the right law: uniform, independent, and the same for a repeated query. This is called programming the oracle.

The second fact is the heart of a proof in Chapter 5, for a key hashed from an RSA value. There the key is $H(x)$ for a random $x$, and the ciphertext is $x^e \bmod N$. By the first fact, an adversary that never asks for $x$ sees a uniform key. So an adversary that tells the key from a random string must ask for $x$, and the reduction tests each query $z$ by the check $z^e \equiv c \pmod N$ and so inverts RSA. The third fact is the heart of a proof in Chapter 8, for the RSA signature $H(m)^d \bmod N$. The reduction receives a challenge $y$ and must find its root $y^d$. It answers one of the hash queries of the adversary with $y$, and the others with values $r^e$ for random $r$, whose signatures $r$ it knows. Both kinds of answers are uniform, so the adversary sees a random oracle. If it forges a signature on the message whose hash is $y$, it has computed $y^d$.

::: example ex:hmsg-ro-prf (A random oracle with a key is a pseudorandom function)
Let $H$ be a random oracle with outputs of $\ell$ bits, and let $F_k(x) = H(k \,\|\, x)$ for a key $k \leftarrow \{0,1\}^\lambda$. Let $\mathcal{A}$ be a distinguisher that queries its function oracle. It also makes at most $q$ queries to $H$. In the real world its function oracle is $F_k$. In the random world it is a random function $R$, drawn independently of $H$. We claim that the two probabilities of output 1 differ by at most $q/2^{\lambda}$.

Let Bad be the event that $\mathcal{A}$ asks $H$ for a string of the form $k \,\|\, x$. Until Bad happens, the two worlds give $\mathcal{A}$ the same law of answers. In the real world each new value $H(k \,\|\, x)$ is a uniform string that no other answer has used, and so is $R(x)$ in the random world. So the worlds are equal unless Bad happens, and the difference lemma (@lem:secd-difference) bounds the difference by $\Pr[\text{Bad}]$. We compute this probability in the random world, where nothing that $\mathcal{A}$ sees depends on $k$. Each of the $q$ queries to $H$ begins with $k$ with probability at most $2^{-\lambda}$, so $\Pr[\text{Bad}] \le q/2^{\lambda}$.

The same construction with SHA-256 in place of $H$ is the code $H(k \,\|\, m)$ of Section 4.4, which is broken by length extension (@prop:hmsg-length-extension). The proof is correct, and the model is the reason: SHA-256 is built from a compression function, and a random oracle has no such inner structure.
:::

The example shows the price of the model. A proof in the model shows that an attack must use some property of the real hash function that a random function does not have. For SHA-256 and the length extension there is such a property, and a good proof in the model does not see it. Designers therefore avoid uses where such a property is known to help: for a keyed hash they take HMAC or SHA-3 of Section 4.5, not $\mathrm{SHA256}(k \,\|\, m)$.

::: pitfall pit:hmsg-domains (One oracle for two tasks)
A proof that needs two independent random oracles $H_1$ and $H_2$ does not hold when a scheme uses the same SHA-256 for both: the adversary may ask for $H_1(x)$ and learn $H_2(x)$. Separate the inputs by a fixed first byte, $H_1(x) = H(\texttt{01} \,\|\, x)$ and $H_2(x) = H(\texttt{02} \,\|\, x)$. Then two random oracles come from one, because their queries never meet. The trees of Section 4.6 use the same rule (@exr:hmsg-tree-domains).
:::

## A heuristic, not a theorem

A real hash function is a fixed program, and everybody can read it. A random oracle is not a program at all. So a proof in the model is not a proof about any real scheme; it is a heuristic argument that no attack treats the hash function as a black box. Canetti, Goldreich and Halevi showed that the gap can be total [@canettigoldreichhalevi2004]. There are signature and encryption schemes that are secure in the random oracle model and insecure for every implementation of the oracle by a family of functions.

Their idea in plain words: the signer first checks whether the message is the text of a program that computes the hash function it uses. If the check succeeds, the signer reveals its secret key. With a random oracle the check fails, except with negligible probability, since no short program predicts a random function. With any real family the adversary sends the text of the family's own program, and the check succeeds. @exr:hmsg-cgh asks for this argument in outline. The schemes in use do not test their messages in this way, and no attack of this kind on a scheme in use is known. The model remains a heuristic, and proofs without it, as in Sections 4.4 and 4.6 and for the encryption of Chapter 6, are preferred where they exist.

::: check chk:hmsg-random-oracle
1. An adversary makes $2^{40}$ queries to a random oracle with outputs of 128 bits. Bound its probability of finding a collision.
2. A reduction wants to program $H(x) = y$, but the adversary has asked for $H(x)$ already, and it got another value. Why can the reduction not change the answer now?
3. @ex:hmsg-ro-prf proves that $H(k \,\|\, m)$ is a pseudorandom function. Why does this not make $\mathrm{SHA256}(k \,\|\, m)$ a good code?
:::
