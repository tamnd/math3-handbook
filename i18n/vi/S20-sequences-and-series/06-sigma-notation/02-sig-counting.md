---
title: "Đếm các số hạng, dịch chuyển chỉ số"
source: content/S20-sequences-and-series/06-sigma-notation/02-sig-counting.md
source_hash: "c482513b"
translator: agent
reviewed_by: ""
---

Trước khi cộng, hãy đếm. Một tổng có số số hạng sai cho một đáp số sai, và lỗi thường đúng bằng một số hạng. Mục này đếm các số hạng của một tổng, rồi đổi chỉ số mà không làm thay đổi tổng.

## Số số hạng

::: proposition prop:sig-count (Số số hạng)
Với các số tự nhiên $m \le n$, tổng $\sum_{k=m}^{n} a_k$ có $n - m + 1$ số hạng.
:::

::: proof
Chỉ số nhận các giá trị $m, m + 1, \dots, n$. Trừ mỗi giá trị cho $m - 1$. Ta được $1, 2, \dots, n - m + 1$, một danh sách có cùng số giá trị. Vậy có $n - m + 1$ giá trị của $k$, và mỗi giá trị ứng với một số hạng.
:::

Đây là cách đếm của @prop:ari-count cho cấp số cộng gồm các giá trị của $k$, với bước 1. @fig:sig-count biểu diễn điều này bằng các cột và các khoảng. Từ $k = 4$ đến $k = 10$, chỉ số đi $10 - 4 = 6$ bước, nhưng nó dừng ở $10 - 4 + 1 = 7$ giá trị.

::: figure fig:sig-count {fig=s20-sig-count width=0.7}
Các giá trị của chỉ số trong $\sum_{k=4}^{10} a_k$ biểu diễn bằng các chấm trên một trục số. Có 6 khoảng giữa các chấm và 7 chấm, nên tổng có 7 số hạng.
:::

::: example ex:sig-constant-sum (Tổng của một hằng số)
$\sum_{k=5}^{24} 3$ bằng bao nhiêu? Số hạng bằng 3 với mọi $k$. Có $24 - 5 + 1 = 20$ số hạng, nên tổng bằng $20 \cdot 3 = 60$. Đáp số $19 \cdot 3 = 57$ là lỗi thường gặp.
:::

## Tổng rỗng

$\sum_{k=1}^{0} a_k$ có nghĩa là gì? Chỉ số phải đi từ 1 lên đến 0, nên nó không nhận giá trị nào, và tổng không có số hạng nào. Theo công thức, nó có $0 - 1 + 1 = 0$ số hạng. Ta quy ước rằng một tổng không có số hạng nào, gọi là tổng rỗng, bằng 0.

Quy ước này có ích. Một tổng có thêm một số hạng bằng tổng cũ cộng với số hạng mới:
$$ \sum_{k=1}^{n+1} a_k = \sum_{k=1}^{n} a_k + a_{n+1}. $$
Với tổng rỗng bằng 0, quy tắc này cũng đúng với $n = 0$: $\sum_{k=1}^{1} a_k = 0 + a_1$. Tương tự, tích rỗng bằng 1, để $2^0 = 1$. Ở Chương 3, tổng $n$ số hạng đầu thỏa mãn $S_n = S_{n-1} + a_n$, và tổng rỗng cho $S_0 = 0$.

## Dịch chuyển chỉ số

Các số hạng của một tổng có thể được đánh số theo nhiều cách. Trong @fig:sig-shift, cùng năm số hạng $3, 5, 7, 9, 11$ được đánh số từ 1 đến 5 ở hàng trên, và từ 0 đến 4 ở hàng dưới.

::: figure fig:sig-shift {fig=s20-sig-shift width=0.7}
Các số hạng $3, 5, 7, 9, 11$ với hai cách đánh số. Ở hàng trên, chỉ số là $k = 1$ đến 5 và số hạng là $2k + 1$. Ở hàng dưới, chỉ số là $j = k - 1 = 0$ đến 4 và số hạng là $2j + 3$.
:::

Với chỉ số $k$ từ 1 đến 5, số hạng là $2k + 1$. Với chỉ số mới $j = k - 1$, ta có $k = j + 1$, nên số hạng là $2(j + 1) + 1 = 2j + 3$, và $j$ chạy từ $1 - 1 = 0$ đến $5 - 1 = 4$. Vậy
$$ \sum_{k=1}^{5} (2k + 1) = \sum_{j=0}^{4} (2j + 3). $$

