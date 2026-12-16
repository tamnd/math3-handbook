---
title: "Tổng của một cấp số cộng"
source: content/S20-sequences-and-series/03-gauss-sum/03-gau-arith-series.md
source_hash: "e0f76264"
translator: agent
reviewed_by: ""
---

Lớp của Büttner phải tính tổng của một cấp số cộng, và các số không nhất thiết là từ 1 đến 100. Trong mục này, ta cộng các [[sequence-term|số hạng]] của một [[arithmetic-sequence|cấp số cộng]] bất kỳ. Mẹo hai hàng lại dùng được.

## Các tổng của một dãy số

::: definition def:gau-first-terms (Tổng $n$ số hạng đầu)
Cho $a_1, a_2, a_3, \dots$ là một [[number-sequence|dãy số]]. **Tổng n số hạng đầu** là
$$ S_n = a_1 + a_2 + \dots + a_n. $$
Vậy $S_1 = a_1$, $S_2 = a_1 + a_2$, $S_3 = a_1 + a_2 + a_3$, và cứ thế. Các tổng tạo thành một dãy số mới $S_1, S_2, S_3, \dots$. Bạn lấy lại được mỗi số hạng từ hai tổng: $S_n$ có số hạng $a_n$ còn $S_{n - 1}$ thì không, nên $a_n = S_n - S_{n - 1}$ với $n \ge 2$.
:::

Với dãy số $1, 2, 3, \dots$, các tổng là các số tam giác 1, 3, 6, 10, ... của @sec:gau-triangular.

::: definition def:gau-arith-series (Tổng của cấp số cộng)
**Tổng của cấp số cộng** là tổng các số hạng của một cấp số cộng, chẳng hạn $3 + 5 + 7 + \dots + 13$. Trong chương này, tổng có một số hạng cuối. Chương 10 hỏi một tổng không có số hạng cuối nghĩa là gì.
:::

## Hai công thức

@fig:gau-bars biểu diễn dãy số $3, 5, 7, 9, 11, 13$ bằng các cột. Một bản sao, lật ngược, khớp lên trên. Khi đó mỗi cột có chiều cao $3 + 13 = 16$, vì các cột tăng 2 còn bản sao giảm 2. Vậy hai bộ cột lấp đầy một hình chữ nhật gồm $6 \cdot 16 = 96$ ô vuông, và tổng là $\frac{96}{2} = 48$.

::: figure fig:gau-bars {fig=s20-gau-bars width=0.85}
Các cột của $3, 5, 7, 9, 11, 13$, màu đậm, và một bản sao lật ngược, màu nhạt. Mỗi cột trong 6 cột có chiều cao $3 + 13 = 16$, nên $2S_6 = 6 \cdot 16$ và $S_6 = 48$.
:::

::: theorem thm:gau-sum (Tổng của cấp số cộng)
Cho $a_1, a_2, \dots$ là một cấp số cộng với bước $d$. Với mọi số tự nhiên $n \ge 1$,
$$ S_n = \frac{n(a_1 + a_n)}{2} = \frac{n\left(2a_1 + (n - 1)d\right)}{2}. $$
:::

::: proof
Các số hạng là $a_k = a_1 + (k - 1)d$. Viết tổng theo chiều xuôi và chiều ngược:
$$ S_n = a_1 + a_2 + \dots + a_n, \qquad S_n = a_n + a_{n - 1} + \dots + a_1. $$
Ở cột $k$ có $a_k$ và $a_{n + 1 - k}$, và
$$ a_k + a_{n + 1 - k} = a_1 + (k - 1)d + a_1 + (n - k)d = 2a_1 + (n - 1)d = a_1 + a_n. $$
Vậy mỗi cột trong $n$ cột có tổng $a_1 + a_n$, và $2S_n = n(a_1 + a_n)$. Để được dạng thứ hai, thay $a_n = a_1 + (n - 1)d$ vào dạng thứ nhất.
:::

Dùng dạng thứ nhất khi bạn biết số hạng đầu và số hạng cuối, và dạng thứ hai khi bạn biết số hạng đầu và bước. Với $a_1 = 1$ và $d = 1$, cả hai dạng đều cho $\frac{n(n + 1)}{2}$, công thức của @prop:gau-first-n.

Có một chứng minh thứ hai, dùng @prop:gau-first-n. Mỗi số hạng bằng $a_1$ cộng với một số bước có độ lớn $d$:
$$ S_n = n a_1 + d\left(0 + 1 + 2 + \dots + (n - 1)\right) = n a_1 + d \cdot \frac{(n - 1)n}{2}. $$
Đây lại là dạng thứ hai.

## Trung bình cộng của các số hạng

Chia công thức thứ nhất cho $n$: [[mean|số trung bình cộng]] của $n$ số hạng là $\frac{S_n}{n} = \frac{a_1 + a_n}{2}$. Vậy trung bình cộng của tất cả các số hạng bằng trung bình cộng của số hạng đầu và số hạng cuối. @fig:gau-balance cho thấy vì sao. Các số hạng đứng thành từng cặp cách đều phía trên và phía dưới số trung bình cộng, nên các khoảng cách triệt tiêu nhau. Nói bằng lời, tổng bằng số số hạng nhân với trung bình cộng của số hạng đầu và số hạng cuối.

::: figure fig:gau-balance {fig=s20-gau-balance width=0.85}
Các số hạng của $4, 7, 10, 13, 16, 19, 22$ biểu diễn bằng các chấm. Đường nét đứt nằm ở số trung bình cộng $\frac{4 + 22}{2} = 13$. Số hạng đầu và số hạng cuối cách nó 9, số hạng thứ hai và số hạng kề cuối cách nó 6, và cứ thế. Tổng là $7 \cdot 13 = 91$.
:::

