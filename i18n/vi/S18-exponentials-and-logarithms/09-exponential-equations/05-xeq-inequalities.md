---
title: "Bất phương trình mũ"
source: content/S18-exponentials-and-logarithms/09-exponential-equations/05-xeq-inequalities.md
source_hash: "1f1de98d"
translator: agent
reviewed_by: ""
---

Nhiều câu hỏi hỏi “khi nào thì lớn hơn” hay “khi nào thì nhỏ hơn”, chứ không phải “khi nào thì bằng”. Một loại thuốc là an toàn khi còn lại ít hơn 1 % lượng thuốc. Một khoản gửi là đủ khi nó lớn hơn một mức giá. Câu trả lời là các bất phương trình, và tập nghiệm của chúng là các khoảng.

## Chiều phụ thuộc vào cơ số

Một hàm số mũ với cơ số $b > 1$ là đồng biến, và với cơ số $0 < b < 1$ thì nó nghịch biến (@thm:expf-shape). Điều này quyết định chiều của bất phương trình.

::: proposition prop:xeq-compare-ineq (So sánh các lũy thừa)
Cho $b > 0$ với $b \ne 1$, và cho $s$ và $t$ là các số thực.

1. Nếu $b > 1$ thì $b^s < b^t \iff s < t$.
2. Nếu $0 < b < 1$ thì $b^s < b^t \iff s > t$.
:::

::: proof
Với $b > 1$ hàm số $x \mapsto b^x$ đồng biến, nên $s < t$ cho $b^s < b^t$. Ngược lại, nếu $s \ge t$ thì $b^s \ge b^t$, nên $b^s < b^t$ cho $s < t$. Với $0 < b < 1$ hàm số nghịch biến, và cùng lập luận đó cho chiều ngược lại.
:::

Điều tương tự đúng với lôgarit, vì [[log-function|hàm số lôgarit]] $\log_b$ đồng biến với $b > 1$ và nghịch biến với $0 < b < 1$, như đồ thị của nó trong Chương 7 cho thấy (@thm:logd-inverse). Với lôgarit thập phân, có cơ số $10 > 1$, việc lấy lôgarit giữ nguyên chiều của một bất đẳng thức giữa các số dương.

::: example ex:xeq-ineq-up
Giải $2^{x - 1} > 8$.

Vì $8 = 2^3$ và cơ số $2 > 1$, bất phương trình tương đương với $x - 1 > 3$, nên $x > 4$.
:::

::: example ex:xeq-ineq-down
Giải $\left(\frac{1}{3}\right)^x \ge 9$.

Vì $9 = \left(\frac{1}{3}\right)^{-2}$ và cơ số $\frac{1}{3} < 1$, bất phương trình tương đương với $x \le -2$. Chiều bị đổi. @fig:xeq-ineq-bases so sánh hai trường hợp.
:::

::: figure fig:xeq-ineq-bases {fig=s18-xeq-ineq-bases width=0.95}
(a) Đường cong $y = 2^{x - 1}$ nằm trên đường thẳng $y = 8$ khi $x > 4$. (b) Đường cong $y = \left(\frac{1}{3}\right)^x$ nằm trên hoặc ở phía trên đường thẳng $y = 9$ khi $x \le -2$. Các tập nghiệm nằm trên trục $x$.
:::

## Lấy lôgarit trong một bất phương trình

Khi vế phải không phải là một lũy thừa của cơ số, ta lấy lôgarit, như trong @sec:xeq-take-logs. Lôgarit thập phân giữ nguyên chiều. Nhưng sau đó ta thường chia cho $\log b$, và $\log b < 0$ khi $b < 1$. Phép chia cho một số âm làm đổi chiều, như với các bất phương trình bậc nhất.

::: example ex:xeq-medicine
Sau mỗi giờ, 80 % lượng thuốc trong máu còn lại. Sau bao nhiêu giờ trọn vẹn thì còn lại ít hơn 1 % lượng thuốc?

