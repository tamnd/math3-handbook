---
title: Phương pháp thế trong các câu chuyện
source: content/S14-linear-functions/07-substitution-method/04-sub-stories.md
source_hash: "3db8fbea"
translator: agent
reviewed_by: ""
---

Nhiều câu chuyện cho một đại lượng theo một đại lượng khác. Chẳng hạn “chiều dài kém ba lần chiều rộng 4 m”, “giá vé người lớn gấp đôi giá vé trẻ em”, “các viên bi được chia theo tỉ số $3 : 5$”. Một câu như vậy cho một phương trình đã được giải sẵn theo một ẩn. Vì vậy phương pháp thế thường là cách làm tự nhiên cho một câu chuyện. Trong mục này, ta giải các câu chuyện bằng phương pháp thế, và chứng minh một quy tắc chia theo một tỉ số.

## Một thửa ruộng

@fig:sub-field cho thấy một thửa ruộng mà hai cạnh của nó được liên hệ với nhau bằng một câu.

::: figure fig:sub-field {fig=s14-sub-field width=0.55}
Một thửa ruộng có chiều rộng $x$ m và chiều dài $y = 3x - 4$ m. Chu vi của nó là 64 m. Phép thế cho $x = 9$ và $y = 23$.
:::

::: example ex:sub-field (Thửa ruộng)
Một thửa ruộng có dạng hình chữ nhật. Chiều dài của nó kém ba lần chiều rộng 4 m, và chu vi của nó là 64 m. Tìm chiều rộng và chiều dài của thửa ruộng.

Bước 1. Gọi chiều rộng là $x$ m và chiều dài là $y$ m. Các dữ kiện cho $y = 3x - 4$ và $2x + 2y = 64$. Phương trình thứ nhất đã được giải theo $y$.

Bước 2. Thế: $2x + 2(3x - 4) = 64$.

Bước 3. Khai triển: $2x + 6x - 8 = 64$, nên $8x = 72$ và $x = 9$.

Bước 4. Khi đó $y = 3 \times 9 - 4 = 23$.

Thử lại trong câu chuyện: $3 \times 9 - 4 = 23$, và $2 \times 9 + 2 \times 23 = 18 + 46 = 64$. Thửa ruộng rộng 9 m và dài 23 m.
:::

## Chia theo một tỉ số

Trong S9, ta đã chia một đại lượng theo một [[ratio|tỉ số]] bằng mô hình thanh. Chia $s$ theo tỉ số $a : b$ nghĩa là tìm $x$ và $y$ với $x + y = s$ và $x : y = a : b$. Điều kiện thứ hai nói rằng $\frac{x}{y} = \frac{a}{b}$, tức là $bx = ay$. Phương pháp thế cho một quy tắc dùng được cho mọi cách chia như vậy.

::: proposition prop:sub-ratio (Chia theo một tỉ số)
Cho $a$ và $b$ là các số dương, và cho $s$ là một số. Hệ $x + y = s$, $bx = ay$ có đúng một nghiệm:
$$x = \frac{as}{a + b}, \qquad y = \frac{bs}{a + b}.$$
:::

::: proof
Vì $a \neq 0$, phương trình $bx = ay$ cho $y = \frac{bx}{a}$. Thế vào $x + y = s$: $x + \frac{bx}{a} = s$. Nhân cả hai vế với $a$: $ax + bx = as$, tức là $(a + b)x = as$. Vì $a + b$ dương nên nó khác 0, do đó $x = \frac{as}{a + b}$ là nghiệm duy nhất. Khi đó
$$y = \frac{b}{a} \times \frac{as}{a + b} = \frac{bs}{a + b}.$$
Mỗi bước đều làm ngược lại được, nên theo @thm:sub-works, cặp này là nghiệm duy nhất của hệ.
:::

Quy tắc nói rằng: chia $s$ thành $a + b$ phần bằng nhau, cho $x$ lấy $a$ phần và cho $y$ lấy $b$ phần. Đây chính là mô hình thanh của S9, như @fig:sub-ratio cho thấy.

