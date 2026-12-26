---
title: Who wrote this?
---

A receiver gets a message and asks two questions. Did it come from the person who shares my key? Did anybody change it on the way? Encryption does not answer them. In counter mode an adversary who changes one bit of the ciphertext changes the same bit of the message, and the receiver does not see it (@prop:symc-malleable, @ex:symc-flip). Many messages need no secrecy at all, such as a public price list or the update of a program, and they still need protection against changes.

The answer is a short tag. The sender computes it from the message and the shared key, and the receiver checks it with the same key.

::: definition def:hmsg-mac (Message authentication code)
A **message authentication code**, or MAC, consists of three efficient algorithms $(\mathrm{Gen}, \mathrm{Mac}, \mathrm{Vrfy})$ and a set $\mathcal{M}$ of messages, which are bit strings.

- $\mathrm{Gen}$ gets $1^\lambda$ and returns a key $k$.
- $\mathrm{Mac}$ gets a key $k$ and a message $m \in \mathcal{M}$ and returns a tag $t = \mathrm{Mac}_k(m)$. It may use random choices of its own.
- $\mathrm{Vrfy}$ gets a key $k$, a message $m$ and a tag $t$, and returns a bit, with no random choice. The value 1 means accept and 0 means reject.

Correctness: $\mathrm{Vrfy}_k(m, \mathrm{Mac}_k(m)) = 1$ for each key $k$ that $\mathrm{Gen}$ can return and each $m \in \mathcal{M}$.
:::

Most codes in this chapter compute the tag with no random choice. Then $\mathrm{Vrfy}_k(m, t)$ computes $\mathrm{Mac}_k(m)$ again and returns 1 if it equals $t$. We call this the usual check.

What may the adversary do? It sees messages with their tags on the line. It can often choose some of these messages: it sends a mail to a person whose server adds a tag, or it asks a bank for a payment to itself. So we let it choose all of them. Its aim is a valid tag for a message that the sender never tagged. We do not ask that this message is useful to it, since the scheme cannot know which messages are useful in an application.

::: definition def:hmsg-unforgeable (Unforgeability under chosen messages)
The forging game for a code $(\mathrm{Gen}, \mathrm{Mac}, \mathrm{Vrfy})$ goes as follows.

1. $\mathcal{C}$ draws $k \leftarrow \mathrm{Gen}(1^\lambda)$.
2. $\mathcal{A}$ gets $1^\lambda$. It sends messages $m \in \mathcal{M}$, one after the other, and gets $\mathrm{Mac}_k(m)$ for each. Let $Q$ be the set of messages that it sent.
3. $\mathcal{A}$ returns a pair $(m^*, t^*)$. It wins if $\mathrm{Vrfy}_k(m^*, t^*) = 1$ and $m^* \notin Q$.

The advantage of $\mathcal{A}$ is $\Pr[\mathcal{A} \text{ wins}]$. The code has **unforgeability under chosen messages**, and we call it existentially unforgeable, if this advantage is negligible for each efficient $\mathcal{A}$.

In the strong form, $Q$ is the set of pairs $(m, t)$ of the queries and their answers, and $\mathcal{A}$ wins if $\mathrm{Vrfy}_k(m^*, t^*) = 1$ and $(m^*, t^*) \notin Q$. A code is strongly unforgeable if each efficient adversary has negligible advantage in this game.
:::

This is a game in which the adversary must find a string, so the advantage is the probability of a win, as in @def:secd-advantage. In the strong form a new tag for an old message is a win too. For codes with the usual check, the two forms are the same. Such a code has exactly one valid tag for each message, namely $\mathrm{Mac}_k(m)$. If $m^* \in Q$, then the only valid tag of $m^*$ is the answer that $\mathcal{A}$ got, and $(m^*, t^*) \in Q$. So a win in the strong game is a win in the plain game. A code with random choices can be unforgeable and not strongly unforgeable (@exr:hmsg-strong). Section 4.8 needs the strong form.