::: example ex:gau-seats (Ghế trong nhà hát)
Một nhà hát có 30 hàng. Hàng 1 có 20 ghế, và mỗi hàng có nhiều hơn hàng ngay phía trước nó 2 ghế. Có tất cả bao nhiêu ghế?

Các hàng tạo thành một cấp số cộng với $a_1 = 20$ và $d = 2$. Hàng cuối có $a_{30} = 20 + 29 \cdot 2 = 78$ ghế. Vậy nhà hát có $\frac{30(20 + 78)}{2} = 15 \cdot 98 = 1470$ ghế.
:::

## Đếm số số hạng trước

Mỗi công thức cần số số hạng $n$. Hãy đếm nó cẩn thận. Ở Chương 2, bạn đã thấy rằng từ $a_1$ đến $a_n$ dãy số đi $n - 1$ bước. Vậy $n = \frac{a_n - a_1}{d} + 1$.

::: example ex:gau-count (Tổng $5 + 8 + 11 + \dots + 95$)
Bước là 3. Từ 5 đến 95, dãy số tăng 90, tức là $\frac{90}{3} = 30$ bước. Vậy nó có $30 + 1 = 31$ số hạng, và tổng là $\frac{31(5 + 95)}{2} = 1550$.

Tương tự, các bội có hai chữ số của 7 là $14, 21, \dots, 98$. Chúng đi $\frac{98 - 14}{7} = 12$ bước, nên có 13 số, và tổng của chúng là $\frac{13(14 + 98)}{2} = 728$.
:::

::: pitfall pit:gau-steps (Bước không phải là số hạng)
Ana viết: “Từ 5 đến 95 với bước 3 có $\frac{95 - 5}{3} = 30$ số hạng, nên tổng là $\frac{30 \cdot 100}{2} = 1500$.” Bạn ấy đã đếm các bước, không phải các số hạng. Một hàng rào có 30 khoảng thì có 31 cột. Hãy thử quy tắc với một trường hợp ngắn: từ 5 đến 11 với bước 3 có 3 số hạng 5, 8, 11, nhưng chỉ có 2 bước.
:::

## Các tổng tuân theo một quy tắc bậc hai

Khai triển dạng thứ hai của @thm:gau-sum:
$$ S_n = \frac{d}{2} n^2 + \left(a_1 - \frac{d}{2}\right) n. $$
Vậy $S_n = pn^2 + qn$ với các số cố định $p$ và $q$. Quy tắc này là bậc hai theo $n$, không có hệ số tự do. Điều ngược lại cũng đúng.

::: proposition prop:gau-quadratic (Các tổng có quy tắc bậc hai)
Cho $p$ và $q$ là các số. Nếu các tổng của một dãy số là $S_n = pn^2 + qn$ với mọi $n \ge 1$, thì dãy số là cấp số cộng, với $a_1 = p + q$ và bước $d = 2p$.
:::

::: proof
Trước hết, $a_1 = S_1 = p + q$. Với $n \ge 2$,
$$ a_n = S_n - S_{n - 1} = pn^2 + qn - p(n - 1)^2 - q(n - 1) = 2pn - p + q. $$
Công thức này cũng cho $a_1 = p + q$ khi $n = 1$. Khi đó $a_{n + 1} - a_n = 2p(n + 1) - 2pn = 2p$ với mọi $n$, nên dãy số là cấp số cộng với bước $2p$.
:::

Chẳng hạn, nếu $S_n = 3n^2 + n$ thì $a_1 = 4$, $d = 6$, và dãy số là $4, 10, 16, \dots$. Kiểm tra: $S_2 = 3 \cdot 4 + 2 = 14 = 4 + 10$.

::: example ex:gau-largest (Khi nào tổng lớn nhất?)
Dãy số $19, 17, 15, \dots$ có $a_1 = 19$ và $d = -2$. Các tổng của nó là
$$ S_n = \frac{n\left(38 - 2(n - 1)\right)}{2} = n(20 - n) = 20n - n^2. $$
Các số hạng dương cho đến $a_{10} = 1$, và âm từ $a_{11} = -1$ trở đi. Vậy các tổng tăng đến $S_{10}$ rồi giảm. Tổng lớn nhất là $S_{10} = 10 \cdot 10 = 100$. Vì $S_{20} = 0$, 20 số hạng triệt tiêu nhau theo từng cặp, như $19 + (-19)$. @fig:gau-parabola biểu diễn các tổng bằng các chấm trên một parabol.
:::

::: figure fig:gau-parabola {fig=s20-gau-parabola width=0.85}
Các tổng $S_n = 20n - n^2$ của dãy số $19, 17, 15, \dots$ với $n = 1$ đến 21. Các chấm nằm trên parabol $y = 20x - x^2$. Chúng tăng đến tổng lớn nhất $S_{10} = 100$, giảm về $S_{20} = 0$ và xuống dưới 0.
:::

::: check chk:gau-arith-series
1. Tìm $2 + 6 + 10 + \dots + 98$.
2. Một cấp số cộng có $a_1 = 7$ và $d = 4$. Tìm $S_{20}$.
3. Các tổng của một dãy số là $S_n = 2n^2 + 5n$. Tìm $a_1$, $d$ và $a_{10}$.
4. Dãy số $12, 17, 22, \dots, 497$ có bao nhiêu số hạng?
:::
