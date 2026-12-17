---
title: "Hệ số góc và diện tích, cạnh nhau"
source: content/S24-precalculus/12-ready-for-calculus/03-rfc-slope-area.md
source_hash: "89dd1756"
translator: agent
reviewed_by: ""
---

Giải tích bắt đầu với hai câu hỏi về một đường cong. Nó dốc đến mức nào tại một điểm? Diện tích dưới nó lớn bao nhiêu? Với một đường cong, cả hai câu trả lời đều cần một giới hạn. Trong mục này ta trả lời cả hai câu hỏi cho $y = 2^x$, và ta thấy mỗi câu trả lời đảo ngược câu trả lời kia.

## Hệ số góc của 2 mũ x tại 0

Đồ thị của $y = 2^x$ đi qua $(0, 1)$. Một đường thẳng qua $(0, 1)$ và một điểm thứ hai $(h, 2^h)$ của đồ thị là một *cát tuyến*, và hệ số góc của nó là
$$ s(h) = \frac{2^h - 1}{h}, \qquad h \ne 0. $$
Khi $h$ co lại, cát tuyến quay dần về phía đường thẳng tiếp xúc với đường cong tại $(0, 1)$. @fig:rfc-secants thể hiện ba cát tuyến và các giá trị của $s(h)$.

| $h$ | 1 | 0.5 | 0.1 | 0.01 | 0.001 |
|---|---|---|---|---|---|
| $s(h)$ | 1 | 0.8284 | 0.7177 | 0.69556 | 0.69339 |
| $s(-h)$ | 0.5 | 0.5858 | 0.6697 | 0.69075 | 0.69291 |

Hai hàng tiến sát về một số từ hai phía. Số đó là $0.693\,1\ldots$, và S18 đã gặp nó dưới dạng $\ln 2 = 0.693\,147\ldots$

::: figure fig:rfc-secants {fig=s24-rfc-secants width=1}
(a) Đường cong $y = 2^x$ với các cát tuyến từ $(0, 1)$ cho $h = 1$, $h = \frac12$ và $h = -1$. Đường nét đứt qua $(0, 1)$ có hệ số góc $\ln 2$. (b) Hệ số góc cát tuyến $s(h)$ với $-1 \le h \le 1$. Nó không xác định tại $h = 0$, nơi có điểm rỗng ở độ cao $\ln 2$.
:::

::: proposition prop:rfc-secant (Hệ số góc các cát tuyến của 2 mũ x)
Với $0 < h \le 1$,
$$ s(-h) < \ln 2 < s(h) \qquad\text{và}\qquad s(h) - s(-h) < h. $$
Vậy cả $s(h)$ và $s(-h)$ đều cách $\ln 2$ không quá $h$, và $s(h)$ dần tới $\ln 2$ khi $h$ dần tới 0 từ cả hai phía.
:::

::: proof
Viết $2^h = e^{h \ln 2}$ và đặt $y = h \ln 2 > 0$. Theo @lem:rfc-exp-line, $e^y > 1 + y$, nên $2^h - 1 > h \ln 2$ và $s(h) > \ln 2$. Thay $y$ bởi $-y$, ta có $e^{-y} > 1 - y$, nên $1 - 2^{-h} < h \ln 2$ và $s(-h) = \frac{1 - 2^{-h}}{h} < \ln 2$.

Tiếp theo, $1 - 2^{-h} = 2^{-h}(2^h - 1)$, nên $s(-h) = 2^{-h} s(h)$, và
$$ s(h) - s(-h) = s(h)\left(1 - 2^{-h}\right) = h \, s(h) \, s(-h) = h \cdot 2^h s(-h)^2. $$
Vì $2^h \le 2$ và $s(-h) < \ln 2$, thừa số cuối nhỏ hơn $2(\ln 2)^2 = 0.96 < 1$. Vậy $s(h) - s(-h) < h$. Số $\ln 2$ nằm giữa $s(-h)$ và $s(h)$, nên cả hai đều cách nó không quá $h$.
:::

Số $\ln 2$ là *hệ số góc của đường cong* $y = 2^x$ tại $(0, 1)$. @sec:sec-shrinking làm cho tên gọi này chính xác với mọi đường cong: [[slope-of-curve|hệ số góc của đường cong]] tại một điểm là số mà hệ số góc của các cát tuyến dần tới. Đường thẳng $y = 1 + x \ln 2$ qua $(0, 1)$ có hệ số góc này là tiếp tuyến, đường nét đứt của @fig:rfc-secants.