::: figure fig:sub-ratio {fig=s14-sub-ratio width=0.75}
Chia 40 theo tỉ số $3 : 5$. Thanh có $3 + 5 = 8$ phần bằng nhau, và mỗi phần là $40 \div 8 = 5$. Vậy hai phần chia là $3 \times 5 = 15$ và $5 \times 5 = 25$.
:::

::: example ex:sub-ratio (Viên bi)
Lan và Bao chia nhau 40 viên bi theo tỉ số $3 : 5$. Mỗi bạn được bao nhiêu viên?

Bước 1. Gọi số bi Lan được là $x$ và số bi Bao được là $y$. Khi đó $x + y = 40$ và $5x = 3y$, nên $y = \frac{5x}{3}$.

Bước 2. Thế: $x + \frac{5x}{3} = 40$.

Bước 3. Nhân với 3: $3x + 5x = 120$, nên $8x = 120$ và $x = 15$.

Bước 4. Khi đó $y = \frac{5 \times 15}{3} = 25$.

Thử lại: $15 + 25 = 40$, và $15 : 25 = 3 : 5$, vì cả hai vế của $5 \times 15 = 3 \times 25$ đều bằng 75. Kết quả này khớp với @prop:sub-ratio: $x = \frac{3 \times 40}{8} = 15$.
:::

::: example ex:sub-tickets (Vé)
Một vé người lớn đắt gấp đôi một vé trẻ em. Ba vé người lớn và bốn vé trẻ em có giá tổng cộng là 60. Tìm giá của mỗi loại vé.

Bước 1. Gọi giá một vé trẻ em là $c$ và giá một vé người lớn là $a$. Khi đó $a = 2c$ và $3a + 4c = 60$.

Bước 2. Thế: $3(2c) + 4c = 60$.

Bước 3. Vậy $10c = 60$ và $c = 6$.

Bước 4. Khi đó $a = 2 \times 6 = 12$.

Thử lại: $12 = 2 \times 6$ và $36 + 24 = 60$. Một vé trẻ em giá 6 và một vé người lớn giá 12.
:::

::: example ex:sub-no-share (Một phản ví dụ: một phần chia không nguyên)
Có thể chia 40 viên bi theo tỉ số $3 : 4$ không? Hệ $x + y = 40$, $4x = 3y$ có một nghiệm: $x = \frac{120}{7}$ và $y = \frac{160}{7}$, theo @prop:sub-ratio. Nhưng không thể cắt một viên bi. Vậy câu chuyện không có đáp số, mặc dù hệ có nghiệm. Một nghiệm của hệ chỉ là đáp số của câu chuyện khi nó có nghĩa trong câu chuyện.
:::

::: pitfall pit:sub-answer (Trả lời đúng câu hỏi)
Trong @ex:sub-field, Bao tìm được $x = 9$ rồi dừng lại. Nhưng câu hỏi hỏi chiều rộng và chiều dài. Hãy viết đáp số thành một câu có đơn vị: “Thửa ruộng rộng 9 m và dài 23 m.” Cũng hãy thử lại đáp số theo lời của câu chuyện, không chỉ trong các phương trình của bạn. Nếu bạn đã viết sai một phương trình, cặp số có thể qua được phép thử trong các phương trình của bạn mà vẫn không phù hợp với câu chuyện.
:::

::: check chk:sub-stories
1. Chia 36 theo tỉ số $4 : 5$.
2. Một hình chữ nhật có chu vi 50 cm. Chiều dài của nó hơn chiều rộng 5 cm. Tìm chiều rộng và chiều dài.
3. Một cây bút mực đắt gấp ba lần một cây bút chì. Hai cây bút mực và năm cây bút chì có giá tổng cộng là 33. Tìm giá của mỗi loại.
4. Một số lớn hơn ba lần một số khác 2 đơn vị, và tổng của chúng là 22. Tìm hai số đó.
:::
