---
title: "Lời giải"
source: content/S10-integers-and-rational-numbers/07-prime-factorization/solutions.md
source_hash: "08635e7d"
translator: agent
reviewed_by: ""
---

::: answer chk:prm-primes-again
1. Các số nguyên tố thỏa mãn $p \times p \le 143$ là 2, 3, 5, 7 và 11, vì $13 \times 13 = 169$. Và $143 = 11 \times 13$, nên 143 không phải là số nguyên tố.
2. Có. Thử 2, 3, 5, 7 và 11, vì $11 \times 11 = 121$ và $13 \times 13 = 169$. Không số nào trong chúng chia hết 127.
3. Số nguyên tố tiếp theo sau 7 là 11, và $11 \times 11 = 121$ lớn hơn 100. Vậy không cần số nguyên tố nào từ 11 trở đi, theo @prop:prm-test.
4. 51, 55 và 57. (51 $= 3 \times 17$, 55 $= 5 \times 11$, 57 $= 3 \times 19$.)
:::

::: answer chk:prm-factor-trees
1. Chẳng hạn, $72 = 8 \times 9$, $8 = 2 \times 4$, $4 = 2 \times 2$, $9 = 3 \times 3$. Vậy $72 = 2^3 \times 3^2$.
2. $210 = 2 \times 3 \times 5 \times 7$ và $243 = 3^5$.
3. $8 \times 25 = 200$.
4. Số 9 ở cuối không phải là số nguyên tố. Hãy tách nó: $9 = 3 \times 3$. Vậy $90 = 2 \times 3^2 \times 5$.
:::

::: answer chk:prm-only-one-way
1. Chẳng hạn, $180 = 10 \times 18 = (2 \times 5) \times (2 \times 3 \times 3)$ và $180 = 4 \times 45 = (2 \times 2) \times (3 \times 3 \times 5)$. Cả hai đều cho $2^2 \times 3^2 \times 5$.
2. Không. Số thứ hai có số nguyên tố 7 còn số thứ nhất thì không. Theo @thm:prm-fundamental, hai số bằng nhau có cùng các số nguyên tố.
3. 14 $= 2 \times 7$ chia hết số đó, vì 2 và 7 có trong phân tích. 21 $= 3 \times 7$ thì không, vì 3 không có trong đó.
4. 16 không phải là số nguyên tố thế giới, vì $16 = 4 \times 4$. 28 cũng không, vì $28 = 4 \times 7$.
:::

::: answer chk:prm-using-the-factorization
1. 1, 2, 4, 7, 14 và 28.
2. $(4 + 1) \times (3 + 1) = 20$.
3. Có, các số mũ 6 và 2 đều chẵn. Nó là bình phương của $2^3 \times 5 = 40$, và $40 \times 40 = 1600$.
4. Các số mũ của 2 và 5 là số lẻ. Nhân với $2 \times 5 = 10$, được $2^2 \times 3^2 \times 5^2 = 900 = 30 \times 30$.
:::

::: solution exr:prm-test-list
57 $= 3 \times 19$, 87 $= 3 \times 29$ và 119 $= 7 \times 17$ là hợp số. 59, 89 và 131 là số nguyên tố: không số nguyên tố nào đến 7 chia hết 59 hay 89, và không số nguyên tố nào đến 11 chia hết 131.
:::

::: solution exr:prm-which-primes
1. 2, 3, 5 và 7, vì $7 \times 7 = 49$ và $11 \times 11 = 121$.
2. 2, 3, 5, 7 và 11, vì $11 \times 11 = 121$ và $13 \times 13 = 169$.
3. 2, 3, 5, 7, 11, 13, 17 và 19, vì $19 \times 19 = 361$ và $23 \times 23 = 529$.
:::

::: solution exr:prm-trees
1. $48 = 6 \times 8 = (2 \times 3) \times (2 \times 2 \times 2) = 2^4 \times 3$.
2. $75 = 3 \times 25 = 3 \times 5^2$.
3. $98 = 2 \times 49 = 2 \times 7^2$.
:::

