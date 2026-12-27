---
title: Đạo hàm tại một điểm
source: content/N1-calculus/07-derivative/01-der-definition.md
source_hash: "9ee93c1a"
translator: agent
reviewed_by: ""
---

Cho $f$ xác định trên một khoảng mở chứa điểm $a$. Với một bước $h \ne 0$ sao cho $a + h$ thuộc khoảng đó, đường thẳng đi qua hai điểm $(a, f(a))$ và $(a + h, f(a + h))$ của đồ thị có hệ số góc
$$ \frac{f(a + h) - f(a)}{h} . $$
Đây là **tỉ sai phân** của $f$ tại $a$ với bước $h$: độ tăng của đồ thị theo phương đứng chia cho độ dời theo phương ngang, như trong @fig:der-difference-quotient. Nó là tốc độ biến thiên trung bình của $f$ giữa $a$ và $a + h$. Tỉ sai phân xác định với mỗi $h \ne 0$ gần 0, và không xác định tại $h = 0$, vì ở đó nó có dạng $0/0$. Vậy giá trị của nó “tại” $h = 0$ chỉ có thể là một giới hạn, theo nghĩa của @def:function-limit.

::: figure fig:der-difference-quotient {fig=n1-difference-quotient width=0.8}
Tỉ sai phân là hệ số góc của cát tuyến đi qua $(a, f(a))$ và $(a + h, f(a + h))$: độ tăng $f(a + h) - f(a)$ chia cho độ dời $h$. Với $h < 0$, điểm thứ hai nằm bên trái $a$, và tỉ sai phân vẫn là hệ số góc của đường thẳng đi qua hai điểm.
:::

