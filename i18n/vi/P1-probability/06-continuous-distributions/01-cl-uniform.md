---
title: Phân phối đều
source: content/P1-probability/06-continuous-distributions/01-cl-uniform.md
source_hash: "9a6ac4cc"
translator: agent
reviewed_by: ""
---

Một cửa hàng làm tròn mỗi giá tiền đến xu gần nhất. Sai số làm tròn nằm giữa $-\frac12$ và $\frac12$ xu, và không phần nào của khoảng này được ưu tiên. Một chuyến xe buýt cứ 10 phút đến một lần, và bạn đến trạm vào một thời điểm ngẫu nhiên. Thời gian bạn chờ nằm giữa 0 và 10 phút, không phần nào được ưu tiên. Cả hai kết quả đều có phân phối đều trên một khoảng.

## Định nghĩa

Chương 1 đã xây dựng xác suất đều trên một khoảng như một không gian xác suất (@def:uniform-interval). Ở đây ta xem nó là phân phối của một biến ngẫu nhiên.

::: definition def:uniform-law (Phân phối đều)
Cho $a < b$ là các số thực. Một biến ngẫu nhiên $X$ có **phân phối đều** trên $[a, b]$ nếu nó có mật độ
$$ f(x) = \begin{cases} \dfrac{1}{b - a} , & a \le x \le b , \\[1ex] 0 , & \text{trường hợp khác.} \end{cases} $$
Ta viết $X \sim \operatorname{Unif}(a, b)$.
:::

::: lean def:uniform-law
:::

