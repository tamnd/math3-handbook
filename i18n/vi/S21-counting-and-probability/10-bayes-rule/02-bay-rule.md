---
title: "Công thức Bayes"
source: content/S21-counting-and-probability/10-bayes-rule/02-bay-rule.md
source_hash: "aeb15d39"
translator: agent
reviewed_by: ""
---

Bảng của @ex:bay-table đã làm ba việc. Nó tìm số người trên mỗi đường đi, nó cộng các đường đi có kết quả dương tính, và nó chia. Mục này viết cùng ba bước đó thành một công thức.

## Công thức

::: theorem thm:bay-rule (Công thức Bayes)
Cho $A$ và $B$ là các biến cố với $0 < P(A) < 1$ và $P(B) > 0$. Khi đó
$$ P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B \mid A) \cdot P(A) + P(B \mid A^{c}) \cdot P(A^{c})}. $$
:::

::: proof
Theo @thm:cnd-swap, $P(A \mid B) \cdot P(B) = P(B \mid A) \cdot P(A)$, nên $P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)}$. Các biến cố $A$ và $A^{c}$ cho một phân hoạch, nên công thức xác suất toàn phần (@thm:cnd-total) cho $P(B) = P(B \mid A) \cdot P(A) + P(B \mid A^{c}) \cdot P(A^{c})$. Thay biểu thức này vào mẫu số.
:::

Công thức này là **công thức Bayes**. Nó cho $P(A \mid B)$ từ ba số $P(A)$, $P(B \mid A)$ và $P(B \mid A^{c})$. Mỗi phần của công thức có một vị trí trong bảng hoặc trong cây.

- Tử số $P(B \mid A) \cdot P(A)$ là xác suất của đường đi qua $A$ đến $B$: những người có bệnh có kết quả dương tính.
- Mẫu số là tổng của hai đường đi kết thúc ở $B$: tất cả những người có kết quả dương tính.

::: example ex:bay-rule-test (Lại là xét nghiệm)
Với $A = I$ và $B = T$, tỉ lệ nền là $P(I) = 0.01$, độ nhạy là $P(T \mid I) = 0.9$, và tỉ lệ dương tính giả là $P(T \mid I^{c}) = 1 - 0.95 = 0.05$. Khi đó
$$ P(I \mid T) = \frac{0.9 \cdot 0.01}{0.9 \cdot 0.01 + 0.05 \cdot 0.99} = \frac{0.009}{0.009 + 0.0495} = \frac{0.009}{0.0585} \approx 0.154. $$
Nhân cả tử số và mẫu số với 10 000 để được $\frac{90}{585}$, phép đếm của bảng.
:::

## Đáp số phụ thuộc vào tỉ lệ nền

Độ nhạy và độ đặc hiệu mô tả xét nghiệm. Tỉ lệ nền mô tả nhóm người. Công thức Bayes cần cả ba, và tỉ lệ nền có thể thay đổi đáp số nhiều hơn xét nghiệm.

::: example ex:bay-groups (Một xét nghiệm, ba nhóm)
Dùng cùng một xét nghiệm, với độ nhạy 90% và độ đặc hiệu 95%, ở ba nhóm.

| Tỉ lệ nền | $P(I \mid T)$ |
|---|---|
| 0.1% | khoảng 0.018 |
| 1% | khoảng 0.154 |
| 10% | $\frac{0.09}{0.09 + 0.045} = \frac{2}{3}$ |

Trong một đợt sàng lọc chung cho người lớn khỏe mạnh, tỉ lệ nền thấp, và hầu hết các kết quả dương tính là dương tính giả. Trong một phòng khám, bệnh nhân đến với các dấu hiệu của bệnh, tỉ lệ nền cao hơn, và một kết quả dương tính có ý nghĩa hơn nhiều.
:::

@fig:bay-rate cho thấy toàn bộ đường cong. Nó tăng nhanh với các tỉ lệ nền nhỏ, rồi tăng chậm hơn.

::: figure fig:bay-rate {fig=s21-bay-rate width=0.85}
Xác suất có bệnh $P(I \mid T)$ sau một kết quả dương tính, với xét nghiệm có độ nhạy 90% và độ đặc hiệu 95%, theo tỉ lệ nền từ 0 đến 0.5. Ở tỉ lệ nền 1%, nó khoảng 0.154, và ở 10%, nó là $\frac{2}{3}$.
:::

::: example ex:bay-casscells (Một câu hỏi cho các bác sĩ)
Năm 1978, các bác sĩ và sinh viên y khoa tại Trường Y Harvard được hỏi câu hỏi này: một bệnh có tỉ lệ nền $\frac{1}{1000}$, và một xét nghiệm cho bệnh này có tỉ lệ dương tính giả 5%. Khả năng để một người có kết quả dương tính có bệnh là bao nhiêu? Lấy độ nhạy bằng 1. Khi đó
$$ P(I \mid T) = \frac{1 \cdot 0.001}{1 \cdot 0.001 + 0.05 \cdot 0.999} = \frac{0.001}{0.05095} \approx 0.020. $$
Trong 100 000 người, 100 người có bệnh và có kết quả dương tính, và khoảng 4995 người khỏe mạnh cũng có kết quả dương tính. Câu trả lời phổ biến nhất là 95% [@casscells1978; @manrai2014]. Phần ghi chú kể câu chuyện này.
:::

::: pitfall pit:bay-swap (Hai câu hỏi khác nhau)
“Xét nghiệm dương tính ở 90% người có bệnh” và “90% người có xét nghiệm dương tính có bệnh” nghe giống nhau. Câu thứ nhất là $P(T \mid I)$, một tính chất của xét nghiệm. Câu thứ hai là $P(I \mid T)$, và nó phụ thuộc vào tỉ lệ nền. Công thức Bayes là cây cầu từ câu thứ nhất đến câu thứ hai, và cây cầu đó cần $P(I)$.
:::

::: check chk:bay-rule
1. $P(A) = 0.2$, $P(B \mid A) = 0.7$ và $P(B \mid A^{c}) = 0.1$. Tìm $P(B)$ và $P(A \mid B)$.
2. Một xét nghiệm có độ nhạy 99% và độ đặc hiệu 99%, và tỉ lệ nền là 1%. Tìm $P(I \mid T)$.
3. Trong @ex:bay-rule-test, số nào trong công thức là số 495 của bảng chia cho 10 000?
:::
