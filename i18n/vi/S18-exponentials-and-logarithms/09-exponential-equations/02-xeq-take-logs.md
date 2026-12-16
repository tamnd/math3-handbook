---
title: "Lấy lôgarit"
source: content/S18-exponentials-and-logarithms/09-exponential-equations/02-xeq-take-logs.md
source_hash: "147369e2"
translator: agent
reviewed_by: ""
---

Phần lớn các phương trình mũ không cho phép ta viết cả hai vế với cùng một cơ số. Trong $3 \cdot 2^x = 50$, số $\frac{50}{3}$ không phải là một lũy thừa của 2 mà ta có thể viết ra. Chương 7 đã đặt tên cho số mũ mà ta cần, và Chương 8 đã cho các quy tắc để tính nó. Trong mục này ta dùng chúng để giải mọi phương trình dạng $a \cdot b^x = c$.

## Các công cụ từ Chương 7 và Chương 8

Ta nhắc lại ba sự kiện. Cho $b > 0$ với $b \ne 1$.

1. Với $y > 0$, [[logarithm|lôgarit]] $\log_b y$ là số $x$ duy nhất có $b^x = y$ (@def:logd-log). Vậy $b^{\log_b y} = y$ và $\log_b \left(b^x\right) = x$. Với $y \le 0$ lôgarit không xác định (@prop:logd-cancel và @thm:logd-exists).
2. [[laws-of-logarithms|Các quy tắc lôgarit]] (@thm:logl-product, @thm:logl-quotient và @thm:logl-power): với $y, z > 0$ và mọi số thực $t$, $\log_b (yz) = \log_b y + \log_b z$, $\log_b \frac{y}{z} = \log_b y - \log_b z$ và $\log_b \left(y^t\right) = t \log_b y$.
3. [[change-of-base|Đổi cơ số]] (@thm:logl-change): $\log_b y = \frac{\log y}{\log b} = \frac{\ln y}{\ln b}$, trong đó $\log$ là [[common-logarithm|lôgarit thập phân]] cơ số 10 và $\ln$ là [[natural-log|lôgarit tự nhiên]] cơ số $e$.

Sự kiện thứ nhất biến một phương trình mũ thành một đáp số. Sự kiện thứ ba biến đáp số thành một số thập phân trên máy tính bỏ túi, vốn chỉ có phím cho $\log$ và $\ln$.

## Định lý chính

::: theorem thm:xeq-solve (Giải $a \cdot b^x = c$)
Cho các số $a \ne 0$ và $c$, và cho $b > 0$ với $b \ne 1$. Nếu $\frac{c}{a} > 0$, phương trình $a \cdot b^x = c$ có đúng một nghiệm,
$$ x = \log_b \frac{c}{a} = \frac{\log \frac{c}{a}}{\log b}. $$
Nếu $\frac{c}{a} \le 0$, phương trình vô nghiệm.
:::

::: proof
Chia cả hai vế cho $a \ne 0$. Ta được phương trình tương đương $b^x = \frac{c}{a}$. Theo @thm:expf-range, mọi giá trị của $b^x$ đều dương, và mọi số dương là một giá trị của $b^x$ đúng một lần. Vậy nếu $\frac{c}{a} \le 0$ thì không có nghiệm. Nếu $\frac{c}{a} > 0$ thì có đúng một nghiệm, và theo định nghĩa của lôgarit nó là $\log_b \frac{c}{a}$. Phép đổi cơ số cho dạng thứ hai.
:::

@fig:xeq-undo trình bày định lý như một cỗ máy và chiều ngược lại của nó. Để tính $a \cdot b^x$ từ $x$, ta nâng $b$ lên lũy thừa $x$ rồi nhân với $a$. Để giải, ta hoàn tác các bước theo thứ tự ngược lại: chia cho $a$, rồi lấy lôgarit cơ số $b$.

::: figure fig:xeq-undo {fig=s18-xeq-undo width=0.9}
Hàng trên tính $y = a \cdot b^x$ từ $x$. Hàng dưới hoàn tác hai bước theo thứ tự ngược lại và cho $x = \log_b \frac{y}{a}$.
:::

::: example ex:xeq-bacteria
Giải $3 \cdot 2^x = 50$, câu hỏi mở đầu.

Chia cho 3: $2^x = \frac{50}{3}$. Định lý cho
$$ x = \log_2 \frac{50}{3} = \frac{\log \frac{50}{3}}{\log 2} \approx \frac{1.2218}{0.30103} \approx 4.059. $$
Đám vi khuẩn đạt 50 nghìn tế bào sau khoảng 4,06 giờ. Điều này khớp với @fig:xeq-opening: $3 \cdot 2^4 = 48$ nhỏ hơn 50 một chút.
:::

Ta viết đáp số chính xác trước và số thập phân sau. Đáp số chính xác $\log_2 \frac{50}{3}$ là nghiệm. Số thập phân $4.059$ là một giá trị gần đúng, có ích để thử lại và để trả lời câu hỏi trong thực tế.

