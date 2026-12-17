---
title: "Những tổng tự thu gọn"
source: content/S20-sequences-and-series/06-sigma-notation/05-sig-telescoping.md
source_hash: "d79280d8"
translator: agent
reviewed_by: ""
---

Một chiếc kính viễn vọng kiểu cũ gồm các ống lồng vào nhau. Khi bạn đẩy các ống vào, chiếc kính dài trở thành một chiếc kính ngắn. Một số tổng cũng như vậy: gần như mọi số hạng của chúng triệt tiêu nhau, và chỉ còn lại một biểu thức ngắn.

## Các hiệu triệt tiêu nhau

Hãy xem tổng này, với các số hạng được viết dưới dạng hiệu:
$$ (2^2 - 1^2) + (3^2 - 2^2) + (4^2 - 3^2) + (5^2 - 4^2). $$
$+2^2$ của ngoặc thứ nhất triệt tiêu với $-2^2$ của ngoặc thứ hai. $+3^2$ triệt tiêu với $-3^2$, và $+4^2$ triệt tiêu với $-4^2$. Chỉ còn lại $5^2 - 1^2 = 24$. Kiểm tra: các ngoặc bằng $3 + 5 + 7 + 9 = 24$.

::: definition def:sig-telescoping (Tổng thu gọn)
Một **tổng thu gọn** là một tổng có dạng
$$ \sum_{k=1}^{n} \left(b_{k+1} - b_k\right), $$
trong đó mỗi số hạng là hiệu của hai số hạng kề nhau của cùng một dãy số $(b_k)$.
:::

::: theorem thm:sig-telescope (Một tổng thu gọn thì rút gọn được)
Với mọi dãy số $(b_k)$ và mọi số tự nhiên $n \ge 1$,
$$ \sum_{k=1}^{n} \left(b_{k+1} - b_k\right) = b_{n+1} - b_1. $$
:::

::: proof
Theo @prop:sig-add, tổng bằng $\sum_{k=1}^{n} b_{k+1} - \sum_{k=1}^{n} b_k$. Dịch chuyển chỉ số của tổng thứ nhất theo @prop:sig-shift: nó bằng $\sum_{k=2}^{n+1} b_k$. Bây giờ tách số hạng cuối của tổng thứ nhất và số hạng đầu của tổng thứ hai theo @prop:sig-split:
$$ \sum_{k=2}^{n+1} b_k - \sum_{k=1}^{n} b_k = \left(\sum_{k=2}^{n} b_k + b_{n+1}\right) - \left(b_1 + \sum_{k=2}^{n} b_k\right) = b_{n+1} - b_1. $$
Với $n = 1$, hai tổng ở giữa là tổng rỗng và bằng 0, và kết quả chính là số hạng $b_2 - b_1$.
:::

@fig:sig-telescope biểu diễn định lý này bằng các bước nhảy trên một trục số. Số hạng $b_{k+1} - b_k$ là bước nhảy từ $b_k$ đến $b_{k+1}$. Một số bước nhảy sang phải và một số bước nhảy sang trái. Tất cả các bước nhảy gộp lại đưa ta từ điểm đầu $b_1$ đến điểm cuối $b_{n+1}$, nên tổng của chúng bằng $b_{n+1} - b_1$.

::: figure fig:sig-telescope {fig=s20-sig-telescope width=0.75}
Các giá trị $b_1 = 2$, $b_2 = 5$, $b_3 = 4$, $b_4 = 8$, $b_5 = 7$ trên một trục số, và các bước nhảy $b_{k+1} - b_k$ giữa chúng: $3, -1, 4, -1$. Các bước nhảy có tổng bằng 5, khoảng cách từ điểm đầu $b_1 = 2$ đến điểm cuối $b_5 = 7$.
:::

## Tìm các hiệu

Để dùng định lý, ta phải nhìn số hạng $a_k$ như một hiệu $b_{k+1} - b_k$. Thường thì một bước biến đổi đại số cho thấy điều này.

::: example ex:sig-unit-fractions (Các phân số tự thu gọn)
Tính $\sum_{k=1}^{n} \frac{1}{k(k + 1)}$. Với mọi $k \ge 1$,
$$ \frac1k - \frac{1}{k + 1} = \frac{(k + 1) - k}{k(k + 1)} = \frac{1}{k(k + 1)}. $$
Vậy số hạng là $b_k - b_{k+1}$ với $b_k = \frac1k$. Đây là số đối của dạng trong @thm:sig-telescope, nên
$$ \sum_{k=1}^{n} \frac{1}{k(k + 1)} = -\left(b_{n+1} - b_1\right) = 1 - \frac{1}{n + 1} = \frac{n}{n + 1}. $$
Với $n = 4$: $\frac12 + \frac16 + \frac{1}{12} + \frac{1}{20} = \frac{30 + 10 + 5 + 3}{60} = \frac{48}{60} = \frac45$.
:::

@fig:sig-unit biểu diễn các mảnh $\frac12, \frac16, \frac{1}{12}, \dots$ trên một đoạn thẳng có độ dài 1. $n$ mảnh đầu tiên lấp đầy đoạn thẳng đến $1 - \frac{1}{n + 1}$, và khoảng trống ở cuối là $\frac{1}{n + 1}$. Khoảng trống nhỏ dần khi $n$ tăng. Chương 10 hỏi điều gì xảy ra với tổng này khi $n$ tăng mãi không dừng.

