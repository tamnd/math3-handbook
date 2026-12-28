---
title: Exercises
---

::: exercise exr:symc-two-texts {level=1}
Alice encrypts two texts of 12 capital letters and spaces in ASCII with the same pad. The ciphertexts are
$$ \begin{aligned} c &= \texttt{a2 db ad fd 45 16 d0 01 c4 db ee 60}, \\ c' &= \texttt{a6 df aa ed 45 04 d7 16 c4 c2 e0 7d} . \end{aligned} $$

1. Compute $c \oplus c'$. At which places do the two texts agree?
2. The adversary guesses that one text has the word THE at places 6 to 8. In ASCII, A to Z are $\texttt{41}$ to $\texttt{5a}$, and a space is $\texttt{20}$. What does the other text have there?
3. The text with THE begins with SEND. How does the other one begin? Guess both texts.
:::

::: exercise exr:symc-field {level=1}
Work in the field $\mathbb{F}_{256}$ of AES by hand.

1. Compute $\texttt{57} \cdot \texttt{02}$, $\texttt{57} \cdot \texttt{04}$, and so on up to $\texttt{57} \cdot \texttt{80}$, and then show $\texttt{57} \cdot \texttt{83} = \texttt{c1}$.
2. Check in the same way that $\texttt{ca}$ is the inverse of $\texttt{53}$.
:::

::: exercise exr:symc-ctr-inverse {level=1}
1. Write down $\mathrm{Dec}(k, N \,\|\, c_1 \,\|\, \cdots \,\|\, c_\ell)$ for counter mode, and check that it returns the message. Why does the receiver never need $E_k^{-1}$?
2. Bob wants only byte number 1000 of a long message, where the first byte has number 0. Which input of AES does he need for $\nu = 96$ and $t = 32$, and which byte of the output?
3. Is counter mode secure if $E_k$ is a pseudorandom function that is no permutation? Which term of @eq:symc-ctr-bound changes?
:::

::: exercise exr:symc-deterministic {level=2}
Prove @prop:symc-deterministic. Where does the proof use that $\mathrm{Dec}(k, \mathrm{Enc}(k, m)) = m$? Then give a cipher in which $\mathrm{Enc}$ makes a random choice each time, and which has no CPA security for the same reason.
:::

::: exercise exr:symc-malleable {level=2}
Prove @prop:symc-malleable. Then show that CBC mode has no CCA security either. Let the messages consist of whole blocks, without padding, and find an adversary with one decryption query and advantage $\frac12$.
:::

::: exercise exr:symc-double {level=2}
1. Prove @prop:symc-double.
2. How many pairs $(m, c)$ of double DES are needed until the expected number of wrong keys is below $2^{-10}$?
3. Describe the attack on $E_{k_3}(E_{k_2}^{-1}(E_{k_1}(m)))$ with a table of $2^\kappa$ entries. How many cipher calls does it make?
:::

::: exercise exr:symc-cbc-iv {level=2}
A sender uses CBC mode with the initial values $c_0 = 1, 2, 3, \ldots$, written as blocks, and never repeats one.

1. Give an adversary with one query, one pair and advantage $\frac12$ in the game with chosen plaintexts.
2. Another sender takes the last block of the ciphertext before as the new initial value. Does your adversary still win?
3. A third sender has a second, independent key $k'$ and takes $c_0 = E_{k'}(N)$ for a nonce $N \in \{0, 1\}^n$ that never repeats. Prove that this has CPA security, and give a bound like @eq:symc-cbc-bound.
:::

::: exercise exr:symc-ctr-repeat {level=2}
Alice has used the same key and the same nonce of counter mode for two messages of 14 bytes. Without the nonce the ciphertexts are
$$ \begin{aligned} c &= \texttt{04 c6 d7 10 c3 ee 55 f2 c8 1a 41 4c a3 85}, \\ c' &= \texttt{04 cc c4 01 c3 fb 4e f2 c8 1a 41 4c a3 88} . \end{aligned} $$