::: example ex:xeq-savings
Với lãi suất 8 % một năm, một khoản gửi 5 tăng lên thành $5 \cdot 1.08^t$ sau $t$ năm. Khi nào nó bằng 20?

Phương trình $5 \cdot 1.08^t = 20$ cho $1.08^t = 4$, nên
$$ t = \log_{1.08} 4 = \frac{\log 4}{\log 1.08} \approx \frac{0.60206}{0.033424} \approx 18.01. $$
Khoản gửi tăng gấp bốn lần sau khoảng 18 năm, như @fig:xeq-savings cho thấy. Đáp số này đúng với mọi khoản gửi, vì khoản gửi bị triệt tiêu ở bước đầu tiên.
:::

::: figure fig:xeq-savings {fig=s18-xeq-savings width=0.65}
Khoản gửi $5 \cdot 1.08^t$ chạm đường thẳng ở mức 20 sau $t = \log_{1.08} 4 \approx 18.01$ năm.
:::

Khi cơ số là $e$, lôgarit tự nhiên là công cụ ngắn gọn nhất.

::: example ex:xeq-natural
Một quần thể tăng theo $P(t) = 800 \cdot e^{0.05t}$, với $t$ tính bằng năm. Khi nào nó bằng 2000?

Từ $800 \cdot e^{0.05t} = 2000$ ta được $e^{0.05t} = 2.5$, nên $0.05t = \ln 2.5$ và $t = 20 \ln 2.5 \approx 18.33$ năm.
:::

## Lấy lôgarit hai vế

Định lý cần một lũy thừa. Khi có hai lũy thừa với các cơ số khác nhau, ta lấy lôgarit hai vế. Vì $\log$ chỉ xác định với các số dương, ta chỉ làm vậy khi cả hai vế đều dương. Vì $y = z$ cho $\log y = \log z$, và $\log y = \log z$ cho $y = 10^{\log y} = 10^{\log z} = z$, bước này cho một phương trình tương đương.

::: example ex:xeq-two-bases
Giải $2^x = 3^{x - 1}$.

Cả hai vế đều dương. Lấy lôgarit thập phân và dùng quy tắc thứ ba:
$$ x \log 2 = (x - 1) \log 3. $$
Đây là một phương trình bậc nhất theo $x$. Gom các số hạng chứa $x$: $x \left(\log 3 - \log 2\right) = \log 3$, nên
$$ x = \frac{\log 3}{\log 3 - \log 2} = \frac{\log 3}{\log 1.5} \approx \frac{0.47712}{0.17609} \approx 2.710. $$
@fig:xeq-two-bases cho thấy giao điểm.
:::

::: figure fig:xeq-two-bases {fig=s18-xeq-two-bases width=0.65}
Các đường cong $y = 2^x$ và $y = 3^{x - 1}$ cắt nhau một lần, tại $x \approx 2.710$, nơi cả hai đều xấp xỉ 6,54. Về bên phải, $3^{x - 1}$ tăng nhanh hơn.
:::

::: example ex:xeq-ratio
Giải $2 \cdot 3^x = 5 \cdot 2^x$.

Chia cả hai vế cho $2 \cdot 2^x > 0$: $\frac{3^x}{2^x} = \left(\frac{3}{2}\right)^x = \frac{5}{2}$. Bây giờ định lý áp dụng được cho một lũy thừa:
$$ x = \log_{1.5} 2.5 = \frac{\log 2.5}{\log 1.5} \approx 2.260. $$
:::

Cách làm của @ex:xeq-ratio thường ngắn hơn: gom mọi lũy thừa chứa $x$ về một vế thành một lũy thừa, rồi dùng @thm:xeq-solve.

::: pitfall pit:xeq-multiply-bases (Gộp $a$ với $b$)
Mai giải $3 \cdot 2^x = 50$ và viết $6^x = 50$. Nhưng $3 \cdot 2^x$ không phải là $6^x$. Số mũ chỉ thuộc về số 2. Với $x = 2$, $3 \cdot 2^2 = 12$ nhưng $6^2 = 36$. Hãy chia cho $a$ trước.
:::

::: pitfall pit:xeq-log-of-sum (Lôgarit của một tổng)
Phương trình $2^x + 2^x = 12$ không trở thành $x \log 2 + x \log 2 = \log 12$, vì $\log (y + z)$ không phải là $\log y + \log z$. Hãy gom trước: $2 \cdot 2^x = 12$, nên $2^x = 6$ và $x = \log_2 6 \approx 2.585$.
:::

::: check chk:xeq-take-logs
1. Giải $4 \cdot 3^x = 100$. Cho đáp số chính xác và một số thập phân.
2. Giải $7 \cdot 0.9^x = -14$.
3. Giải $5^x = 2^{x + 3}$.
4. Một tách trà nguội dần theo $T(t) = 20 + 70 e^{-0.04t}$, với $t$ tính bằng phút. Khi nào trà ở 50 độ C?
:::
