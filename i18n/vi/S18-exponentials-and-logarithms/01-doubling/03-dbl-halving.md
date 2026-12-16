---
title: "Chia đôi và suy giảm"
source: content/S18-exponentials-and-logarithms/01-doubling/03-dbl-halving.md
source_hash: "8c022892"
translator: agent
reviewed_by: ""
---

Cắt đôi một tờ giấy hình vuông, rồi lại cắt đôi một nửa, và cứ tiếp tục như thế. Các mảnh có diện tích bằng $\frac12, \frac14, \frac18, \dots$ của hình vuông. Mỗi lần cắt nhân diện tích với $\frac12$. Một hệ số nằm giữa 0 và 1 làm một đại lượng nhỏ đi, và quy tắc của @sec:dbl-growth-factor vẫn đúng.

## Hệ số giảm

::: definition def:dbl-decay (Giảm theo một hệ số cố định)
Một đại lượng có các giá trị $Q_0, Q_1, Q_2, \dots$ giảm theo hệ số cố định $b$, với $0 < b < 1$, khi $Q_{n+1} = b \cdot Q_n$ với mỗi $n$. Số $b$ là **hệ số giảm**. Các giá trị là $Q_n = a \cdot b^n$, trong đó $a = Q_0$ là giá trị ban đầu, và ta nói rằng đại lượng thể hiện **suy giảm theo hàm mũ**.
:::

Chứng minh công thức $Q_n = a \cdot b^n$ chính là chứng minh của @prop:dbl-formula, từng chữ một: nó không dùng $b > 1$. Cũng vậy, giảm $p$ % ở mỗi bước cho hệ số giảm $1 - \frac{p}{100}$, hệ số nhân của một [[percent-decrease]].

@fig:dbl-halving cho thấy hình vuông bị chia đôi. Nó cũng cho thấy tổng nhân đôi của @sec:dbl-chessboard dưới một dạng mới: $\frac12 + \frac14 + \dots + \frac{1}{2^n} = 1 - \frac{1}{2^n}$. @exr:dbl-half-sum yêu cầu một chứng minh.

::: figure fig:dbl-halving {fig=s18-dbl-halving width=0.6}
Một hình vuông đơn vị bị cắt đôi lặp đi lặp lại. Các mảnh có diện tích $\frac12, \frac14, \frac18, \frac{1}{16}, \frac{1}{32}$ và $\frac{1}{64}$. Mảnh còn lại sau sáu lần cắt cũng có diện tích $\frac{1}{64}$, nên sáu mảnh lấp đầy cả hình vuông trừ $\frac{1}{64}$.
:::

::: example ex:dbl-medicine
Một bệnh nhân uống 200 mg một loại thuốc. Mỗi giờ cơ thể đào thải 30 % lượng thuốc đang có trong người. Còn lại bao nhiêu thuốc sau 1, 2 và 5 giờ?

Hệ số giảm là $b = 1 - 0.3 = 0.7$, nên sau $n$ giờ còn lại $200 \cdot 0.7^n$ mg. Sau 1 giờ còn 140 mg, sau 2 giờ còn 98 mg, và sau 5 giờ còn $200 \cdot 0.7^5 = 200 \cdot 0.16807 \approx 33.6$ mg. @fig:dbl-medicine cho thấy các lượng thuốc.
:::

::: figure fig:dbl-medicine {fig=s18-dbl-medicine width=0.8}
Lượng thuốc của @ex:dbl-medicine: $200 \cdot 0.7^n$ mg sau $n$ giờ, với $n = 0, 1, \dots, 8$. Các điểm càng lúc càng gần trục thời gian, nhưng không bao giờ chạm tới nó. Đường nét đứt là mức 20 mg, mà lượng thuốc vượt xuống dưới trong khoảng giữa giờ thứ 6 và giờ thứ 7.
:::

## Không bao giờ bằng không, nhưng xuống dưới mọi mức

Một đại lượng giảm theo một hệ số cố định không bao giờ bằng 0. Nếu $a > 0$ và $b > 0$, thì $a \cdot b^n$ là một tích các số dương, nên nó dương. Nhưng liệu nó có thể luôn ở trên một mức nào đó, chẳng hạn trên 1 % giá trị lúc đầu, không? Với phép chia đôi, câu trả lời là không.

::: proposition prop:dbl-halving-small (Chia đôi xuống dưới mọi mức)
Với mọi số tự nhiên $n \ge 0$ ta có $2^n \ge n + 1$, và do đó $\left(\frac12\right)^n \le \frac{1}{n + 1}$. Với mọi số dương $\varepsilon$ cho trước, có một bước $n$ mà $\left(\frac12\right)^n < \varepsilon$.
:::

::: proof
Theo @prop:dbl-sum, $2^n = 1 + \left(1 + 2 + \dots + 2^{n-1}\right)$ với $n \ge 1$. Mỗi số hạng trong $n$ số hạng trong ngoặc đều ít nhất bằng 1, nên $2^n \ge 1 + n$. Với $n = 0$ cả hai vế đều bằng 1. Lấy nghịch đảo của các số dương thì bất đẳng thức đổi chiều, nên $\left(\frac12\right)^n = \frac{1}{2^n} \le \frac{1}{n + 1}$.

Bây giờ cho $\varepsilon > 0$. Chọn một số tự nhiên $n$ với $n + 1 > \frac{1}{\varepsilon}$. Khi đó $\frac{1}{n + 1} < \varepsilon$, nên $\left(\frac12\right)^n < \varepsilon$.
:::

Cận $\frac{1}{n + 1}$ là yếu, nhưng nó đủ cho chứng minh. Các giá trị thật giảm nhanh hơn nhiều: $\left(\frac12\right)^{10} = \frac{1}{1024}$, trong khi cận chỉ cho $\frac{1}{11}$. @sec:dbl-linear chứng minh cùng sự kiện đó cho mọi hệ số giảm nằm giữa 0 và 1.

::: pitfall pit:dbl-down-up (Giảm 20 %, rồi tăng 20 %)
Một giá tiền bằng 100 giảm 20 % rồi tăng 20 %. Nó có trở lại 100 không? Không. Các hệ số là $0.8$ và $1.2$, nên giá tiền là $100 \cdot 0.8 \cdot 1.2 = 96$. Mức tăng 20 % là tăng 20 % của giá thấp hơn, 80. Để hoàn tác một hệ số giảm $b$, hãy nhân với $\frac{1}{b}$: ở đây $\frac{1}{0.8} = 1.25$, một mức tăng 25 %.
:::

::: check chk:dbl-halving
1. Một chiếc ô tô mất 15 % giá trị mỗi năm. Giá trị hiện nay của nó là 12 000. Hãy viết giá trị của nó sau $n$ năm.
2. Dãy 81, 54, 36, 24 có giảm theo một hệ số cố định không? Hãy cho quy tắc.
3. Sau bao nhiêu lần chia đôi thì một đại lượng nhỏ hơn $\frac{1}{1000}$ giá trị lúc đầu của nó?
4. Một giá tiền giảm 50 %. Nó phải tăng bao nhiêu phần trăm để trở lại giá lúc đầu?
:::
