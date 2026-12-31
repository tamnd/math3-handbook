---
title: Lời giải
source: content/S20-sequences-and-series/03-gauss-sum/solutions.md
source_hash: "42bf7718"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gau-story
1. Nó chỉ nói rằng cả lớp phải tính tổng của một cấp số cộng. Nó không nêu các số hay phương pháp.
2. $\frac{60 \cdot 61}{2} = 1830$.
3. Dưới dạng hiệu: $\frac{200 \cdot 201}{2} - \frac{100 \cdot 101}{2} = 20\,100 - 5050 = 15\,050$. Bằng hai hàng: có 100 số và mỗi cột có tổng $101 + 200 = 301$, nên tổng là $\frac{100 \cdot 301}{2} = 15\,050$.
4. Các số 7 và $21 - 7 = 14$.
:::

::: answer chk:gau-triangular
1. $T_{12} = 78$ và $T_{13} = 91$, và $78 + 91 = 169 = 13^2$.
2. Hai bậc thang gồm $T_n$ ô vuông lấp đầy một hình chữ nhật $n$ cột và $n + 1$ hàng, nên một bậc thang bằng một nửa của $n(n + 1)$.
3. $8 \cdot 300 + 1 = 2401 = 49^2$, nên $300 = T_{24}$. $8 \cdot 400 + 1 = 3201$ nằm giữa $56^2 = 3136$ và $57^2 = 3249$, nên 400 không phải là số tam giác.
4. $289 = 17^2$ và $\frac{17 - 1}{2} = 8$, nên $36 = T_8$.
:::

::: answer chk:gau-arith-series
1. Bước là 4 và $\frac{98 - 2}{4} = 24$, nên có 25 số hạng. Tổng là $\frac{25 \cdot 100}{2} = 1250$.
2. $S_{20} = \frac{20(14 + 19 \cdot 4)}{2} = 10 \cdot 90 = 900$.
3. $a_1 = S_1 = 7$ và $d = 2 \cdot 2 = 4$, nên $a_{10} = 7 + 9 \cdot 4 = 43$.
4. $\frac{497 - 12}{5} + 1 = 97 + 1 = 98$ số hạng.
:::

::: answer chk:gau-odd
1. $30^2 = 900$ và $30 \cdot 31 = 930$.
2. 51 là số lẻ thứ 26 và 99 là số lẻ thứ 50, nên tổng là $50^2 - 25^2 = 2500 - 625 = 1875$.
3. Tổng cộng $4.9 \cdot 25 = 122.5$ m, và $4.9 \cdot 9 = 44.1$ m trong giây thứ năm.
4. Nó có 6 ô vuông ở trên, 6 ô ở bên cạnh và 1 ô ở góc: 13 ô vuông, số lẻ thứ 7.
:::

::: answer chk:gau-backwards
1. $T_{31} = 496$ và $T_{32} = 528$, nên cần 32 số hạng.
2. $S_n = \frac{n(10 + 2(n - 1))}{2} = n(n + 4) = 192$ cho $(n - 12)(n + 16) = 0$, nên $n = 12$.
3. $n(n - 1) = 90$, nên có 10 người.
4. $n(n - 3) = 60$ cho $n^2 - 3n - 60 = 0$, với biệt thức $249$. Đây không phải là số chính phương, nên không có đa giác nào có 30 đường chéo.
:::

## Bài tập

::: solution exr:gau-whole
(a) $\frac{80 \cdot 81}{2} = 3240$. (b) $\frac{250 \cdot 251}{2} = 31\,375$. (c) 40 số hạng với tổng mỗi cột là $41 + 80 = 121$: $\frac{40 \cdot 121}{2} = 2420$.
:::

::: solution exr:gau-series
(a) $\frac{99 - 4}{5} + 1 = 20$ số hạng, tổng $\frac{20 \cdot 103}{2} = 1030$. (b) $\frac{100 - 1}{3} + 1 = 34$ số hạng, tổng $\frac{34 \cdot 101}{2} = 1717$. (c) $\frac{40 + 12}{4} + 1 = 14$ số hạng, tổng $\frac{14 \cdot 28}{2} = 196$.
:::

::: solution exr:gau-step
$S_{25} = \frac{25(12 + 24 \cdot 5)}{2} = \frac{25 \cdot 132}{2} = 1650$. $S_{15} = \frac{15(-6 + 14 \cdot (-2))}{2} = \frac{15 \cdot (-34)}{2} = -255$.
:::

::: solution exr:gau-which-triangle
$8m + 1$ là 841, 1225, 1601 và 2601. Các số chính phương là $29^2$, $35^2$ và $51^2$, nên $105 = T_{14}$, $153 = T_{17}$ và $325 = T_{25}$. 1601 nằm giữa $40^2$ và $41^2$, nên 200 không phải là số tam giác.
:::