::: definition def:derivative (Đạo hàm)
Cho $f$ xác định trên một khoảng mở chứa $a$. **Đạo hàm** của $f$ tại $a$ là giới hạn
$$ f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h} , $$ {#eq:der-derivative}
khi giới hạn này tồn tại.
:::

::: lean def:derivative
:::

::: definition def:differentiable-at (Khả vi tại một điểm)
Hàm $f$ **khả vi** tại $a$ khi giới hạn trong @eq:der-derivative tồn tại, nghĩa là khi $f$ có đạo hàm tại $a$.
:::

::: lean def:differentiable-at
:::

Đặt $x = a + h$, giới hạn trên trở thành
$$ f'(a) = \lim_{x \to a} \frac{f(x) - f(a)}{x - a} , $$
và ta dùng song song cả hai dạng. Đạo hàm là một số. Nó là hệ số góc của đồ thị tại điểm $(a, f(a))$, và là tốc độ biến thiên của $f$ tại $a$. Khi $f(t)$ là vị trí của một vật tại thời điểm $t$, đạo hàm $f'(t)$ là tốc độ của vật.

::: example ex:der-from-definition (Tính đạo hàm từ định nghĩa)
1. Hàm hằng $f(x) = c$ có tỉ sai phân $(c - c)/h = 0$ với mỗi $h \ne 0$, nên $f'(a) = 0$.
2. Hàm tuyến tính $f(x) = mx + c$ có tỉ sai phân $mh/h = m$, nên $f'(a) = m$ tại mọi $a$.
3. Với $f(x) = x^2$, tỉ sai phân là $\big((a + h)^2 - a^2\big)/h = (2ah + h^2)/h = 2a + h$ với $h \ne 0$, và nó dần tới $2a$. Vậy $f'(a) = 2a$.
4. Với $f(x) = x^3$, tỉ sai phân là $3a^2 + 3ah + h^2$, và nó dần tới $3a^2$.
5. Với $f(x) = 1/x$ và $a \ne 0$, lấy $|h| < |a|$ để $a + h \ne 0$. Khi đó
$$ \frac{1}{h} \Big( \frac{1}{a + h} - \frac{1}{a} \Big) = \frac{a - (a + h)}{h \, a (a + h)} = \frac{-1}{a(a + h)} , $$
và theo @prop:cont-limit-algebra, biểu thức này dần tới $-1/a^2$. Vậy $f'(a) = -1/a^2$.
6. Với $f(x) = \sqrt x$ và $a > 0$, lấy $|h| < a$. Ta nhân cả tử và mẫu với $\sqrt{a + h} + \sqrt a$:
$$ \frac{\sqrt{a + h} - \sqrt a}{h} = \frac{(a + h) - a}{h \big(\sqrt{a + h} + \sqrt a\big)} = \frac{1}{\sqrt{a + h} + \sqrt a} . $$
Hàm căn bậc hai liên tục tại $a$ (@ex:cont-sqrt), nên tỉ sai phân dần tới $1/(2\sqrt a)$.
:::

Trong trường hợp thứ tư, tại $a = 1$, tỉ sai phân là $3 + 3h + h^2$. Bảng dưới đây cho giá trị của nó với một vài bước ở cả hai phía của 0.

| $h$ | $0.1$ | $0.01$ | $0.001$ | $-0.001$ | $-0.01$ | $-0.1$ |
| --- | --- | --- | --- | --- | --- | --- |
| tỉ sai phân | $3.31$ | $3.0301$ | $3.003001$ | $2.997001$ | $2.9701$ | $2.71$ |

Các giá trị tiến gần 3 từ phía trên khi $h > 0$ và từ phía dưới khi $h < 0$. Một bảng như vậy gợi ý giới hạn, còn phép biến đổi đại số trong ví dụ thì chứng minh nó. Với một hàm cho bởi một chương trình, ta chỉ có bảng; @exr:der-quotient-compute chỉ ra rằng khi đó sai số làm tròn không cho phép chọn bước nhỏ tùy ý.

Với hòn đá rơi ở phần mở đầu, $s(t) = 5t^2$ cho $s'(t) = 10t$ theo trường hợp thứ ba. Vậy tốc độ tại thời điểm 1 là 10 mét trên giây, đúng như các tốc độ trung bình đã gợi ý.

::: definition def:tangent-line (Tiếp tuyến)
Cho $f$ khả vi tại $a$. **Tiếp tuyến** của đồ thị $f$ tại $(a, f(a))$ là đường thẳng đi qua điểm này với hệ số góc $f'(a)$:
$$ y = f(a) + f'(a)(x - a) . $$
:::

::: lean def:tangent-line
:::

Với $f(x) = x^3$ tại $a = 1$, tiếp tuyến là $y = 1 + 3(x - 1) = 3x - 2$. Nó còn cắt đồ thị ở một điểm khác: $x^3 - 3x + 2 = (x - 1)^2 (x + 2)$, nên đường thẳng và đồ thị gặp nhau tại $x = 1$ và tại $x = -2$. Nhân tử kép $(x - 1)^2$ là dấu hiệu đại số của một tiếp tuyến; Chương 9 làm chính xác điều này thành khái niệm cấp tiếp xúc.

::: pitfall pit:der-tangent-touch
Ở trường phổ thông, tiếp tuyến của một đường tròn là một đường thẳng chỉ có một điểm chung với đường tròn và nằm về một phía của nó. Với đồ thị, cả hai tính chất này đều có thể sai. Tiếp tuyến của $x^3$ tại 1 còn cắt đồ thị tại $-2$. Tiếp tuyến của $x^3$ tại 0 là đường thẳng $y = 0$, và đồ thị cắt qua nó: đồ thị nằm dưới đường thẳng khi $x < 0$ và nằm trên khi $x > 0$. Định nghĩa của tiếp tuyến là hệ số góc $f'(a)$, và không gì khác.
:::

Một hàm có thể có đạo hàm tại mọi điểm của một khoảng. Khi đó đạo hàm tự nó là một hàm.

::: definition def:differentiable-on (Khả vi trên một khoảng)
Cho $f$ xác định trên một khoảng mở $I$. Hàm $f$ **khả vi** trên $I$ khi nó khả vi tại mọi điểm của $I$. Khi đó hàm $f' : I \to \mathbb{R}$ nhận giá trị $f'(x)$ tại $x$ là đạo hàm của $f$ trên $I$. Trên một khoảng đóng $[a, b]$, hàm $f$ khả vi khi nó khả vi trên $(a, b)$ và các giới hạn một phía
$$ f'_+(a) = \lim_{h \to 0^+} \frac{f(a + h) - f(a)}{h} , \qquad f'_-(b) = \lim_{h \to 0^-} \frac{f(b + h) - f(b)}{h} $$
tồn tại. Đây là đạo hàm bên phải tại $a$ và đạo hàm bên trái tại $b$.
:::

::: lean def:differentiable-on
:::

Vậy $(x^2)' = 2x$ trên $\mathbb{R}$, và $(1/x)' = -1/x^2$ trên mỗi khoảng $(-\infty, 0)$ và $(0, \infty)$. Leibniz viết đạo hàm của $f$ là $\frac{df}{dx}$, và với $y = f(x)$ cũng viết là $\frac{dy}{dx}$. Ký hiệu này gợi lại tỉ sai phân, một thay đổi nhỏ của $f$ chia cho một thay đổi nhỏ của $x$, nhưng nó là một ký hiệu duy nhất chứ không phải một phân số. Theo ký hiệu này, $\frac{d}{dx} x^3 = 3x^2$ và $\frac{d}{dx}\sqrt x = \frac{1}{2\sqrt x}$ với $x > 0$.

@fig:der-derivative-graph vẽ một hàm ở trên đạo hàm của nó. Đồ thị của $f'$ ghi lại hệ số góc của đồ thị $f$ tại mỗi điểm. Nó dương ở nơi đồ thị đi lên, âm ở nơi đồ thị đi xuống, và bằng 0 tại ba điểm có tiếp tuyến nằm ngang. Chương 8 chứng minh mối liên hệ giữa dấu của $f'$ và sự đi lên, đi xuống của $f$.

::: figure fig:der-derivative-graph {fig=n1-derivative-graph width=0.8}
Phía trên là đồ thị của $f(x) = x^4 - 2x^2$. Phía dưới, trên cùng trục $x$, là đạo hàm của nó $f'(x) = 4x^3 - 4x$, theo @prop:power-rule. Các chấm đánh dấu $x = -1, 0, 1$, nơi tiếp tuyến của $f$ nằm ngang và $f'$ bằng 0. Giữa các điểm này, $f'$ giữ nguyên một dấu, và $f$ đi lên hoặc đi xuống.
:::

::: check chk:der-definition
1. Tính $f'(2)$ với $f(x) = x^2 - 3x$ từ định nghĩa.
2. Tìm tiếp tuyến của đồ thị $1/x$ tại điểm $(2, \tfrac12)$.
3. Với $f(x) = |x - 1| + x$, tính đạo hàm bên phải và đạo hàm bên trái tại 1.
:::
