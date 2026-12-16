---
title: "Số mũ $\\frac{1}{n}$"
source: content/S18-exponentials-and-logarithms/02-fractional-exponents/03-rtx-unit-fractions.md
source_hash: "3c33f841"
translator: agent
reviewed_by: ""
---

Trong S15, số mũ đếm các thừa số: $2^3 = 2 \cdot 2 \cdot 2$. Rồi các quy tắc về số mũ cho $2^0$ và $2^{-3}$ một nghĩa, dù ở đó không có gì để đếm. Ta đã chọn $2^0 = 1$ và $2^{-3} = \frac{1}{8}$ vì không có cách chọn nào khác giữ cho các quy tắc đúng. Bây giờ ta làm như vậy với số mũ $\frac{1}{2}$.

## Các quy tắc đòi hỏi gì

Giả sử số $2^{1/2}$ có nghĩa, và quy tắc $\left(a^m\right)^n = a^{mn}$ vẫn đúng với nó. Khi đó

$$\left(2^{1/2}\right)^2 = 2^{\frac{1}{2} \cdot 2} = 2^1 = 2.$$

Vậy $2^{1/2}$ phải là một số có bình phương bằng 2: hoặc $\sqrt{2}$ hoặc $-\sqrt{2}$. Các lũy thừa $2^n$ của S15 đều dương, nên ta lấy số dương, $2^{1/2} = \sqrt{2}$. Cũng như vậy, $\left(2^{1/3}\right)^3 = 2$ buộc $2^{1/3} = \sqrt[3]{2}$, cạnh của cái bể ở đầu chương.

Quy tắc $a^m \cdot a^n = a^{m+n}$ cho cùng một câu trả lời: $2^{1/2} \cdot 2^{1/2} = 2^{1/2 + 1/2} = 2^1$. @fig:rtx-side-edge cho thấy ý nghĩa này bằng hình vẽ. Lũy thừa $a^{1/2}$ là cạnh của một hình vuông có diện tích $a$, và $a^{1/3}$ là cạnh của một hình lập phương có thể tích $a$.

::: figure fig:rtx-side-edge {fig=s18-rtx-side-edge width=0.85}
(a) Một hình vuông có diện tích 5 có cạnh $5^{1/2} = \sqrt{5} \approx 2.24$. (b) Một hình lập phương có thể tích 5 có cạnh $5^{1/3} = \sqrt[3]{5} \approx 1.71$.
:::

::: definition def:rtx-unit-fraction (Số mũ $\frac{1}{n}$)
Cho $a > 0$ và cho $n \ge 2$ là một số tự nhiên. Khi đó $a^{1/n} = \sqrt[n]{a}$.
:::

Vậy $81^{1/4} = 3$, $1000^{1/3} = 10$, $\left(\frac{1}{32}\right)^{1/5} = \frac{1}{2}$ và $7^{1/2} = \sqrt{7}$. Theo định nghĩa, $a^{1/n}$ dương và $\left(a^{1/n}\right)^n = a$.

Ta đòi hỏi $a > 0$, kể cả khi $n$ lẻ và $\sqrt[n]{a}$ có nghĩa với $a$ âm. Mục 4 cho thấy điều gì đi sai với một cơ số âm. Với một số âm, ta giữ dấu căn, như trong $\sqrt[3]{-8}$. Với cơ số 0, ta viết $\sqrt[n]{0} = 0$ khi cần.

## Những bước bằng một phần tư

Lấy cơ số 16 và các số mũ $0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$. Ta có $16^0 = 1$ và $16^1 = 16$. Tiếp theo, $16^{1/4} = \sqrt[4]{16} = 2$ và $16^{1/2} = 4$. Nếu quy tắc $a^m \cdot a^n = a^{m+n}$ vẫn phải đúng, thì $16^{3/4} = 16^{1/2} \cdot 16^{1/4} = 8$. Mục 4 định nghĩa $16^{3/4}$ và cho cùng giá trị này. Vậy các giá trị là $1, 2, 4, 8, 16$. Mỗi bước $\frac{1}{4}$ ở số mũ nhân giá trị với cùng một hệ số 2, như @fig:rtx-quarters cho thấy.

::: figure fig:rtx-quarters {fig=s18-rtx-quarters width=0.9}
Ở trên, các số mũ $0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$ cách đều nhau. Ở dưới, các lũy thừa của 16 tại các số mũ này. Cộng $\frac{1}{4}$ vào số mũ thì nhân lũy thừa với $16^{1/4} = 2$.
:::