1. What does the adversary see at once, with no guess?
2. Later the first message becomes known. It is MEET AT PIER 9. Find the second one.
3. In a variant of counter mode the inputs of $E_k$ are $r, r + 1, \ldots, r + \ell - 1$ modulo $2^n$, with a new uniform block $r$ for each message. Show that among $q$ messages of $\ell$ blocks each, some input repeats with probability less than $q^2 \ell / 2^n$.
:::

::: exercise exr:symc-ctr-loss {level=2}
The second term of @eq:symc-ctr-bound is real. An adversary sends one pair. The message $m_0$ has $\ell$ blocks and is all zero, and $m_1$ consists of $\ell \le 2^t$ uniform blocks that the adversary draws. It answers 1 if two blocks of the ciphertext are equal, and 0 otherwise.

1. Show that its advantage is $\frac12 \rho$, where $\rho$ is the probability that $\ell$ uniform blocks are not all different.
2. Compute the advantage for $n = 64$ and $\ell = 2^{32}$, and bound it for $n = 128$ and $\ell = 2^{48}$.
3. Why does the attack not work against the cipher @eq:symc-prf-encryption with a uniform function?
:::

::: exercise exr:symc-small-trail {level=2}
Take the small cipher of @sec:symc-differential.

1. Compute the entry $D_S(\texttt{4}, \texttt{6})$ of its table from the list of values of $S$.
2. Start with the difference $\texttt{0b00}$. Use $D_S(\texttt{b}, \texttt{2}) = 8$, then your entry, then $D_S(\texttt{2}, \texttt{5}) = 6$, and follow the trail for three rounds. What is the difference before round 4?
3. What is the probability of this trail? Compare the number of pairs that follow it among 400 with the number for the trail of @ex:symc-trail.
:::

::: exercise exr:symc-many {level=3}
Prove @prop:symc-many. For $0 \le i \le q$ let $H_i$ be the game in which the first $i$ pairs are answered with $\mathrm{Enc}(k, m_1^j)$ and the others with $\mathrm{Enc}(k, m_0^j)$. Say what $\mathcal{B}$ does if $\mathcal{A}$ sends fewer than $q$ pairs.
:::

::: exercise exr:symc-sbox {level=3}
Prove @prop:symc-sbox in these steps.

1. Write $S(a) = L(a^{-1}) \oplus \texttt{63}$ and show that the linear map $L$ is bijective. Bytes may be read as elements of $\mathbb{F}_2[z]/(z^8 + 1)$.
2. For $a \ne 0$ and $c \ne 0$ show that $(x + a)^{-1} + x^{-1} = c$ has exactly these solutions: the roots of $x^2 + ax + a/c$, and also $0$ and $a$ if $c = a^{-1}$.
3. Show that $y^2 + y = 1$ has a solution in $\mathbb{F}_{256}$, and count the values of $y^2 + y$. Then finish the proof.
:::

::: exercise exr:symc-mixcolumns {level=3}
1. Let $A$ be a matrix of size $r$ over a field, and let every square submatrix of $A$ be invertible. Show that $\operatorname{wt}(u) + \operatorname{wt}(Au) \ge r + 1$ for each $u \ne 0$.
2. The matrix $M$ of @eq:symc-mix is a polynomial in the matrix $P$ of a cyclic shift. Compute $M^2$ and $M^4$, and deduce $\det M = 1$ and $M^{-1} = M^3$.
3. A square submatrix of $M$ has size 1, 2, 3 or 4. Show that the 69 determinants are not 0. Use part 2 for size 3, and use the cyclic shift for size 2.
4. Finish the proof of @prop:symc-mixcolumns.
:::

::: exercise exr:symc-key-leak {level=3}
Let $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$ be a cipher with CPA security, whose keys are words of $\kappa$ bits, and let the words of $\kappa$ bits be among its messages.

