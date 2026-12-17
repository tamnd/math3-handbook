---
title: "Các quy tắc cho tổng"
source: content/S20-sequences-and-series/06-sigma-notation/03-sig-rules.md
source_hash: "32abade8"
translator: agent
reviewed_by: ""
---

Một tổng dài thường được tạo thành từ những tổng đơn giản hơn mà ta đã biết. Các quy tắc của mục này tách một tổng ra thành nhiều phần. Mỗi quy tắc là một tính chất của phép cộng hoặc phép nhân từ S1 đến S10, được dùng nhiều lần cùng một lúc.

## Hằng số và thừa số

::: proposition prop:sig-constant (Số hạng là hằng số)
Với mọi số $c$ và mọi số tự nhiên $n \ge 1$,
$$ \sum_{k=1}^{n} c = nc. $$
:::

::: proof
Theo @prop:sig-count, tổng có $n$ số hạng, và mỗi số hạng bằng $c$. Một tổng gồm $n$ số hạng đều bằng $c$ thì bằng $n \cdot c$.
:::

::: proposition prop:sig-factor (Thừa số chung)
Với mọi số $c$,
$$ \sum_{k=m}^{n} c\,a_k = c \sum_{k=m}^{n} a_k. $$
:::

::: proof
Vế trái là $c a_m + c a_{m+1} + \dots + c a_n$. Theo tính chất phân phối, biểu thức này bằng $c(a_m + a_{m+1} + \dots + a_n)$, chính là vế phải.
:::

Vậy một thừa số không phụ thuộc vào chỉ số có thể được đưa ra ngoài tổng. Chẳng hạn, $\sum_{k=1}^{10} 5k = 5 \sum_{k=1}^{10} k = 5 \cdot 55 = 275$. Một thừa số có chứa chỉ số thì không thể đưa ra ngoài: $\sum_{k=1}^{3} k \cdot k$ bằng $1 + 4 + 9 = 14$, nhưng $3 \sum_{k=1}^{3} k = 18$.

## Tổng của hai tổng

::: proposition prop:sig-add (Tổng của hai tổng)
$$ \sum_{k=m}^{n} \left(a_k + b_k\right) = \sum_{k=m}^{n} a_k + \sum_{k=m}^{n} b_k. $$
Điều tương tự cũng đúng khi thay $+$ bằng $-$ ở cả hai vế.
:::

::: proof
Vế trái là $(a_m + b_m) + (a_{m+1} + b_{m+1}) + \dots + (a_n + b_n)$. Phép cộng không phụ thuộc vào thứ tự hay vào dấu ngoặc. Vậy ta có thể cộng tất cả các $a_k$ trước, rồi tất cả các $b_k$, rồi cộng hai kết quả lại. Với dấu $-$, dùng $a_k - b_k = a_k + (-1)b_k$ và @prop:sig-factor.
:::

@fig:sig-add biểu diễn quy tắc này bằng các cột. Mỗi cột có một phần đậm $a_k$ và một phần nhạt $b_k$ ở trên. Ta có thể đếm toàn bộ diện tích theo từng cột, hoặc đếm tất cả các phần đậm rồi tất cả các phần nhạt.

::: figure fig:sig-add {fig=s20-sig-add width=0.65}
Năm cột. Cột $k$ có một phần đậm $a_k = k$ và một phần nhạt $b_k = 2$ ở trên. Tổng diện tích là $\sum_{k=1}^{5} (k + 2) = 25$. Các phần đậm cho $\sum_{k=1}^{5} k = 15$, và các phần nhạt cho $\sum_{k=1}^{5} 2 = 10$.
:::

Gộp ba quy tắc lại, ta nói tổng có tính tuyến tính: với các số $c$ và $d$,
$$ \sum_{k=m}^{n} \left(c\,a_k + d\,b_k\right) = c\sum_{k=m}^{n} a_k + d\sum_{k=m}^{n} b_k. $$

::: example ex:sig-linear (Dùng các quy tắc)
Tính $\sum_{k=1}^{20} (3k + 2)$. Theo các quy tắc,
$$ \sum_{k=1}^{20} (3k + 2) = 3 \sum_{k=1}^{20} k + \sum_{k=1}^{20} 2 = 3 \cdot \frac{20 \cdot 21}{2} + 20 \cdot 2 = 630 + 40 = 670. $$
Kiểm tra bằng @thm:gau-sum: các số hạng đi từ 5 đến 62, nên tổng bằng $\frac{20(5 + 62)}{2} = 670$.
:::

## Tách khoảng

