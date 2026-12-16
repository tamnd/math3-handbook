---
title: Thời gian nhân đôi
source: content/S18-exponentials-and-logarithms/10-half-lives/01-hlf-doubling-time.md
source_hash: "5e258218"
translator: agent
reviewed_by: ""
---

Trong Chương 1 một đại lượng nhân đôi sau mỗi bước: các hạt gạo trên bàn cờ, hay một đám vi khuẩn nuôi cấy cứ 20 phút lại phân đôi. Phần lớn các đại lượng trong tự nhiên tăng theo một hệ số khác trong mỗi đơn vị thời gian, chẳng hạn 1,15 trong một giờ hay 1,05 trong một năm. Chúng vẫn nhân đôi, nhưng sau một khoảng thời gian mà ta phải tính. Ta chứng minh rằng khoảng thời gian này không phụ thuộc vào thời điểm bắt đầu.

## Cùng một khoảng thời gian từ mọi thời điểm bắt đầu

Xét một [[exponential-model|mô hình hàm mũ]] $Q(t) = a \cdot b^t$ với [[initial-value|giá trị ban đầu]] $a > 0$ và [[growth-factor|hệ số tăng]] $b > 1$, để $Q$ thể hiện sự [[exponential-growth|tăng trưởng theo hàm mũ]]. Bắt đầu tại một thời điểm $t$, với lượng $Q(t)$. Sau bao lâu thì lượng này nhân đôi?

::: theorem thm:hlf-doubling (Thời gian nhân đôi)
Cho $Q(t) = a \cdot b^t$ với $a > 0$ và $b > 1$. Có đúng một số $T > 0$ sao cho $Q(t + T) = 2\,Q(t)$ với mọi số thực $t$. Số đó là
$$ T = \log_b 2 = \frac{\log 2}{\log b} = \frac{\ln 2}{\ln b}. $$
:::

::: proof
Cố định một thời điểm $t$ và cho $s$ là một số thực. Theo quy tắc của tổng các số mũ (@thm:rexp-laws), $Q(t + s) = a \, b^{t + s} = a \, b^t \, b^s = Q(t) \, b^s$. Số $Q(t) = a \, b^t$ dương, nên ta có thể chia cho nó:
$$ Q(t + s) = 2\,Q(t) \quad \text{khi và chỉ khi} \quad b^s = 2. $$
[[exponential-equation|Phương trình mũ]] $b^s = 2$ không chứa $t$. Theo @thm:xeq-solve nó có đúng một nghiệm, $s = \log_b 2$, [[logarithm|lôgarit]] cơ số $b$ của 2. Vì $2 > 1 = b^0$ và $x \mapsto b^x$ đồng biến (@thm:expf-shape), $s > 0$. Công thức đổi cơ số (@thm:logl-change) cho hai thương.
:::

::: definition def:hlf-doubling-time (Thời gian nhân đôi)
**Thời gian nhân đôi** của một mô hình hàm mũ tăng $Q(t) = a \cdot b^t$ là số $T = \log_b 2$. Trong mỗi khoảng thời gian có độ dài $T$, đại lượng nhân đôi, bất kể thời điểm bắt đầu.
:::

@fig:hlf-same-time minh họa định lý. Mỗi bước có độ dài $T$ trên trục thời gian làm chiều cao của đồ thị nhân đôi.

::: figure fig:hlf-same-time {fig=s18-hlf-same-time width=0.7}
Mô hình $Q(t) = 3 \cdot 1.5^t$ có thời gian nhân đôi $T = \frac{\log 2}{\log 1.5} \approx 1.71$. Từ thời điểm bắt đầu $t = 0.5$, mỗi chiều cao $3.67$, $7.35$, $14.7$ và $29.4$ gấp đôi chiều cao trước nó. Các khoảng cách trên trục thời gian bằng nhau.
:::

