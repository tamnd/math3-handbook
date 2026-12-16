---
title: Lời giải
source: content/S20-sequences-and-series/09-squares-and-cubes/solutions.md
source_hash: "6291ba73"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sqc-squares-guess
1. $P_{11} = 385 + 121 = 506$, và $\frac{11 \cdot 12 \cdot 23}{6} = 506$.
2. $\frac{P_{12}}{T_{12}} = \frac{650}{78} = \frac{25}{3}$. Đúng, và $25 = 2 \cdot 12 + 1$.
3. $\frac{50 \cdot 51 \cdot 101}{6} = 42\,925$.
4. Có: $P_{15} = \frac{15 \cdot 16 \cdot 31}{6} = 1240$.
:::

::: answer chk:sqc-squares-proof
1. $P_{30} = \frac{30 \cdot 31 \cdot 61}{6} = 9455$.
2. $P_{30} - P_{20} = 9455 - 2870 = 6585$.
3. $B(5, 2) = 5 - (5 - 2) = 2$.
4. $3 \cdot 91 = 273$ và $13 \cdot 21 = 273$.
:::

::: answer chk:sqc-telescoping
1. $6^3 - 5^3 = 91$ và $75 + 15 + 1 = 91$.
2. Bằng cách thu gọn, $11^3 - 1 = 1330$. Bằng các quy tắc, $3 \cdot 385 + 3 \cdot 55 + 10 = 1330$.
3. $\frac{1000}{3} < 385 < \frac{1331}{3}$, tức là $333\frac13 < 385 < 443\frac23$.
4. Theo @prop:sqc-bounds, tổng nhỏ hơn $\frac{101^3}{3} < 343\,434$. Vậy $350\,000$ lớn hơn.
:::

::: answer chk:sqc-cubes
1. $T_{20}^2 = 210^2 = 44\,100$.
2. $43, 45, 47, 49, 51, 53, 55$. Tổng của chúng là $7 \cdot 49 = 343 = 7^3$.
3. $C_{10} - C_5 = 3025 - 225 = 2800$.
4. $C_n = T_n^2$ là một số chính phương với mọi $n$. $P_n$ thì không: $P_2 = 5$.
:::

::: answer chk:sqc-mixed
1. $\frac{10 \cdot 11 \cdot 12}{3} = 440$.
2. $\mathrm{Te}_{10} = 220$ và $\mathrm{Te}_9 = 165$. Hiệu là $55 = T_{10}$.
3. $385 - 2 \cdot 55 = 275$.
4. $P_9 = 285 = 165 + 120 = \mathrm{Te}_9 + \mathrm{Te}_8$.
:::

## Bài tập

::: solution exr:sqc-compute
(a) $\frac{15 \cdot 16 \cdot 31}{6} = 1240$. (b) $T_{15}^2 = 120^2 = 14\,400$. (c) $P_{30} - P_{20} = 9455 - 2870 = 6585$.
:::

::: solution exr:sqc-oranges
(a) $P_{12} = 650$. (b) Năm tầng dưới cùng là các tầng từ 8 đến 12, nên chúng chứa $P_{12} - P_7 = 650 - 140 = 510$ quả cam.
:::

::: solution exr:sqc-rules
(a) $P_{20} - T_{20} = 2870 - 210 = 2660$. (b) $(2k + 1)^2 = 4k^2 + 4k + 1$, nên tổng là $4 \cdot 385 + 4 \cdot 55 + 10 = 1770$. (c) $C_6 - 6T_6 = 441 - 126 = 315$.
:::

::: solution exr:sqc-find-n
(a) $P_{11} = \frac{11 \cdot 12 \cdot 23}{6} = 506$, nên tháp có 11 tầng. (b) $T_n^2 = 2025 = 45^2$, nên $T_n = 45$ và $n = 9$.
:::

::: solution exr:sqc-row-six
(a) Hàng 6 bắt đầu từ $36 - 6 + 1 = 31$: $31 + 33 + 35 + 37 + 39 + 41 = 216 = 6^3$. (b) Hàng 9 kết thúc ở $81 + 9 - 1 = 89$, và hàng 10 chứa các số từ 91 đến 109. Vậy 99 nằm ở hàng 10.
:::

::: solution exr:sqc-tetra-count
(a) $T_8 = 36$. (b) $\mathrm{Te}_8 = \frac{8 \cdot 9 \cdot 10}{6} = 120$. (c) $\mathrm{Te}_{10} = \frac{10 \cdot 11 \cdot 12}{6} = 220$, nên đống có 10 tầng.
:::

