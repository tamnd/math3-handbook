---
title: "Tính chia hết và bất đẳng thức"
source: content/S20-sequences-and-series/08-proof-by-induction/04-dmn-divisibility.md
source_hash: "16c5c56e"
translator: agent
reviewed_by: ""
---

Quy nạp không chỉ dùng cho các tổng. Mọi mệnh đề về tất cả các số tự nhiên đều có thể là một hàng quân domino, nếu mỗi mệnh đề dẫn tới mệnh đề tiếp theo. Mục này chứng minh các sự kiện về tính chia hết và các bất đẳng thức giữa các lũy thừa.

## Tính chia hết

Ở bước quy nạp, hãy viết biểu thức ứng với $n + 1$ thành biểu thức ứng với $n$ cộng với một phần [[divisible|chia hết]] cho cùng số đó.

::: proposition prop:dmn-three (Một bội của 3)
Với mọi số tự nhiên $n \ge 1$, số $n^3 + 2n$ chia hết cho 3.
:::

::: proof
Bước cơ sở. Với $n = 1$, $n^3 + 2n = 3$, chia hết cho 3.

Bước quy nạp. Giả sử $n^3 + 2n$ chia hết cho 3 với một $n \ge 1$ nào đó. Ta phải chứng minh $(n + 1)^3 + 2(n + 1)$ chia hết cho 3. Khai triển:
$$ (n + 1)^3 + 2(n + 1) = n^3 + 3n^2 + 3n + 1 + 2n + 2 = (n^3 + 2n) + 3(n^2 + n + 1). $$
Phần thứ nhất chia hết cho 3 theo giả thiết quy nạp, và phần thứ hai bằng 3 lần một số tự nhiên. Vậy tổng chia hết cho 3.

Theo quy nạp, mệnh đề đúng với mọi $n \ge 1$.
:::

::: proposition prop:dmn-five (Các lũy thừa của 5)
Với mọi số tự nhiên $n \ge 1$, số $5^n - 1$ chia hết cho 4.
:::

::: proof
Bước cơ sở. $5^1 - 1 = 4$.

Bước quy nạp. Giả sử $5^n - 1$ chia hết cho 4 với một $n \ge 1$ nào đó. Khi đó
$$ 5^{n + 1} - 1 = 5 \cdot 5^n - 5 + 4 = 5(5^n - 1) + 4. $$
Cả hai phần đều chia hết cho 4, nên $5^{n + 1} - 1$ chia hết cho 4. Theo quy nạp, mệnh đề đúng với mọi $n \ge 1$.
:::

Một chứng minh thứ hai dùng [[geometric-sum]]: $5^n - 1 = (5 - 1)(5^{n - 1} + \dots + 5 + 1)$, và thừa số thứ nhất là 4.

## Một hàng bắt đầu muộn hơn

Một số mệnh đề sai với $n$ nhỏ và đúng từ một chỗ nào đó trở đi. Khi đó hàng quân domino bắt đầu tại một quân muộn hơn.

::: theorem thm:dmn-from-m (Quy nạp từ một giá trị bắt đầu)
Cho $m$ là một số tự nhiên, và cho $P(n)$ là một mệnh đề với mỗi số tự nhiên $n \ge m$. Nếu $P(m)$ đúng, và với mọi $n \ge m$ mệnh đề $P(n)$ kéo theo $P(n + 1)$, thì $P(n)$ đúng với mọi $n \ge m$.
:::

::: proof
Gọi $Q(k)$ là mệnh đề $P(m + k - 1)$ với $k \ge 1$. Khi đó $Q(1)$ là $P(m)$, là mệnh đề đúng. Nếu $Q(k)$ đúng thì $P(m + k - 1)$ đúng, nên $P(m + k)$ đúng, và đó là $Q(k + 1)$. Theo @thm:dmn-principle, $Q(k)$ đúng với mọi $k \ge 1$, nên $P(n)$ đúng với mọi $n \ge m$.
:::

Giá trị bắt đầu có thể là 0. Bất đẳng thức Bernoulli ở S18, $(1 + r)^n \ge 1 + nr$ với $r \ge -1$, đã được chứng minh từ $n = 0$ bằng phương pháp này (@prop:dbl-bernoulli). Hãy xem lại chứng minh đó: nó có một bước cơ sở, một giả thiết quy nạp và một bước quy nạp.

