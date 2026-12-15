---
title: Puzzles and their models
---

Some puzzles in probability start long arguments, and the people on both sides are sure. In most of them the two sides use different models, often without saying so. Each model gives a clear answer, and the arguments end when the model is written down. This section looks at three such puzzles. The method is the same each time: list the outcomes, give each one its probability from the story, name the event that we learn, and condition on it.

## The three doors {#sec:cp-three-doors}

A game show has three closed doors. Behind one is a car, and behind the other two are goats. You pick door 1. The host, who knows where the car is, opens one of the other doors and shows a goat, say door 3. Then the host asks: do you want to switch to door 2? The puzzle was posed in a letter to a journal of statistics in 1975 [@selvin1975]. When a popular magazine printed it in 1990, thousands of readers wrote in to say that switching cannot help, because two doors are left and each has probability $1/2$.

The answer depends on the rules of the host, so we write them down. The car is behind each door with probability $1/3$. The host always opens a door that is not yours and that hides a goat. When both other doors hide goats (the car is behind door 1), the host picks one of them with a fair coin. An outcome is a pair: the door $C$ of the car and the door $O$ that the host opens. @fig:cp-monty-hall-tree draws the tree.

::: figure fig:cp-monty-hall-tree {fig=p1-monty-hall-tree width=0.9}
The three doors as a tree, when you pick door 1. The first level is the door of the car, the second is the door that the host opens. The leaves with "host opens door 3" (in the accent colour) have probabilities $1/6$ (car behind door 1) and $1/3$ (car behind door 2). Given that the host opens door 3, the car is behind door 2 with probability $2/3$.
:::

::: example ex:cp-monty-hall (The three doors, computed)
The outcomes with $O = 3$ are $(C, O) = (1, 3)$, with probability $\frac{1}{3} \cdot \frac{1}{2} = \frac{1}{6}$, and $(2, 3)$, with probability $\frac{1}{3} \cdot 1 = \frac{1}{3}$, because the host must open door 3 when the car is behind door 2. The outcome $(3, 3)$ is impossible. So $\mathbb{P}(O = 3) = 1/6 + 1/3 = 1/2$ and
$$\mathbb{P}(C = 2 \mid O = 3) = \frac{1/3}{1/2} = \frac{2}{3}, \qquad \mathbb{P}(C = 1 \mid O = 3) = \frac{1/6}{1/2} = \frac{1}{3}.$$
Switching wins with probability $2/3$. A shorter view gives the same answer: your first pick is right with probability $1/3$, and the host's action cannot change that, because the host can always open a door with a goat. Switching wins exactly when your first pick was wrong.
:::

Now change the rules. Suppose the host does not know where the car is and opens door 2 or door 3 at random, each with probability $1/2$. This time the host could show the car. Suppose that the host opens door 3 and it shows a goat. The outcomes $(1, 3)$ and $(2, 3)$ now have probability $\frac{1}{3} \cdot \frac{1}{2} = \frac{1}{6}$ each, and $(3, 3)$ has probability $1/6$ but shows the car, so the event "door 3 shows a goat" rules it out. Given what we saw, doors 1 and 2 each hide the car with probability $1/2$. The same scene on the stage gives a different answer, because the rules that produced it are different. The readers who wrote in had this second model in mind.

## The two children {#sec:cp-two-children}

A family has two children. Write B for a boy and G for a girl. Model the children by the four orders $\mathrm{BB}, \mathrm{BG}, \mathrm{GB}, \mathrm{GG}$ (older child first), each with probability $1/4$. This is close to the real numbers, and it ignores twins.

::: example ex:cp-two-children (Three answers to one question)
1. You learn that at least one child is a boy. The event is $\{\mathrm{BB}, \mathrm{BG}, \mathrm{GB}\}$, and $\mathbb{P}(\mathrm{BB} \mid \text{at least one boy}) = (1/4)/(3/4) = 1/3$.
2. You learn that the older child is a boy. The event is $\{\mathrm{BB}, \mathrm{BG}\}$, and the answer is $(1/4)/(1/2) = 1/2$.
3. You meet one of the two children, chosen at random, and it is a boy. Now an outcome is an order together with the child you meet, eight outcomes of probability $1/8$ each. You meet a boy in four of them: both outcomes of $\mathrm{BB}$, and one outcome each of $\mathrm{BG}$ and $\mathrm{GB}$. Two of the four are in $\mathrm{BB}$, so the answer is $(2/8)/(4/8) = 1/2$.
:::

The first and the third stories both seem to say "there is a boy in the family", but they are different events in different models. In the first, someone checked both children and reported a fact about the pair. In the third, you saw one child. The way you learn a fact is part of the model.

## The prosecutor's fallacy {#sec:cp-prosecutor}

A crime has happened in a city with $1000001$ adults, and one of them is guilty. A trace from the scene matches a suspect. An expert says that a person who is not the source of the trace matches it with probability $1/100000$. The prosecutor tells the jury: "The chance that an innocent person matches is 1 in 100000, so the chance that the suspect is innocent is 1 in 100000." This is the prosecutor's fallacy [@thompson1987]. It mixes up $\mathbb{P}(\text{match} \mid \text{innocent})$ and $\mathbb{P}(\text{innocent} \mid \text{match})$, the error of the pitfall in @sec:cp-conditioning.

::: example ex:cp-prosecutor (The two conditional probabilities)
Suppose, as a model, that the suspect was found by a search of the whole city and that there is no other evidence. Then before the match each of the $1000001$ adults is guilty with the same probability. The guilty person matches. Of the $1000000$ innocent people, about $1000000/100000 = 10$ match too. So about 11 people match, and only one of them is guilty. Bayes's rule makes this exact: with $N = 1000000$ innocent people and $q = 1/100000$,
$$\mathbb{P}(\text{guilty} \mid \text{match}) = \frac{1 \cdot \frac{1}{N+1}}{1 \cdot \frac{1}{N+1} + q \cdot \frac{N}{N+1}} = \frac{1}{1 + Nq} = \frac{1}{11}.$$
So $\mathbb{P}(\text{innocent} \mid \text{match}) = 10/11$, not $1/100000$. @fig:cp-prosecutor shows the two numbers side by side.
:::

::: figure fig:cp-prosecutor {fig=p1-prosecutor width=1}
The two conditional probabilities of the trace. (a) Among the one million innocent people, only about 10 match: $\mathbb{P}(\text{match} \mid \text{innocent}) = 1/100000$. (b) Among the 11 people who match, 10 are innocent: $\mathbb{P}(\text{innocent} \mid \text{match}) = 10/11$.
:::

The model matters here too. If the suspect was found by other evidence, for example a witness, the prior is not uniform over the whole city, and the answer changes. A match is strong evidence, but its weight depends on how many other people could have matched. A court needs both numbers, and it needs to know which one it hears.

::: pitfall
A puzzle with no model has no answer. Before you compute, write down the outcomes and their probabilities, and say how the information was obtained. If two people get different answers, compare their models before you compare their arithmetic.
:::

::: check chk:cp-puzzles
1. In the three doors game with the knowing host, you pick door 2 and the host opens door 1. Find the probability that the car is behind door 3.
2. A family has two children. You learn that at least one is a girl. Find the probability that both are girls.
3. In @ex:cp-prosecutor the city has $100001$ adults instead. Find $\mathbb{P}(\text{guilty} \mid \text{match})$.
:::
