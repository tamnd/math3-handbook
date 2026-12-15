---
title: A zero on top
---

Lan's book has 403 pages. She has read 168 of them. How many pages does she still have to read? We find $403 - 168$.

Look at the ones first. There are 3 ones, and you must take 8. So you must break a ten. But 403 has 0 tens. There is no ten to break.

So go one more place to the left. Build 403 with blocks, as in @fig:col-zero-blocks (a). Break a hundred into ten tens, as in (b). Now there are 3 hundreds, 10 tens and 3 ones. Now there is a ten to break. Break it into ten ones, as in (c). Now there are 3 hundreds, 9 tens and 13 ones. That is still 403.

::: figure fig:col-zero-blocks {fig=s2-col-zero-blocks width=0.9}
403 before you take 168 away. (a) 4 flats, no rods and 3 small cubes. (b) A flat is now ten rods (white). (c) A rod is now ten small cubes (white): 3 flats, 9 rods and 13 small cubes.
:::

Now every place has enough. Ones: $13 - 8 = 5$. Tens: $9 - 6 = 3$. Hundreds: $3 - 1 = 2$. So $403 - 168 = 235$, and Lan has 235 pages to read.

@fig:col-zero-written (a) shows the same steps in columns. The 4 is crossed out to 3. The 0 is crossed out to 9, because it became 10 tens and then gave one ten to the ones. The 3 is crossed out to 13.

::: figure fig:col-zero-written {fig=s2-col-zero-written width=0.6}
$403 - 168$ in columns. (a) Right: 3 hundreds, 9 tens and 13 ones, and the answer is 235. (b) Kim's work: she wrote 10 over the 0, and the answer 245 is wrong.
:::

::: proposition prop:col-zero-on-top (A zero on top)
If you must break a ten, but the tens digit of the top number is 0, break a hundred first. The 0 tens become 10 tens. Then break one of them: the hundreds digit goes down by one, the 0 becomes 9, and the ones get 10 more.
:::

::: proof (Why it works)
A hundred is ten tens, and a ten is ten ones (@prop:break-a-hundred). So the two swaps do not change the top number. One hundred became 9 tens and 10 ones, and $90 + 10 = 100$.
:::

::: example ex:col-five-hundred (Five hundred take away)
What is $500 - 237$? Ones: 0 is less than 7. The tens are 0 too, so break a hundred first. 500 becomes 4 hundreds, 9 tens and 10 ones. Ones: $10 - 7 = 3$. Tens: $9 - 3 = 6$. Hundreds: $4 - 2 = 2$. So $500 - 237 = 263$. Check: $263 + 237 = 500$.
:::

::: example ex:col-from-thousand (A thousand take away)
What is $1000 - 365$? You can break the thousand, the hundreds and the tens one by one. But there is a quicker way. 1000 is one more than 999. And $999 - 365$ needs no break: $9 - 5 = 4$, $9 - 6 = 3$ and $9 - 3 = 6$, so it is 634. Then add the one back: $1000 - 365 = 635$. Check: $635 + 365 = 1000$.
:::

::: pitfall pit:col-ten-not-nine (Ten tens, then nine)
Kim finds $403 - 168$, as in @fig:col-zero-written (b). She breaks a hundred and writes 10 over the 0. Then she breaks a ten and writes 13 over the 3. But she does not change the 10 to 9. So she takes $10 - 6 = 4$ in the tens, and she gets 245. The check shows the error: $245 + 168 = 413$, not 403. When a ten goes to the ones, the 10 tens become 9 tens.
:::

::: check chk:col-zero-on-top
1. Find $605 - 248$.
2. Find $700 - 456$.
3. Find $1000 - 528$ in the quick way.
:::