::: solution exr:prm-ladder
1. $252 \div 2 = 126$, $126 \div 2 = 63$, $63 \div 3 = 21$, $21 \div 3 = 7$. Vậy $252 = 2^2 \times 3^2 \times 7$.
2. $990 \div 2 = 495$, $495 \div 3 = 165$, $165 \div 3 = 55$, $55 \div 5 = 11$. Vậy $990 = 2 \times 3^2 \times 5 \times 11$.
:::

::: solution exr:prm-back
1. 60.
2. 54.
3. 315.
4. 400.
:::

::: solution exr:prm-powers
1. $2^2 \times 3^3 \times 5$.
2. $5^3 \times 7^2$.
:::

::: solution exr:prm-sieve
Các bội của 2, 3, 5, 7, 11 và 13. Số nguyên tố tiếp theo là 17, và $17 \times 17 = 289$ lớn hơn 200. Một hợp số đến 200 có một ước nguyên tố $p$ với $p \times p \le 200$, theo chứng minh của @prop:prm-test, nên nó đã bị gạch bỏ rồi.
:::

::: solution exr:prm-two-trees
$120 = 10 \times 12 = (2 \times 5) \times (2 \times 2 \times 3)$ và $120 = 2 \times 60 = 2 \times (2 \times 30) = 2 \times 2 \times (2 \times 15) = 2 \times 2 \times 2 \times 3 \times 5$. Cả hai cây đều kết thúc với 2, 2, 2, 3 và 5, nên $120 = 2^3 \times 3 \times 5$.
:::

::: solution exr:prm-divides
$8 = 2^3$, $25 = 5^2$, $12 = 2^2 \times 3$ và $50 = 2 \times 5^2$ chia hết $n$. $9 = 3^2$ thì không, vì $n$ chỉ có một số 3. $16 = 2^4$ thì không, vì $n$ chỉ có ba số 2.
:::

::: solution exr:prm-count
1. $5 + 1 = 6$.
2. $3 \times 3 = 9$.
3. $2 \times 2 \times 2 \times 2 = 16$.
4. $100 = 2^2 \times 5^2$, nên $3 \times 3 = 9$.
:::

::: solution exr:prm-squares
1. Là số chính phương: $m = 2^2 \times 3 = 12$.
2. Không phải số chính phương: các số mũ là số lẻ.
3. $196 = 2^2 \times 7^2$ là số chính phương: $m = 2 \times 7 = 14$.
4. $252 = 2^2 \times 3^2 \times 7$ không phải là số chính phương: số mũ của 7 là 1.
:::

::: solution exr:prm-make-square
1. $12 = 2^2 \times 3$: nhân với 3, được $36$.
2. $45 = 3^2 \times 5$: nhân với 5, được $225$.
3. $360 = 2^3 \times 3^2 \times 5$: nhân với $2 \times 5 = 10$, được $3600 = 60 \times 60$.
:::

::: solution exr:prm-chairs
$96 = 2^5 \times 3$ có $6 \times 2 = 12$ ước. Bỏ đi 1 hàng và 96 hàng, vì mỗi trường hợp đó vi phạm một điều kiện. Vậy có 10 số hàng có thể xếp: 2, 3, 4, 6, 8, 12, 16, 24, 32 và 48.
:::

::: solution exr:prm-world
1. $22 = 3 \times 7 + 1$ và $55 = 3 \times 18 + 1$.
2. Các số của thế giới lớn hơn 1 và nhỏ hơn 55 là 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37, 40, 43, 46, 49 và 52. Không có hai số nào trong chúng có tích bằng 4, 10, 22 hay 55. Chẳng hạn, các ước lớn hơn 1 của 55 chỉ là 5, 11 và 55, mà 5 và 11 không ở trong thế giới.
3. $220 = 10 \times 22 = 4 \times 55$, và 220 ở trong thế giới, vì $220 = 3 \times 73 + 1$.
:::

::: solution exr:prm-six
Chỉ có $6k + 1$ và $6k + 5$. Các số $6k$, $6k + 2$ và $6k + 4$ là số chẵn, nên chúng là 2 hoặc là hợp số. Số $6k + 3 = 3 \times (2k + 1)$ là một bội của 3, nên nó là 3 hoặc là hợp số.
:::

