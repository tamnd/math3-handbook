---
title: Security games and advantage
---

## Security games and advantage {#sec:secd-games}

Let the adversary choose two messages, ATTACKATDAWN and RETREATSOUTH. We encipher one of them, chosen by a fair coin, with a substitution cipher and a uniform key. The adversary sees the ciphertext and says which message it was. The first message has the letter A four times, and in the second no letter comes more than three times. A substitution keeps these numbers. So the adversary looks for a sign that comes four times, and it is right every time. A blind guess is right half of the time.

This contest fixes what the adversary may do, what it sees and when it wins.

::: definition def:secd-game (Security game)
A **security game** is a random experiment with two players who exchange messages. The challenger $\mathcal{C}$ follows fixed public rules and makes its random choices in secret. The adversary $\mathcal{A}$ is any probabilistic algorithm, or any one in a stated class. It knows the rules, and it sees the messages of $\mathcal{C}$ and nothing else. At the end the rules decide, from the choices of $\mathcal{C}$ and the output of $\mathcal{A}$, whether $\mathcal{A}$ wins.

In a guessing game $\mathcal{C}$ draws a hidden bit $b \leftarrow \{0, 1\}$ at the start, and the output of $\mathcal{A}$ is a bit $b'$. The adversary wins if $b' = b$.
:::

::: definition def:secd-advantage (Advantage)
The **advantage of an adversary** $\mathcal{A}$ in a guessing game is
$$ \mathrm{Adv}(\mathcal{A}) = \lvert \Pr[b' = b] - \tfrac12 \rvert . $$ {#eq:secd-advantage}
In a game where $\mathcal{A}$ must find a string, such as a key, the advantage is $\Pr[\mathcal{A} \text{ wins}]$. The probabilities are over all random choices of both players.
:::

An adversary that is wrong with probability $0.9$ is as dangerous as one that is right with probability $0.9$, since it can turn its answer around. The absolute value counts both the same.

::: definition def:secd-one-message (The one-message game)
Let a cipher have messages of one fixed length. The one-message game goes as follows.

1. $\mathcal{A}$ sends two messages $m_0, m_1 \in \mathcal{M}$ of its choice.
2. $\mathcal{C}$ draws $b \leftarrow \{0, 1\}$ and $k \leftarrow \mathrm{Gen}$, and sends $c = \mathrm{Enc}(k, m_b)$.
3. $\mathcal{A}$ sends a bit $b'$, and wins if $b' = b$.
:::

@fig:secd-game shows the two worlds of the game. The adversary sees one ciphertext. It cannot ask for a second one, and Chapter 3 gives it that right. The messages have the same length because a cipher does not hide the length of a message.

::: figure fig:secd-game {fig=c9-secd-game width=0.95}
The two worlds of the one-message game. The adversary sends the same two messages in both worlds, and it sees one ciphertext. In the world $b = 0$ the ciphertext holds $m_0$, and in the world $b = 1$ it holds $m_1$. The adversary has to say in which world it is.
:::

::: example ex:secd-substitution-game (Letter counts in the one-message game)
Play with the substitution cipher on words of 12 letters. The adversary of the opening paragraph sends $m_0 = \texttt{ATTACKATDAWN}$ and $m_1 = \texttt{RETREATSOUTH}$. The letter counts, sorted, are $4, 3, 1, 1, 1, 1, 1$ for $m_0$ and $3, 2, 2, 1, 1, 1, 1, 1$ for $m_1$. It answers $b' = 0$ if some letter comes four times in $c$, and $b' = 1$ otherwise. It always wins, so its advantage is $1/2$, the largest value possible.

Another adversary sends DAWN and MIST. Each word has four different letters, so under a uniform key both ciphertexts are uniform among the words of four different letters. The hidden bit is then independent of $c$, and the advantage is 0. A cipher is broken by its best adversary. One bad pair of messages is enough.
:::

Many proofs do not draw a bit. They compare what $\mathcal{A}$ does in the world $b = 0$ with what it does in the world $b = 1$. The two forms differ by a factor 2.

::: proposition prop:secd-two-forms (Guessing and two worlds)
In a guessing game let $p_0 = \Pr[b' = 1 \mid b = 0]$ and $p_1 = \Pr[b' = 1 \mid b = 1]$. Then
$$ \Pr[b' = b] - \tfrac12 = \tfrac12 (p_1 - p_0), \qquad \mathrm{Adv}(\mathcal{A}) = \tfrac12 \lvert p_1 - p_0 \rvert . $$ {#eq:secd-two-forms}
:::

The proof takes one line with the law of total probability, and it is @exr:secd-two-forms. In the example the first adversary has $p_0 = 0$ and $p_1 = 1$. The difference is 1 and the advantage is $1/2$. Other books may use the other form.

The game gives a new form of perfect secrecy, with an adversary in place of a law of messages.

::: proposition prop:secd-perfect-game (Perfect secrecy as a game)
A cipher is perfectly secret if and only if every adversary, with no bound on its time, has advantage 0 in the one-message game.
:::

::: proof
Let the cipher be perfectly secret. Fix the random choices of $\mathcal{A}$. Then $m_0$ and $m_1$ are fixed, and $b'$ is a function of $c$. By form 3 of @prop:secd-perfect-forms, $c$ has the same law in both worlds, so $p_1 = p_0$ for these choices. The average over the choices of $\mathcal{A}$ gives $p_1 = p_0$, and the advantage is 0.

Now let the cipher not be perfectly secret. By form 3 there are messages $m, m'$ and a ciphertext $c_0$ with $\Pr[\mathrm{Enc}(K, m) = c_0] \ne \Pr[\mathrm{Enc}(K, m') = c_0]$. The adversary sends $m_0 = m$ and $m_1 = m'$, and answers 1 if $c = c_0$ and 0 otherwise. Then $p_0$ and $p_1$ are these two probabilities, and $\mathrm{Adv}(\mathcal{A}) = \lvert p_1 - p_0 \rvert / 2 > 0$.
:::

This form can be weakened. @sec:secd-efficient bounds the time of $\mathcal{A}$ and allows a small advantage in place of 0. We may also give $\mathcal{A}$ more to see, such as other ciphertexts. Each later chapter chooses its own game.

::: check chk:secd-games
1. An adversary ignores $c$ and answers $b' = 1$ always. Find $p_0$, $p_1$, $\Pr[b' = b]$ and the advantage.
2. An adversary has $p_0 = 0.7$ and $p_1 = 0.3$. How often is its answer right, what is its advantage, and how does it become right with probability $0.7$?
3. Give an adversary with advantage $1/2$ against the shift cipher on words of two letters.
:::
