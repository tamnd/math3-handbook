---
title: "Học từ thêm bằng chứng"
source: content/S21-counting-and-probability/10-bayes-rule/04-bay-update.md
source_hash: "3cd00f30"
translator: agent
reviewed_by: ""
---

Một bác sĩ thấy một kết quả dương tính với một bệnh hiếm thường yêu cầu một xét nghiệm thứ hai. Sau xét nghiệm thứ nhất, xác suất có bệnh là khoảng 15%. Sau một kết quả dương tính thứ hai, xác suất đó là bao nhiêu? Công thức Bayes lại trả lời câu hỏi này, với một điểm xuất phát mới.

## Một xét nghiệm thứ hai

Trước xét nghiệm thứ nhất, xác suất có bệnh là tỉ lệ nền. Sau xét nghiệm thứ nhất, nó là $P(I \mid T)$. Với xét nghiệm thứ hai, số mới này thay thế cho tỉ lệ nền. Xác suất trước khi có bằng chứng được gọi là xác suất tiên nghiệm, và xác suất sau khi có bằng chứng được gọi là xác suất hậu nghiệm. Xác suất hậu nghiệm của một bước là xác suất tiên nghiệm của bước tiếp theo.

Điều này đúng khi hai kết quả là độc lập đối với mỗi người có bệnh và đối với mỗi người khỏe mạnh. Ví dụ, xét nghiệm thứ hai có thể là một xét nghiệm khác, được làm ở một phòng thí nghiệm khác. Ta giả thiết điều này trong mục này.

::: example ex:bay-second (Hai kết quả dương tính)
Lấy xét nghiệm của @ex:bay-table, với độ nhạy 90% và độ đặc hiệu 95%. Sau một kết quả dương tính, $P(I \mid T) = \frac{90}{585} = \frac{2}{13}$. Sau một kết quả dương tính thứ hai,
$$ P(I \mid T_1 \cap T_2) = \frac{0.9 \cdot \frac{2}{13}}{0.9 \cdot \frac{2}{13} + 0.05 \cdot \frac{11}{13}} = \frac{1.8}{1.8 + 0.55} = \frac{36}{47} \approx 0.77. $$
Một phép đếm cho cùng kết quả. Lấy 1 000 000 người. Trong 10 000 người có bệnh, 9000 người có kết quả thứ nhất dương tính và 8100 người trong số này có kết quả thứ hai dương tính. Trong 990 000 người khỏe mạnh, 49 500 người có kết quả thứ nhất dương tính và 2475 người trong số này có kết quả thứ hai dương tính. Vì vậy $\frac{8100}{8100 + 2475} = \frac{8100}{10\,575} = \frac{36}{47}$.
:::

Một kết quả dương tính đã làm tăng xác suất từ 1% lên khoảng 15%. Một kết quả dương tính thứ hai làm tăng nó lên khoảng 77%, và một kết quả thứ ba lên khoảng 98%. @fig:bay-update cho thấy các bước.

::: figure fig:bay-update {fig=s21-bay-update width=0.75}
Xác suất có bệnh trước mọi xét nghiệm và sau một, hai và ba kết quả dương tính, với xét nghiệm có độ nhạy 90% và độ đặc hiệu 95% và tỉ lệ nền 1%. Các cột là 0.01, khoảng 0.15, khoảng 0.77 và khoảng 0.98.
:::

::: pitfall pit:bay-same-cause (Các kết quả không độc lập)
Nếu xét nghiệm thứ hai lặp lại xét nghiệm thứ nhất trên cùng một mẫu máu ở cùng một phòng thí nghiệm, một sai lầm có thể đến từ một nguyên nhân không thay đổi. Một ví dụ là một chất trong máu của người này. Khi đó một người khỏe mạnh có một kết quả dương tính giả có khả năng cao có kết quả dương tính giả thứ hai. Khi đó quy tắc của @ex:bay-second cho một xác suất quá cao. Hai kết quả có cùng nguyên nhân gần như chỉ được tính là một kết quả.
:::

## Tỉ số cược

