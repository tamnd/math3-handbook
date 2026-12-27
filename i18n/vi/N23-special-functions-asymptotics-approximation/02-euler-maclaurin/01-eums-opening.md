---
title: "Sáu chữ số từ mười số hạng"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/01-eums-opening.md
source_hash: "ea438eec"
translator: agent
reviewed_by: ""
---

## Một tổng hội tụ chậm

Theo @eq:gz-zeta-even, tổng của tất cả các số $1/k^2$ là $\pi^2/6 = 1.6449340668$. Giả sử ta không biết giá trị này, và ta cộng mười số hạng:
$$ S_{10} = \sum_{k=1}^{10} \frac{1}{k^2} = 1.5497677312 . $$
Sai số là $0.0952$, nên ngay chữ số thứ hai cũng đã sai. Muốn có sai số dưới $10^{-6}$ chỉ bằng phép cộng, ta cần một triệu số hạng, vì các số hạng mà ta bỏ đi sau $N$ số hạng có tổng khoảng $1/N$.

Nhưng ta có thể nói nhiều hơn về phần còn thiếu. Tổng $\sum_{k > N} 1/k^2$ gần bằng $\int_N^\infty x^{-2} \, dx = \frac1N$. Kết quả này gợi ra số hạng hiệu chỉnh thứ nhất $\frac{1}{10}$. Tiếp theo ta dùng các hình thang như trong @fig:eums-staircase, và cách này gợi ra số hạng hiệu chỉnh $-\frac12 \cdot \frac{1}{N^2} = -\frac{1}{200}$. Số hạng hiệu chỉnh thứ ba trong bảng dưới đây là $\frac{1}{6 N^3} = \frac{1}{6000}$. Số hạng này từ đâu ra chính là câu hỏi của chương này.

Trong chương này, *sai số* của một giá trị xấp xỉ luôn là giá trị đúng trừ đi giá trị xấp xỉ. Vậy sai số dương có nghĩa là giá trị xấp xỉ quá nhỏ.

::: example ex:eums-basel (Mười số hạng và các số hạng hiệu chỉnh của chúng)
Ta bắt đầu với $S_{10}$ và lần lượt cộng thêm từng số hạng hiệu chỉnh. Sai số là $\frac{\pi^2}{6}$ trừ đi số ở cột thứ hai.

| Số hạng hiệu chỉnh | Tổng đến lúc này | Sai số |
| --- | --- | --- |
| không có | $1.549767731167$ | $9.5 \cdot 10^{-2}$ |
| $+ 1/10$ | $1.649767731167$ | $-4.8 \cdot 10^{-3}$ |
| $- 1/200$ | $1.644767731167$ | $1.66 \cdot 10^{-4}$ |
| $+ 1/6000$ | $1.644934397833$ | $-3.3 \cdot 10^{-7}$ |
| $- 1/(30 \cdot 10^5)$ | $1.644934064500$ | $2.3 \cdot 10^{-9}$ |
| $+ 1/(42 \cdot 10^7)$ | $1.644934066881$ | $-3.3 \cdot 10^{-11}$ |

Mười số hạng và năm số hạng hiệu chỉnh cho mười chữ số thập phân đúng. Các mẫu số $6, 30, 42$ là mẫu số của các số Bernoulli $B_2 = \frac16$, $B_4 = -\frac1{30}$ và $B_6 = \frac1{42}$, và các dấu cũng khớp.
:::

Bảng còn cho thấy một sự kiện khác. Mỗi sai số có giá trị tuyệt đối nhỏ hơn một chút so với số hạng hiệu chỉnh tiếp theo, và có cùng dấu với số hạng đó. Vậy số hạng hiệu chỉnh tiếp theo cho ta biết độ lớn của sai số, dù ta không biết giá trị đúng. Trong @thm:eums-sign-of-error ta chứng minh điều này cho một lớp hàm rộng.

## Một phép tính bằng ký hiệu