::: example ex:hlf-culture (Một đám vi khuẩn nuôi cấy)
Một đám vi khuẩn nuôi cấy tăng 15 % mỗi giờ. Tìm thời gian nhân đôi của nó.

Hệ số tăng là $b = 1.15$. Vậy $T = \frac{\log 2}{\log 1.15} \approx \frac{0.30103}{0.06070} \approx 4.96$ giờ. Kiểm tra: $1.15^{4.96} \approx 2.00$.
:::

Các bước giống hệt cho ta thời gian nhân đôi của tiền. Tiền sinh lãi 5 % một năm, ghép lãi hằng năm, có $b = 1.05$ và $T = \frac{\log 2}{\log 1.05} \approx 14.21$ năm. Đây là câu trả lời cho câu hỏi của Chương 8 (@ex:logl-calculator).

## Thời gian nhân đôi và cơ số 2

::: proposition prop:hlf-base-two (Mô hình với cơ số 2)
Cho $Q(t) = a \cdot b^t$ với $a > 0$, $b > 1$ và thời gian nhân đôi $T$. Khi đó
$$ Q(t) = a \cdot 2^{t/T} \qquad \text{với mọi số thực } t. $$
:::

::: proof
Theo @thm:hlf-doubling, $b^T = 2$. Nâng cả hai vế lên lũy thừa $\frac1T$, và dùng quy tắc lũy thừa của một lũy thừa (@thm:rexp-laws): $b = \left(b^T\right)^{1/T} = 2^{1/T}$. Vậy $b^t = \left(2^{1/T}\right)^t = 2^{t/T}$, và $Q(t) = a \cdot 2^{t/T}$.
:::

Số mũ $\frac{t}{T}$ đếm số lần nhân đôi trong khoảng thời gian $t$. Trong 10 giờ, đám vi khuẩn của @ex:hlf-culture nhân đôi $\frac{10}{4.96} \approx 2.02$ lần, và tăng theo hệ số $2^{2.02} \approx 4.05$.

## Thời gian nhân đôi từ hai lần đo

Ta thường không biết $b$. Ta đo đại lượng hai lần và tìm thời gian nhân đôi từ tỉ số.

::: example ex:hlf-two-counts (Hai lần đếm tế bào)
Một nhà sinh học đếm được 500 tế bào lúc 2 giờ và 4500 tế bào lúc 8 giờ. Giả sử sự tăng trưởng là theo hàm mũ. Tìm thời gian nhân đôi.

Trong 6 giờ số tế bào tăng theo hệ số $\frac{4500}{500} = 9$. Số lần nhân đôi trong 6 giờ là $\log_2 9 = \frac{\log 9}{\log 2} \approx 3.17$. Vậy $T \approx \frac{6}{3.17} \approx 1.89$ giờ.
:::

Cách làm của ví dụ dùng được cho mọi cặp số đo. Nếu $Q$ tăng theo hệ số $F > 1$ trong khoảng thời gian $D$, thì $F = 2^{D/T}$, nên $\frac{D}{T} = \log_2 F$ và
$$ T = \frac{D}{\log_2 F} = \frac{D \log 2}{\log F}. $$
Cùng ý tưởng đó cho thời gian để tăng gấp ba: nó là $T \log_2 3 \approx 1.585\,T$.

::: check chk:hlf-doubling-time
1. Tìm thời gian nhân đôi của $Q(t) = 7 \cdot 1.08^t$, với $t$ tính bằng năm.
2. Một thị trấn tăng từ 20 000 lên 26 000 người trong 6 năm. Giả sử sự tăng trưởng là theo hàm mũ. Tìm thời gian nhân đôi của nó.
3. Thời gian nhân đôi của một mô hình là 3 ngày. Đại lượng tăng theo hệ số nào trong 12 ngày? Trong 1 ngày?
4. Chứng tỏ rằng thời gian để tăng theo hệ số 8 là ba lần thời gian nhân đôi.
:::