::: solution exr:prm-errors
1. $51 = 3 \times 17$, nên 51 là hợp số.
2. 9 không phải là số nguyên tố. Phân tích ra thừa số nguyên tố là $2^2 \times 3^2$.
3. Các số mũ là 3 và 1, nên số ước là $(3 + 1) \times (1 + 1) = 8$.
4. Một số nguyên tố phải lớn hơn 1. Số 1 chỉ có một ước, nên nó không phải là số nguyên tố.
:::

::: solution exr:prm-odd-divisors
$360 = 2^3 \times 3^2 \times 5$. Một ước lẻ không có số 2, nên nó chia hết $3^2 \times 5 = 45$. Các ước lẻ là 1, 3, 5, 9, 15 và 45.
:::

::: hint exr:prm-endless
Ở câu 1, mỗi số nguyên tố 2, 3, 5 và 7 chia hết tích, nên nó để lại số dư 1 khi chia tích cộng 1. Ở câu 2, hãy dùng @prop:prm-prime-divisor.
:::

::: solution exr:prm-endless
1. $2 \times 3 \times 5 \times 7 + 1 = 211$. Mỗi số 2, 3, 5 và 7 chia hết 210, nên mỗi số để lại số dư 1 khi chia 211.
2. Nhân tất cả các số nguyên tố của danh sách rồi cộng 1. Gọi kết quả là $N$. Như ở câu 1, không số nguyên tố nào của danh sách chia hết $N$. Nhưng $N$ lớn hơn 1, nên nó có một ước nguyên tố, theo @prop:prm-prime-divisor. Số nguyên tố đó không có trong danh sách.
3. Không. Lập luận không nói rằng $N$ là số nguyên tố. Nó nói rằng $N$ có một ước nguyên tố không có trong danh sách. Ở đây các số nguyên tố 59 và 509 không có trong danh sách 2, 3, 5, 7, 11, 13.
:::

::: hint exr:prm-twelve
Viết 12 thành tích của các số lớn hơn 1 theo mọi cách: 12, $6 \times 2$, $4 \times 3$ và $3 \times 2 \times 2$. Mỗi cách cho một dạng của phân tích, chẳng hạn $p^2 \times q \times r$.
:::

::: solution exr:prm-twelve
Theo @prop:prm-count, các số mũ cộng 1 phải có tích bằng 12. Các cách là 12, $6 \times 2$, $4 \times 3$ và $3 \times 2 \times 2$. Vậy số đó có một trong các dạng $p^{11}$, $p^5 \times q$, $p^3 \times q^2$ hoặc $p^2 \times q \times r$. Số nhỏ nhất của mỗi dạng đặt các số mũ lớn nhất lên các số nguyên tố nhỏ nhất: $2^{11} = 2048$, $2^5 \times 3 = 96$, $2^3 \times 3^2 = 72$ và $2^2 \times 3 \times 5 = 60$. Số nhỏ nhất trong các số này là 60. Mọi số có 12 ước đều có một trong các dạng này, nên không có số nào nhỏ hơn 60 có 12 ước.
:::

::: hint exr:prm-odd-count
Khi nào $(a + 1) \times (b + 1) \times \dots$ là số lẻ? Với các cặp: khi nào một ước là bạn cặp của chính nó?
:::

::: solution exr:prm-odd-count
Các số chính phương, và chỉ các số chính phương. Lý do thứ nhất: số các ước là tích của các số $a + 1$, mỗi số ứng với một số mũ $a$. Tích này là số lẻ khi và chỉ khi mọi thừa số $a + 1$ đều lẻ, tức là khi mọi số mũ đều chẵn. Theo @prop:prm-square, điều này có nghĩa là số đó là số chính phương. Lý do thứ hai: các ước của $n$ đi theo từng cặp $d$ và $n \div d$. Mỗi cặp có hai ước khác nhau, trừ khi $d \times d = n$. Vậy số các ước là số lẻ khi và chỉ khi $n$ là số chính phương. Số 1 có một ước, và nó cũng là số chính phương.
:::