Có một phép tính cổ tìm ra tất cả các số hạng hiệu chỉnh cùng một lúc. Phép tính này có từ Lagrange, và nó không phải là một chứng minh. Gọi $D$ là toán tử $f \mapsto f'$. Công thức Taylor nói rằng
$$ f(x + 1) = f(x) + f'(x) + \frac{f''(x)}{2!} + \cdots = \Big( 1 + D + \frac{D^2}{2!} + \cdots \Big) f(x) = e^D f(x) . $$
Vậy hiệu $f(x + 1) - f(x)$ là $(e^D - 1) f(x)$. Phép lấy tổng là phép ngược của phép lấy hiệu. Vì vậy ta tìm toán tử $\frac{1}{e^D - 1}$, và ta khai triển nó như thể $D$ là một số (@eq:laur-bernoulli):
$$ \frac{1}{e^D - 1} = \frac1D \cdot \frac{D}{e^D - 1} = \frac1D - \frac12 + \frac{B_2}{2!} D + \frac{B_4}{4!} D^3 + \cdots . $$ {#eq:eums-symbols}
Toán tử $\frac1D$ là phép lấy tích phân. Số hạng tiếp theo là $-\frac12 f$, và sau đó đến các đạo hàm cấp lẻ. Với $f(x) = 1/x^2$, đạo hàm cấp lẻ $2j - 1$ là $-(2j)! \, x^{-2j-1}$. Tổng trên các $k > N$ có $N$ là đầu dưới, nên đạo hàm xuất hiện với dấu trừ. Số hạng hiệu chỉnh ứng với $B_{2j}$ là $-\frac{B_{2j}}{(2j)!} \cdot \big( -(2j)! \, N^{-2j-1} \big) = B_{2j} / N^{2j+1}$. Đó là các số hạng hiệu chỉnh của bảng.

Phép tính này tìm ra công thức, nhưng không nói gì về sai số. Nó không thể đúng như một đẳng thức giữa các số: với $f(x) = 1/x^2$, chuỗi $\sum_j B_{2j} / N^{2j+1}$ phân kỳ với mọi $N$, vì $|B_{2j}|$ tăng như $(2j)!/(2\pi)^{2j}$. @fig:eums-corrections cho thấy điều đó có nghĩa gì khi tính toán. Với $N = 3$, các sai số lúc đầu giảm, và sau chín số hạng hiệu chỉnh thì chúng tăng. Với $N = 10$, điều tương tự phải xảy ra, nhưng muộn hơn nhiều.

::: figure fig:eums-corrections {fig=n23-eums-corrections width=0.85}
Tổng các số $1/k^2$ tính từ $N$ số hạng, với các số hạng hiệu chỉnh $\frac1N$, $-\frac{1}{2N^2}$ và $m$ số hạng hiệu chỉnh nữa $B_{2j}/N^{2j+1}$, $1 \le j \le m$. Giá trị tuyệt đối của sai số theo $m$, trên thang lôgarit, với $N = 3$ (vòng tròn) và $N = 10$ (chấm). Với $N = 3$, sai số nhỏ nhất đạt tại $m = 9$, và bằng $2.3 \cdot 10^{-8}$.
:::

Vậy ta cần một công thức có số hạng dư. Ta phải biết số hạng dư lớn đến mức nào, và khi nào thì nên dừng. Bước đầu tiên là xem kỹ hơn các số Bernoulli. Số hạng dư sẽ là một tích phân chứa một hàm tuần hoàn, và hàm này được dựng từ những đa thức có giá trị tại 0 là các số Bernoulli.

::: check chk:eums-opening
1. Theo bảng, tổng với các số hạng hiệu chỉnh $\frac1{10}$, $-\frac1{200}$ và $\frac1{6000}$ có bao nhiêu chữ số thập phân đúng?
2. Dùng @eq:eums-symbols để tìm số hạng hiệu chỉnh ứng với $B_2$ cho tổng $\sum_{k > N} k^{-3}$.
3. Với $f(x) = x^2$, chỉ có hữu hạn số hạng của @eq:eums-symbols khác 0. Phép tính cho kết quả gì với $f(0) + f(1) + \dots + f(n - 1)$?
:::
