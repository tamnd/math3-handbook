---
title: "Hai chứng minh cho tổng các bình phương"
source: content/S20-sequences-and-series/09-squares-and-cubes/02-sqc-squares-proof.md
source_hash: "7123d0fd"
translator: agent
reviewed_by: ""
---

Một đống quả bóng có đáy hình vuông có một tên gọi riêng. Người bán hoa quả xếp nó bằng cam, và các pháo đài xưa xếp nó bằng đạn đại bác.

::: definition def:sqc-pyramidal (Số hình chóp vuông)
Với một số tự nhiên $n \ge 1$, **số hình chóp vuông** thứ $n$ là
$$ P_n = 1^2 + 2^2 + \dots + n^2 = \sum_{k=1}^{n} k^2. $$
Nó là số quả bóng trong một tháp có $n$ tầng, trong đó tầng thứ $k$ tính từ trên xuống là một hình vuông $k$ nhân $k$ quả bóng.
:::

@fig:sqc-layers cho thấy các tầng của một tháp có 4 tầng.

::: figure fig:sqc-layers {fig=s20-sqc-layers width=0.6}
Bốn tầng của một tháp có 4 tầng, nhìn từ trên xuống. Chúng chứa 1, 4, 9 và 16 quả bóng, nên tháp chứa $P_4 = 30$ quả bóng.
:::

Các số hình chóp vuông đầu tiên là 1, 5, 14, 30, 55, 91. Mỗi số là tổng các [[square-number|số chính phương]] đến một chỗ nào đó, cũng như các số tam giác là tổng các số tự nhiên.

## Một chứng minh bằng quy nạp

::: theorem thm:sqc-squares (Tổng của n số chính phương đầu tiên)
Với mọi số tự nhiên $n \ge 1$,
$$ 1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}. $$
:::

::: proof
Ta dùng [[mathematical-induction|chứng minh quy nạp]], như trong @thm:dmn-principle. Gọi $P(n)$ là mệnh đề của định lý.

[[induction-base|Bước cơ sở]]. Với $n = 1$, vế trái là $1^2 = 1$, và vế phải là $\frac{1 \cdot 2 \cdot 3}{6} = 1$.

[[induction-step|Bước quy nạp]]. Cho $n \ge 1$, và giả sử rằng $1^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$. Đây là [[induction-assumption|giả thiết quy nạp]]. Ta phải chứng minh rằng $1^2 + \dots + n^2 + (n + 1)^2 = \frac{(n + 1)(n + 2)(2n + 3)}{6}$. Theo giả thiết quy nạp, vế trái bằng
$$ \frac{n(n + 1)(2n + 1)}{6} + (n + 1)^2 = \frac{(n + 1)\left(n(2n + 1) + 6(n + 1)\right)}{6} = \frac{(n + 1)(2n^2 + 7n + 6)}{6}. $$
Vì $(n + 2)(2n + 3) = 2n^2 + 7n + 6$, đây là vế phải.

Theo nguyên lý quy nạp, $P(n)$ đúng với mọi $n \ge 1$.
:::

Trong bước quy nạp, ta đã đặt thừa số chung $n + 1$ ra ngoài trước khi nhân. Điều này giữ cho các số nhỏ, và nó làm lộ ra thừa số $n + 1$ mà vế phải cần. Hãy tìm các thừa số chung của số hạng mới và tổng cũ trước khi khai triển.

Chứng minh quy nạp kiểm tra công thức. Nó không cho ta biết công thức đến từ đâu. Chứng minh tiếp theo cho thấy vì sao thừa số $2n + 1$ xuất hiện.

## Ba tam giác số

Viết số $k$ vào hàng thứ $k$ của một tam giác, $k$ lần. Với $n = 4$, các hàng là $1$; $2, 2$; $3, 3, 3$; $4, 4, 4, 4$. Hàng thứ $k$ chứa $k \cdot k = k^2$, nên cả tam giác chứa $P_n$. Bây giờ hãy xoay tam giác để một cạnh khác nằm ở dưới, và xoay nó thêm một lần nữa (@fig:sqc-triangles).

::: figure fig:sqc-triangles {fig=s20-sqc-triangles width=0.95}
Ba tam giác số với $n = 4$. Trong (a), hàng thứ $k$ chứa số $k$, $k$ lần. Các tam giác (b) và (c) là tam giác (a) được xoay, nên mỗi tam giác cũng chứa $1 + 4 + 9 + 16 = 30$. Trong (d), mỗi vị trí chứa tổng của ba số ở vị trí đó, và tổng đó luôn bằng 9.
:::

