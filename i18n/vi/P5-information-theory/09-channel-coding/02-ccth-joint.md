---
title: "Hai dãy đi cùng nhau"
source: content/P5-information-theory/09-channel-coding/02-ccth-joint.md
source_hash: "fe2b2735"
translator: agent
reviewed_by: ""
---

Bộ giải mã nhìn thấy một từ $y^n$ và có một danh sách các từ đầu vào có thể. Với mỗi từ $x^n$ trong danh sách, bộ giải mã hỏi: từ $y^n$ này có thể là bản sao có nhiễu của từ $x^n$ này không? Mục này làm cho câu hỏi trở nên chính xác. Ta cần một phân phối đồng thời và phương pháp của @sec:aepr-typical.

Cho $(X, Y)$ là một cặp có giá trị trong $\mathcal{X} \times \mathcal{Y}$ với phân phối đồng thời $p(x, y)$. Ta viết $p(x)$ cho phân phối của $X$ và $q(y)$ cho phân phối của $Y$. Cho $(X_1, Y_1), \ldots, (X_n, Y_n)$ là các cặp độc lập với phân phối này, và đặt
$$ p(x^n, y^n) = \prod_{i=1}^n p(x_i, y_i) , \qquad p(x^n) = \prod_{i=1}^n p(x_i) , \qquad q(y^n) = \prod_{i=1}^n q(y_i) . $$

