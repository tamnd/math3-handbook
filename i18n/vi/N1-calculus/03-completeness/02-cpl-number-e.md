---
title: Số e
source: content/N1-calculus/03-completeness/02-cpl-number-e.md
source_hash: "b5b40465"
translator: agent
reviewed_by: ""
---

Bạn gửi một đơn vị tiền vào một ngân hàng trả lãi 100 phần trăm mỗi năm. Nếu ngân hàng cộng lãi một lần vào cuối năm, bạn có 2. Nếu ngân hàng cộng một nửa tiền lãi sau sáu tháng và nửa còn lại vào cuối năm, bạn có $(1 + \tfrac12)^2 = 2.25$. Với $n$ lần cộng lãi đều nhau, bạn có
$$ e_n = \Bigl( 1 + \frac{1}{n} \Bigr)^n . $$
Cộng lãi càng nhiều lần thì tiền càng nhiều: $e_4 = 2.4414$, $e_{12} = 2.6130$, $e_{365} = 2.7146$. Số tiền này tăng vô hạn, hay dừng lại ở một mức nào đó? Câu hỏi này có một câu trả lời nổi tiếng, và định lý hội tụ đơn điệu chứng minh nó.

## Hai dãy đơn điệu

Khi $n$ tăng, mỗi thừa số $1 + 1/n$ càng gần 1, trong khi số thừa số tăng lên. Hai tác động này kéo theo hai hướng ngược nhau, nên các quy tắc tính giới hạn không cho ta biết gì ở đây. Ta so sánh $e_n$ với một dãy thứ hai,
$$ f_n = \Bigl( 1 + \frac{1}{n} \Bigr)^{n+1} = e_n \Bigl( 1 + \frac{1}{n} \Bigr) . $$
Công cụ cho cả hai dãy là bất đẳng thức Bernoulli ở F1, Chương 7: $(1 + x)^m \ge 1 + mx$ với $x \ge -1$ và mọi số nguyên $m \ge 1$, với bất đẳng thức ngặt khi $x \ne 0$ và $m \ge 2$.

::: proposition prop:e-limit-exists (Giới hạn e tồn tại)
Dãy $e_n = (1 + 1/n)^n$ tăng ngặt, dãy $f_n = (1 + 1/n)^{n+1}$ giảm ngặt, và $e_n < f_n$ với mọi $n$. Cả hai dãy đều hội tụ và có cùng giới hạn.
:::

::: proof
Với $e_n$, ta viết thương của hai số hạng liên tiếp với cùng một số mũ:
$$ \frac{e_{n+1}}{e_n} = \Bigl( \frac{n+2}{n+1} \Bigr)^{n+1} \Bigl( \frac{n}{n+1} \Bigr)^{n} = \Bigl( \frac{n(n+2)}{(n+1)^2} \Bigr)^{n+1} \frac{n+1}{n} = \Bigl( 1 - \frac{1}{(n+1)^2} \Bigr)^{n+1} \frac{n+1}{n} . $$
Bất đẳng thức Bernoulli với $x = -1/(n+1)^2$ và $m = n + 1 \ge 2$ cho
$$ \frac{e_{n+1}}{e_n} > \Bigl( 1 - \frac{1}{n+1} \Bigr) \frac{n+1}{n} = \frac{n}{n+1} \cdot \frac{n+1}{n} = 1 . $$
Với $f_n$, cho $n \ge 2$ và làm tương tự với $f_{n-1}$ và $f_n$:
$$ \frac{f_{n-1}}{f_n} = \Bigl( \frac{n}{n-1} \Bigr)^{n} \Bigl( \frac{n}{n+1} \Bigr)^{n+1} = \Bigl( \frac{n^2}{n^2 - 1} \Bigr)^{n} \frac{n}{n+1} = \Bigl( 1 + \frac{1}{n^2 - 1} \Bigr)^{n} \frac{n}{n+1} . $$
Bất đẳng thức Bernoulli, rồi $n/(n^2 - 1) > n/n^2 = 1/n$, cho
$$ \frac{f_{n-1}}{f_n} > \Bigl( 1 + \frac{n}{n^2 - 1} \Bigr) \frac{n}{n+1} > \Bigl( 1 + \frac{1}{n} \Bigr) \frac{n}{n+1} = 1 . $$
Vậy $e_1 < e_2 < \dots$ và $f_1 > f_2 > \dots$. Ngoài ra $e_n < e_n (1 + 1/n) = f_n$. Gộp lại, $2 = e_1 \le e_n < f_n \le f_1 = 4$ với mọi $n$. Dãy $(e_n)$ tăng và bị chặn trên bởi 4, nên hội tụ theo @thm:monotone-convergence. Khi đó $f_n = e_n (1 + 1/n)$ hội tụ về cùng giới hạn đó theo @thm:limit-algebra.
:::