::: proposition prop:sqc-three (Ba tam giác)
Với mọi số tự nhiên $n \ge 1$, $3P_n = (2n + 1)\,T_n$.
:::

::: proof
Đánh số các vị trí của tam giác theo hàng $i$ tính từ trên xuống và vị trí $j$ trong hàng, với $1 \le j \le i \le n$. Có $1 + 2 + \dots + n = T_n$ vị trí. Điền ba tam giác:
$$ A(i, j) = i, \qquad B(i, j) = n - (i - j), \qquad C(i, j) = n - (j - 1). $$
Trong $A$, số $k$ lấp đầy hàng $k$, nên nó xuất hiện $k$ lần. Trong $B$, số $k$ lấp đầy các vị trí có $i - j = n - k$. Đó là các vị trí $(n - k + j, j)$ với $j = 1, \dots, k$, nên $k$ lại xuất hiện $k$ lần. Trong $C$, số $k$ lấp đầy các vị trí có $j = n - k + 1$, tức là ở các hàng $i = n - k + 1, \dots, n$: lại là $k$ vị trí. Vậy mỗi tam giác chứa $\sum_{k=1}^{n} k \cdot k = P_n$.

Tại mỗi vị trí, $A + B + C = i + n - i + j + n - j + 1 = 2n + 1$. Vậy ba tam giác gộp lại có $T_n$ vị trí, mỗi vị trí chứa $2n + 1$, và $3P_n = (2n + 1)T_n$.
:::

Chia cho 3 và thay $T_n = \frac{n(n + 1)}{2}$ vào: ta được $P_n = \frac{(2n + 1)n(n + 1)}{6}$, lại là @thm:sqc-squares. Chứng minh này cũng giải thích tỉ số $\frac{P_n}{T_n} = \frac{2n + 1}{3}$ mà ta đã thấy trong @fig:sqc-ratio.

## Tổng trên một phần của khoảng

Với công thức và quy tắc tách @prop:sig-split, ta có thể cộng các số chính phương trên bất kỳ khoảng số tự nhiên nào.

::: example ex:sqc-part-range (Các số chính phương từ 11 đến 20)
Theo @prop:sig-split,
$$ \sum_{k=11}^{20} k^2 = P_{20} - P_{10} = 2870 - 385 = 2485. $$
Tổng thứ hai dừng ở 10, trước điểm bắt đầu của khoảng một đơn vị.
:::

::: example ex:sqc-pile-top (Một đống không có phần đỉnh)
Lan có một đống cam mà tầng dưới cùng là một hình vuông 12 nhân 12 và tầng trên cùng là một hình vuông 5 nhân 5. Phần đỉnh của tháp, gồm các tầng từ 1 đến 4 nhân 4, bị thiếu. Đống cam chứa $P_{12} - P_4 = \frac{12 \cdot 13 \cdot 25}{6} - 30 = 650 - 30 = 620$ quả cam.
:::

## Một tháp cũng là một hình vuông

Các quả bóng của một tháp đáy vuông có thể được xếp lại thành một hình vuông phẳng không? Với $n = 1$, có: một quả bóng. Với $n = 24$,
$$ P_{24} = \frac{24 \cdot 25 \cdot 49}{6} = 4 \cdot 25 \cdot 49 = 4900 = 70^2. $$
Vậy một tháp 24 tầng chứa số quả bóng bằng một hình vuông 70 nhân 70. @fig:sqc-cannonball cho thấy không có $n$ nào khác đến 30 thỏa mãn. Năm 1875, Édouard Lucas hỏi liệu có những giá trị khác của $n$ hay không, và câu trả lời là không. Chứng minh cần nhiều hơn rất nhiều so với cuốn sách này: G. N. Watson đưa ra chứng minh đầy đủ đầu tiên vào năm 1918 [@pletser2014].

::: figure fig:sqc-cannonball {fig=s20-sqc-cannonball width=0.8}
Với $n = 1$ đến $30$, phần thập phân của $\sqrt{P_n}$. Ví dụ, $\sqrt{P_2} = \sqrt5 = 2.236\dots$, nên cột ứng với $n = 2$ có chiều cao $0.236\dots$. Phần này bằng 0 chỉ khi $n = 1$ và $n = 24$, ở đó $P_n$ là một số chính phương.
:::

::: check chk:sqc-squares-proof
1. Tính $P_{30}$ bằng @thm:sqc-squares.
2. Tính $\sum_{k=21}^{30} k^2$.
3. Trong tam giác $B$ của chứng minh @prop:sqc-three với $n = 5$, số nào nằm ở vị trí $i = 5$, $j = 2$?
4. Kiểm tra $3P_6 = 13 \cdot T_6$ bằng các số.
:::
