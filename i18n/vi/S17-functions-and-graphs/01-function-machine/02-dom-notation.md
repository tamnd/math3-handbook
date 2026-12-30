---
title: "Ký hiệu $f(x)$"
source: content/S17-functions-and-graphs/01-function-machine/02-dom-notation.md
source_hash: "6b07e30f"
translator: agent
reviewed_by: ""
---

Cái tên $f(x)$ thì ngắn, nhưng nó mang nhiều thông tin. Nó gọi tên cùng lúc hàm số $f$, đầu vào $x$ và đầu ra. Trong mục này ta học cách đọc nó, cách đưa các số và các biểu thức vào nó, và cách tránh lỗi đọc sai thường gặp nhất của nó.

## Giá trị

Cho $f$ là một hàm số và $a$ là một phần tử của tập xác định của nó. Đầu ra $f(a)$ là **giá trị của hàm số** $f$ tại $a$, hay gọi tắt là giá trị của $f$ tại $a$. Ta đọc $f(a)$ là “$f$ của $a$”. Dấu ngoặc ở đây không chỉ một tích: $f(a)$ không phải là $f$ nhân với $a$.

::: example ex:dom-values
Cho $f(x) = x^2 - 2x$ với mọi số thực $x$. Khi đó
$$ f(3) = 9 - 6 = 3, \qquad f(-1) = 1 + 2 = 3, \qquad f(0) = 0, \qquad f\left(\tfrac12\right) = \tfrac14 - 1 = -\tfrac34. $$
Các đầu vào 3 và $-1$ cho cùng giá trị 3. Trên đồ thị của $f$ (@fig:dom-height), giá trị $f(a)$ là độ cao của đồ thị phía trên điểm $a$ của trục $x$. Một giá trị âm là một độ sâu phía dưới trục.
:::

::: figure fig:dom-height {fig=s17-dom-height width=0.8}
Đồ thị của $f(x) = x^2 - 2x$. Giá trị $f(3) = 3$ là độ cao của đồ thị phía trên 3, và $f(-1) = 3$ là độ cao phía trên $-1$. Giá trị $f\left(\frac12\right) = -\frac34$ là một độ sâu phía dưới trục.
:::

Chữ $x$ trong quy tắc chỉ là một chỗ giữ chỗ. Các quy tắc $f(x) = x^2 - 2x$, $f(t) = t^2 - 2t$ và $f(u) = u^2 - 2u$ mô tả cùng một hàm số. Ta cũng có thể viết quy tắc bằng một ô trống:
$$ f(\square) = \square^2 - 2\,\square. $$
Để tìm một giá trị, ta đặt cùng một thứ vào mọi ô.

## Biểu thức làm đầu vào

Ô trống có thể chứa một biểu thức, chứ không chỉ một số. Khi đó giá trị cũng là một biểu thức.

::: example ex:dom-substitute
Lại cho $f(x) = x^2 - 2x$. Hãy đặt biểu thức vào mọi chỗ của $x$, kèm theo dấu ngoặc.

(a) $f(a + 1) = (a + 1)^2 - 2(a + 1) = a^2 + 2a + 1 - 2a - 2 = a^2 - 1$.

(b) $f(2x) = (2x)^2 - 2(2x) = 4x^2 - 4x$.

(c) $f(-x) = (-x)^2 - 2(-x) = x^2 + 2x$.

(d) $f(x + h) = (x + h)^2 - 2(x + h) = x^2 + 2xh + h^2 - 2x - 2h$.
:::

Dấu ngoặc rất quan trọng. Không có chúng, $f(-x)$ có thể trở thành $-x^2 - 2 \cdot -x$, với hạng tử đầu tiên bị sai. Bình phương của $-x$ là $(-x)^2 = x^2$, không phải $-x^2$.

::: pitfall pit:dom-not-linear ($f(a + b)$ không phải là $f(a) + f(b)$)
Với hầu hết các hàm số, $f(a + b)$ khác $f(a) + f(b)$. Với $f(x) = x^2$ ta được $f(1 + 2) = f(3) = 9$, nhưng $f(1) + f(2) = 1 + 4 = 5$. Tương tự, $f(2x)$ thường không bằng $2f(x)$: ở đây $f(2x) = 4x^2$. Đừng chuyển một hàm số qua một tổng hay một tích. Thay vào đó, hãy đặt toàn bộ đầu vào vào quy tắc.
:::

Một số hàm số có tính chất này. Mệnh đề tiếp theo tìm tất cả các hàm số như vậy trong số các quy tắc bậc nhất.

::: proposition prop:dom-additive (Các quy tắc bậc nhất giữ nguyên tổng)
Cho $m$ và $c$ là các số, và cho $f(x) = mx + c$ với mọi số thực $x$. Khi đó đẳng thức
$$ f(a + b) = f(a) + f(b) $$
đúng với mọi số thực $a$ và $b$ khi và chỉ khi $c = 0$. Khi $c = 0$, ta cũng có $f(ka) = k f(a)$ với mọi số thực $k$ và $a$.
:::

::: proof
Với mọi $a$ và $b$,
$$ f(a + b) - f(a) - f(b) = m(a + b) + c - (ma + c) - (mb + c) = -c. $$
Nếu $c = 0$, hiệu bằng 0 với mọi $a$ và $b$, nên đẳng thức đúng. Nếu $c \ne 0$, hiệu bằng $-c \ne 0$ với mọi $a$ và $b$, nên đẳng thức sai, chẳng hạn với $a = b = 0$. Cuối cùng, nếu $c = 0$ thì $f(ka) = mka = k(ma) = k f(a)$.
:::