Các bước của @ex:bay-second dễ hơn khi dùng tỉ số cược.

::: definition def:bay-odds (Tỉ số cược) {lean="none: the school name for the quotient P(A) / P(A^c)"}
Cho $A$ là một biến cố với $P(A) < 1$. **Tỉ số cược** của $A$ là số
$$ \frac{P(A)}{P(A^{c})} = \frac{P(A)}{1 - P(A)}. $$
Ta thường viết tỉ số cược $\frac{a}{b}$ là “$a$ so với $b$”. Với một xét nghiệm có xác suất dương tính giả $P(T \mid I^{c}) > 0$, **tỉ số khả năng** của một kết quả dương tính là số $\frac{P(T \mid I)}{P(T \mid I^{c})}$, độ nhạy chia cho tỉ lệ dương tính giả.
:::

Tỉ số cược $a$ so với $b$ cho xác suất $\frac{a}{a + b}$. Ví dụ, một xác suất $\frac{1}{4}$ cho tỉ số cược 1 so với 3, và tỉ số cược 2 so với 11 cho xác suất $\frac{2}{13}$.

::: theorem thm:bay-odds (Công thức Bayes với tỉ số cược) {lean="none: a quotient of two cases of Bayes' rule in a finite probability space"}
Cho $0 < P(I) < 1$, và cho $P(T) > 0$ và $P(T \mid I^{c}) > 0$. Khi đó
$$ \frac{P(I \mid T)}{P(I^{c} \mid T)} = \frac{P(T \mid I)}{P(T \mid I^{c})} \cdot \frac{P(I)}{P(I^{c})}. $$
Nói bằng lời, tỉ số cược sau kết quả bằng tỉ số khả năng nhân với tỉ số cược trước kết quả.
:::

::: proof
Theo @thm:cnd-swap, $P(I \mid T) \cdot P(T) = P(T \mid I) \cdot P(I)$ và $P(I^{c} \mid T) \cdot P(T) = P(T \mid I^{c}) \cdot P(I^{c})$. Số thứ hai là số dương. Chia đẳng thức thứ nhất cho đẳng thức thứ hai. Thừa số $P(T)$ được giản ước.
:::

::: example ex:bay-odds-steps (Các bước với tỉ số cược)
Với xét nghiệm có độ nhạy 90% và độ đặc hiệu 95%, tỉ số khả năng của một kết quả dương tính là $\frac{0.9}{0.05} = 18$. Tỉ lệ nền 1% cho tỉ số cược 1 so với 99.

- Sau một kết quả dương tính: $18 \cdot \frac{1}{99} = \frac{2}{11}$, tỉ số cược 2 so với 11, nên xác suất là $\frac{2}{13}$.
- Sau hai kết quả dương tính: $18 \cdot \frac{2}{11} = \frac{36}{11}$, nên xác suất là $\frac{36}{47}$.
- Sau ba kết quả dương tính: $18 \cdot \frac{36}{11} = \frac{648}{11}$, nên xác suất là $\frac{648}{659} \approx 0.98$.

Mỗi kết quả dương tính nhân tỉ số cược với 18.
:::

Một kết quả âm tính có tỉ số khả năng $\frac{P(T^{c} \mid I)}{P(T^{c} \mid I^{c})} = \frac{0.1}{0.95} = \frac{2}{19}$, nhỏ hơn 1. Nó chia tỉ số cược cho 9.5. Một kết quả có tỉ số khả năng bằng 1 không thay đổi tỉ số cược. Một kết quả như vậy không cho ta biết gì về bệnh.

::: check chk:bay-update
1. Đổi các xác suất $\frac{1}{5}$ và $\frac{9}{10}$ thành tỉ số cược, và tỉ số cược 3 so với 7 thành một xác suất.
2. Một xét nghiệm có độ nhạy 80% và độ đặc hiệu 90%. Tìm tỉ số khả năng của một kết quả dương tính và của một kết quả âm tính.
3. Với xét nghiệm của câu 2 và tỉ lệ nền 5%, tìm xác suất có bệnh sau hai kết quả dương tính, bằng tỉ số cược.
:::
