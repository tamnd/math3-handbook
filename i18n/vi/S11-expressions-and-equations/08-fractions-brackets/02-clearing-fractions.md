---
title: Khử mẫu
source: content/S11-expressions-and-equations/08-fractions-brackets/02-clearing-fractions.md
source_hash: "36149202"
translator: agent
reviewed_by: ""
---

Một phần ba của một số cộng với một phần tư của số đó được 7. Số đó là bao nhiêu? Phương trình là $\frac{x}{3} + \frac{x}{4} = 7$. @fig:fra-bar-thirds vẽ nó thành một [[bar-model|mô hình thanh]]. Chia thanh $x$ thành 12 phần bằng nhau, vì 12 là bội của 3 và của 4. Một phần ba thanh là 4 phần, và một phần tư thanh là 3 phần. Gộp lại là 7 phần, và chúng bằng 7, nên mỗi phần là 1. Số cần tìm là 12.

::: figure fig:fra-bar-thirds {fig=s11-fra-bar-thirds width=0.8}
Thanh $x$ chia thành 12 phần bằng nhau. Các vạch đậm chia nó thành ba phần bằng nhau. Một phần ba là 4 phần và một phần tư là 3 phần, nên $\frac{x}{3} + \frac{x}{4}$ là 7 phần. 7 phần này bằng 7, nên một phần bằng 1 và $x = 12$.
:::

Mỗi phần của thanh có độ lớn $\frac{x}{12}$. Đếm theo các phần mười hai cũng là nhân với 12. Hãy làm như vậy với phương trình: nhân hai vế với 12. Mỗi phân số trở thành một bội nguyên của $x$, như @fig:fra-times12 cho thấy.

::: figure fig:fra-times12 {fig=s11-fra-times12 width=0.6}
Nhân mỗi hạng tử của $\frac{x}{3} + \frac{x}{4} = 7$ với 12. Khi đó $12 \cdot \frac{x}{3} = 4x$, $12 \cdot \frac{x}{4} = 3x$ và $12 \cdot 7 = 84$. Phương trình mới không có phân số.
:::

Phương trình mới là $4x + 3x = 84$, nên $7x = 84$ và $x = 12$. Nhân hai vế với một số khác 0 cho một phương trình tương đương, nên các nghiệm không thay đổi.

::: definition def:fra-clear (Khử mẫu) {lean="none: a name for a step; the fact behind it is that multiplying both sides by a nonzero number gives an equivalent equation"}
**Khử mẫu** một phương trình là nhân hai vế với một bội chung của tất cả các mẫu số. Bạn nhân mọi hạng tử ở cả hai vế. Phương trình mới không có phân số và có cùng các nghiệm.
:::

Bội chung nào cũng dùng được, nhưng bội chung nhỏ nhất giữ cho các số nhỏ. Với $\frac{x}{3} + \frac{x}{4} = 7$, bạn cũng có thể nhân với 24. Khi đó bạn được $8x + 6x = 168$, và lại có $x = 12$.

::: example ex:fra-clear (Khử mẫu, khai triển, giải)
Giải $\frac{x + 1}{2} - \frac{x}{5} = 2$.

Các mẫu số là 2 và 5. Bội chung nhỏ nhất của chúng là 10.

$$
\begin{aligned} \frac{x + 1}{2} - \frac{x}{5} &= 2 && \text{phương trình} \\ 5(x + 1) - 2x &= 20 && \text{nhân mọi hạng tử với } 10 \\ 5x + 5 - 2x &= 20 && \text{khai triển dấu ngoặc} \\ 3x + 5 &= 20 && \text{thu gọn các hạng tử đồng dạng} \\ 3x &= 15 && \text{trừ } 5 \\ x &= 5 && \text{chia cho } 3 \end{aligned}
$$

Thử lại: $\frac{5 + 1}{2} - \frac{5}{5} = 3 - 1 = 2$.
:::