::: solution exr:sqc-even-squares
$\sum_{k=1}^{n} (2k)^2 = 4P_n = \frac{2n(n + 1)(2n + 1)}{3}$. Với $n = 3$: $4 + 16 + 36 = 56 = \frac{2 \cdot 3 \cdot 4 \cdot 7}{3}$.
:::

::: solution exr:sqc-odd-induction
Bước cơ sở: $1 = \frac{1 \cdot 1 \cdot 3}{3}$. Bước quy nạp: theo giả thiết quy nạp, tổng đến $(2n + 1)^2$ là
$$ \frac{n(2n - 1)(2n + 1)}{3} + (2n + 1)^2 = \frac{(2n + 1)(2n^2 + 5n + 3)}{3} = \frac{(n + 1)(2n + 1)(2n + 3)}{3}, $$
đây là công thức ứng với $n + 1$.
:::

::: solution exr:sqc-rect-pile
(a) $\sum_{k=1}^{n} k(k + 1) = \frac{n(n + 1)(n + 2)}{3}$ theo @prop:sqc-neighbours. (b) $n = 5$: $\frac{5 \cdot 6 \cdot 7}{3} = 70$.
:::

::: solution exr:sqc-chessboard
Một hình vuông cạnh $k$ có góc dưới bên trái ở $n - k + 1$ vị trí theo mỗi chiều, nên có $(n - k + 1)^2$ hình vuông như vậy. Với $k = 1, \dots, n$, các số này là $n^2, (n - 1)^2, \dots, 1^2$, nên tổng số là $P_n$. Một bàn cờ vua có $P_8 = 204$ hình vuông.
:::

::: solution exr:sqc-odd-cubes
Các lập phương chẵn là $(2k)^3 = 8k^3$. Vậy tổng là $C_{2n} - 8C_n = n^2(2n + 1)^2 - 2n^2(n + 1)^2 = n^2\left(4n^2 + 4n + 1 - 2n^2 - 4n - 2\right) = n^2(2n^2 - 1)$.
:::

::: solution exr:sqc-reverse-product
Số hạng là $k(n + 1 - k) = (n + 1)k - k^2$. Tổng là $(n + 1)T_n - P_n = \frac{n(n + 1)}{6}\left(3(n + 1) - (2n + 1)\right) = \frac{n(n + 1)(n + 2)}{6}$. Với $n = 4$: $4 + 6 + 6 + 4 = 20$.
:::

::: solution exr:sqc-cubes-fold
Phép thu gọn cho $(n + 1)^4 - 1 = 4C_n + 6P_n + 4T_n + n$. Vậy $4C_n = (n + 1)^4 - (n + 1) - n(n + 1)(2n + 1) - 2n(n + 1)$. Đặt $n + 1$ ra ngoài: biểu thức trong ngoặc là $n^3 + 3n^2 + 3n - 2n^2 - n - 2n = n^3 + n^2$. Vậy $C_n = \frac{n^2(n + 1)^2}{4} = T_n^2$.
:::

::: solution exr:sqc-cube-bounds
Tổng bằng $\frac{n^2(n + 1)^2}{4}$. Vì $n^2 < (n + 1)^2$, nó nằm giữa $\frac{n^2 \cdot n^2}{4}$ và $\frac{(n + 1)^2(n + 1)^2}{4}$.
:::

::: solution exr:sqc-three-neighbours
$k(k + 1)(k + 2) = k^3 + 3k^2 + 2k$, nên tổng là $C_n + 3P_n + 2T_n = \frac{n(n + 1)}{4}\left(n(n + 1) + 2(2n + 1) + 4\right)$. Biểu thức trong ngoặc là $n^2 + 5n + 6 = (n + 2)(n + 3)$.
:::

::: hint exr:sqc-fourth
Gợi ý. Phép thu gọn cho $(n + 1)^5 - 1 = 5\sum k^4 + 10C_n + 10P_n + 5T_n + n$. Giải để tìm $\sum k^4$ và kiểm tra kết quả với $n = 1, 2, 3$: các tổng là 1, 17, 98.
:::

::: hint exr:sqc-rectangles
Gợi ý. Một hình chữ nhật được xác định bởi hai trong $n + 1$ đường dọc và hai trong $n + 1$ đường ngang. Đếm các cặp đường dọc: với đường bên trái ở vị trí $i$, có $n - i$ cách chọn đường bên phải. Vậy có $T_n$ cặp, và $T_n^2$ hình chữ nhật.
:::

::: hint exr:sqc-spread
Gợi ý. Khai triển: $(k - m)^2 = k^2 - 2mk + m^2$. Tổng là $P_n - (n + 1)T_n + n\,m^2$. Đặt thừa số $\frac{n(n + 1)}{12}$ ra ngoài.
:::