Mật độ là hằng số trên $[a, b]$, và tích phân của nó bằng $(b - a) \cdot \frac{1}{b - a} = 1$. Giá trị của một mật độ tại từng điểm riêng lẻ không làm thay đổi xác suất nào (@prop:rv-density-facts). Vì vậy khoảng mở $(a, b)$ cho cùng một phân phối, và ta không tách hai trường hợp. Lấy tích phân mật độ, ta được hàm phân phối
$$ F(x) = \begin{cases} 0 , & x < a , \\ \dfrac{x - a}{b - a} , & a \le x \le b , \\ 1 , & x > b . \end{cases} $$ {#eq:cl-uniform-cdf}
@fig:cl-uniform vẽ hai hàm này cho $\operatorname{Unif}(1, 4)$. Xác suất của một đoạn con của khoảng bằng độ dài của nó chia cho $b - a$, dù đoạn đó nằm ở đâu.

::: figure fig:cl-uniform {fig=p1-uniform-density width=1}
Phân phối đều trên $[1, 4]$. (a) Mật độ, với giá trị $\frac13$ trên $[1, 4]$; diện tích tô bóng trên $[2, 3]$ là $\mathbb{P}(2 \le X \le 3) = \frac13$. (b) Hàm phân phối, một đường dốc thẳng từ 0 tại 1 đến 1 tại 4; từ 2 đến 3 nó tăng thêm $\frac13$.
:::

Ví dụ về các biến có phân phối đều:

- sai số làm tròn của một giá tiền, $\operatorname{Unif}(-\frac12, \frac12)$ tính bằng xu;
- thời gian chờ một chuyến xe buýt cứ 10 phút đến một lần, $\operatorname{Unif}(0, 10)$, khi ta đến vào một thời điểm ngẫu nhiên;
- góc của một con quay, $\operatorname{Unif}(0, 2\pi)$;
- đầu ra của một bộ sinh số ngẫu nhiên, $\operatorname{Unif}(0, 1)$, như một sự lý tưởng hóa của rất nhiều giá trị của nó.

Một phản ví dụ: không có phân phối đều trên cả đường thẳng $\mathbb{R}$. Một mật độ hằng $c$ trên $\mathbb{R}$ có tích phân bằng $\infty$ nếu $c > 0$ và bằng $0$ nếu $c = 0$, không bao giờ bằng 1. Tương tự, không có phân phối đều trên $[0, \infty)$. Một “số thực ngẫu nhiên” mà mọi giá trị đều có khả năng như nhau thì không tồn tại.

## Các tính chất của phân phối đều

::: proposition prop:cl-uniform-facts (Các tính chất của phân phối đều)
Cho $X \sim \operatorname{Unif}(a, b)$.

1. Với $a \le c \le d \le b$, $\mathbb{P}(c \le X \le d) = \dfrac{d - c}{b - a}$.
2. Nếu $U \sim \operatorname{Unif}(0, 1)$ thì $a + (b - a) U \sim \operatorname{Unif}(a, b)$.
3. $\mathbb{E}[X] = \dfrac{a + b}{2}$ và $\operatorname{Var}(X) = \dfrac{(b - a)^2}{12}$.
:::

::: proof
1. Theo @prop:rv-density-facts, xác suất bằng $\int_c^d \frac{dx}{b - a} = \frac{d - c}{b - a}$.
2. Áp dụng @thm:density-transform với $I = (0, 1)$ và $g(u) = a + (b - a) u$. Mật độ của $U$ bằng 1 trên $I$, và $g'(u) = b - a \neq 0$. Vậy $J = (a, b)$, hàm ngược là $h(y) = (y - a)/(b - a)$, và $h'(y) = 1/(b - a)$. Định lý cho mật độ $1 \cdot \frac{1}{b - a}$ trên $(a, b)$, và 0 ở chỗ khác.
3. Trước hết cho $U \sim \operatorname{Unif}(0, 1)$. Khi đó $\mathbb{E}[U] = \int_0^1 u \, du = \frac12$, và $\mathbb{E}[U^2] = \int_0^1 u^2 \, du = \frac13$ theo @thm:lotus. Vậy $\operatorname{Var}(U) = \frac13 - \frac14 = \frac1{12}$ theo @prop:variance-formula. Theo phần 2, $X$ có cùng phân phối với $a + (b - a) U$, và kỳ vọng cùng phương sai chỉ phụ thuộc vào phân phối. Tính tuyến tính (@thm:linearity-expectation) cho $\mathbb{E}[X] = a + \frac{b - a}{2} = \frac{a + b}{2}$, và @prop:variance-formula cho $\operatorname{Var}(X) = (b - a)^2 \cdot \frac1{12}$.
:::

::: lean prop:cl-uniform-facts
:::

Kỳ vọng là trung điểm, đúng như tính đối xứng gợi ý. Độ lệch chuẩn bằng $(b - a)/\sqrt{12} \approx 0.29 \, (b - a)$. Phần 2 cũng đúng theo chiều ngược lại: nếu $X \sim \operatorname{Unif}(a, b)$ thì $(X - a)/(b - a) \sim \operatorname{Unif}(0, 1)$. Vậy mỗi phân phối đều là một bản sao được kéo giãn và tịnh tiến của $\operatorname{Unif}(0, 1)$, phân phối đều tiêu chuẩn.

::: example ex:cl-uniform-stick (Ví dụ mẫu: đầu gần hơn)
Một điểm $X$ có phân phối đều trên một que dài 1, tức là đoạn $[0, 1]$. Gọi $D$ là khoảng cách từ $X$ đến đầu que gần hơn. Tìm phân phối của $D$ và kỳ vọng của nó.

Khoảng cách là $D = \min(X, 1 - X)$, với giá trị trong $[0, \frac12]$. Với $0 \le d \le \frac12$, biến cố $\{D \le d\}$ là $\{X \le d\} \cup \{X \ge 1 - d\}$, hợp của hai đoạn rời nhau có độ dài $d$. Vậy $F_D(d) = 2d$ trên $[0, \frac12]$, với $F_D = 0$ ở bên dưới và $F_D = 1$ ở bên trên. Đây là @eq:cl-uniform-cdf với $a = 0$ và $b = \frac12$, nên $D \sim \operatorname{Unif}(0, \frac12)$, và $\mathbb{E}[D] = \frac14$.
:::

::: pitfall pit:cl-uniform-functions (Một hàm của một biến có phân phối đều hiếm khi có phân phối đều)
Nếu $U \sim \operatorname{Unif}(0, 1)$ thì $2U$ và $3 - U$ có phân phối đều, nhưng $U^2$ thì không. Hàm phân phối của nó là $\mathbb{P}(U^2 \le y) = \mathbb{P}(U \le \sqrt y) = \sqrt y$ với $0 \le y \le 1$, nên $U^2$ nhận giá trị nhỏ thường xuyên hơn giá trị lớn. Chỉ các ánh xạ affine mới giữ cho một phân phối là phân phối đều.
:::

::: check chk:cl-uniform
1. Sai số làm tròn $E$ của một giá tiền có phân phối $\operatorname{Unif}(-\frac12, \frac12)$ tính bằng xu. Tìm $\mathbb{P}(\lvert E \rvert > 0.4)$ và độ lệch chuẩn của $E$.
2. Một chuyến xe buýt cứ 15 phút đến một lần, và bạn đến vào một thời điểm ngẫu nhiên. Tìm xác suất bạn phải chờ hơn 10 phút, và thời gian chờ trung bình.
3. Cho $X \sim \operatorname{Unif}(0, 2)$. Tìm $\mathbb{E}[X^3]$ và phân phối của $1 - X/2$.
:::
