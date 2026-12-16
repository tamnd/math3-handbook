---
title: "Bậc thang và số tam giác"
source: content/S20-sequences-and-series/03-gauss-sum/02-gau-triangular.md
source_hash: "28bc0494"
translator: agent
reviewed_by: ""
---

Trong S8, bạn đã xây các bậc thang bằng chấm với 1, 2, 3, ... chấm ở các hàng. Số chấm của chúng là các [[triangle-number|số tam giác]] 1, 3, 6, 10, 15, và cứ thế. Ta viết $T_n$ cho số tam giác có $n$ hàng, nên $T_n = 1 + 2 + \dots + n$. Theo @prop:gau-first-n,
$$ T_n = \frac{n(n + 1)}{2}. $$
Trong mục này, ta thấy cùng công thức đó qua hình vẽ, và ta tìm thêm các tính chất của số tam giác.

## Hai bậc thang tạo thành một hình chữ nhật

@fig:gau-staircase (a) xây một bậc thang gồm $T_6$ ô vuông, với 1 ô ở cột đầu tiên và 6 ô ở cột cuối cùng. Một bản sao của bậc thang, xoay nửa vòng, khớp lên trên nó. Chúng cùng nhau lấp đầy một hình chữ nhật 6 cột và 7 hàng, nên $2T_6 = 6 \cdot 7 = 42$ và $T_6 = 21$. Đây là hình ảnh của hai hàng trong @fig:gau-rows: mỗi cột của hình chữ nhật chứa một số $k$ và số ghép cặp với nó là $7 - k$.

::: figure fig:gau-staircase {fig=s20-gau-staircase width=1}
(a) Bậc thang gồm $T_6 = 21$ ô vuông, màu đậm, và một bản sao của nó xoay ngược lại, màu nhạt, lấp đầy một hình chữ nhật gồm $6 \cdot 7 = 42$ ô vuông. (b) Các bậc thang của $T_6$, màu đậm, và của $T_5$, màu nhạt, lấp đầy một hình vuông gồm $6 \cdot 6 = 36$ ô vuông.
:::

## Hai số liền nhau tạo thành một hình vuông

Trong @fig:gau-staircase (b), bản sao thấp hơn một bậc. Bậc thang của $T_5$ khớp lên trên bậc thang của $T_6$, và chúng lấp đầy một hình vuông 6 nhân 6. Vậy hai số tam giác liền nhau có tổng là một [[square-number|số chính phương]].

::: proposition prop:gau-neighbours (Hai số tam giác liền nhau)
Với mọi số tự nhiên $n \ge 1$, $T_{n - 1} + T_n = n^2$. Ở đây $T_0 = 0$.
:::

::: proof
Theo công thức của $T_n$,
$$ T_{n - 1} + T_n = \frac{(n - 1)n}{2} + \frac{n(n + 1)}{2} = \frac{n\left((n - 1) + (n + 1)\right)}{2} = \frac{n \cdot 2n}{2} = n^2. $$
Với $n = 1$, công thức cho $T_0 = \frac{0 \cdot 1}{2} = 0$, nên mệnh đề là $0 + 1 = 1$, và điều này đúng.
:::

Chẳng hạn, $T_9 + T_{10} = 45 + 55 = 100 = 10^2$. Hiệu của hai số liền nhau còn đơn giản hơn: $T_n - T_{n - 1} = n$, vì $T_n$ có nhiều hơn $T_{n - 1}$ một hàng, và hàng đó có $n$ ô vuông.

## Tám bậc thang và một ô vuông

Đây là một tính chất lạ hơn. Lấy một số tam giác, nhân nó với 8 và cộng thêm 1. Từ $T_1, T_2, T_3, T_4 = 1, 3, 6, 10$ ta được 9, 25, 49, 81. Đó là bình phương của 3, 5, 7 và 9.

::: proposition prop:gau-eight (Tám lần một số tam giác)
Với mọi số tự nhiên $n \ge 1$, $8T_n + 1 = (2n + 1)^2$.
:::

::: proof
$8T_n + 1 = 8 \cdot \frac{n(n + 1)}{2} + 1 = 4n^2 + 4n + 1 = (2n + 1)^2$, theo [[square-of-sum|bình phương của một tổng]] trong S15.
:::

@fig:gau-pinwheel cho thấy cùng tính chất đó. Bốn hình chữ nhật $n$ nhân $n + 1$ ô vuông nằm quanh một ô vuông nhỏ ở giữa, và chúng lấp đầy một hình vuông có cạnh $2n + 1$. Mỗi hình chữ nhật là hai bậc thang, như trong @fig:gau-staircase (a). Vậy hình vuông lớn chứa 8 bậc thang và thêm 1 ô vuông.

::: figure fig:gau-pinwheel {fig=s20-gau-pinwheel width=0.6}
Tám bậc thang gồm $T_3 = 6$ ô vuông, thành bốn cặp, nằm quanh một ô vuông ở giữa. Chúng cùng nhau lấp đầy một hình vuông gồm $7 \cdot 7 = 49 = 8 \cdot 6 + 1$ ô vuông.
:::

Tính chất này cho ta một phép thử. Một số tự nhiên $m \ge 1$ là số tam giác khi và chỉ khi $8m + 1$ là bình phương của một số tự nhiên. Nếu $8m + 1 = k^2$ thì $k$ là số lẻ, và $m = T_n$ với $n = \frac{k - 1}{2}$.

::: example ex:gau-test (Có phải là số tam giác không?)
210 có phải là số tam giác không? $8 \cdot 210 + 1 = 1681 = 41^2$. Vậy có: $210 = T_{20}$, vì $\frac{41 - 1}{2} = 20$. Kiểm tra: $\frac{20 \cdot 21}{2} = 210$.

500 có phải là số tam giác không? $8 \cdot 500 + 1 = 4001$. Nhưng $63^2 = 3969$ và $64^2 = 4096$, nên 4001 nằm giữa hai số chính phương liền nhau và không phải là số chính phương. Vậy 500 không phải là số tam giác. Nó nằm giữa $T_{31} = 496$ và $T_{32} = 528$.
:::

::: check chk:gau-triangular
1. Tìm $T_{12}$ và $T_{13}$, và kiểm tra rằng $T_{12} + T_{13} = 13^2$.
2. Dùng @fig:gau-staircase (a) để giải thích vì sao $T_n$ bằng một nửa của $n(n + 1)$.
3. 300 có phải là số tam giác không? 400 thì sao?
4. $8 \cdot 36 + 1 = 289$ gắn với số tam giác nào?
:::