::: lean prop:e-limit-exists
:::

::: definition def:euler-number (Số Euler)
**Số Euler** là giới hạn
$$ e = \lim_{n \to \infty} \Bigl( 1 + \frac{1}{n} \Bigr)^n . $$
:::

::: lean def:euler-number
:::

Vậy số tiền trong tài khoản dừng lại ở một mức: không có số lần cộng lãi nào cho nhiều hơn $e \approx 2.71828$. @fig:cpl-e-sequence cho thấy hai dãy kẹp dần lấy $e$ từ hai phía.

::: figure fig:cpl-e-sequence {fig=n1-e-sequence width=1}
Các dãy $e_n = (1 + 1/n)^n$ (điểm tô đặc) và $f_n = (1 + 1/n)^{n+1}$ (điểm rỗng) với $n = 1, \dots, 30$. Dãy thứ nhất tăng từ 2, dãy thứ hai giảm từ 4, và cả hai dần tới $e$ (đường nét đứt). Khoảng cách $f_n - e_n = e_n / n$ giảm như $1/n$.
:::

## Các cận tính được

Một dãy tăng nằm dưới giới hạn của nó, và một dãy giảm nằm trên giới hạn của nó. Vì cả hai dãy đều đơn điệu ngặt nên
$$ e_n < e < f_n \quad \text{với mọi } n . $$ {#eq:cpl-e-bounds}
Đây là một cặp cận tính được, và khoảng cách giữa chúng là $f_n - e_n = e_n / n < 3/n$ với $n \ge 6$, vì khi đó $e_n < f_n \le f_6 < 3$.

| $n$ | $e_n$ | $f_n$ | $f_n - e_n$ |
| --- | --- | --- | --- |
| 1 | 2 | 4 | 2 |
| 10 | 2.59374 | 2.85312 | 0.25937 |
| 100 | 2.70481 | 2.73186 | 0.02705 |
| 1000 | 2.71692 | 2.71964 | 0.00272 |
| $10^6$ | 2.7182805 | 2.7182832 | 0.0000027 |

Với $n = 1000$, các cận của @eq:cpl-e-bounds cho $2.71692 < e < 2.71964$, nên $e = 2.71\dots$ với hai chữ số thập phân đúng. Sự hội tụ chậm: mỗi chữ số thập phân mới đòi $n$ lớn gấp 10 lần. Chương 16 chứng minh rằng
$$ e = \sum_{k=0}^{\infty} \frac{1}{k!} = 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \dots , $$
và chuỗi này cho mười chữ số thập phân chỉ với 14 số hạng. Chương 4 đã dùng chuỗi này làm ví dụ về một chuỗi hội tụ.

::: remark rem:cpl-e-closed-form (Những gì ta chưa dùng)
Ta chưa dùng tính chất nào của hàm mũ hay hàm lôgarit. Ở đây số $e$ được định nghĩa là một giới hạn, và sự tồn tại của nó dựa vào tính đầy đủ. Các chương sau định nghĩa $\exp$ và $\ln$, và chứng minh rằng $e = \exp(1)$ và $(1 + x/n)^n \to e^x$ với mọi số thực $x$. @exr:cpl-e-variants xét một vài trường hợp riêng ngay bây giờ.
:::

::: check chk:cpl-number-e
1. Tính $e_2$, $e_3$, $f_2$ và $f_3$ dưới dạng phân số, và kiểm tra rằng $e_2 < e_3 < f_3 < f_2$.
2. Với $n$ nào thì cận $f_n - e_n < 3/n$ nhỏ hơn $10^{-4}$?
3. Vì sao chứng minh $(f_n)$ giảm cần $n \ge 2$?
:::
