---
title: "Bắt lấy e"
source: content/S18-exponentials-and-logarithms/06-number-e/02-enum-limit.md
source_hash: "50dca975"
translator: agent
reviewed_by: ""
---

Số tiền $a_n$ tăng. Chúng tăng vượt mọi giới hạn, như $2^n$, hay luôn nằm dưới một số nào đó? Để trả lời, ta dựng một dãy thứ hai đi xuống từ phía trên.

## Một dãy từ phía trên

Đặt
$$ b_n = \left(1 + \frac1n\right)^{n+1} = a_n \cdot \left(1 + \frac1n\right). $$
Vậy $b_n$ là thêm một bước nữa của cùng sự tăng trưởng đó, và $b_n > a_n$ với mọi $n$. Các giá trị đầu tiên là $b_1 = 4$, $b_2 = 3.375$, $b_3 \approx 3.160$ và $b_5 = 1.2^6 \approx 2.986$.

::: proposition prop:enum-fall (Dãy từ phía trên giảm)
Với mọi số tự nhiên $n \ge 2$, $b_{n-1} > b_n$.
:::

::: proof
Ta chỉ ra rằng $\frac{b_{n-1}}{b_n} > 1$. Như trong chứng minh của @prop:enum-rise,
$$ \frac{b_{n-1}}{b_n} = \frac{\left(\frac{n}{n-1}\right)^n}{\left(\frac{n+1}{n}\right)^{n+1}} = \left(\frac{n^2}{n^2 - 1}\right)^n \cdot \frac{n}{n+1} = \left(1 + \frac{1}{n^2 - 1}\right)^n \cdot \frac{n}{n+1}. $$
Theo bất đẳng thức Bernoulli, $\left(1 + \frac{1}{n^2 - 1}\right)^n \ge 1 + \frac{n}{n^2 - 1}$. Vì $n^2 - 1 < n^2$, ta có $\frac{n}{n^2 - 1} > \frac{n}{n^2} = \frac1n$. Vậy
$$ \frac{b_{n-1}}{b_n} > \left(1 + \frac1n\right) \cdot \frac{n}{n+1} = \frac{n+1}{n} \cdot \frac{n}{n+1} = 1. $$
:::

## Hai dãy khép lại

Bây giờ ta có một dãy tăng và một dãy giảm, và mỗi $a_n$ nằm dưới $b_n$ tương ứng. Còn hơn thế: mọi $a$ đều nằm dưới mọi $b$.

::: proposition prop:enum-between (Mọi a nằm dưới mọi b)
Với mọi số tự nhiên $m, n \ge 1$, $a_m < b_n$. Nói riêng, $2 \le a_m < 3$ với mọi $m$.
:::

::: proof
Gọi $k$ là số lớn hơn trong hai số $m$ và $n$. Dãy $a$ tăng và dãy $b$ giảm, nên $a_m \le a_k < b_k \le b_n$. Với khẳng định thứ hai, $a_1 = 2$ và dãy tăng, nên $a_m \ge 2$. Lấy $n = 5$: $a_m < b_5 = 1.2^6 = 2.985\,984 < 3$.
:::

Khoảng cách giữa hai dãy trở nên nhỏ. Vì $b_n = a_n \left(1 + \frac1n\right)$,
$$ b_n - a_n = \frac{a_n}{n} < \frac3n. $$
Với $n = 1000$ khoảng cách nhỏ hơn $0.003$, và với $n = 10^6$ nó nhỏ hơn $0.000\,003$.

Vậy các khoảng $[a_n, b_n]$ nằm lồng vào nhau: mỗi khoảng bắt đầu cao hơn và kết thúc thấp hơn khoảng đứng trước. Độ rộng của chúng giảm xuống dưới mọi số dương (@fig:enum-nested). Đây chính là tình huống của phép kẹp trong Chương 3, và tính đầy đủ của tập số thực (@rem:rexp-complete) cho đúng một số nằm trong mọi khoảng.

::: figure fig:enum-nested {fig=s18-enum-nested width=0.9}
Các khoảng $[a_n, b_n]$ với $n = 1, 2, 3, 5, 10, 30$ và 100, mỗi khoảng trên một trục số riêng, khoảng này dưới khoảng kia. Mỗi khoảng nằm trong khoảng phía trên nó, và đường nét đứt tại $2.718\ldots$ đi qua tất cả các khoảng.
:::

::: definition def:enum-e (Số e)
**Số e** là số thực duy nhất nằm trong mọi khoảng $\left[\left(1 + \frac1n\right)^n, \left(1 + \frac1n\right)^{n+1}\right]$ với $n = 1, 2, 3, \dots$ Tới mười chữ số thập phân,
$$ e = 2.718\,281\,828\,4\ldots $$
:::

Số $e$ là số tiền mà một đồng tiến tới với lãi suất 100 % một năm khi tiền lãi được cộng ngày càng dày. Với mỗi $n$, $a_n < e < b_n$, nên $a_n$ và $b_n$ cho $e$ với sai số dưới $\frac3n$. @fig:enum-rows cho thấy hai dãy khép lại quanh $e$.

::: figure fig:enum-rows {fig=s18-enum-rows width=0.85}
Các điểm $(n, a_n)$ ở dưới và $(n, b_n)$ ở trên, với $n = 1, \dots, 20$. Dãy dưới tăng và dãy trên giảm. Cả hai đến gần đường nét đứt $y = e$, và không dãy nào cắt nó.
:::

::: example ex:enum-decimals (n phải lớn đến đâu?)
$n$ phải lớn đến đâu để $a_n$ cho hai chữ số thập phân đầu tiên của $e$?

Ta muốn $e - a_n < 0.005$. Vì $e - a_n < b_n - a_n < \frac3n$, lựa chọn $n = 600$ là được, vì $\frac{3}{600} = 0.005$. Thật ra $a_{600} \approx 2.7160$ và $b_{600} \approx 2.7205$, nên $e$ nằm giữa chúng và bắt đầu bằng $2.7$. Hai dãy khép lại chậm: mỗi chữ số thập phân mới cần khoảng gấp mười lần số phần. @sec:enum-series cho một cách nhanh hơn nhiều.
:::

::: pitfall pit:enum-not-fraction
“$e$ xấp xỉ $2.718$, nên $e = \frac{2718}{1000}$.” Không có phân số nào bằng $e$. Giống như $\sqrt{2}$ và $\pi$, số $e$ là số vô tỉ: các chữ số thập phân của nó không bao giờ dừng và không bao giờ lặp lại. Euler đã chứng minh điều này năm 1737. Một số thập phân như $2.718$ chỉ là một giá trị gần đúng.
:::

::: check chk:enum-limit
1. Tính $b_4 = \left(\frac54\right)^5$ tới ba chữ số thập phân. Nó cho bạn biết gì về $e$?
2. Các giá trị $a_{10} \approx 2.594$ và $b_{10} \approx 2.853$. Hãy cho một khoảng có độ rộng nhỏ hơn $0.3$ chứa $e$.
3. Vì sao $e$ không thể bằng $2.7$? Hãy dùng $a_n$ và $b_n$ với một giá trị của $n$.
4. Dùng $b_n - a_n < \frac3n$ để tìm một $n$ sao cho $a_n$ và $b_n$ chênh nhau ít hơn $0.0001$.
:::
