---
title: Carry a hundred
---

In the morning, 254 people visit the zoo. In the afternoon, 172 more people come. How many people visit the zoo that day? We find $254 + 172$.

Build both numbers with blocks and put them together. You get 3 flats, 12 rods and 6 small cubes, as in @fig:carry-hundred-steps (a). Look at the ones first: $4 + 2 = 6$. That is 9 or less, so there is nothing to carry. Now look at the tens: $5 + 7 = 12$. That is more than 9.

::: figure fig:carry-hundred-steps {fig=s2-carry-hundred-steps width=1}
$254 + 172$ with blocks. (a) Together: 3 flats, 12 rods and 6 small cubes. The dashed line goes round ten rods. (b) The ten rods are now one flat (white): 4 flats, 2 rods and 6 small cubes.
:::

So swap ten rods for one flat, as in @fig:carry-hundred-steps (b). Ten tens are a hundred, so the amount stays the same. Now there are 4 flats, 2 rods and 6 small cubes. So $254 + 172 = 426$, and 426 people visit the zoo.

@fig:carry-hundred-written shows the same steps in columns. The ones need no carry. The tens make 12 tens. Write 2 in the tens place, and write a small 1 over the hundreds: that is the carried hundred. Then the hundreds: $1 + 2 + 1 = 4$.

::: figure fig:carry-hundred-written {fig=s2-carry-hundred-written width=0.3}
$254 + 172$ in columns. The small 1 over the hundreds is the carried hundred.
:::

::: proposition prop:carry-next-place (Carry to the next place)
If a place adds up to 10 or more, make ten of them into one of the next place to the left. Ten ones make a ten, and ten tens make a hundred. Write what is left in the place, and add the carried 1 to the next place.
:::

::: proof (Why it works)
A hundred is ten tens, as a ten is ten ones (@prop:break-a-hundred). So the swap does not change the sum. A place gets at most $9 + 9 = 18$, and 1 more if a 1 was carried into it. That is at most 19. So one carry from each place is always enough, and what is left is one digit.
:::

::: example ex:carry-two-carries (Two carries)
What is $257 + 175$? Ones: $7 + 5 = 12$. Write 2, and carry 1 to the tens. Tens: $1 + 5 + 7 = 13$. Write 3, and carry 1 to the hundreds. Hundreds: $1 + 2 + 1 = 4$. So $257 + 175 = 432$. In Chapter 5 you will find $432 - 175 = 257$ (@ex:brk-two-breaks). The two answers fit together: the carries of the sum are the breaks of the difference, the other way round.
:::

::: example ex:carry-tens-only (A carry in the tens only)
What is $381 + 145$? Ones: $1 + 5 = 6$, no carry. Tens: $8 + 4 = 12$. Write 2, and carry 1. Hundreds: $1 + 3 + 1 = 5$. So $381 + 145 = 526$.
:::

::: pitfall pit:carry-each-place (Look at each place)
Kim finds $254 + 172$. The ones need no carry, so she thinks that the tens need none too. She writes $5 + 7 = 12$ as a 2, forgets the carried hundred and gets 326. Each place needs its own look. A carry can come in any place: in the ones, in the tens, in both, or in none. Check the answer with a sum in your head: 254 is more than 250, and 172 is more than 150, so the sum is more than 400.
:::

::: check chk:carry-hundred
1. Find $163 + 254$.
2. Find $348 + 276$. How many carries do you need?
3. A school has 186 girls and 207 boys. How many children are in the school?
:::