Đây là ý chính của chương. Những bước bằng nhau ở số mũ cho những hệ số bằng nhau ở giá trị. Chương 4 xây dựng các hàm số mũ dựa trên ý này.

## Căn của một số lớn hơn 1

::: proposition prop:rtx-roots-to-one (Các căn của một số lớn hơn 1)
Cho $a > 1$ và cho $n \ge 1$ là một số tự nhiên. Khi đó $a^{1/(n+1)} < a^{1/n}$, và mọi căn này đều lớn hơn 1. (Với $n = 1$ ta đọc $a^{1/1}$ là $a$.)
:::

::: proof
Đặt $x = a^{1/n}$ và $y = a^{1/(n+1)}$. Khi đó $x > 1$: nếu không thì $0 < x \le 1$, và khi đó $a = x^n \le 1$ theo @prop:rtx-power-order, điều này sai. Cũng như vậy, $y > 1$. Giả sử $y \ge x$. Khi đó $y^{n+1} \ge x^{n+1}$ theo @prop:rtx-power-order, và $x^{n+1} = x \cdot x^n > x^n$ vì $x > 1$. Vậy $a = y^{n+1} > x^n = a$, điều này không thể xảy ra. Vậy $y < x$.
:::

Vậy $2 > \sqrt{2} > \sqrt[3]{2} > \sqrt[4]{2} > \ldots > 1$. @fig:rtx-roots-of-two cho thấy mười hai căn đầu tiên của 2. Chúng ngày càng gần 1. Chẳng hạn, $2^{1/12} \approx 1.0595$, và $2^{1/100} \approx 1.0070$.

::: figure fig:rtx-roots-of-two {fig=s18-rtx-roots-of-two width=0.8}
Các căn $2^{1/n}$ với $n = 1, 2, \ldots, 12$. Mỗi căn nhỏ hơn căn đứng trước nó, và tất cả đều lớn hơn 1.
:::

## Mười hai bước bằng nhau trong âm nhạc

Căn $2^{1/12}$ có trong mọi cây đàn piano. Khi một dây đàn rung nhanh gấp đôi, nốt nhạc của nó cao hơn một quãng tám. Đàn piano chia mỗi quãng tám thành 12 bước, và theo cách lên dây thông thường, mỗi bước nhân tần số với cùng một hệ số $f$. Mười hai bước tạo thành một quãng tám, nên $f^{12} = 2$ và $f = 2^{1/12} \approx 1.0595$.

::: example ex:rtx-piano
Nốt La ở trên nốt Đô giữa của đàn piano có tần số 440 hertz. Hãy tìm tần số của nốt La cao hơn một quãng tám, và của nốt cao hơn nốt La đầu tiên 7 bước.

Cao hơn một quãng tám, tần số là $440 \cdot 2 = 880$ hertz. Bảy bước nhân nó với $\left(2^{1/12}\right)^7 = 2^{7/12} \approx 1.4983$. Vậy nốt này có khoảng $440 \cdot 1.4983 \approx 659.3$ hertz. Hệ số này gần bằng $\frac{3}{2}$, và hai nốt có tỉ số này nghe hòa hợp với nhau.
:::

@fig:rtx-semitones cho thấy mười hai bước của một quãng tám. Các tần số tăng theo những hệ số bằng nhau, chứ không theo những lượng bằng nhau.

::: figure fig:rtx-semitones {fig=s18-rtx-semitones width=0.95}
Tần số của 13 nốt từ nốt La 440 hertz đến nốt La 880 hertz. Mỗi cột cao gấp $2^{1/12}$ lần cột đứng trước nó, nên các cột tăng theo những hệ số bằng nhau. Đường nét đứt nối cột đầu tiên với cột cuối cùng. Mọi cột ở giữa đều nằm dưới đường đó.
:::

::: check chk:rtx-unit-fractions
1. Tính $49^{1/2}$, $125^{1/3}$, $\left(\frac{16}{81}\right)^{1/4}$ và $0.00001^{1/5}$.
2. Dùng các quy tắc về số mũ để giải thích vì sao $10^{1/2}$ phải bằng $\sqrt{10}$.
3. Số nào lớn hơn, $3^{1/3}$ hay $3^{1/4}$? Hãy nêu lý do.
4. Dùng $2^{1/12} \approx 1.0595$ để tìm tần số của nốt cao hơn nốt La 440 hertz một bước.
:::