## Mọi hạng tử, kể cả các số nguyên

Để khử mẫu, bạn nhân từng vế, và mỗi vế là một tổng các hạng tử. Vậy mọi hạng tử đều được nhân, kể cả hạng tử không có phân số. @fig:fra-every-term giải thích lý do với $\frac{x}{2} + 3 = 5$. Hai bản của vế trái là $x + 6$, và hai bản của vế phải là 10.

::: figure fig:fra-every-term {fig=s11-fra-every-term width=0.85}
(a) Hai vế của $\frac{x}{2} + 3 = 5$ vẽ thành các thanh. (b) Hai bản của mỗi vế. Vế trái gấp đôi thành $x + 6$, không phải $x + 3$. Vế phải gấp đôi thành $10$.
:::

::: pitfall pit:fra-every-term (Nhân mọi hạng tử)
Khi giải $\frac{x}{2} + 3 = 5$, một số người học nhân phân số với 2 mà quên số 3. Họ viết $x + 3 = 10$ và được $x = 7$. Thử lại: $\frac{7}{2} + 3 = 6.5$, không phải 5. Phương trình đúng là $x + 6 = 10$, nên $x = 4$. Thử lại: $2 + 3 = 5$.
:::

## Gạch phân số là một dấu ngoặc

Phân số $\frac{x + 1}{2}$ là một nửa của cả tổng $x + 1$. Gạch phân số đóng vai trò một dấu ngoặc bao quanh tử số: $\frac{x + 1}{2} = \frac{1}{2}(x + 1)$. Nó không phải là $\frac{x}{2} + 1$. @fig:fra-numerator so sánh hai biểu thức với $x = 6$.

::: figure fig:fra-numerator {fig=s11-fra-numerator width=0.7}
Với $x = 6$, một nửa của thanh $x + 1$ là $\frac{7}{2}$. Thanh $\frac{x}{2} + 1$ là $3 + 1 = 4$. Hai biểu thức có giá trị khác nhau.
:::

Khi khử mẫu, hãy giữ dấu ngoặc. Nhân $\frac{x - 3}{3}$ với 6, bạn được $2(x - 3)$, tức là $2x - 6$.

::: pitfall pit:fra-numerator (Giữ dấu ngoặc quanh tử số)
Trong $\frac{x}{2} - \frac{x - 3}{3} = 1$, hãy nhân với 6. Hạng tử thứ hai trở thành $-2(x - 3) = -2x + 6$. Nếu bạn bỏ dấu ngoặc và viết $-2x - 3$ hoặc $-2x - 6$, đáp số sẽ sai. Hãy viết dấu ngoặc trước, rồi khai triển nó. Phương trình đúng là $3x - 2x + 6 = 6$, nên $x = 0$. Thử lại: $0 - \frac{-3}{3} = 1$.
:::

## Phương trình, không phải biểu thức

Bạn có thể nhân hai vế của một phương trình, vì hai vế thay đổi theo cùng một cách. Bạn không thể nhân một biểu thức mà vẫn giữ nguyên giá trị của nó.

::: example ex:fra-not-expression (Không dùng cho biểu thức)
Biểu thức $\frac{x}{3} + 2$ có giá trị 3 khi $x = 3$. Nếu bạn “khử mẫu” và viết $x + 6$, thì giá trị khi $x = 3$ là 9. Các biểu thức $\frac{x}{3} + 2$ và $x + 6$ không tương đương. Để thu gọn một biểu thức có phân số, hãy viết nó với một mẫu số chung: $\frac{x}{3} + 2 = \frac{x + 6}{3}$.
:::

::: check chk:fra-clear
1. Giải $\frac{x}{2} + \frac{x}{5} = 14$.
2. Giải $\frac{x}{3} - 1 = \frac{x}{4}$.
3. Giải $\frac{x - 4}{3} = 2$. Điều gì xảy ra với dấu ngoặc quanh tử số?
:::