Với $y = b^x$, cùng một chứng minh cho hệ số góc $\ln b$ tại $(0, 1)$. Vậy $y = e^x$ là đường cong duy nhất có dạng $y = b^x$ cắt trục $y$ với hệ số góc đúng bằng 1.

::: pitfall pit:rfc-tiny-h (Đừng cho h bằng 0, và đừng lấy h quá nhỏ)
Tại $h = 0$, hệ số góc cát tuyến là $\frac{0}{0}$, một biểu thức không có giá trị. Hệ số góc của đường cong là số mà hệ số góc các cát tuyến tiến tới. Máy tính mang đến một cái bẫy thứ hai: nó giữ khoảng 16 chữ số, và $2^h - 1$ với $h$ rất nhỏ làm mất phần lớn số chữ số đó. Với độ chính xác kép, $h = 10^{-12}$ cho $0.69322$, $h = 10^{-15}$ cho $0.66613$, và $h = 10^{-16}$ cho $0$.
:::

## Diện tích dưới 2 mũ x

Bây giờ là câu hỏi thứ hai: diện tích dưới $y = 2^x$ trên $[0, 1]$ là bao nhiêu? Cắt $[0, 1]$ thành $n$ dải có độ rộng $\frac1n$. Vì đường cong đi lên, hình chữ nhật có chiều cao lấy tại đầu mút trái của một dải nằm dưới đường cong, còn hình chữ nhật có chiều cao lấy tại đầu mút phải phủ lên nó. Cộng lại ta được *tổng trái* $L_n$ và *tổng phải* $R_n$:
$$ L_n = \frac1n \sum_{k=0}^{n-1} 2^{k/n}, \qquad R_n = \frac1n \sum_{k=1}^{n} 2^{k/n}. $$
Diện tích $A$ nằm giữa hai tổng này. @fig:rfc-rectangles thể hiện trường hợp $n = 4$.

::: figure fig:rfc-rectangles {fig=s24-rfc-rectangles width=1}
Bốn dải dưới $y = 2^x$ trên $[0, 1]$. (a) Các hình chữ nhật với chiều cao bên trái nằm dưới đường cong, với tổng diện tích $L_4 = 1.321$. (b) Các hình chữ nhật với chiều cao bên phải phủ lên miền, với tổng diện tích $R_4 = 1.571$.
:::

| $n$ | 4 | 10 | 100 | 1000 |
|---|---|---|---|---|
| $L_n$ | 1.3213 | 1.3933 | 1.4377 | 1.44220 |
| $R_n$ | 1.5713 | 1.4933 | 1.4477 | 1.44320 |

Khoảng cách $R_n - L_n$ bằng $\frac{2 - 1}{n} = \frac1n$, vì hai tổng có chung mọi số hạng trừ số hạng đầu và số hạng cuối. Các số hạng lập thành một [[geometric-sequence|cấp số nhân]], và tổng của nó gọi tên giới hạn.

::: proposition prop:rfc-area (Diện tích dưới 2 mũ x)
Tổng trái và tổng phải thỏa mãn $L_n = \frac{1}{s(1/n)}$ và $R_n = \frac{1}{s(-1/n)}$, và cả hai đều dần tới $\frac{1}{\ln 2} = 1.4427\ldots$ Vậy diện tích dưới $y = 2^x$ trên $[0, 1]$ là $\frac{1}{\ln 2}$.
:::

::: proof
Các số hạng của $L_n$ lập thành một cấp số nhân có số hạng đầu 1 và công bội $q = 2^{1/n}$, và $q^n = 2$. Tổng của nó là $\frac{q^n - 1}{q - 1} = \frac{1}{2^{1/n} - 1}$, nên
$$ L_n = \frac{1}{n\left(2^{1/n} - 1\right)} = \frac{1}{s(1/n)}. $$
Mỗi số hạng của $R_n$ bằng $q$ lần một số hạng của $L_n$, nên $R_n = 2^{1/n} L_n$. Trong chứng minh của @prop:rfc-secant ta đã thấy $s(-h) = 2^{-h} s(h)$, nên $R_n = \frac{1}{s(-1/n)}$. Theo @prop:rfc-secant, cả $s(1/n)$ và $s(-1/n)$ đều dần tới $\ln 2$, nên theo các quy tắc giới hạn @thm:sql-rules, cả hai tổng đều dần tới $\frac{1}{\ln 2}$. Diện tích nằm giữa $L_n$ và $R_n$ với mọi $n$, nên nó bằng giới hạn này.
:::

