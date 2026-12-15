---
title: Share the hundreds, the tens and the ones
---

In S3 you shared a few counters among a few children, one counter at a time. You also learned the division facts, such as $36 \div 6 = 6$. But 936 counters would take a long time to share one by one. Base ten blocks are faster: we share a hundred at a time, then a ten at a time, then a one at a time.

## Share from the biggest place

Kim shares 936 among 6 trays. She starts with the biggest place, the hundreds. @fig:s4-ldiv-share shows the three steps.

- *Hundreds.* There are 9 hundreds. Each of the 6 trays gets 1 hundred, and 3 hundreds remain. In numbers: $9 \div 6 = 1 \text{ r } 3$.
- *Change and share the tens.* The 3 hundreds that remain are 30 tens. With the 3 tens of 936 there are 33 tens. Each tray gets 5 tens, and 3 tens remain: $33 \div 6 = 5 \text{ r } 3$.
- *Change and share the ones.* The 3 tens that remain are 30 ones. With the 6 ones of 936 there are 36 ones. Each tray gets 6 ones, and none remain: $36 \div 6 = 6$.

Each tray holds 1 hundred, 5 tens and 6 ones. So $936 \div 6 = 156$.

::: figure fig:s4-ldiv-share {fig=s4-ldiv-share width=1}
936 shared among 6 trays, one place at a time. The 3 hundreds that remain become 30 tens, and the 3 tens that remain become 30 ones.
:::

Each step used one fact from the tables: $6 \times 1 = 6$, $6 \times 5 = 30$ and $6 \times 6 = 36$. You do not need a table of 6 that goes up to 936.

::: proposition prop:ldiv-share (Share from the biggest place)
To divide a big number by a one-digit number, share the biggest place first. Change what remains in one place for ten times as many of the next place, and share them together with the digit of that place. The share of each tray is the answer of the division, and what remains after the ones is the remainder.
:::

::: proof (Why it works)
Each change keeps the amount the same: 1 hundred is 10 tens, and 1 ten is 10 ones. So we lose no block and add no block, as you see in @fig:s4-ldiv-share. At each step every tray gets the same number of blocks. In the end all the trays hold the same amount, and what remains is too small to give one more to each tray.
:::

::: example ex:ldiv-168 (Too few hundreds)
Share 168 among 7 trays. There is 1 hundred, and 1 hundred is too few for 7 trays. So change it for 10 tens. With the 6 tens there are 16 tens, as in @fig:s4-ldiv-168 (a). Each tray gets 2 tens, because $7 \times 2 = 14$, and 2 tens remain. These are 20 ones, and with the 8 ones there are 28 ones. Each tray gets 4 ones, because $7 \times 4 = 28$. So $168 \div 7 = 24$.
:::

::: figure fig:s4-ldiv-168 {fig=s4-ldiv-168 width=1}
$168 \div 7$ with blocks. (a) Kim changes the 1 hundred for 10 tens, so there are 16 tens. (b) Each of the 7 trays gets 2 tens and 4 ones.
:::

::: example ex:ldiv-757 (Some remain at the end)
Share 757 among 4 trays. The 7 hundreds give 1 hundred to each tray, and 3 hundreds remain. They are 30 tens, and with the 5 tens there are 35 tens. Each tray gets 8 tens, because $4 \times 8 = 32$, and 3 tens remain. They are 30 ones, and with the 7 ones there are 37 ones. Each tray gets 9 ones, because $4 \times 9 = 36$, and 1 one remains. So $757 \div 4 = 189 \text{ r } 1$.
:::

::: pitfall pit:ldiv-keep-the-rest (Change what remains)
Ben shares 936 among 6. He gives 1 hundred to each tray. Then he puts the 3 hundreds that remain on one side, and he shares only the 3 tens of 936. But 3 tens are too few for 6 trays, and his answer is far too small. Nothing makes the 3 hundreds disappear: change them for tens, and share them with the other tens.
:::

::: check chk:ldiv-share
1. Share 484 among 4 with blocks. What does each tray get?
2. Share 375 among 3. Say what you change at each step.
3. Kim shares 512 among 4. After the hundreds, 1 hundred remains. What does she do with it? Find the share of each tray.
:::