## Lũy thừa so với bình phương

Số nào lớn hơn, $2^n$ hay $n^2$? @fig:dmn-race cho thấy các giá trị đầu.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $2^n$ | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
| $n^2$ | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 |

Lũy thừa thắng tại $n = 1$, hòa tại $n = 2$, thua tại $n = 3$, hòa tại $n = 4$, rồi thắng tại mọi $n$ trong bảng. Bảng không thể cho ta biết về $n = 1000$, nhưng quy nạp từ $m = 5$ thì có thể.

::: figure fig:dmn-race {fig=s20-dmn-race width=0.55}
Các giá trị của $2^n$, biểu diễn bằng chấm, và của $n^2$, biểu diễn bằng vòng tròn, với $n = 1$ đến $8$. Từ $n = 5$ trở đi, các chấm nằm trên các vòng tròn, và khoảng cách tăng dần.
:::

::: proposition prop:dmn-race (Lũy thừa của 2 thắng bình phương)
Với mọi số tự nhiên $n \ge 5$, $2^n > n^2$.
:::

::: proof
Bước cơ sở. Với $n = 5$, $2^5 = 32 > 25 = 5^2$.

Bước quy nạp. Giả sử $2^n > n^2$ với một $n \ge 5$ nào đó. Ta phải chứng minh $2^{n + 1} > (n + 1)^2$. Theo giả thiết quy nạp, $2^{n + 1} = 2 \cdot 2^n > 2n^2$. Chỉ cần chứng minh $2n^2 \ge (n + 1)^2$, tức là $n^2 \ge 2n + 1$. Với $n \ge 5$, $n^2 = n \cdot n \ge 5n = 2n + 3n > 2n + 1$. Vậy $2^{n + 1} > 2n^2 > (n + 1)^2$.

Theo @thm:dmn-from-m, $2^n > n^2$ với mọi $n \ge 5$.
:::

Bước quy nạp đúng với $n \ge 3$, nhưng mệnh đề sai với $n = 3$ và $n = 4$. Một bước quy nạp không có bước cơ sở đúng thì không chứng minh được gì. Bước cơ sở phải được kiểm tra tại giá trị bắt đầu, và bước quy nạp phải đúng từ đó trở đi.

## Tích so với lũy thừa

Gọi $q_n = 1 \cdot 2 \cdot 3 \cdots n$ là tích của $n$ số tự nhiên đầu tiên. Các giá trị đầu là $1, 2, 6, 24, 120$. Các lũy thừa $2^n$ là $2, 4, 8, 16, 32$.

::: proposition prop:dmn-product (Tích thắng lũy thừa của 2)
Với mọi số tự nhiên $n \ge 4$, $1 \cdot 2 \cdots n > 2^n$.
:::

::: proof
Bước cơ sở. Với $n = 4$, $1 \cdot 2 \cdot 3 \cdot 4 = 24 > 16 = 2^4$.

Bước quy nạp. Giả sử $q_n > 2^n$ với một $n \ge 4$ nào đó. Khi đó $q_{n + 1} = q_n \cdot (n + 1) > 2^n (n + 1) > 2^n \cdot 2 = 2^{n + 1}$, vì $n + 1 \ge 5 > 2$.

Theo @thm:dmn-from-m, $q_n > 2^n$ với mọi $n \ge 4$.
:::

Trong bước quy nạp cho $2^n$, mỗi thừa số mới là 2. Trong bước quy nạp cho $q_n$, mỗi thừa số mới là $n + 1$, và nó tăng dần. Đó là lý do tích thắng.

::: check chk:dmn-divisibility
1. Chứng minh bằng quy nạp rằng $3^n - 1$ là số chẵn với mọi $n \ge 1$.
2. Viết $(n + 1)^3 - (n + 1)$ thành $(n^3 - n)$ cộng với một phần thứ hai. Số nào chia hết phần thứ hai?
3. Với những $n$ nào từ 1 đến 6 thì $3^n > n^3 + 1$ đúng? Một chứng minh quy nạp sẽ cần giá trị bắt đầu nào?
4. Tìm số tự nhiên $m$ nhỏ nhất sao cho $1 \cdot 2 \cdots m > 3^m$.
:::