::: definition def:ccth-jointly-typical (Điển hình đồng thời) {lean="none: chưa có trong Mathlib"}
Cho $\varepsilon > 0$ và $n \ge 1$. Các từ $x^n$ và $y^n$ là **các dãy điển hình đồng thời** (jointly typical sequences) nếu $p(x^n, y^n) > 0$ và ba số
$$ \Big| \frac1n \log \frac1{p(x^n)} - H(X) \Big| , \quad \Big| \frac1n \log \frac1{q(y^n)} - H(Y) \Big| , \quad \Big| \frac1n \log \frac1{p(x^n, y^n)} - H(X, Y) \Big| $$ {#eq:ccth-jointly-typical}
đều không vượt quá $\varepsilon$. Tập tất cả các cặp như vậy là $A_\varepsilon^n$.
:::

Nếu $p(x^n, y^n) > 0$ thì $p(x^n) > 0$ và $q(y^n) > 0$, nên các lôgarit là hữu hạn. Một cặp chữ cái với $p(x, y) = 0$ không bao giờ xuất hiện trong một cặp từ điển hình đồng thời. Hai điều kiện đầu nói rằng mỗi từ, xét riêng, là điển hình theo nghĩa của @def:aepr-typical. Điều kiện thứ ba nói rằng hai từ khớp với nhau.

::: example ex:ccth-joint-bsc (Một bản sao có nhiễu)
Cho $X$ là một bit cân đối và $Y$ là bản sao của $X$ với nhiễu 0.1. Mỗi từ $x^n$ có xác suất $2^{-n}$, và mỗi từ $y^n$ cũng vậy. Vậy hai điều kiện đầu luôn được thỏa mãn. Nếu $x^n$ và $y^n$ khác nhau ở $t$ vị trí thì
$$ p(x^n, y^n) = 2^{-n} \, 0.1^t \, 0.9^{n-t} , \qquad \frac1n \log \frac1{p(x^n, y^n)} - H(X, Y) = \Big( \frac tn - 0.1 \Big) \log 9 . $$
Cặp này là điển hình đồng thời nếu $\frac tn$ gần 0.1. Với $n = 1000$ và $\varepsilon = 0.1$, điều kiện này có nghĩa là $69 \le t \le 131$. Một bản sao có nhiễu thỏa mãn điều kiện với xác suất 0.9991.

Bây giờ lấy hai từ không liên quan gì đến nhau, tức là hai lần 1000 lần tung một đồng xu cân đối. Hai từ này khác nhau ở khoảng 500 vị trí. Xác suất để chúng khác nhau ở 69 đến 131 vị trí là $2^{-444}$.
:::

Vậy phép thử hầu như luôn nhận ra các cặp thật, và gần như không bao giờ bị một từ không liên quan đánh lừa. Định lý tiếp theo phát biểu điều này một cách tổng quát. Cho phần thứ nhất, gọi $V_X$, $V_Y$ và $V_{XY}$ là các phương sai thông tin (@def:aepr-varentropy) của các phân phối của $X$, $Y$ và $(X, Y)$. Chứng minh dùng công thức $I(X; Y) = H(X) + H(Y) - H(X, Y)$ của thông tin tương hỗ.

::: theorem thm:ccth-joint-aep (Phân hoạch đều đồng thời) {lean="none: chưa có trong Mathlib"}
Cho $\varepsilon > 0$ và $n \ge 1$, và cho $(X^n, Y^n)$ gồm $n$ cặp độc lập với phân phối $p(x, y)$.

1. Cặp $(X^n, Y^n)$ là điển hình đồng thời với xác suất ít nhất là $1 - \frac{V_X + V_Y + V_{XY}}{n \varepsilon^2}$.
2. Tập $A_\varepsilon^n$ có nhiều nhất $2^{n (H(X, Y) + \varepsilon)}$ cặp.
3. Cho $\tilde X^n$ và $\tilde Y^n$ là hai từ độc lập với các phân phối $p(x^n)$ và $q(y^n)$. Khi đó
$$ \mathbb{P}\big( (X^n, Y^n) \in A_\varepsilon^n \big) \, 2^{-n (I(X; Y) + 3 \varepsilon)} \le \mathbb{P}\big( (\tilde X^n, \tilde Y^n) \in A_\varepsilon^n \big) \le 2^{-n (I(X; Y) - 3 \varepsilon)} . $$ {#eq:ccth-stranger}
:::

::: proof
*Phần 1.* Với xác suất một, ta có $p(X^n, Y^n) > 0$. Theo @eq:aepr-chebyshev, xác suất để điều kiện thứ nhất của @eq:ccth-jointly-typical không được thỏa mãn không vượt quá $\frac{V_X}{n \varepsilon^2}$. Các cặp $(X_i, Y_i)$ là các chữ cái độc lập từ bảng chữ cái $\mathcal{X} \times \mathcal{Y}$, nên cùng cận đó, với $V_{XY}$, đúng cho điều kiện thứ ba. Điều kiện thứ hai có cận với $V_Y$. Cận hợp (@thm:union-bound) cộng ba xác suất này.

*Phần 2.* Mỗi cặp trong $A_\varepsilon^n$ có xác suất ít nhất là $2^{-n (H(X, Y) + \varepsilon)}$, và tổng của tất cả các xác suất này không vượt quá 1.

*Phần 3.* Với một cặp trong $A_\varepsilon^n$, xét số
$$ \frac1n \log \frac{p(x^n) \, q(y^n)}{p(x^n, y^n)} = \frac1n \log \frac1{p(x^n, y^n)} - \frac1n \log \frac1{p(x^n)} - \frac1n \log \frac1{q(y^n)} . $$
Số này khác $H(X, Y) - H(X) - H(Y) = - I(X; Y)$ không quá $3 \varepsilon$. Vậy với mỗi cặp trong $A_\varepsilon^n$ ta có
$$ 2^{-n (I(X; Y) + 3 \varepsilon)} \, p(x^n, y^n) \le p(x^n) \, q(y^n) \le 2^{-n (I(X; Y) - 3 \varepsilon)} \, p(x^n, y^n) . $$ {#eq:ccth-pointwise}
Cộng các bất đẳng thức này trên mọi cặp trong $A_\varepsilon^n$. Phần ở giữa cho xác suất đối với các từ độc lập, còn tổng của $p(x^n, y^n)$ là xác suất đối với cặp thật, và xác suất này không vượt quá 1.
:::

Cả ba phần đều đúng với mỗi $n$. Chỉ phần thứ nhất cần $n$ lớn thì mới có ích. Trong @ex:ccth-joint-bsc, ta có $V_X = V_Y = 0$ và $V_{XY} = 0.1 \cdot 0.9 \cdot \log^2 9 = 0.904$. Vậy với $n = 1000$ và $\varepsilon = 0.1$, theo phần này, xác suất để cặp thật bị bỏ sót không vượt quá 0.0904, trong khi xác suất chính xác là 0.0009. Cận trong phần 3 là $2^{-231}$, vì $I(X; Y) = 0.531$. Số mũ thật 444 lớn hơn, vì ở đây $3 \varepsilon$ là khá rộng rãi.

## Bức tranh về các cặp

Hãy hình dung một bảng. Các hàng là các từ điển hình $x^n$, có khoảng $2^{n H(X)}$ từ như vậy, và các cột là các từ điển hình $y^n$, có khoảng $2^{n H(Y)}$ từ. Đặt một chấm ở chỗ mà hai từ là điển hình đồng thời. Có khoảng $2^{n H(X, Y)}$ chấm. Vậy một phần khoảng
$$ \frac{2^{n H(X, Y)}}{2^{n H(X)} \cdot 2^{n H(Y)}} = 2^{-n I(X; Y)} $$
của các ô có chấm, như phần 3 đã nói. Một cột trung bình có $2^{n H(X \mid Y)}$ chấm: đó là các đầu vào có thể đã dẫn đến đầu ra này. @fig:ccth-joint cho thấy một bảng nhỏ thuộc loại này.

::: figure fig:ccth-joint {fig=p5-ccth-joint width=0.8}
Các hàng là các từ đầu vào gồm 6 chữ cái với đúng hai số một, và các cột là các từ đầu ra cùng loại. Một chấm đánh dấu hai từ khác nhau ở hai vị trí. Mỗi hàng có 8 chấm trong 15 cột.
:::

Một mã chọn ra một số hàng. Bộ giải mã nhận một cột và tìm một hàng được chọn có chấm trong cột đó. Nếu chỉ tính $2^{nR}$ hàng được chọn, và nếu tỉ lệ các ô có chấm là $2^{-n I(X; Y)}$, thì một cột có một chấm sai với xác suất khoảng $2^{-n (I(X; Y) - R)}$. Xác suất này nhỏ khi $R < I(X; Y)$. Mục tiếp theo biến câu này thành một chứng minh.

::: remark rem:ccth-many (Ba dãy và nhiều dãy hơn)
Với một bộ ba $(X, Y, Z)$, ta đòi hỏi điều kiện $|\frac1n \log \frac1{p(\cdot)} - H(\cdot)| \le \varepsilon$ cho mỗi nhóm trong bảy nhóm $X$, $Y$, $Z$, $(X, Y)$, $(X, Z)$, $(Y, Z)$ và $(X, Y, Z)$. Khi đó phần 1 có bảy phương sai, và phần 2 vẫn đúng như trước. Chương 12 dùng cách này cho nhiều bên gửi.
:::

::: check chk:ccth-joint
1. Cho $X$ là một bit cân đối và $Y = X$. Những cặp từ nào là điển hình đồng thời? Phần 3 nói gì, và xác suất chính xác đối với hai từ độc lập là bao nhiêu?
2. Cho $X$ và $Y$ độc lập. Hai cận của phần 3 nói gì về các từ độc lập?
3. Tìm một phân phối đồng thời với hai từ điển hình $x^n$ và $y^n$ mà không điển hình đồng thời khi $\varepsilon = 0.01$ và $n = 10$.
4. Chứng minh của phần 3 dùng ở đâu sự kiện là một cặp với $p(x^n, y^n) = 0$ không thuộc tập $A_\varepsilon^n$?
:::