::: proposition prop:sig-split (Tách khoảng)
Với các số tự nhiên $m \le p < n$,
$$ \sum_{k=m}^{n} a_k = \sum_{k=m}^{p} a_k + \sum_{k=p+1}^{n} a_k. $$
:::

::: proof
Vế trái là $a_m + \dots + a_p + a_{p+1} + \dots + a_n$. Đặt dấu ngoặc quanh các số hạng đến $a_p$ và quanh các số hạng từ $a_{p+1}$ trở đi. Ngoặc thứ nhất là tổng thứ nhất ở vế phải và ngoặc thứ hai là tổng thứ hai.
:::

Quy tắc này có ích nhất khi dùng theo chiều ngược lại. Một tổng không bắt đầu từ 1 là hiệu của hai tổng bắt đầu từ 1:
$$ \sum_{k=p+1}^{n} a_k = \sum_{k=1}^{n} a_k - \sum_{k=1}^{p} a_k. $$
Lưu ý rằng tổng thứ hai dừng ở $p$, trước điểm bắt đầu $p + 1$ một đơn vị. @fig:sig-split biểu diễn điều này với $\sum_{k=5}^{12} k$.

::: figure fig:sig-split {fig=s20-sig-split width=0.65}
Một cầu thang với các bậc $1, 2, \dots, 12$. Các bậc nhạt từ 1 đến 4 tạo thành $\sum_{k=1}^{4} k = 10$, và các bậc đậm từ 5 đến 12 tạo thành $\sum_{k=5}^{12} k$. Cả cầu thang là $\sum_{k=1}^{12} k = 78$, nên phần đậm bằng $78 - 10 = 68$.
:::

::: example ex:sig-middle-range (Từ 10 đến 50)
$$ \sum_{k=10}^{50} k = \sum_{k=1}^{50} k - \sum_{k=1}^{9} k = \frac{50 \cdot 51}{2} - \frac{9 \cdot 10}{2} = 1275 - 45 = 1230. $$
Một đáp số sai là $1275 - 55 = 1220$, vì nó bỏ luôn cả số hạng 10. Có $50 - 10 + 1 = 41$ số hạng, và số trung bình cộng của chúng là $\frac{10 + 50}{2} = 30$, nên tổng bằng $41 \cdot 30 = 1230$.
:::

## Điều mà các quy tắc không nói

Các quy tắc nói về tổng và thừa số là hằng số. Không có quy tắc nào cho tích của các số hạng, cho bình phương của một tổng hay cho một thương.

::: pitfall pit:sig-product (Tổng của các tích không phải là tích của các tổng)
Sara viết $\sum_{k=1}^{3} k^2 = \left(\sum_{k=1}^{3} k\right)^2$. Vế trái bằng $1 + 4 + 9 = 14$, nhưng vế phải bằng $6^2 = 36$. Tương tự, $\sum a_k b_k$ không bằng $\left(\sum a_k\right)\left(\sum b_k\right)$, và $\sum \frac{1}{a_k}$ không bằng $\frac{1}{\sum a_k}$. Chỉ cần một [[counterexample|phản ví dụ]] là đủ để chỉ ra rằng một quy tắc sai.
:::

@fig:sig-product chỉ ra lý do. Nhân khai triển $(a_1 + a_2 + a_3)(b_1 + b_2 + b_3)$. Mỗi $a_i$ gặp mỗi $b_j$, nên tích có 9 số hạng, mỗi số hạng ứng với một ô của một lưới 3 nhân 3. Tổng $a_1 b_1 + a_2 b_2 + a_3 b_3$ chỉ có 3 ô trên đường chéo. Thiếu 6 ô còn lại.

::: figure fig:sig-product {fig=s20-sig-product width=0.6}
Tích $(a_1 + a_2 + a_3)(b_1 + b_2 + b_3)$ biểu diễn bằng một lưới 9 ô. Ô ở hàng $i$ và cột $j$ là $a_i b_j$. Các ô đậm trên đường chéo tạo thành $\sum_{k=1}^{3} a_k b_k$, chỉ 3 trong 9 ô.
:::

::: check chk:sig-rules
1. Tính $\sum_{k=1}^{30} (2k - 1)$ bằng các quy tắc.
2. Tính $\sum_{k=21}^{40} k$.
3. Biết rằng $\sum_{k=1}^{10} a_k = 12$ và $\sum_{k=1}^{10} b_k = 5$. Tìm $\sum_{k=1}^{10} (4a_k - b_k + 1)$.
4. $\sum_{k=1}^{4} (k + 1)^2$ có bằng $\sum_{k=1}^{4} k^2 + \sum_{k=1}^{4} 1$ không? Tính cả hai vế.
:::
