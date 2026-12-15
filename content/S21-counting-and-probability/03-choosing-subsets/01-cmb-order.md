---
title: "Does the order matter?"
---

In the clubs at the start of the chapter, both results are three people of the club. The difference is the order. A committee $\{A, B, C\}$ is the same committee as $\{C, A, B\}$. But "president $A$, secretary $B$, treasurer $C$" is not the same result as "president $C$, secretary $A$, treasurer $B$".

## The test

Before you count, apply this test.

1. Write down one of the objects that you count.
2. Write a second object with the same members in a different order.
3. Ask: are these the same object, or two different objects?

If they are two different objects, the order matters, and you count lists, as in Chapter 2. If they are the same object, the order does not matter, and you count sets. This chapter counts the sets.

::: example ex:cmb-test (Six counts)
Apply the test to each count.

| Count | Two objects with the same members | Same object? | Order matters? |
| --- | --- | --- | --- |
| hands of 5 cards | the same 5 cards, picked up in another order | yes | no |
| codes of 4 digits | 1234 and 4321 | no | yes |
| pizzas with 3 toppings | ham, olives, mushrooms and mushrooms, ham, olives | yes | no |
| medals in a race of 8 | gold to Ana, silver to Bo, and the other way round | no | yes |
| teams of 5 from 12 players | the same 5 players, named in another order | yes | no |
| words of 4 letters | STOP and POTS | no | yes |
:::

The test asks about the objects, not about the way you pick them. You may pick the cards of a hand one after the other, but the hand is the same set of cards at the end.

::: example ex:cmb-pairs (Handshakes)
Six people meet, and each person shakes hands with each other person once. How many handshakes are there?

Apply the test. The handshake of Ana with Bo is the same handshake as the handshake of Bo with Ana. So the order does not matter. Count the lists first: the first person has 6 options, and the second person 5. This gives $6 \cdot 5 = 30$ lists. Each handshake appears twice in them, so there are $\frac{30}{2} = 15$ handshakes.
:::

::: pitfall pit:cmb-lock (A "combination lock")
A lock with a code of 3 numbers is often called a "combination lock". But the code 4, 17, 25 does not open the lock if you enter 25, 17, 4. The order matters, so the codes are lists, not combinations in the sense of this chapter. Apply the test to the objects, and do not trust the name.
:::

::: check chk:cmb-order
Apply the test. Does the order matter?

1. A class chooses 4 students to clean the room.
2. A class chooses a captain and a vice captain.
3. A student answers 3 of the 5 questions of a test.
4. A family sets the order of 3 visits to friends.
:::
