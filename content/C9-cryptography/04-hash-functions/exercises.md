---
title: Exercises
---

::: exercise exr:hmsg-poly-compute {level=1}
Take the polynomial code of @ex:hmsg-poly-code over $\mathbb{F}_{1019}$, with the point $k = 345$ and the pad $r = 712$.

1. Compute the tag of $m = (1, 2, 3)$ with Horner's rule. Write down each step.
2. Compute the tags of $(3, 141, 0)$ and of $(0, 3, 141)$, and compare them with the tag $886$ of $(3, 141)$.
3. Drop the length block, so that a message $(m_1, \ldots, m_s)$ gives the polynomial $m_1 x^s + \cdots + m_s x$. Which of the three messages of part 2 then have the same polynomial?
:::

::: exercise exr:hmsg-proof-size {level=1}
A server keeps $n = 2^{16}$ records in a Merkle tree with SHA-256, as in @def:hmsg-merkle-tree.

1. How many values does a proof have, and how many bytes?
2. How many calls of SHA-256 does the client make to check one proof, and how many does the server make to build the tree?
3. The server adds records until there are $2^{17}$. How do the answers to parts 1 and 2 change?
:::

::: exercise exr:hmsg-birthday-160 {level=1}
SHA-1 has outputs of 160 bits.

1. Use the numbers after @prop:hmsg-birthday-attack to compute the mean number of evaluations of the birthday attack on a random function of 160 bits, and the number after which it succeeds with probability $1/2$.
2. A machine computes $2^{40}$ values each second. About how many years does it need for the number of part 1?
3. The collision of SHA-1 in Section 4.5 took about $2^{63.1}$ calls of the compression function. How many times faster than the birthday attack was it?
:::

::: exercise exr:hmsg-cbc-fails {level=2}
Let $E$ be a block cipher on blocks of $n$ bits, and let $\mathrm{CBC}_k$ be the chain of @eq:hmsg-cbc-mac on messages of any number of blocks.

1. Give an adversary that asks for the tag of one message of one block and then forges a tag of a message of two blocks.
2. The adversary knows the tags $t$ and $t'$ of two messages $m = (m_1, \ldots, m_s)$ and $m' = (m'_1, \ldots, m'_r)$. Find a message of $s + r$ blocks with the tag $t'$.
3. A repaired code appends a block that holds the number of blocks: the tag of $m = (m_1, \ldots, m_s)$ is $\mathrm{CBC}_k(m_1, \ldots, m_s, \langle s \rangle)$, where $\langle s \rangle$ is the block of the number $s$. Give an adversary that asks for three tags and then forges a tag. Hint: ask for the tags of two messages of one block, and then for the tag of a message of three blocks whose second block is $\langle 1 \rangle$.
:::

::: exercise exr:hmsg-nonce-reuse {level=2}
Prove @prop:hmsg-nonce-reuse. Show first that $D$ is a nonzero polynomial of degree at most $l$ with $D(k) = 0$. Then let the adversary pick one root $x$ of $D$ uniformly, and show that its guess of the pad and its forged tag are correct when $x = k$. Why is the probability of this event at least $1/l$, whatever the law of $k$ given the two tags?
:::

::: exercise exr:hmsg-length-extension {level=2}
The package `examples/C9/hashing` has the function `Compress`, which carries out one step of the chain of SHA-256 on a chain value of eight words. It also has the function `Pad`, which returns the padding of a text of $n$ bytes.

1. Write a function that gets a value $t = \mathrm{SHA256}(x)$, the length $n$ of $x$ in bytes and a string $y$, and returns $\mathrm{SHA256}(x \,\|\, \mathrm{Pad}(n) \,\|\, y)$ without using $x$. Follow the proof of @prop:hmsg-length-extension.
2. Test it with a key that you know. Let $x = k \,\|\, m$, where $k$ is the 16 bytes $\texttt{00}, \texttt{01}, \ldots, \texttt{0f}$ and $m$ is the text `colour=red`, and let $y$ be the text `&colour=blue`. Compare the result of your function with `Sum256` of the whole string.
3. Why does the same function fail for SHA-512/256, which outputs 256 bits of a chain value of 512 bits?
:::