::: proposition prop:sig-shift (Dịch chuyển chỉ số)
Với mọi số nguyên $p$,
$$ \sum_{k=m}^{n} a_k = \sum_{j=m-p}^{n-p} a_{j+p}. $$
:::

::: proof
Cả hai vế đều có $n - m + 1$ số hạng. Ở vế phải, chỉ số $j$ chạy từ $m - p$ đến $n - p$, nên $j + p$ chạy từ $m$ đến $n$. Vậy các số hạng ở vế phải là $a_m, a_{m+1}, \dots, a_n$, đúng là các số hạng ở vế trái, theo cùng thứ tự.
:::

Để dịch chuyển, hãy làm cùng lúc ba việc: thay $k$ bằng $j + p$ trong số hạng, trừ cận dưới cho $p$, và trừ cận trên cho $p$. Sau đó, nếu muốn, đổi tên $j$ thành $k$, vì chỉ số là một chữ câm.

::: example ex:sig-start-one (Bắt đầu từ 1)
Viết $\sum_{k=4}^{12} (k - 3)^2$ với chỉ số bắt đầu từ 1. Đặt $k = j + 3$. Số hạng trở thành $j^2$, và $j$ chạy từ 1 đến 9. Vậy tổng là $\sum_{j=1}^{9} j^2 = 285$.
:::

::: pitfall pit:sig-half-shift (Dịch chuyển cả ba phần)
Kenji viết $\sum_{k=1}^{10} k^2 = \sum_{k=0}^{9} k^2$. Bạn ấy đã dịch chuyển các cận nhưng không dịch chuyển số hạng. Tổng bên trái có các số hạng $1, 4, \dots, 100$, còn tổng bên phải có $0, 1, \dots, 81$. Cách dịch chuyển đúng là $\sum_{k=0}^{9} (k + 1)^2$. Hãy kiểm tra một phép dịch chuyển bằng số hạng đầu và số hạng cuối ở cả hai vế.
:::

## Đảo ngược thứ tự

Một tổng không thay đổi khi ta cộng các số hạng của nó theo thứ tự ngược lại. Trong ký hiệu tổng sigma, phép đảo ngược thay $k$ bằng $n + 1 - k$. Khi $k$ tăng từ 1 đến $n$, vị trí mới $n + 1 - k$ giảm từ $n$ xuống 1.

::: proposition prop:sig-reverse (Đảo ngược)
Với mọi số tự nhiên $n \ge 1$,
$$ \sum_{k=1}^{n} a_k = \sum_{k=1}^{n} a_{n+1-k}. $$
:::

::: proof
Vế phải là $a_n + a_{n-1} + \dots + a_1$. Đây là các số hạng của vế trái theo thứ tự ngược lại, và phép cộng không phụ thuộc vào thứ tự.
:::

Đây là mẹo hai hàng trong @thm:gau-sum, được viết bằng ký hiệu. Cộng hai dạng của tổng và dùng quy tắc cho tổng của hai tổng ở @sec:sig-rules:
$$ 2\sum_{k=1}^{n} a_k = \sum_{k=1}^{n} \left(a_k + a_{n+1-k}\right). $$
@fig:sig-reverse biểu diễn các cặp của $\sum_{k=1}^{6} k$. Mỗi cặp $k + (7 - k)$ bằng 7, nên vế phải bằng $6 \cdot 7 = 42$, và tổng bằng 21.

::: figure fig:sig-reverse {fig=s20-sig-reverse width=0.7}
Các số hạng $1, 2, \dots, 6$ và cùng các số hạng đó theo thứ tự ngược lại. Số hạng ở vị trí $k$ gặp số hạng $7 - k$, và mỗi cột trong 6 cột có tổng bằng 7.
:::

::: check chk:sig-counting
1. $\sum_{k=0}^{30} a_k$ có bao nhiêu số hạng? $\sum_{k=15}^{40} a_k$ có bao nhiêu số hạng?
2. Tính $\sum_{k=11}^{30} 5$.
3. Viết $\sum_{k=1}^{8} 2^{k-1}$ với chỉ số bắt đầu từ 0.
4. Viết $\sum_{k=5}^{20} \frac{1}{k - 4}$ với chỉ số bắt đầu từ 1.
:::
