---
title: Public coins
---

## Arthur and Merlin

L. Babai gave names to the two players when the coins are open [@babai1985]. King Arthur tosses coins and has polynomial time. The wizard Merlin can compute everything, and can lie. In a [[public-coin-protocol|**protocol with public coins**]] each message of Arthur consists of all the coins that he has tossed since his last message. After the last message a deterministic machine reads the input and all messages and decides in polynomial time. So Merlin knows all of Arthur's coins of the past, and none of the future.

Two orders of two messages give two classes.

::: definition def:ipsp-am (MA and AM) {lean="none: Mathlib has no classes defined by coins"}
Let $A$ be a set, $q$ a polynomial with $q(n) \geq 1$, and $D \in \mathrm{P}$. For an input $x$ of length $n$, let $r$ be uniform in $\{0, 1\}^{q(n)}$, and let $y$ run through $\{0, 1\}^{q(n)}$.

1. $A$ is in the [[merlin-arthur-class|**class MA**]] if for some $q$ and $D$: for $x \in A$ there is a $y$ with $\Pr_r[\langle x, r y \rangle \in D] \geq \frac23$, and for $x \notin A$ each $y$ has $\Pr_r[\langle x, r y \rangle \in D] \leq \frac13$.
2. $A$ is in the [[arthur-merlin-class|**class AM**]] if for some $q$ and $D$: the probability over $r$ that some $y$ has $\langle x, r y \rangle \in D$ is at least $\frac23$ for $x \in A$, and at most $\frac13$ for $x \notin A$.
:::

In $\mathrm{MA}$ Merlin writes first and Arthur then tests the message with coins. In $\mathrm{AM}$ Arthur sends the coins first, so Merlin's $y$ may depend on $r$. We say that $y$ is *good for* $r$ if $\langle x, ry \rangle \in D$. The words $r$ and $y$ may also have two different polynomial lengths: fill up the shorter one, and let $D$ ignore the added letters. If Arthur ignores his coins, we get $\mathrm{NP} \subseteq \mathrm{MA}$, and if he ignores Merlin's message, we get $\mathrm{BPP} \subseteq \mathrm{MA}$. Both classes are in $\mathrm{IP}$. For $\mathrm{AM}$ the verifier sends its coins as its question. For $\mathrm{MA}$ it asks an empty question and then tests the answer with its coins.

::: lemma lem:ipsp-votes (Small error) {lean="none: a statement about classes with coins"}
Let $s$ be a polynomial with $s(n) \geq 1$. A set in $\mathrm{MA}$ or $\mathrm{AM}$ has a protocol of the same kind with error at most $2^{-s(n)}$. For $\mathrm{MA}$ the length of $y$ does not change.
:::

::: proof
Arthur uses $t = 18 s(n)$ independent coin words $r_1, \dots, r_t$ and counts votes. In $\mathrm{MA}$ the same $y$ is tested with all $t$ words. In $\mathrm{AM}$ Merlin answers with $y_1, \dots, y_t$, and vote $i$ is "yes" if $y_i$ is good for $r_i$. The best Merlin gets "yes" exactly for those $i$ for which a good word exists, and these $t$ events are independent, because event $i$ depends only on $r_i$. In both cases the share of "yes" differs from its mean by $\frac16$ or more on the wrong side with probability at most $e^{-2t/36} = e^{-s(n)}$ by @thm:hoeffding. (Accept if the share is more than $\frac12$.)
:::

## The order of the messages

::: theorem thm:ipsp-am-pi-two (Babai) {lean="none: Mathlib has no such classes and no polynomial hierarchy"}
$\mathrm{MA} \subseteq \mathrm{AM} \subseteq \Pi_2^p$.
:::

The idea for the first inclusion: a liar gains something if he sees $r$ first, but there are only $2^{q}$ messages, and an error below $2^{-q}$ pays for all of them. For the second inclusion we use shifts of a set, as in @thm:bppr-sigma-two.