::: exercise exr:hmsg-mac-then-encrypt {level=2}
In MAC-then-encrypt with CBC mode, the sender appends the tag $\mathrm{Mac}_{k_M}(m)$ to $m$, pads the result as in Chapter 3, with $p$ bytes of the value $p$, and encrypts it. The receiver decrypts, checks the padding, removes it, and then checks the tag.

1. The receiver reports a wrong padding and a wrong tag as two different errors. Show that the padding oracle attack of Chapter 3 decrypts any ciphertext. Why does the tag not stop it?
2. The receiver now returns the same $\bot$ in both cases, but it computes the tag only when the padding is correct. What can the adversary still measure?
3. Why does encrypt-then-MAC not have this problem?
:::

::: exercise exr:hmsg-half-input {level=2}
Let $(\mathrm{Gen}, H)$ be a collision-resistant hash function with outputs of $\ell$ bits.

1. Let $H'^s(x) = b \,\|\, H^s(x)$, where $b$ is the first bit of $x$, and $b = 0$ for the empty string. Show that $H'$ is collision-resistant.
2. On inputs of exactly $2\ell$ bits, let $G^s(x) = u \,\|\, H^s(x)$, where $u$ is the first half of $x$. Show that $G$ is collision-resistant on these inputs.
3. A key is derived as $G^s(x)$ from a secret $x$ of $2\ell$ bits. How much of $x$ does the key show? What does this say about collision resistance and secrecy?
:::

::: exercise exr:hmsg-strong {level=2}
Let $(\mathrm{Mac}, \mathrm{Vrfy})$ be an existentially unforgeable code with the usual check. A new code appends a uniform bit $\beta$ to each tag, $\mathrm{Mac}'_k(m) = \mathrm{Mac}_k(m) \,\|\, \beta$, and its check ignores the last bit of the tag.

1. Show that the new code is existentially unforgeable. Turn a forger against it into a forger against the old code.
2. Show that it is not strongly unforgeable.
:::

::: exercise exr:hmsg-encrypt-and-mac {level=2}
In encrypt-and-MAC the sender sends $\mathrm{Enc}(k_E, m)$ and $\mathrm{Mac}_{k_M}(m)$.

1. Let the code be deterministic and existentially unforgeable, as HMAC is. Give an adversary in the game with chosen plaintexts whose advantage is $\frac12$ less a negligible amount, whatever the cipher.
2. Let $(\mathrm{Mac}, \mathrm{Vrfy})$ be an existentially unforgeable code. Show that $\mathrm{Mac}'_k(m) = b \,\|\, \mathrm{Mac}_k(m)$, with $b$ the first bit of $m$, is existentially unforgeable too. What does encrypt-and-MAC with this code show to an eavesdropper?
:::

::: exercise exr:hmsg-compute {level=2 compute=true}
The function `Prefix32` of the package `examples/C9/hashing` returns the first 32 bits of SHA-256 of the decimal string of a number. Hash the strings `0`, `1`, `2`, and so on, keep a table of the values, and stop at the first value that comes a second time. Which two numbers give it, and what is the common value? How many entries does the table hold at the end? Compare with the mean of @prop:hmsg-birthday-attack for $N = 2^{32}$.
:::

::: exercise exr:hmsg-lean {level=2 lean=true}
A hash from words of 9 bits to words of 8 bits must have a collision, by the pigeonhole principle. A word of $n$ bits is a function from `Fin n` to `Bool` in Lean. Prove the claim with `Fintype.exists_ne_map_eq_of_card_lt`.

```lean
example (f : (Fin 9 → Bool) → (Fin 8 → Bool)) :
    ∃ x y, x ≠ y ∧ f x = f y := by
  sorry
```
:::

::: exercise exr:hmsg-suffix-free {level=3}
In @def:hmsg-merkle-damgard, replace the zero bits and the length block with any rule that turns each input $x$ into a padded string $\mathrm{pad}(x)$ of whole blocks. Call the rule suffix-free if for $x \ne x'$ the block string $\mathrm{pad}(x)$ is never the end part of $\mathrm{pad}(x')$, equality included.

