---
title: "Các hộp rỗng và người sưu tầm phiếu"
source: content/D15-randomized-algorithms/02-balls-into-bins/06-bins-empty.md
source_hash: "4f210d4a"
translator: agent
reviewed_by: ""
---

Hai mục vừa rồi nghiên cứu hộp đầy nhất. Mục này nghiên cứu các hộp rỗng. Sau $m$ viên bi, bao nhiêu hộp vẫn rỗng, và cần bao nhiêu viên bi để không còn hộp nào rỗng? Trong một [[hash-table|bảng băm]] với $m$ khóa trong $n$ ô, [[load-factor|hệ số tải]] là $\alpha = m/n$, và câu hỏi thứ nhất hỏi có bao nhiêu ô không được dùng.

::: proposition prop:bins-empty (Các hộp rỗng) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Bỏ $m \ge 1$ viên bi vào $n \ge 1$ hộp như trong @def:bins-model, và gọi $Z$ là số hộp rỗng. Khi đó

$$ \mathbb{E}Z = n\Bigl(1 - \frac{1}{n}\Bigr)^{m} , $$ {#eq:bins-empty-mean}

và với mỗi $c > 0$

$$ \mathbb{P}\bigl(|Z - \mathbb{E}Z| \ge c\sqrt{m}\bigr) \le 2e^{-2c^2} . $$ {#eq:bins-empty-tail}
:::

::: proof
Hộp $j$ rỗng khi không viên nào trong $m$ viên bi đi vào nó. Các viên bi độc lập, và mỗi viên không vào hộp $j$ với xác suất $1 - \frac{1}{n}$. Vậy hộp $j$ rỗng với xác suất $(1 - \frac{1}{n})^m$. Số $Z$ là tổng của $n$ biến chỉ thị của các biến cố này, và tính tuyến tính của kỳ vọng (@thm:linearity-expectation) cho @eq:bins-empty-mean.

Về phần đuôi, gọi $B_t \in \{1, \dots, n\}$ là hộp của viên bi $t$. Các $B_t$ độc lập, mỗi biến nhận giá trị trong một tập hữu hạn, và $Z = F(B_1, \dots, B_m)$ với một hàm $F$. Nếu ta đổi một tọa độ $B_t$, một viên bi chuyển từ một hộp sang hộp khác. Việc này làm nhiều nhất một hộp trở thành rỗng và nhiều nhất một hộp hết rỗng, nên $Z$ thay đổi nhiều nhất $1$. Bất đẳng thức hiệu bị chặn (@thm:expo-bounded-differences, D4, Chương 7) với $c_t = 1$ cho mỗi $t$ và $C = m$ cho
$$ \mathbb{P}(Z - \mathbb{E}Z \ge c\sqrt{m}) \le e^{-2c^2 m/m} = e^{-2c^2} , $$
và cùng cận đó cho $\mathbb{P}(Z - \mathbb{E}Z \le -c\sqrt{m})$. Cận hợp (@thm:union-bound) trên hai biến cố cho @eq:bins-empty-tail.
:::

Vì $1 - \frac{1}{n} \le e^{-1/n}$, trung bình nhiều nhất là $ne^{-m/n} = ne^{-\alpha}$. Khi $n$ lớn và hệ số tải $\alpha$ cố định, tỷ lệ các hộp rỗng tiến tới $e^{-\alpha}$. Với $\alpha = 1$, giới hạn này là $e^{-1} = 0.368$. Mô hình Poisson của @sec:bins-poisson cho ngay cùng con số này: một tải $\operatorname{Poisson}(\alpha)$ bằng $0$ với xác suất $e^{-\alpha}$.

::: example ex:bins-empty-thousand (Các hộp rỗng trong một nghìn hộp)
Cho $m = n = 1000$. Khi đó $\mathbb{E}Z = 1000 \cdot 0.999^{1000} = 367.695$, và lần chạy của @sec:bins-opening để lại $367$ hộp rỗng. Với $c = 2$ ta được $c\sqrt{m} = 63.2$. Vậy $|Z - 367.695| < 63.2$ sai với xác suất nhiều nhất là $2e^{-8} = 6.70925 \cdot 10^{-4}$. Cận này không chặt. Bất đẳng thức hiệu bị chặn chỉ dùng việc một viên bi làm $Z$ thay đổi nhiều nhất $1$, và nó không dùng nhận xét rằng phần lớn các lần chuyển làm $Z$ thay đổi $0$.
:::

Bây giờ hãy tiếp tục bỏ bi cho đến khi không còn hộp nào rỗng. Gọi $T$ là số viên bi cần cho việc này. Đây là bài toán người sưu tầm phiếu: mỗi gói ngũ cốc chứa ngẫu nhiên một trong $n$ loại phiếu, và $T$ là số gói ngũ cốc ta phải mua để có đủ $n$ loại phiếu. Trong D1, Chương 15, @prop:coupon-collector chứng minh rằng $\mathbb{E}T = nH_n$, trong đó $H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$. Vì $\ln n \le H_n \le \ln n + 1$, trung bình là $n\ln n + O(n)$. Đuôi phía trên trung bình giảm nhanh.

::: proposition prop:bins-coupon-tail (Đuôi của người sưu tầm phiếu) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Bỏ bi từng viên một vào $n \ge 1$ hộp, mỗi viên bi vào một hộp được chọn ngẫu nhiên đều và độc lập với các viên bi khác. Gọi $T$ là số viên bi được bỏ cho đến khi không còn hộp nào rỗng. Khi đó với mỗi số nguyên $t \ge 0$,

$$ \mathbb{P}(T > t) \le n\Bigl(1 - \frac{1}{n}\Bigr)^{t} . $$ {#eq:bins-coupon-tail}

Nói riêng, với mỗi số thực $c \ge 0$ và mỗi số nguyên $t \ge n\ln n + cn$, $\mathbb{P}(T > t) \le e^{-c}$.
:::

::: proof
Ta có $T > t$ khi và chỉ khi có hộp vẫn rỗng sau $t$ viên bi đầu tiên. Các viên bi này tuân theo @def:bins-model với $m = t$. Theo cận hợp trên $n$ hộp, và theo bước đầu tiên trong chứng minh của @prop:bins-empty, $\mathbb{P}(T > t) \le n(1 - \frac{1}{n})^t$. Với $t \ge n\ln n + cn$, ta dùng $1 - \frac{1}{n} \le e^{-1/n}$:
$$ n\Bigl(1 - \frac{1}{n}\Bigr)^{t} \le n e^{-t/n} \le n e^{-\ln n - c} = e^{-c} . $$
:::

Xác suất để $T$ nhỏ hơn trung bình của nó nhiều cũng nhỏ, nhưng chứng minh cần một công cụ khác. @exr:bins-coupon-lower dùng bất đẳng thức Chebyshev để chứng minh rằng $T \ge n\ln n - cn$ với xác suất ít nhất là $1 - \pi^2/(6c^2)$.

::: example ex:bins-die (Tung một con xúc xắc)
Một con xúc xắc có $n = 6$ mặt. Số lần tung trung bình để mọi mặt đều đã xuất hiện là $6H_6 = 6 \cdot \frac{49}{20} = \frac{147}{10} = 14.7$, còn $6\ln 6 = 10.75$. Đuôi chính xác suy ra từ nguyên lý bao hàm và loại trừ trên tập các mặt còn thiếu:
$$ \mathbb{P}(T > t) = \sum_{j=1}^{6} (-1)^{j+1}\binom{6}{j}\Bigl(1 - \frac{j}{6}\Bigr)^{t} . $$
Bảng dưới đây so sánh nó với @eq:bins-coupon-tail và với $e^{-c}$, cho số nguyên $t \ge 6\ln 6 + 6c$ nhỏ nhất.

| $c$ | $t$ | $\mathbb{P}(T > t)$ chính xác | $6(5/6)^t$ | $e^{-c}$ |
| --- | --- | --- | --- | --- |
| $1$ | $17$ | $0.255368$ | $0.270439$ | $0.367879$ |
| $2$ | $23$ | $0.089235$ | $0.090570$ | $0.135335$ |
| $3$ | $29$ | $0.030214$ | $0.030332$ | $0.049787$ |

Cận hợp $6(5/6)^t$ gần với giá trị chính xác. Số hạng đầu tiên của tổng bao hàm và loại trừ là cận hợp, và các số hạng khác nhỏ, vì hiếm khi hai mặt cùng thiếu.
:::

::: pitfall pit:bins-coupon-mean (Trung bình không phải là hạn chót)
Trung bình $nH_n$ không phải là một thời điểm mà đến lúc đó mọi hộp đều có bi với xác suất cao. Với con xúc xắc, $\mathbb{P}(T > 14) = 0.417$, dù $14$ gần với trung bình $14.7$. Để chắc chắn với xác suất $1 - e^{-c}$, ta cần thêm $cn$ viên bi của @prop:bins-coupon-tail.
:::

::: check chk:bins-empty

1. Bỏ $m = 2n$ viên bi vào $n$ hộp với $n$ lớn. Tỷ lệ các hộp vẫn rỗng vào khoảng bao nhiêu?
2. Trong chứng minh của @prop:bins-empty, vì sao việc chuyển một viên bi làm $Z$ thay đổi nhiều nhất $1$?
3. Với $n = 100$ hộp, @prop:bins-coupon-tail cần bao nhiêu viên bi để mọi hộp đều có bi với xác suất ít nhất là $0.99$?
:::