::: solution exr:gau-odd-three
(a) 100 số lẻ: $100^2 = 10\,000$. (b) $100 \cdot 101 = 10\,100$. (c) $3(1 + 2 + \dots + 33) = 3 \cdot 561 = 1683$.
:::

::: solution exr:gau-stadium
Hàng cuối có $30 + 24 \cdot 2 = 78$ ghế. Tổng cộng có $\frac{25(30 + 78)}{2} = 1350$ ghế.
:::

::: solution exr:gau-clock
Trong 12 giờ, nó đánh $T_{12} = 78$ tiếng, nên trong một ngày nó đánh $2 \cdot 78 = 156$ tiếng.
:::

::: solution exr:gau-two-terms
Từ $a_5$ đến $a_{12}$ có 7 bước, nên $7d = 28$ và $d = 4$. Khi đó $a_1 = 17 - 4 \cdot 4 = 1$, $a_{20} = 77$ và $S_{20} = \frac{20 \cdot 78}{2} = 780$.
:::

::: solution exr:gau-from-sums
Theo @prop:gau-quadratic với $p = 5$ và $q = -2$: $a_1 = 3$, $d = 10$ và $a_n = 10n - 7$.
:::

::: solution exr:gau-constant
$a_1 = S_1 = 3$, $a_2 = S_2 - S_1 = 4$ và $a_3 = S_3 - S_2 = 6$. Các hiệu 1 và 2 khác nhau, nên dãy số không phải là cấp số cộng. @prop:gau-quadratic cần các tổng không có hệ số tự do. Ở đây $a_n = 2n$ với $n \ge 2$, nhưng $a_1 = 3$ chứ không phải 2: hằng số 1 đi vào số hạng đầu.
:::

::: solution exr:gau-pass
$S_n = \frac{n(4 + 3(n - 1))}{2} = \frac{n(3n + 1)}{2}$. Từ $3n^2 + n - 2000 = 0$, nghiệm dương là $\frac{-1 + \sqrt{24\,001}}{6} \approx 25.65$. Vậy $n = 26$: $S_{25} = 950$ và $S_{26} = 1027$.
:::

::: solution exr:gau-saving
$S_n = \frac{n(20 + 5(n - 1))}{2} = \frac{5n(n + 3)}{2}$. Từ $n^2 + 3n - 400 = 0$, nghiệm dương là $\frac{-3 + \sqrt{1609}}{2} \approx 18.6$. Vậy sau 19 tuần: $S_{18} = 945$ và $S_{19} = 1045$.
:::

::: solution exr:gau-league
Mỗi cặp trong $\frac{n(n - 1)}{2}$ cặp đội đấu hai trận, nên có $n(n - 1)$ trận: 380 trận với 20 đội. Từ $n^2 - n - 240 = 0$ ta được $(n - 16)(n + 15) = 0$, nên có 16 đội.
:::

::: solution exr:gau-largest-sum
Các số hạng là $a_n = 53 - 3n$. Chúng dương cho đến $a_{17} = 2$, và $a_{18} = -1$. Vậy $S_{17} = \frac{17(50 + 2)}{2} = 442$ là tổng lớn nhất. $S_n = \frac{n(103 - 3n)}{2}$ âm khi $3n > 103$, nên lần đầu tiên là với $n = 35$.
:::

::: solution exr:gau-middle
Với $n = 2m + 1$ số hạng, $a_1$ và $a_n$ cách $a_{m + 1}$ $m$ bước về phía dưới và phía trên, nên $a_1 + a_n = 2a_{m + 1}$. Theo @thm:gau-sum, $S_n = \frac{n \cdot 2a_{m + 1}}{2} = n a_{m + 1}$. Với 7 số hạng có số hạng ở giữa là 13, tổng là $7 \cdot 13 = 91$, như trong @fig:gau-balance.
:::

::: hint exr:gau-consecutive
Gợi ý. Với $k$ số hạng bắt đầu từ $a$, tổng là $\frac{k(2a + k - 1)}{2}$. Vậy $k(2a + k - 1) = 200$, và hai thừa số khác tính chẵn lẻ. Với 64, tích là 128, và 128 không có ước lẻ nào lớn hơn 1.
:::

::: hint exr:gau-digits
Gợi ý. Viết các số từ 0 đến 99 bằng hai chữ số, từ 00 đến 99. Ghép mỗi số với số cộng với nó được 99, chẳng hạn 27 và 72. Các chữ số của mỗi cặp có tổng 18.
:::

::: hint exr:gau-nine
Gợi ý. Chứng tỏ rằng $9T_n + 1 = T_{3n + 1}$. Với câu hỏi thứ hai, so sánh $25T_n + 3$ với $T_{5n + 2}$.
:::
