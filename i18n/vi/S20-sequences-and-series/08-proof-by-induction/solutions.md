---
title: Lời giải
source: content/S20-sequences-and-series/08-proof-by-induction/solutions.md
source_hash: "dce3e795"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dmn-patterns
1. $p(10) = 151$ và $p(11) = 173$. Cả hai đều là số nguyên tố.
2. $p(41) = 41^2 + 41 + 41 = 41(41 + 2) = 41 \cdot 43$.
3. $3, 5, 17, 257$.
4. Với $n = 11$, $11^2 - 11 + 11 = 121 = 11^2$, không phải là số nguyên tố.
:::

::: answer chk:dmn-principle
1. $P(1)$ đúng, và $P(n)$ kéo theo $P(n + 1)$ với mọi $n \ge 1$.
2. $P(1)$: $2 = 1 \cdot 2$. $P(n)$: $2 + 4 + \dots + 2n = n(n + 1)$. $P(n + 1)$: $2 + 4 + \dots + 2n + 2(n + 1) = (n + 1)(n + 2)$.
3. Bước cơ sở là $2 = 2$. Ở bước quy nạp, vế trái của $P(n + 1)$ bằng $n(n + 1) + 2(n + 1) = (n + 1)(n + 2)$ theo giả thiết quy nạp.
4. Các quân từ 1 đến 500 đổ. Quân 501 và các quân sau nó vẫn đứng.
:::

::: answer chk:dmn-sums
1. Bước cơ sở: $2 = 2^2 - 2$. Bước quy nạp: $2 + \dots + 2^n + 2^{n + 1} = 2^{n + 1} - 2 + 2^{n + 1} = 2^{n + 2} - 2$.
2. $(n + 1)(n + 2)$.
3. $\frac12 + \frac16 + \frac1{12} = \frac34$, và $\frac{3}{3 + 1} = \frac34$.
4. $M_1, \dots, M_5 = 1, 3, 7, 15, 31$, và $2^5 - 1 = 31$.
:::

::: answer chk:dmn-divisibility
1. Bước cơ sở: $3 - 1 = 2$. Bước quy nạp: $3^{n + 1} - 1 = 3(3^n - 1) + 2$, tổng của hai số chẵn.
2. $(n + 1)^3 - (n + 1) = (n^3 - n) + 3n(n + 1)$. Phần thứ hai chia hết cho 3, và cũng chia hết cho 6, vì $n(n + 1)$ là số chẵn.
3. Bất đẳng thức đúng với $n = 1, 4, 5, 6$ và sai với $n = 2, 3$ ($9 = 9$ và $27 < 28$). Một chứng minh sẽ bắt đầu tại $m = 4$.
4. $m = 7$: $1 \cdot 2 \cdots 6 = 720 < 729 = 3^6$, nhưng $1 \cdot 2 \cdots 7 = 5040 > 2187 = 3^7$.
:::

::: answer chk:dmn-pitfalls
1. Nếu $n = n + 1$, cộng 1 vào cả hai vế: $n + 1 = n + 2$, đó là $P(n + 1)$. Nhưng $P(1)$ nói rằng $1 = 2$, nên không có bước cơ sở.
2. Với $n \ge 2$, khi nhóm gồm $n + 1 \ge 3$ con ngựa có một con ngựa ở giữa.
3. $84 = 4 \cdot 21$, $4 = 2 \cdot 2$, $21 = 3 \cdot 7$, nên $84 = 2 \cdot 2 \cdot 3 \cdot 7$.
4. $\varphi^3 = \varphi^2 + \varphi = 2\varphi + 1$ và $\varphi^4 = 2\varphi^2 + \varphi = 3\varphi + 2$.
:::

## Bài tập

::: solution exr:dmn-write
(a) $P(1)$: $1 = 1 \cdot 1$. $P(n + 1)$: $1 + 5 + \dots + (4n - 3) + (4n + 1) = (n + 1)(2n + 1)$. (b) $P(1)$: 6 chia hết cho 6. $P(n + 1)$: $7^{n + 1} - 1$ chia hết cho 6. (c) $P(1)$: $3 \ge 3$. $P(n + 1)$: $3^{n + 1} \ge 2n + 3$.
:::

::: solution exr:dmn-three-step
Bước cơ sở: $1 = \frac{1 \cdot 2}{2}$. Bước quy nạp: $\frac{n(3n - 1)}{2} + (3n + 1) = \frac{3n^2 + 5n + 2}{2} = \frac{(n + 1)(3n + 2)}{2}$, đó là công thức ứng với $n + 1$.
:::

::: solution exr:dmn-product
$2 \cdot \frac32 \cdot \frac43 = 4$. Phỏng đoán: tích của $n$ thừa số là $n + 1$. Bước cơ sở: $1 + 1 = 2$. Bước quy nạp: $(n + 1)\left(1 + \frac1{n + 1}\right) = (n + 1) + 1 = n + 2$.
:::

::: solution exr:dmn-find-error
Bạn ấy bắt đầu từ $P(n + 1)$, điều mà bạn ấy phải chứng minh, và đi đến $P(n)$. Điều này chứng minh “$P(n + 1)$ kéo theo $P(n)$”, theo hướng sai. Bước quy nạp đúng: $2 + \dots + 2n + 2(n + 1) = n(n + 1) + 2(n + 1) = (n + 1)(n + 2)$ theo giả thiết quy nạp.
:::

