---
title: Xấp xỉ tuyến tính tốt nhất
source: content/N1-calculus/07-derivative/02-der-linear.md
source_hash: "86d5b1c3"
translator: agent
reviewed_by: ""
---

Gần $a$, đồ thị của một hàm khả vi nằm gần tiếp tuyến của nó. Để nói gần đến mức nào, ta viết giá trị của $f$ tại $a + h$ thành giá trị của tiếp tuyến cộng với một sai số:
$$ f(a + h) = f(a) + f'(a) h + E(h) . $$
Với $f(x) = x^2$, sai số là $E(h) = (a + h)^2 - a^2 - 2ah = h^2$. Sai số không chỉ nhỏ khi $h$ nhỏ; nó còn nhỏ so với $h$, vì $E(h)/h = h$ dần tới 0. Đây là tính chất đặc trưng cho đạo hàm.

::: proposition prop:linear-approximation (Xấp xỉ tuyến tính)
Cho $f$ xác định trên một khoảng mở chứa $a$, và cho $L$ là một số. Khi đó $f$ khả vi tại $a$ với $f'(a) = L$ khi và chỉ khi có một hàm $\varepsilon$, xác định với các $h$ mà $a + h$ thuộc khoảng đó, sao cho
$$ f(a + h) = f(a) + L h + h \, \varepsilon(h) , \qquad \varepsilon(0) = 0 , \qquad \lim_{h \to 0} \varepsilon(h) = 0 . $$ {#eq:der-linear-approximation}
:::

::: proof
Giả sử $f'(a) = L$. Với $h \ne 0$, đặt $\varepsilon(h) = \big(f(a + h) - f(a)\big)/h - L$, và đặt $\varepsilon(0) = 0$. Khi đó @eq:der-linear-approximation đúng với $h \ne 0$ theo định nghĩa của $\varepsilon$, và với $h = 0$ cả hai vế đều bằng $f(a)$. Theo @def:derivative, $\varepsilon(h) \to L - L = 0$. Ngược lại, giả sử $\varepsilon$ như trong @eq:der-linear-approximation. Với $h \ne 0$, ta chia cho $h$ và được
$$ \frac{f(a + h) - f(a)}{h} = L + \varepsilon(h) , $$
và biểu thức này dần tới $L$. Vậy $f'(a) = L$.
:::

::: lean prop:linear-approximation
:::

Hai điều kiện $\varepsilon(0) = 0$ và $\varepsilon(h) \to 0$ cùng nói rằng $\varepsilon$ liên tục tại 0 với giá trị 0. Chứng minh quy tắc dây chuyền trong @sec:der-rules dùng $\varepsilon$ ở dạng này. Số hạng sai số $h\,\varepsilon(h)$ nhỏ so với $h$; Chương 9 viết nó là $o(h)$, đọc là “o nhỏ của $h$”.

Mệnh đề giải thích vì sao tiếp tuyến là **xấp xỉ tuyến tính** của $f$ tại $a$, và vì sao nó là xấp xỉ tốt nhất. Một đường thẳng đi qua $(a, f(a))$ với hệ số góc $M$ có sai số $f(a + h) - f(a) - Mh = (L - M)h + h\,\varepsilon(h)$. Chia cho $h$, biểu thức này dần tới $L - M$. Vậy tiếp tuyến là đường thẳng duy nhất đi qua $(a, f(a))$ có sai số nhỏ so với $h$. Mọi đường thẳng khác có sai số cỡ $|L - M|\,|h|$ khi $h$ nhỏ. @fig:der-linear-approximation minh họa sai số cho hàm căn bậc hai.

::: figure fig:der-linear-approximation {fig=n1-linear-approximation width=0.8}
Đồ thị của $\sqrt x$ và tiếp tuyến của nó tại $a = 4$, với hệ số góc $\tfrac14$. Tại $x = 4 + h$, tiếp tuyến tăng thêm $h/4$, và đồ thị nằm dưới tiếp tuyến một khoảng bằng sai số $|E(h)|$, phần được tô bóng. Với $h$ nhỏ, sai số xấp xỉ $h^2/64$, nên nó giảm nhanh hơn $h$ nhiều.
:::

::: example ex:der-estimates (Ước lượng bằng tiếp tuyến)
1. Với $\sqrt x$ tại $a = 4$, đạo hàm là $1/(2\sqrt 4) = \tfrac14$ theo @ex:der-from-definition. Vậy $\sqrt{4 + h} \approx 2 + h/4$. Với $h = 0.1$, ta được $\sqrt{4.1} \approx 2.025$, trong khi $\sqrt{4.1} = 2.0248457\dots$; sai số khoảng $0.00015$. Để chặn sai số, để ý rằng $(2 + h/4)^2 = 4 + h + h^2/16$, nên với $h > 0$
$$ 0 < 2 + \frac h4 - \sqrt{4 + h} = \frac{h^2/16}{2 + h/4 + \sqrt{4 + h}} < \frac{h^2}{64} . $$
2. Với $(1 + h)^n$ tại $h = 0$, đạo hàm của $x^n$ tại 1 là $n$, theo @prop:power-rule. Vậy $(1 + h)^n \approx 1 + nh$. Với $1.001^{10}$, ta được $1.01$, trong khi $1.001^{10} = 1.0100451\dots$.
3. Với $1/x$ tại $a = 1$, đạo hàm là $-1$, nên $1/(1 + h) \approx 1 - h$. Sai số là $1/(1 + h) - (1 - h) = h^2/(1 + h)$, nhỏ so với $h$.
:::

Xấp xỉ này tốt khi gần $a$ và có thể kém khi xa $a$. Tiếp tuyến của $\sqrt x$ tại 4 cho $\sqrt 9 \approx 2 + 5/4 = 3.25$, với sai số $0.25$. Chương 9 thêm các số hạng chứa $h^2$, $h^3$ và các lũy thừa cao hơn, và chứng minh các chặn cho sai số tại một khoảng cách cho trước từ $a$.

Dạng @eq:der-linear-approximation là dạng mà các tập sau mở rộng. Với một hàm hai biến, một hệ số góc duy nhất là không đủ; đạo hàm tại một điểm trở thành một ánh xạ tuyến tính, và $Lh$ trở thành ánh xạ này tác động lên một vectơ $h$. Tỉ sai phân của @def:derivative không còn nghĩa ở đó, vì ta không thể chia cho một vectơ, nhưng điều kiện “sai số nhỏ so với $h$” thì vẫn có nghĩa.

Một dạng thứ hai của đạo hàm tránh được số hạng sai số. Nếu $f$ khả vi tại $a$, đặt $\varphi(x) = \big(f(x) - f(a)\big)/(x - a)$ với $x \ne a$ và $\varphi(a) = f'(a)$. Khi đó
$$ f(x) - f(a) = \varphi(x)(x - a) \quad \text{với mọi } x , $$
và $\varphi$ liên tục tại $a$. Ngược lại, nếu có một hàm $\varphi$ như vậy liên tục tại $a$, thì $f$ khả vi tại $a$ với $f'(a) = \varphi(a)$. Đây là dạng của Carathéodory, và @exr:der-caratheodory chứng minh quy tắc dây chuyền bằng dạng này.

::: check chk:der-linear
1. Ước lượng $1/1.02$ bằng tiếp tuyến của $1/x$ tại 1, và chặn sai số.
2. Với $f(x) = x^2$ tại $a = 1$, tìm $\varepsilon(h)$ trong @eq:der-linear-approximation.
3. Chứng minh rằng với $f(x) = |x|$ tại 0, không tồn tại số $L$ và hàm $\varepsilon$ nào như trong @eq:der-linear-approximation.
:::