Vậy diện tích là nghịch đảo của hệ số góc tại 0. Điều đó đến từ $2 - 1 = 1$: với $3^x$, diện tích là $\frac{2}{\ln 3}$. Mối liên hệ đúng với mọi đường cong sẽ đến ngay sau đây.

## Hai câu hỏi đảo ngược nhau như thế nào

Chứng minh của @prop:rfc-area dùng được trên $[0, x]$ với mọi $x > 0$. Với $n$ dải có độ rộng $\frac{x}{n}$, tổng trái là $\frac{x}{n} \cdot \frac{2^x - 1}{2^{x/n} - 1} = \frac{2^x - 1}{s(x/n)}$, và nó dần tới $\frac{2^x - 1}{\ln 2}$. Vậy diện tích dưới $y = 2^t$ từ $t = 0$ đến $t = x$ là
$$ A(x) = \frac{2^x - 1}{\ln 2}. $$
Đây là một hàm số mới của $x$, *hàm diện tích*. Hệ số góc của nó là bao nhiêu? Hệ số góc cát tuyến của $A$ tại $x$ là
$$ \frac{A(x + h) - A(x)}{h} = \frac{2^x \left(2^h - 1\right)}{h \ln 2} = 2^x \cdot \frac{s(h)}{\ln 2}, $$
và nó dần tới $2^x$ khi $h$ dần tới 0. Hệ số góc của hàm diện tích tại $x$ là chiều cao của đường cong tại $x$. @fig:rfc-strip cho thấy vì sao điều này đúng với mọi đường cong đi lên, không chỉ với $2^x$.

::: figure fig:rfc-strip {fig=s24-rfc-strip width=0.65}
Diện tích $A(x)$ dưới một đường cong đi lên tính tới $x$, và dải mỏng $A(x + h) - A(x)$ từ $x$ tới $x + h$. Dải này nằm giữa một hình chữ nhật có chiều cao $f(x)$ và một hình chữ nhật có chiều cao $f(x + h)$, được đánh dấu bằng các đường nét đứt.
:::

::: proposition prop:rfc-strip (Hệ số góc của diện tích là chiều cao)
Cho $f$ liên tục và đồng biến, và cho $A(x)$ là diện tích dưới $y = f(t)$ từ một điểm cố định tới $x$. Với $h > 0$,
$$ f(x) \le \frac{A(x + h) - A(x)}{h} \le f(x + h). $$
Vậy hệ số góc các cát tuyến của $A$ tại $x$ dần tới $f(x)$ khi $h$ dần tới 0.
:::

::: proof
Hiệu $A(x + h) - A(x)$ là diện tích của dải dưới đường cong từ $x$ tới $x + h$. Vì $f$ đồng biến, dải này chứa hình chữ nhật có độ rộng $h$ và chiều cao $f(x)$, và nằm bên trong hình chữ nhật có độ rộng $h$ và chiều cao $f(x + h)$. Chia ba diện tích cho $h$. Khi $h$ dần tới 0, $x + h$ dần tới $x$ và $f(x + h)$ dần tới $f(x)$ theo tính liên tục, nên định lý kẹp @thm:sql-squeeze cho giới hạn. Với $h < 0$, lập luận tương tự vẫn đúng khi đổi vai trò của $x$ và $x + h$.
:::

Chương 10 kể cùng câu chuyện này cho các đường cong khác trong @thm:are-slope-height: lấy diện tích rồi lấy hệ số góc thì ta lại được đường cong. N1 gọi hệ số góc là *đạo hàm* và diện tích là *tích phân*, và chứng minh mối liên hệ này, định lý cơ bản của giải tích, cho mọi hàm liên tục. Nhờ nó, một diện tích được tính từ một hàm số có hệ số góc là đường cong, như trong @exr:rfc-area-x2.

::: check chk:rfc-slope-area
1. Tính hệ số góc cát tuyến $\frac{3^h - 1}{h}$ với $h = 0.01$ và so sánh nó với $\ln 3$.
2. Tính $L_2$ và $R_2$ cho diện tích dưới $2^x$ trên $[0, 1]$.
3. Vì sao máy tính cho một hệ số góc kém chính xác hơn tại $h = 10^{-15}$ so với tại $h = 10^{-3}$?
4. Diện tích dưới $y = 2x$ từ 0 tới $x$ là $A(x) = x^2$. Hệ số góc của $A$ tại $x = 3$ là bao nhiêu, và nó so với chiều cao của $y = 2x$ tại đó như thế nào?
:::