1. Prove @thm:hmsg-merkle-damgard for every suffix-free rule.
2. Show that the padding of SHA-256 is suffix-free.
3. Let the rule append only the bit 1 and zero bits up to a whole block. Show that it is not suffix-free, and give the collision of @eq:hmsg-chain for a block $u$ with $h^s(\mathrm{IV} \,\|\, u) = \mathrm{IV}$.
:::

::: exercise exr:hmsg-multicollision {level=3}
A 3-collision is a set of three different inputs with the same value. Let $y_1, \ldots, y_n$ be independent and uniform on a set of $N$ elements.

1. Show that the probability that three of them are equal is at most $\binom{n}{3} / N^2$.
2. For $N = 2^{32}$, find the $n$ for which the expected number of equal triples is 1. Compare it with the birthday attack.
3. Extend part 1 to $r$ equal values, and conclude that a random function of $\ell$ bits needs about $2^{(r-1)\ell/r}$ evaluations for an $r$-collision.
:::

::: exercise exr:hmsg-tree-domains {level=3}
A verifier accepts proofs of any length for a root $r$: it runs @alg:hmsg-merkle-tree with $D$ equal to the length of the proof. The honest tree has depth $D$ and the root $r$.

1. An adversary gives an index $i$, a string $d$ and a proof of length $D' \ne D$ that the verifier accepts. Show that a collision of $H^s$ follows from these data and the honest tree. Hint: walk down from the root along the two paths, and look at the first byte of the inputs where the shorter path ends.
2. Drop the bytes $\mathtt{00}$ and $\mathtt{01}$. Show that the attack of @pit:hmsg-leaf-node gives an accepted proof of length $D - 1$, and that no collision follows.
3. Compare with @pit:hmsg-domains. Which two random oracles do the two bytes keep apart?
:::

::: exercise exr:hmsg-hash-then-prf {level=3}
Let $(\mathrm{Gen}, H)$ be collision-resistant with outputs of $\ell$ bits, and let $F$ be a pseudorandom function on inputs of $\ell$ bits with outputs of $\ell'$ bits. The code hashes first: $\mathrm{Mac}_k(m) = F_k(H^s(m))$, where $s$ is drawn once and made public.

1. Prove that this code is existentially unforgeable. Split on the event that $H^s(m^*)$ equals $H^s(m_i)$ for some query $m_i$, and use @thm:hmsg-prf-mac for the other case.
2. Write the bound in the form of @eq:hmsg-prf-mac.
3. An adversary knows a collision $m \ne m'$ of $H^s$. Forge a tag with one query. Why does HMAC need only a weak form of collision resistance, and this code the full form?
:::

::: exercise exr:hmsg-joux {level=4 source=joux2004b}
Let $H$ be a Merkle-Damgård function from a compression function $h$ with chain values of $n$ bits.

1. Show that $r$ birthday attacks on $h$ give $2^r$ inputs of $r$ blocks each with the same value of $H$. Each attack starts from the chain value that the last one reached. About how many evaluations of $h$ does this take?
2. Let $G$ be any hash function with outputs of $n'$ bits, and let $K(x) = H(x) \,\|\, G(x)$ have outputs of $n + n'$ bits. Find a collision of $K$ with about $(n'/2) \cdot 2^{n/2} + 2^{n'/2}$ evaluations. Compare this with the birthday attack on $n + n'$ bits.
:::

::: exercise exr:hmsg-cgh {level=4 source=canettigoldreichhalevi2004}
Start from a signature scheme that is secure in the random oracle model, with outputs of $\ell$ bits for the oracle. The new signer first reads the message $m$ as a program $P$ of at most $\lvert m \rvert$ bits. Programs are plain programs: they cannot query the oracle. It runs $P$ for a fixed polynomial number of steps on the $t = \lvert m \rvert + \lambda$ inputs $1, 2, \ldots, t$, written as strings. If $P(j) = H(j)$ for all of them, it outputs its secret key. Otherwise it signs as before.

1. Fix a program $P$. Show that $P(j) = H(j)$ for all $j \le t$ with probability $2^{-\ell t}$. Sum over all programs of at most $\lvert m \rvert$ bits, and conclude that the new scheme stays secure in the model.
2. Let $H$ be replaced by a family of functions $H^s$ with a short program. Give an adversary that gets the secret key.
3. Why is this no attack on the schemes in use?
:::