::: pitfall pit:hmsg-replay (A valid tag on an old message)
The game does not count $(m^*, t^*) \in Q$ as a win. So an unforgeable code does not prevent the adversary from sending an old message with its old tag again. If the line `PAY 100 EUR TO BOB` with its tag reaches the bank twice, the bank pays twice. A code does not detect such a replay. The sender must put a counter or a time into each message, and the receiver must reject a counter that it has seen. The schemes of Section 4.8 do this with their nonces.
:::

## A code from a pseudorandom function

Chapter 2 defined pseudorandom functions (@def:owfn-prf), and we state the definition again. A keyed function $F$ computes a value $F_k(x) \in \{0, 1\}^{\ell}$ from a key $k \in \{0, 1\}^\lambda$ and an input $x \in \{0, 1\}^n$ in polynomial time, where $n = n(\lambda)$ and $\ell = \ell(\lambda)$ are polynomials. A distinguisher $\mathcal{D}$ gets $1^\lambda$ and sends inputs of its choice, one after the other. In one world the answers are $F_k(x)$ for one uniform key $k$. In the other world they are $R(x)$ for one uniform random function $R \colon \{0, 1\}^n \to \{0, 1\}^{\ell}$. $\mathcal{D}$ returns a bit, and its advantage is
$$ \mathrm{Adv}^{\mathrm{prf}}_F(\mathcal{D}) = \bigl\lvert \Pr[\mathcal{D}^{F_k} = 1] - \Pr[\mathcal{D}^{R} = 1] \bigr\rvert . $$ {#eq:hmsg-prf}
$F$ is a pseudorandom function if this advantage is negligible for each efficient $\mathcal{D}$. A uniform random function need not be drawn at the start. Draw a new uniform value for each new input, and repeat the old value for an old input: the answers have the same law.

A pseudorandom function is a code: let $\mathrm{Mac}_k(m) = F_k(m)$ for $m \in \{0, 1\}^n$, with the usual check. The proof of its security is a first reduction of this chapter, and it is short.

::: theorem thm:hmsg-prf-mac (A pseudorandom function is a code)
Let $F$ be a keyed function with inputs of $n$ bits and values of $\ell$ bits, and let $\mathrm{Mac}_k = F_k$ on $\mathcal{M} = \{0, 1\}^n$, with the usual check. For each forger $\mathcal{A}$ that makes $q$ queries in time $t$, there is a distinguisher $\mathcal{D}$ that makes at most $q + 1$ queries in time about $t$, with
$$ \Pr[\mathcal{A} \text{ wins}] \le \mathrm{Adv}^{\mathrm{prf}}_F(\mathcal{D}) + 2^{-\ell} . $$ {#eq:hmsg-prf-mac}
So if $F$ is a pseudorandom function and $2^{-\ell}$ is negligible, the code is strongly unforgeable.
:::

::: proof
$\mathcal{D}$ runs $\mathcal{A}$ and answers each query $m$ of $\mathcal{A}$ with the answer $O(m)$ of its own oracle $O$. It keeps the set $Q$ of these queries. When $\mathcal{A}$ returns $(m^*, t^*)$, then $\mathcal{D}$ returns 0 if $m^* \in Q$. Otherwise it asks for $O(m^*)$ and returns 1 if $O(m^*) = t^*$.

If $O = F_k$, then $\mathcal{A}$ sees the forging game exactly, and $\mathcal{D}$ returns 1 exactly when $\mathcal{A}$ wins. So $\Pr[\mathcal{D}^{F_k} = 1] = \Pr[\mathcal{A} \text{ wins}]$.

If $O = R$, then $\mathcal{D}$ returns 1 only if $m^* \notin Q$ and $R(m^*) = t^*$. Draw the values of $R$ when they are asked for. The value $R(m^*)$ is drawn after $\mathcal{A}$ has chosen $t^*$, and it is uniform on $\{0, 1\}^\ell$. So $\Pr[\mathcal{D}^{R} = 1] \le 2^{-\ell}$. The difference of the two probabilities gives @eq:hmsg-prf-mac. $\mathcal{D}$ makes the $q$ queries of $\mathcal{A}$ and one more, and it adds only the work for the set $Q$ to the time of $\mathcal{A}$. The code has the usual check, so it is strongly unforgeable when it is unforgeable.
:::

The term $2^{-\ell}$ is the chance of a guess, and no code with tags of $\ell$ bits avoids it: a random tag is valid with probability $2^{-\ell}$ for the usual check. For tags of 32 bits this is one in about four billion for each try, and each try costs the adversary one message to the receiver. The code Poly1305 of Section 4.8 has tags of 128 bits [@rfc8439, Section 2.5].

In practice $F$ is a block cipher $E$ with blocks of $n$ bits, and $\mathcal{M}$ has only one block. Chapter 3 measures a block cipher against a uniform permutation $P$ (@def:symc-block-cipher), and @thm:hmsg-prf-mac needs a uniform function $R$. The step between them costs little, by the switching lemma of Chapter 2 (@lem:owfn-switching). The reason is short. Let $\mathcal{D}$ ask at most $q$ different inputs; a repeated input gives it nothing, since it knows the answer. For $R$ the oracle can draw an independent uniform block for each new input. For $P$ it does the same, but when a block repeats an earlier answer, it draws again until the block is new. So the two oracles agree unless a block repeats in the first draws. This is the situation of @ex:secd-repeats with blocks of $n$ bits, and @eq:secd-repeats gives
$$ \bigl\lvert \Pr[\mathcal{D}^{P} = 1] - \Pr[\mathcal{D}^{R} = 1] \bigr\rvert \le \frac{q(q-1)}{2^{n+1}} . $$ {#eq:hmsg-switch}
So for the code $\mathrm{Mac}_k = E_k$, the bound @eq:hmsg-prf-mac holds with the advantage of $\mathcal{D}$ against $E$ in place of $\mathrm{Adv}^{\mathrm{prf}}_F(\mathcal{D})$, plus the term $q(q+1)/2^{n+1}$ for its $q + 1$ queries. For $n = 128$ and $q = 2^{32}$ this term is about $2^{-65}$. So @thm:hmsg-prf-mac gives a good code for messages of one block. The rest of the chapter is about long messages.

## Chaining is not enough

The first idea for long messages copies cipher block chaining (@def:symc-cbc). Let $E$ be a block cipher with blocks of $n$ bits, and let $m = m_1 \| \cdots \| m_s$ be a message of $s$ blocks. Let
$$ t_0 = 0^n, \qquad t_i = E_k(t_{i-1} \oplus m_i) \quad (i = 1, \ldots, s), \qquad \mathrm{Mac}_k(m) = t_s , $$ {#eq:hmsg-cbc-mac}
with the usual check. Two things differ from encryption: the start value is the fixed block $0^n$, and only the last block is the tag. Both are needed. With a random start value sent with the tag, an adversary changes $m_1$ and the start value by the same block, and the tag stays valid. With all blocks $(t_1, t_2)$ of the chain as the tag of a two-block message $(m_1, m_2)$, the pair $(t_2, t_1)$ is a valid tag of the message $(m_2 \oplus t_1, m_1 \oplus t_2)$.

For messages of one fixed number $s$ of blocks, this code is unforgeable when $E$ is a pseudorandom function [@katzlindell2020, Chapter 4]. The proof is longer than that of @thm:hmsg-prf-mac, and we do not give it. If the lengths may vary, the code fails at once.

::: proposition prop:hmsg-cbc-mac-fails (A forgery when lengths vary)
Let the code @eq:hmsg-cbc-mac accept messages of one and of two blocks. An adversary asks for the tags $t_1$ of the one-block message $m_1$ and $t_2$ of the one-block message $m_2$. Then the tag of the two-block message $m_1 \| (m_2 \oplus t_1)$ is $t_2$. So the adversary wins the forging game with probability 1.
:::

::: proof
The chain of the new message starts with $E_k(0^n \oplus m_1) = t_1$. The second step is $E_k(t_1 \oplus m_2 \oplus t_1) = E_k(m_2) = t_2$. The new message has two blocks, and the queries had one block each, so the message is new.
:::

The adversary does not know $k$ and does not break $E$. It uses the chain: the xor with $t_1$ cancels the first step, and the second step starts again from zero. @exr:hmsg-cbc-fails shows that one query is enough, and it joins two tagged messages of any length in this way.

::: example ex:hmsg-cbc-forgery (A forgery with two queries)
Take blocks of 8 bits, written in hexadecimal, and the toy cipher
$$ E_k(x) = 167 \cdot (x \oplus k) + 13 \bmod 256 $$
with the key $k = \texttt{5a}$. It is a permutation of the bytes, since 167 is odd, and it is not secure. The adversary does not know $k$.

The first query is $m_1 = \texttt{41}$. Then $\texttt{41} \oplus \texttt{5a} = \texttt{1b} = 27$, and $167 \cdot 27 + 13 = 4522 \equiv 170 \pmod{256}$, so $t_1 = \texttt{aa}$. The second query is $m_2 = \texttt{42}$. Then $\texttt{42} \oplus \texttt{5a} = \texttt{18} = 24$ and $167 \cdot 24 + 13 = 4021 \equiv 181$, so $t_2 = \texttt{b5}$.

The adversary computes $m_2 \oplus t_1 = \texttt{42} \oplus \texttt{aa} = \texttt{e8}$ and sends the message $(\texttt{41}, \texttt{e8})$ with the tag $\texttt{b5}$. The receiver computes $E_k(\texttt{41}) = \texttt{aa}$, then $\texttt{aa} \oplus \texttt{e8} = \texttt{42}$ and $E_k(\texttt{42}) = \texttt{b5}$. The tag is valid (@fig:hmsg-cbc-forgery). For comparison, the honest message $(\texttt{41}, \texttt{42})$ has the tag $E_k(\texttt{aa} \oplus \texttt{42}) = E_k(\texttt{e8}) = \texttt{2b}$.
:::

::: figure fig:hmsg-cbc-forgery {fig=c9-hmsg-cbc-forgery width=0.95}
The forgery of @ex:hmsg-cbc-forgery. Top: the two queries, each one call of the toy cipher $E_k$, give the tags $\texttt{aa}$ and $\texttt{b5}$. Bottom: the forged message $(\texttt{41}, \texttt{e8})$. Its first step repeats the first query. The xor with $\texttt{e8}$ turns $\texttt{aa}$ into $\texttt{42}$, so the second step repeats the second query and gives the tag $\texttt{b5}$.
:::

There are two known repairs. The first puts the number of blocks into the first block of the message. The second encrypts the tag $t_s$ again with a second key. Both give codes for messages of any length [@katzlindell2020, Chapter 4]. Putting the length into the last block does not help (@exr:hmsg-cbc-fails). This chapter goes other ways. Section 4.2 builds codes from polynomials, which have short proofs and a bound that holds for every adversary. Sections 4.3 to 4.5 build codes from hash functions.

::: check chk:hmsg-opening
1. A code has the usual check. An adversary asked for the tag of $m$ and got $t$. Can it win the strong game with $(m, t')$ for some $t' \ne t$?
2. In @ex:hmsg-cbc-forgery the adversary asks for the tags in the other order, first of $\texttt{42}$, then of $\texttt{41}$. Which forged message does it send, and with which tag?
3. Why does the bound @eq:hmsg-prf-mac contain the term $2^{-\ell}$ even for a truly random function?
:::