::: proof
*MA is in AM.* Let $A \in \mathrm{MA}$, and let $q = q(n)$ be the length of $y$. By @lem:ipsp-votes we may assume an error of at most $2^{-q-2}$. Now Arthur sends the coins $r$ first. For $x \in A$, the word $y$ of the old protocol is good for $r$ with probability at least $1 - 2^{-q-2} \geq \frac34$. For $x \notin A$, each fixed $y$ is good for $r$ with probability at most $2^{-q-2}$. The union bound over all $2^q$ words says that some $y$ is good for $r$ with probability at most $\frac14$.

*AM is in $\Pi_2^p$.* Let $A \in \mathrm{AM}$ with a protocol that uses $p = p(n) \geq 1$ coins. With $90p$ votes the protocol has $m = 90p^2$ coins, and its error is at most $e^{-5p} < \frac1m$, as in @thm:bppr-sigma-two. Let $S_x \subseteq \{0, 1\}^m$ be the set of those $r$ for which a good $y$ exists. We claim
$$ x \in A \iff \forall u_1, \dots, u_m \; \exists r, y_1, \dots, y_m : \; y_i \text{ is good for } r \oplus u_i \text{ for all } i \leq m , $$ {#eq:ipsp-pi-two}
where all $u_i$ and $r$ have length $m$. The part after the quantifiers is decided in polynomial time. So the claim gives $A \in \Pi_2^p$, after all blocks get the same length (@prop:phie-rules).

Let $x \in A$, and let $u_1, \dots, u_m$ be given. For a random $r$ each word $r \oplus u_i$ is uniform, so it is outside $S_x$ with probability less than $\frac1m$. By the union bound some $r$ has all $m$ words $r \oplus u_i$ in $S_x$. Take a good $y_i$ for each of them.

Let $x \notin A$. Then $S_x$ has fewer than $\frac{2^m}{m}$ elements. Choose $u_1, \dots, u_m$ at random. For a fixed $r$ all $m$ words $r \oplus u_i$ are in $S_x$ with probability less than $m^{-m}$. There are $2^m$ words $r$, and $2^m m^{-m} < 1$. So for some $u_1, \dots, u_m$ no $r$ has all its shifted words in $S_x$, and the right side of @eq:ipsp-pi-two is false.
:::

@fig:ipsp-classes shows these classes together with $\mathrm{IP}$. A change of the protocol gives completeness $1$ for $\mathrm{MA}$ (@exr:ipsp-perfect), and then $\mathrm{MA} \subseteq \Sigma_2^p$ follows too.

::: figure fig:ipsp-classes {fig=d14-ipsp-classes width=0.9}
The classes of this chapter. A line goes from a class up to a class that contains it. All these inclusions have proofs in this book.
:::

## A constant number of rounds

More messages, for example in the order AMAM, do not lead to more sets. Babai and S. Moran proved this [@babaimoran1988].

::: theorem thm:ipsp-babai-moran (Babai, Moran) {lean="none: a statement about games with coins"}
Let $k$ be a constant. If a set has a protocol with public coins and $k$ messages, with completeness $\frac23$ and soundness error $\frac13$, then it is in $\mathrm{AM}$.
:::

The idea is the exchange of MA and AM, used inside a longer game (@fig:ipsp-swap). The rest of the game after an exchange has to be played in many copies. In the middle of a game we cannot speak of an error, so we work with the mean of a score.

::: figure fig:ipsp-swap {fig=d14-ipsp-swap width=1}
One exchange. In the order AMAM the messages two and three change places. Arthur sends $l$ words in the place of one, and Merlin plays the end $l$ times. Neighbours of the same player become one message.
:::

*Games with a score.* At the end of a game a deterministic machine computes in polynomial time from $x$ and all messages a rational number between $0$ and $1$, the *score*. The *value* of the game is the mean score if Merlin plays best: go back from the end, take the mean over the words of Arthur and the maximum over the words of Merlin. A protocol is a game with the scores $0$ and $1$, and its value is the largest probability of acceptance.

::: lemma lem:ipsp-copies (Independent games) {lean="none: a statement about games with coins"}
Play $l$ games at the same time, with independent coins, and let the score be the mean of the $l$ scores. Then the value is the mean of the $l$ values. So for $l$ copies of one game it is the value of one copy.
:::

::: proof
Go back from the end. The mean score is a sum of $l$ terms, and term $j$ depends only on the messages of game $j$. The mean over independent words is taken in each term. The maximum over $(y^1, \dots, y^l)$ of a sum whose term $j$ depends only on $y^j$ is the sum of the maxima. So the sum keeps this form up to the first message.
:::

::: proof {of=thm:ipsp-babai-moran}
*One exchange.* Consider a game in which Merlin sends $y$ with $q$ letters, Arthur then sends $r$, and a rest of the game follows. Let $g(y, r) \in [0, 1]$ be the value of the rest. The value of the whole game is $v = \max_y \mathbb{E}_r \, g(y, r)$. In the new game Arthur sends independent words $r^1, \dots, r^l$, then Merlin sends one word $y$, and then they play the rest $l$ times at the same time, copy $j$ after $y$ and $r^j$. The score is the mean. By @lem:ipsp-copies the new value is
$$ v' = \mathbb{E}_{r^1, \dots, r^l} \, \max_y \, \frac1l \sum_{j=1}^{l} g(y, r^j) . $$
If Merlin uses the best $y$ of the old game, he gets the mean $v$. So $v' \geq v$. For a fixed $y$ the terms $g(y, r^j)$ are independent, are in $[0, 1]$ and have a mean of at most $v$. By @thm:hoeffding their average is above $v + \delta$ with probability at most $e^{-2 \delta^2 l}$. By the union bound over $y$, and since scores are at most $1$,
$$ v \leq v' \leq v + \delta + 2^q e^{-2 \delta^2 l} . $$ {#eq:ipsp-exchange}
If other messages come before $y$, this holds for each value of these messages, and so for the means and maxima over them.

*All exchanges.* Add empty messages such that the order is AMAM...AM with $2j$ messages, where $j$ is a constant. If $j \geq 2$, then exchange the messages $2$ and $3$. Now the messages $1$ and $2$ belong to Arthur, and $3$ and $4$ to Merlin. Join them. The new game has $2j - 2$ messages. After $j - 1$ exchanges the order is AM.

In each exchange let $q$ be the present length of message $2$, and let $\delta = \frac{1}{24j}$ and $l = 288 j^2 \, (q + \lceil \log 24j \rceil)$. Then $2 \delta^2 l \geq q + \log 24j$, so the last term in @eq:ipsp-exchange is at most $\delta$. All exchanges together raise the value by at most $(j - 1) \cdot 2\delta < \frac1{12}$. So the value of the last game is at least $\frac23$ for members, and at most $\frac13 + \frac1{12} = \frac5{12}$ for non-members.

*Length.* If all messages have at most $L$ letters, then after an exchange they have at most $(l + 1) L$ letters, and $l$ is at most linear in $L$. So after a constant number of exchanges the length is still a polynomial in $n$, and so is the time for the score.

*From scores to acceptance.* Play $80$ copies of the last game at the same time, and accept if the mean score is at least $\frac12$. The best score of copy $i$ depends only on Arthur's word for this copy. So these are $80$ independent numbers in $[0, 1]$ with the mean $v$. Here $v$ differs from $\frac12$ by at least $\frac1{12}$. By @thm:hoeffding the error is at most $e^{-160/144} = 0.329\ldots < \frac13$.
:::

The number of exchanges must be a constant here. An exchange can square the length of the messages. After $\log n$ exchanges the length could be $n^{n}$, and Arthur could not read it.

The proofs of this section relativize: put the same oracle into each machine.

::: check chk:ipsp-public-coins
1. Why does a vote among $t$ copies of an $\mathrm{AM}$ protocol work, although Merlin sees all $t$ coin words before he answers?
2. Which part of the proof of $\mathrm{MA} \subseteq \mathrm{AM}$ fails if the error is only $\frac13$?
3. In which order do Arthur and Merlin speak after the first exchange in the order MAMA?
:::