Sau $n$ giờ phần còn lại là $0.8^n$. Ta cần $0.8^n < 0.01$. Lấy lôgarit thập phân; chiều giữ nguyên:
$$ n \log 0.8 < \log 0.01 = -2. $$
Bây giờ $\log 0.8 \approx -0.09691$ là số âm, nên phép chia làm đổi chiều:
$$ n > \frac{-2}{\log 0.8} \approx 20.64. $$
Số nguyên đầu tiên là $n = 21$. Thử lại: $0.8^{20} \approx 0.0115$ và $0.8^{21} \approx 0.0092$. @fig:xeq-medicine cho thấy các bước.
:::

::: figure fig:xeq-medicine {fig=s18-xeq-medicine width=0.85}
Phần $0.8^n$ còn lại sau $n$ giờ, từ $n = 14$ đến $n = 24$. Các giá trị xuống dưới đường $0.01$ lần đầu tiên tại $n = 21$.
:::

::: pitfall pit:xeq-negative-log (Quên rằng $\log 0.8 < 0$)
Lin được $n < 20.64$ cho @ex:xeq-medicine. Điều đó nói rằng thuốc gần như hết ngay từ đầu, mà điều này sai: $0.8^0 = 1$. Lỗi là phép chia cho $\log 0.8$ mà không đổi chiều. Thử lại với một số, chẳng hạn $n = 0$, sẽ phát hiện ra lỗi này.
:::

::: example ex:xeq-deposit
Một khoản gửi 1000 tăng 5 % một năm. Sau bao nhiêu năm trọn vẹn thì nó lớn hơn 2000?

Ta cần $1000 \cdot 1.05^t > 2000$, nên $1.05^t > 2$. Ở đây $\log 1.05 > 0$, nên $t > \frac{\log 2}{\log 1.05} \approx 14.21$. Sau 15 năm khoản gửi lớn hơn 2000.
:::

## Bất phương trình lôgarit và bất phương trình bậc hai

Với một bất phương trình lôgarit, tập xác định lại là bước đầu tiên.

::: example ex:xeq-log-ineq
Giải $\log_2 (x - 1) < 3$.

Tập xác định: $x > 1$. Trên tập xác định, cơ số $2 > 1$ giữ nguyên chiều: $x - 1 < 2^3 = 8$, nên $x < 9$. Kết hợp với tập xác định, tập nghiệm là $1 < x < 9$. @fig:xeq-log-line cho thấy cả hai điều kiện.
:::

::: figure fig:xeq-log-line {fig=s18-xeq-log-line width=0.7}
Tập xác định $x > 1$ và điều kiện $x < 9$ trên cùng một trục số. Tập nghiệm là khoảng mà cả hai cùng đúng, $1 < x < 9$.
:::

Nếu quên tập xác định, ta được $x < 9$, tập này chứa $x = 0$, nơi $\log_2 (-1)$ không xác định.

::: example ex:xeq-quadratic-ineq
Giải $4^x - 3 \cdot 2^x - 4 < 0$.

Với $u = 2^x > 0$: $u^2 - 3u - 4 = (u - 4)(u + 1) < 0$. Vì $u + 1 > 0$, bất phương trình này tương đương với $u - 4 < 0$, nên $2^x < 4$ và $x < 2$.
:::

## Chọn một phương pháp

Bây giờ ta có bốn phương pháp giải phương trình, và mỗi phương pháp cũng dùng được cho bất phương trình. @fig:xeq-methods cho thấy dạng phương trình nào dẫn tới phương pháp nào. Trước khi bắt đầu, hãy nhìn vào dạng của phương trình, không chỉ nhìn vào các con số.

::: figure fig:xeq-methods {fig=s18-xeq-methods width=0.85}
Bốn dạng phương trình và phương pháp cho mỗi dạng, cùng với mục giải thích phương pháp đó.
:::

::: check chk:xeq-inequalities
1. Giải $3^{2x} \le 27$.
2. Giải $0.5^x > 0.1$. Cho cận chính xác và một số thập phân.
3. Sau bao nhiêu năm trọn vẹn thì một chiếc xe ô tô mất 15 % giá trị mỗi năm còn lại ít hơn một nửa giá trị ban đầu?
4. Giải $\log_{0.5} x > -2$.
:::
