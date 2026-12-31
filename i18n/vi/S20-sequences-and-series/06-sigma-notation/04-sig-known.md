---
title: "Những tổng bạn đã biết"
source: content/S20-sequences-and-series/06-sigma-notation/04-sig-known.md
source_hash: "9edf1d21"
translator: agent
reviewed_by: ""
---

Chương 3, Chương 5 và cuốn S18 đã tìm ra công thức cho một vài tổng. Với ký hiệu $\sum$, chúng trở thành những dòng ngắn, và với các quy tắc của @sec:sig-rules, chúng cho ta thêm rất nhiều tổng khác.

## Một bảng ngắn

| tổng | giá trị | ở đâu |
|---|---|---|
| $\displaystyle\sum_{k=1}^{n} 1$ | $n$ | @prop:sig-constant |
| $\displaystyle\sum_{k=1}^{n} k$ | $\dfrac{n(n + 1)}{2}$ | @prop:gau-first-n |
| $\displaystyle\sum_{k=1}^{n} (2k - 1)$ | $n^2$ | @prop:gau-odd |
| $\displaystyle\sum_{k=0}^{n-1} r^k$, $r \ne 1$ | $\dfrac{r^n - 1}{r - 1}$ | @prop:cmpd-sum |

Dòng cuối là tổng các lũy thừa của S18. Chương 5 gọi một tổng như vậy là [[geometric-sum|tổng của cấp số nhân]] (@thm:gsm-sum) và dùng nó cho tiết kiệm và các khoản vay. Với $r = 2$, nó cho $\sum_{k=0}^{n-1} 2^k = 2^n - 1$, tổng gấp đôi của @prop:dbl-sum. Hãy chú ý chỉ số bắt đầu từ đâu. Tổng $\sum_{k=0}^{n-1} r^k$ có $n$ số hạng $1, r, \dots, r^{n-1}$. Tổng $\sum_{k=1}^{n} r^k$ có $n$ số hạng $r, r^2, \dots, r^n$, và nó bằng $r$ nhân với tổng thứ nhất.

## Số hạng bậc nhất

Mỗi số hạng của một [[arithmetic-sequence|cấp số cộng]] là $a_k = a_1 + (k - 1)d$. Vậy các quy tắc cho ta cách chứng minh thứ ba của @thm:gau-sum:
$$ \sum_{k=1}^{n} \left(a_1 + (k - 1)d\right) = n a_1 + d \sum_{k=1}^{n} (k - 1) = n a_1 + d \cdot \frac{(n - 1)n}{2}. $$
Ở đây $\sum_{k=1}^{n} (k - 1) = \sum_{j=0}^{n-1} j$ nhờ một phép dịch chuyển, và số hạng $j = 0$ không thêm gì vào tổng. Với các quy tắc, ta không cần nhớ công thức tổng của cấp số cộng. Ta tách số hạng thành một phần hằng số và một phần chứa $k$, như trong @fig:sig-linear.

::: figure fig:sig-linear {fig=s20-sig-linear width=0.65}
Các số hạng $3k + 2$ với $k = 1$ đến 5 biểu diễn bằng các cột. Mỗi cột có một phần đế nhạt cao 2 và một phần đậm cao $3k$. Các phần đế tạo thành một hình chữ nhật bằng $5 \cdot 2 = 10$, và các phần đậm tạo thành ba cầu thang, mỗi cầu thang bằng $1 + 2 + 3 + 4 + 5 = 15$. Tổng cộng là $10 + 45 = 55$.
:::

::: example ex:sig-arith-again (Các hàng ghế)
Một hội trường có 25 hàng ghế. Hàng $k$ có $14 + 2k$ ghế. Tổng số ghế là
$$ \sum_{k=1}^{25} (14 + 2k) = 25 \cdot 14 + 2 \cdot \frac{25 \cdot 26}{2} = 350 + 650 = 1000. $$
:::

## Số hạng hỗn hợp

Một số hạng có thể trộn lẫn các loại trong bảng. Hãy tách nó thành từng phần, và dùng một dòng của bảng cho mỗi phần.

::: example ex:sig-mixed (Lũy thừa và số tự nhiên)
Tính $\sum_{k=1}^{10} \left(2^k + 4k\right)$. Theo @prop:sig-add, tổng này bằng
$$ \sum_{k=1}^{10} 2^k + 4\sum_{k=1}^{10} k. $$
Tổng thứ nhất là $2 + 4 + \dots + 1024 = 2\sum_{k=0}^{9} 2^k = 2(2^{10} - 1) = 2046$. Phần thứ hai là $4 \cdot 55 = 220$. Tổng cộng là 2266.
:::

## Các tổng có đáp số bậc hai

Ở Chương 3, @prop:gau-quadratic đã chỉ ra rằng các tổng của một cấp số cộng tuân theo một quy tắc $S_n = pn^2 + qn$. Các quy tắc cho ta cùng kết quả đó chỉ trong một dòng. Nếu $a_k = ck + e$ thì
$$ \sum_{k=1}^{n} (ck + e) = c \cdot \frac{n(n + 1)}{2} + en = \frac{c}{2} n^2 + \left(\frac{c}{2} + e\right) n. $$

::: example ex:sig-find-n (Bao nhiêu số hạng?)
Với $n$ nào thì $\sum_{k=1}^{n} (2k + 3) = 165$? Theo các quy tắc, tổng bằng $n(n + 1) + 3n = n^2 + 4n$. Vậy $n^2 + 4n - 165 = 0$, phân tích được thành $(n - 11)(n + 15) = 0$. Chỉ có $n = 11$ là số tự nhiên lớn hơn hoặc bằng 1. Kiểm tra: các số hạng $5, 7, \dots, 25$ có tổng $\frac{11(5 + 25)}{2} = 165$.

Với tổng 160, phương trình là $n^2 + 4n - 160 = 0$, với các nghiệm $-2 \pm \sqrt{164}$. Chúng không phải là số tự nhiên, nên không có $n$ nào cho tổng 160. Các tổng nhảy từ 140 khi $n = 10$ lên 165 khi $n = 11$.
:::

Bảng chưa có dòng nào cho $\sum k^2$ hay $\sum k^3$. Chương 9 sẽ tìm các tổng này. Khi đó các quy tắc cho ta tổng của mọi đa thức theo $k$ có bậc không quá 3.

::: check chk:sig-known
1. Tính $\sum_{k=1}^{40} (5k - 2)$.
2. Tính $\sum_{k=0}^{7} 3^k$.
3. Tính $\sum_{k=1}^{6} \left(2^{k-1} - k\right)$.
4. Với $n$ nào thì $\sum_{k=1}^{n} (2k + 3) = 96$?
:::