Vậy hàm số $x \mapsto 3x$ giữ nguyên tổng, còn $x \mapsto 3x + 1$ thì không: $f(0 + 0) = 1$, nhưng $f(0) + f(0) = 2$.

## Độ thay đổi của một hàm số

Biểu thức $f(x + h) - f(x)$ là độ thay đổi của giá trị khi đầu vào thay đổi từ $x$ đến $x + h$. Chia cho $h$, nó cho độ thay đổi ứng với mỗi đơn vị đầu vào.

::: example ex:dom-difference
Cho $f(x) = x^2$ và $h \ne 0$. Khi đó
$$ \frac{f(x + h) - f(x)}{h} = \frac{x^2 + 2xh + h^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h. $$
Với $x = 1$ và $h = 2$, biểu thức này bằng $4$. Các điểm $(1, 1)$ và $(3, 9)$ nằm trên đồ thị, và đường thẳng đi qua chúng có hệ số góc $\frac{9 - 1}{3 - 1} = 4$ (@fig:dom-secant).
:::

::: figure fig:dom-secant {fig=s17-dom-secant width=0.8}
Đồ thị của $y = x^2$ và đường thẳng đi qua các điểm $(1, 1)$ và $(3, 9)$ của nó. Đầu vào thay đổi một lượng $h = 2$, giá trị thay đổi một lượng $8$, và hệ số góc của đường thẳng là $\frac{8}{2} = 4 = 2 \cdot 1 + 2$.
:::

Vậy thương này là hệ số góc của đường thẳng đi qua hai điểm của đồ thị. Trong S14, Chương 2, hệ số góc của một đường thẳng là như nhau với mọi cặp điểm. Với $y = x^2$, hệ số góc $2x + h$ phụ thuộc vào các điểm: đồ thị không phải là một đường thẳng. Giải tích trong N1 nghiên cứu thương này khi $h$ tiến gần tới 0.

## Giải $f(x) = c$

Một câu hỏi về giá trị đi từ đầu vào đến đầu ra. Câu hỏi ngược lại đi từ đầu ra đến các đầu vào: với những $x$ nào thì $f(x) = c$?

::: example ex:dom-solve
Cho $f(x) = x^2 - 2x$. Những đầu vào nào cho giá trị 3? Ta giải $x^2 - 2x = 3$, tức là $x^2 - 2x - 3 = 0$, hay $(x - 3)(x + 1) = 0$. Tính chất tích bằng không của S15, Chương 6, cho $x = 3$ hoặc $x = -1$. Điều này khớp với @ex:dom-values. Những đầu vào nào cho $-2$? Phương trình $x^2 - 2x + 2 = 0$ có biệt thức $4 - 8 < 0$, nên không có đầu vào nào cho $-2$.
:::

Câu hỏi ngược lại có thể không có câu trả lời, có một câu trả lời hoặc có nhiều câu trả lời. Đây không phải là một khiếm khuyết: định nghĩa hàm số đòi hỏi mỗi đầu vào có một đầu ra, chứ không đòi hỏi mỗi đầu ra có một đầu vào.

## Hàm số cho bằng lời

Một hàm số không cần có công thức. Quy tắc của nó có thể là một câu, nếu câu đó cho đúng một đầu ra với mỗi đầu vào.

::: example ex:dom-divisors
Với mỗi số nguyên dương $n$, gọi $d(n)$ là số các ước dương của $n$. Các ước của 12 là 1, 2, 3, 4, 6 và 12, nên $d(12) = 6$. Ngoài ra $d(1) = 1$, $d(7) = 2$ và $d(9) = 3$. Tập xác định là tập các số nguyên dương. Giá trị $d(n) = 2$ có nghĩa là $n$ là một số nguyên tố. Không có công thức đơn giản nào cho $d(n)$, nhưng câu trên là một quy tắc đầy đủ.
:::

::: example ex:dom-fare
Một chiếc taxi tính 10 khi bắt đầu và 2 cho mỗi kilômét hoặc một phần của kilômét. Một chuyến đi 3 km tốn $10 + 2 \cdot 3 = 16$. Một chuyến đi 3.2 km được tính là 4 kilômét đã bắt đầu và tốn 18. Giá cước là một hàm số của quãng đường. Quy tắc của nó là một câu có chữ “đã bắt đầu”. Chương 4 viết các quy tắc như vậy bằng hàm phần nguyên trên.
:::

::: check chk:dom-notation
1. Cho $g(x) = 3 - x^2$. Tìm $g(2)$, $g(-2)$, $g(0.5)$ và $g(a - 1)$.
2. Với $f(x) = 2x + 5$, hãy so sánh $f(1 + 4)$ với $f(1) + f(4)$. Giải thích sự khác nhau bằng @prop:dom-additive.
3. Với $f(x) = 3x^2$ và $h \ne 0$, hãy rút gọn $\frac{f(x + h) - f(x)}{h}$.
4. Với $g(x) = 3 - x^2$, những đầu vào nào cho giá trị $-6$? Những đầu vào nào cho giá trị 4?
:::
