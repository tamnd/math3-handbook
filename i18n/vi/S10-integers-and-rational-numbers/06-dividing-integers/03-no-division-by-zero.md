---
title: "Không chia cho số không"
source: content/S10-integers-and-rational-numbers/06-dividing-integers/03-no-division-by-zero.md
source_hash: "b1ccfbda"
translator: agent
reviewed_by: ""
---

Hãy bấm $5 \div 0$ trên máy tính cầm tay. Máy báo lỗi, hoặc hiện chữ E. Phần lớn mọi người học ở trường rằng “không được chia cho 0”. Nhưng vì sao? Định nghĩa của thương cho câu trả lời. Để tìm $5 \div 0$, hãy hỏi “số nào nhân với 0 thì được 5?”. Theo Chương 5, mọi số nhân với 0 đều bằng 0. Vậy không số nào nhân với 0 được 5, như @fig:idv-zero cho thấy.

::: figure fig:idv-zero {fig=s10-idv-zero width=0.8}
Nhân với 0 đưa mọi số về 0. Không mũi tên nào tới 5, nên không có số $c$ nào mà $c \times 0 = 5$.
:::

::: proposition prop:idv-no-zero (Không có thương khi chia cho số không)
Cho $a$ là một số khác 0. Khi đó không có số $c$ nào mà $c \times 0 = a$. Vậy $a \div 0$ không có giá trị.
:::

::: proof
Với mọi số $c$, $c \times 0 = 0$, theo Chương 5. Vì $a$ khác 0, $c \times 0$ không bao giờ bằng $a$. Vậy không số nào thỏa mãn định nghĩa của $a \div 0$.
:::

Còn $0 \div 0$ thì sao? Hãy hỏi “số nào nhân với 0 thì được 0?”. Lần này vấn đề ngược lại. Mọi số đều thỏa mãn: $3 \times 0 = 0$, $(-7) \times 0 = 0$, và $1 \times 0 = 0$. Một thương phải là một số, nhưng ở đây không số nào tốt hơn các số khác. Vậy $0 \div 0$ cũng không có giá trị.

::: proposition prop:idv-zero-over-zero (Mọi số đều thỏa mãn c nhân 0 bằng 0)
Với mọi số $c$, $c \times 0 = 0$. Vậy câu hỏi “số nào nhân với 0 thì được 0?” không có một câu trả lời duy nhất, và $0 \div 0$ không có giá trị.
:::

::: proof
Câu thứ nhất là quy tắc $c \times 0 = 0$ ở Chương 5. Vậy cả hai số 1 và 2 đều thỏa mãn câu hỏi, và chúng khác nhau. Một thương là số duy nhất thỏa mãn, nên không có thương.
:::

Vậy ta không bao giờ chia cho 0. Đó là lý do định nghĩa của $a \div b$ nói “trong đó $b$ khác 0”. Nhưng chia 0 cho một số khác thì được: $0 \div (-6) = 0$, vì $0 \times (-6) = 0$.

::: example ex:idv-zero (Thương có số 0)
1. $0 \div 8 = 0$ và $0 \div (-8) = 0$.
2. $(-8) \div 0$ không có giá trị.
3. $0 \div 0$ không có giá trị.
4. $(-8) \div (4 + (-4))$ không có giá trị, vì $4 + (-4) = 0$.
:::

::: example ex:idv-zero-non (Một ví dụ sai)
Mia viết $5 \div 0 = 0$. Bạn ấy kiểm tra: $0 \times 0 = 0$, không phải 5. Vậy 0 không phải là thương. Ben viết $5 \div 0 = 5$. Bạn ấy kiểm tra: $5 \times 0 = 0$, không phải 5. Không số nào qua được phép kiểm tra, nên $5 \div 0$ không có giá trị.
:::

## Chia cho các số gần 0

Vì sao không chọn một số rất lớn làm giá trị của $1 \div 0$? Hãy xem điều gì xảy ra khi số chia tiến lại gần 0. Bảng cho thấy 1 chia cho các số dương nhỏ và các số âm nhỏ.

| Số chia | $0.1$ | $0.01$ | $0.001$ | $-0.001$ | $-0.01$ | $-0.1$ |
| --- | --- | --- | --- | --- | --- | --- |
| $1 \div$ số chia | $10$ | $100$ | $1{,}000$ | $-1{,}000$ | $-100$ | $-10$ |

Từ phía bên phải của 0, các thương lớn dần không giới hạn. Từ phía bên trái, chúng là số âm và độ lớn của chúng tăng không giới hạn. Không số nào có thể là giá trị của $1 \div 0$. Ngay cả ý tưởng “một số rất lớn” cũng không dùng được, vì dấu ở hai phía khác nhau.

::: example ex:idv-method-zero (Thương có giá trị không?)
Hãy xét xem $(-6) \div (2 - 2)$ và $(2 - 2) \div (-6)$ có giá trị không.

Bước 1. Tính các số trong ngoặc trước: $2 - 2 = 0$.

Bước 2. Nhìn số chia của mỗi thương. Trong $(-6) \div (2 - 2)$ số chia là 0. Trong $(2 - 2) \div (-6)$ số chia là $-6$.

Bước 3. Số chia bằng 0 thì không có giá trị. Vậy $(-6) \div (2 - 2)$ không có giá trị.

Bước 4. Thương còn lại là $0 \div (-6) = 0$. Kiểm tra: $0 \times (-6) = 0$.
:::

::: pitfall pit:idv-hidden-zero (Số chia có thể là số 0 trá hình)
Số chia $5 + (-5)$, hay $3 - 3$, hay $(-2) \times 0$, đều bằng 0. Trước khi chia cho một biểu thức, hãy tính giá trị của nó. Nếu giá trị đó bằng 0, thương không có giá trị.
:::

::: check chk:idv-no-division-by-zero
1. Những thương nào sau đây có giá trị: $0 \div (-3)$, $(-3) \div 0$, $0 \div 0$?
2. Dùng một phép nhân để giải thích vì sao $(-4) \div 0$ không có giá trị.
3. Tính $1 \div (-0.001)$ và $1 \div 0.001$.
4. $10 \div (7 + (-7))$ có giá trị không? Hãy giải thích.
:::