1. Put $\mathrm{Enc}'(k, m) = 0 \,\|\, \mathrm{Enc}(k, m)$, and let $\mathrm{Dec}'(k, 0 \,\|\, c) = \mathrm{Dec}(k, c)$ and $\mathrm{Dec}'(k, 1 \,\|\, w) = k$ for all $w$. Prove that the new cipher has CPA security, with the same advantages.
2. Give an adversary with one decryption query that finds the key, and compute its advantage in the game with chosen ciphertexts.
3. Change $\mathrm{Dec}'$ so that an adversary who only sees whether the answer is $\bot$ finds the key with $\kappa$ queries.
:::

::: exercise exr:symc-vaudenay {level=4 source=vaudenay2002}
The padding attack in the form of Vaudenay [@vaudenay2002]. Let a block have $b$ bytes, where a byte is a word of $s$ bits with $W = 2^s > b$ values. A correct padding consists of $p$ bytes with the value $p$ at the end of the block, for some $1 \le p \le b$. The adversary knows a block $c$, and $x = E_k^{-1}(c)$ has the bytes $x_1, \ldots, x_b$. The oracle says whether $x \oplus r$ ends in a correct padding.

1. Let $r$ be uniform. Show that the answer is yes with probability $W^{-1} + W^{-2} + \cdots + W^{-b}$. Show that after a yes the padding has length 1 with probability more than $1 - 1/W$.
2. The answer for $r$ was yes. The adversary changes byte 1 of $r$ and asks. Then it changes byte 2 as well and asks, and so on up to byte $b - 1$. Show how the answers give the length $p$ of the padding, and so the last $p$ bytes of $x$.
3. Let $x$ be uniform. Give a complete attack that finds $x$ with at most $b(W+1)/2 + b - 1$ queries on average. What is this for $b = 16$ and $W = 256$?
4. In another kind of padding only the last byte has the value $p$, with $1 \le p \le b$, and the bytes before it are arbitrary and are not checked. Let $b = 16$ and $W = 256$. Show that the oracle gives the last byte of $x$ and tells nothing about the other bytes.
:::

::: exercise exr:symc-wide-trail {level=4 source=daemen2002}
The wide trail design of Daemen and Rijmen [@daemen2002]. A state has $r$ rows and $C$ columns of bytes, and $r \ge 2$. A round applies a bijective S-box to each byte and moves the bytes by a fixed permutation $\pi$ of the $rC$ places. Then it multiplies each column by an invertible matrix $A$ with branch number $B$ and adds a round key. Suppose that $\pi$ takes the $r$ bytes of each column to $r$ different columns.

1. Why must $C \ge r$ hold? Show that also $\pi^{-1}$ takes the bytes of each column to different columns.
2. Prove that each trail over four rounds with a difference other than 0 has at least $B^2$ active S-boxes.
3. Let $A$ have the branch number $r + 1$. Show that there is a trail over four rounds with exactly $(r+1)^2$ active S-boxes and a positive probability. So 25 is the exact minimum for AES.
4. A designer omits the step $\pi$. Show that there is a trail with at most $4r$ active S-boxes over four rounds, and compare with AES.
:::

::: exercise exr:symc-compute {level=2 compute=true}
The functions `Toy`, `ToyInverse` and `MeetMiddle` of the package `symmetric` belong to @ex:symc-meet. Two new keys $k_1$ and $k_2$ of 16 bits have been chosen. The double cipher sends the block $\texttt{00000002}$ to $\texttt{8ab0000b}$ and the block $\texttt{00000003}$ to $\texttt{45e7076f}$. Find the 32 bits of key. How many cipher calls does your program make, and how many candidates does it have to test?
:::

::: exercise exr:symc-lean {level=2 lean=true}
Adding a pad two times gives the message back, so $\mathrm{Dec}(k, \mathrm{Enc}(k, m)) = m$ for each cipher that adds a pad. A word of $n$ bits is a function from `Fin n` to `Bool` in Lean, and `xor` is the sum of two bits. Prove the claim with `Bool.xor_assoc`, `Bool.xor_self` and `Bool.xor_false`.

```lean
example {n : ℕ} (m pad : Fin n → Bool) :
    (fun i => xor (xor (m i) (pad i)) (pad i)) = m := by
  sorry
```
:::