::: figure fig:sig-unit {fig=s20-sig-unit width=0.8}
Một đoạn thẳng từ 0 đến 1. Các mảnh $\frac{1}{1 \cdot 2}, \frac{1}{2 \cdot 3}, \frac{1}{3 \cdot 4}, \dots$ nằm nối tiếp nhau. Sau 5 mảnh, điểm cuối ở $\frac56$, và khoảng trống đến 1 là $\frac16$.
:::

::: example ex:sig-again-gauss (Gauss lần thứ tư)
Với mọi $k$, $(k + 1)^2 - k^2 = 2k + 1$. Vậy theo @thm:sig-telescope với $b_k = k^2$,
$$ \sum_{k=1}^{n} (2k + 1) = (n + 1)^2 - 1 = n^2 + 2n. $$
Theo các quy tắc, vế trái bằng $2\sum_{k=1}^{n} k + n$. Vậy $2\sum_{k=1}^{n} k = n^2 + n$, và một lần nữa $\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}$. Chương 9 dùng cùng ý tưởng này với $(k + 1)^3 - k^3$ để tìm tổng các bình phương.
:::

::: example ex:sig-powers-fold (Tổng các lũy thừa bằng cách thu gọn)
Cho $r \ne 1$. Khi đó $r^{k+1} - r^k = r^k(r - 1)$. Theo @thm:sig-telescope với $b_k = r^k$ và chỉ số bắt đầu từ 0,
$$ (r - 1)\sum_{k=0}^{n-1} r^k = \sum_{k=0}^{n-1} \left(r^{k+1} - r^k\right) = r^n - 1. $$
Chia cho $r - 1$, và bạn lại được @prop:cmpd-sum. Cách chứng minh ở S18, “nhân với $r$ rồi trừ”, chính là sự triệt tiêu này.
:::

::: pitfall pit:sig-gap-two (Nhìn cả hai đầu)
Ana tính $\sum_{k=1}^{n} \left(\frac1k - \frac{1}{k + 2}\right)$ và viết $1 - \frac{1}{n + 2}$. Nhưng các số hạng triệt tiêu nhau cách nhau hai vị trí. Hãy viết chúng ra: $\left(1 - \frac13\right) + \left(\frac12 - \frac14\right) + \left(\frac13 - \frac15\right) + \dots$. Hai số hạng còn lại ở đầu, $1 + \frac12$, và hai số hạng còn lại ở cuối, $-\frac{1}{n + 1} - \frac{1}{n + 2}$. Trước khi triệt tiêu, hãy viết ra ba số hạng đầu và ba số hạng cuối.
:::

## Tổng là phép ngược của hiệu

Mọi tổng đều là một tổng thu gọn. Cho $S_n = \sum_{k=1}^{n} a_k$ là các tổng của một dãy số, với $S_0 = 0$. Ở Chương 3, ta đã thấy $a_k = S_k - S_{k-1}$. Vậy số hạng $a_k$ là hiệu của hai tổng kề nhau, và @thm:sig-telescope cho lại $S_n - S_0 = S_n$.

Điều này có một ứng dụng. Nếu ta đoán được một công thức $F(n)$ cho các tổng, ta có thể kiểm tra nó bằng các hiệu.

::: proposition prop:sig-guess (Kiểm tra một công thức tổng)
Cho $F(0) = 0$, và cho $F(k) - F(k - 1) = a_k$ với mọi $k \ge 1$. Khi đó $\sum_{k=1}^{n} a_k = F(n)$ với mọi $n \ge 1$.
:::

::: proof
Theo @thm:sig-telescope với $b_k = F(k - 1)$,
$$ \sum_{k=1}^{n} a_k = \sum_{k=1}^{n} \left(F(k) - F(k - 1)\right) = F(n) - F(0) = F(n). $$
:::

::: example ex:sig-test-guess (Kiểm tra một dự đoán)
Minh đoán rằng $\sum_{k=1}^{n} (3k^2 - 3k + 1) = n^3$. Đặt $F(n) = n^3$. Khi đó $F(0) = 0$, và
$$ F(k) - F(k - 1) = k^3 - (k^3 - 3k^2 + 3k - 1) = 3k^2 - 3k + 1. $$
Vậy dự đoán đúng với mọi $n$. Với $n = 3$: $1 + 7 + 19 = 27$.
:::

Ở Chương 1, ta đã lấy dãy hiệu của một dãy số. Ở đây ta đã cộng một dãy số để được các tổng của nó. Hai phép toán này ngược nhau, giống như phép trừ là phép ngược của phép cộng: hiệu của các tổng cho lại các số hạng, và tổng của các hiệu cho lại độ thay đổi từ đầu đến cuối.

::: check chk:sig-telescoping
1. Tính $\sum_{k=1}^{20} \left(\sqrt{k + 1} - \sqrt{k}\right)$.
2. Tính $\sum_{k=1}^{9} \frac{1}{k(k + 1)}$.
3. Viết $\frac{1}{(k + 1)(k + 2)}$ dưới dạng hiệu của hai phân số, và tính $\sum_{k=1}^{n} \frac{1}{(k + 1)(k + 2)}$.
4. Dùng @prop:sig-guess để chứng minh rằng $\sum_{k=1}^{n} 2k = n^2 + n$.
:::