::: solution exr:dmn-neighbours
Bước cơ sở: $2 = \frac{1 \cdot 2 \cdot 3}{3}$. Bước quy nạp: $\frac{n(n + 1)(n + 2)}{3} + (n + 1)(n + 2) = \frac{(n + 1)(n + 2)(n + 3)}{3}$.
:::

::: solution exr:dmn-guess-thirds
$S_1 = \frac14$, $S_2 = \frac27$, $S_3 = \frac3{10}$. Phỏng đoán $S_n = \frac{n}{3n + 1}$. Bước quy nạp: $\frac{n}{3n + 1} + \frac1{(3n + 1)(3n + 4)} = \frac{3n^2 + 4n + 1}{(3n + 1)(3n + 4)} = \frac{(3n + 1)(n + 1)}{(3n + 1)(3n + 4)} = \frac{n + 1}{3n + 4}$.
:::

::: solution exr:dmn-six
Bước cơ sở: $1 + 5 = 6$. Bước quy nạp: $(n + 1)^3 + 5(n + 1) = (n^3 + 5n) + 3n(n + 1) + 6$. Vì $n(n + 1)$ là số chẵn nên $3n(n + 1)$ chia hết cho 6, và hai phần còn lại cũng vậy.
:::

::: solution exr:dmn-cubes
$2^9 = 512 < 729 = 9^3$ và $2^{10} = 1024 > 1000 = 10^3$. Bước quy nạp với $n \ge 10$: $2^{n + 1} > 2n^3 > \left(\frac{n + 1}{n}\right)^3 n^3 = (n + 1)^3$, vì $\left(\frac{n + 1}{n}\right)^3 \le 1.1^3 = 1.331 < 2$.
:::

::: solution exr:dmn-recursive
$a_2 = 4$, $a_3 = 10$, $a_4 = 28$, nên $a_n = 3^{n - 1} + 1$. Bước cơ sở: $3^0 + 1 = 2$. Bước quy nạp: $a_{n + 1} = 3(3^{n - 1} + 1) - 2 = 3^n + 1$.
:::

::: solution exr:dmn-fib-bound
Các bước cơ sở: $F_1 = 1 < 2$ và $F_2 = 1 < 4$. Bước quy nạp: nếu $F_n < 2^n$ và $F_{n + 1} < 2^{n + 1}$ thì $F_{n + 2} = F_{n + 1} + F_n < 2^{n + 1} + 2^n < 2^{n + 1} + 2^{n + 1} = 2^{n + 2}$.
:::

::: solution exr:dmn-lines
Một đường thẳng tạo ra $2 = 1 + 1$ miền. Đường thẳng mới thứ $n + 1$ cắt $n$ đường thẳng cũ tại $n$ điểm khác nhau, các điểm này chia nó thành $n + 1$ đoạn. Mỗi đoạn chia một miền cũ thành hai, nên có $n + 1$ miền mới: $1 + \frac{n(n + 1)}{2} + (n + 1) = 1 + \frac{(n + 1)(n + 2)}{2}$.
:::

::: solution exr:dmn-coins
$8 = 3 + 5$, $9 = 3 + 3 + 3$ và $10 = 5 + 5$. Với $n + 1 \ge 11$, số tiền $n - 2$ ít nhất là 8, nên trả được theo giả thiết. Thêm một đồng xu 3.
:::

::: hint exr:dmn-binary
Gợi ý. Bước cơ sở: $1 = 2^0$. Bước quy nạp: gọi $2^k$ là lũy thừa lớn nhất của 2 với $2^k \le n + 1$. Nếu $n + 1 = 2^k$ thì ta đã xong. Nếu không, thì $n + 1 - 2^k$ nằm giữa 1 và $n$, và nó nhỏ hơn $2^k$, nên các lũy thừa của 2 trong nó đều khác $2^k$.
:::

::: hint exr:dmn-fib-add
Gợi ý. Với $m = 3$, $n = 4$: $F_7 = 13 = 1 \cdot 3 + 2 \cdot 5$. Các bước cơ sở: $n = 1$ cho $F_{m + 1} = F_{m - 1} + F_m$, và $n = 2$ cho $F_{m + 2} = F_{m - 1} + 2F_m = F_{m + 1} + F_m$. Bước quy nạp: cộng các mệnh đề ứng với $n$ và $n + 1$.
:::

::: hint exr:dmn-all-equal
Gợi ý. Thử $n = 1$, $a = 2$ và $b = 1$. Khi đó $b - 1 = 0$, không phải là một số tự nhiên $\ge 1$, nên không áp dụng được $P(1)$.
:::

::: hint exr:dmn-squares-bound
Gợi ý. Từ “$< 2$”, bước quy nạp chỉ cho được “$< 2 + \frac1{(n + 1)^2}$”. Với mệnh đề mạnh hơn, hãy chứng minh $2 - \frac1n + \frac1{(n + 1)^2} \le 2 - \frac1{n + 1}$, bất đẳng thức này quy về $n^2 + 2n \le (n + 1)^2$.
:::
