---
title: "Thông tin tương hỗ"
source: content/P5-information-theory/02-divergence-information/03-mutu-information.md
source_hash: "ba070d69"
translator: agent
reviewed_by: ""
---

Hai chữ cái $X$ và $Y$ được gửi cho một người bạn. Một người chơi biết cả hai phân phối biên nhưng không biết rằng hai chữ cái phụ thuộc nhau thì làm việc với phân phối $P_X(x) P_Y(y)$. Cái giá mà người đó trả cho niềm tin sai này là độ phân kỳ của phân phối đồng thời đúng so với tích. Cái giá ấy đo xem $X$ và $Y$ cho biết bao nhiêu về nhau.

::: definition def:mutu-information (Thông tin tương hỗ) {lean="none: chưa có trong Mathlib"}
Cho $X$ và $Y$ là các biến ngẫu nhiên nhận giá trị trong các tập hữu hạn. **Thông tin tương hỗ** của $X$ và $Y$ là
$$ I(X; Y) = \sum_{x, y} P_{XY}(x, y) \log \frac{P_{XY}(x, y)}{P_X(x) P_Y(y)} . $$ {#eq:mutu-information}
Đây là độ phân kỳ của $P_{XY}$ so với phân phối của hai biến độc lập có cùng các phân phối biên.
:::

Nếu $P_{XY}(x, y) > 0$, thì $P_X(x)$ và $P_Y(y)$ cũng dương. Vậy thông tin tương hỗ luôn hữu hạn. Theo @thm:mutu-nonnegative, thông tin tương hỗ không bao giờ âm, và bằng $0$ khi và chỉ khi $X$ và $Y$ độc lập. Thông tin tương hỗ có tính đối xứng: $I(X; Y) = I(Y; X)$. Dấu phẩy ghép các biến thành một biến, nên $I(X; Y, Z)$ là thông tin giữa $X$ và cặp $(Y, Z)$.

::: proposition prop:mutu-forms (Bốn dạng của thông tin tương hỗ) {lean="none: chưa có trong Mathlib"}
Với mọi $X$ và $Y$ chỉ nhận hữu hạn giá trị,
$$ I(X; Y) = H(X) + H(Y) - H(X, Y) = H(X) - H(X \mid Y) = H(Y) - H(Y \mid X) . $$ {#eq:mutu-forms}
Nếu $W_x$ là phân phối có điều kiện của $Y$ khi biết $X = x$, thì ta cũng có
$$ I(X; Y) = \sum_{x : P_X(x) > 0} P_X(x) \, D(W_x \,\Vert\, P_Y) . $$ {#eq:mutu-mean-divergence}
:::

::: proof
Mọi số hạng của @eq:mutu-information với $P_{XY}(x, y) > 0$ đều hữu hạn. Viết lôgarit dưới dạng $\log \frac1{P_X(x)} + \log \frac1{P_Y(y)} - \log \frac1{P_{XY}(x, y)}$. Trung bình của phần thứ nhất là $H(X)$, vì tổng theo $y$ của $P_{XY}(x, y)$ là $P_X(x)$. Tương tự, các phần khác cho $H(Y)$ và $H(X, Y)$. Theo @thm:entr-chain-rule, $H(X, Y) = H(Y) + H(X \mid Y) = H(X) + H(Y \mid X)$. Từ đó ta được @eq:mutu-forms.

Với @eq:mutu-mean-divergence, ta dùng @prop:mutu-divergence-chain. Phân phối biên thứ nhất của $P_{XY}$ và của tích đều là $P_X$, nên độ phân kỳ của chúng bằng $0$. Các phân phối có điều kiện của $y$ khi biết $x$ là $W_x$ và $P_Y$.
:::

Vậy tính trung bình, $I(X; Y)$ là số bit mà $Y$ làm giảm độ bất định của $X$, và theo chiều ngược lại cũng vậy. Từ đó suy ra $I(X; Y) \le \min(H(X), H(Y))$. Với $Y = X$ ta được $I(X; X) = H(X)$. @fig:mutu-bars cho thấy các đại lượng này khớp với nhau như thế nào.

::: figure fig:mutu-bars {fig=p5-mutu-bars width=1.0}
Các đại lượng của bảng trong @ex:mutu-table, vẽ thành các thanh trên cùng một thang. Thanh của $H(X, Y) = 2.366$ được phủ kín bởi $H(X) = 1$ và $H(Y \mid X) = 1.366$, và cũng được phủ kín bởi $H(X \mid Y) = 0.785$ và $H(Y) = 1.581$. Thông tin $I(X; Y) = 0.215$ là phần chồng lên nhau của hai thanh $H(X)$ và $H(Y)$.
:::

::: example ex:mutu-table (Bảng của Chương 1)
Cho $X$ có hai giá trị và $Y$ có ba giá trị, với các xác suất đồng thời
$$ \begin{array}{c|ccc} & y_1 & y_2 & y_3 \\ \hline x_1 & 0.3 & 0.1 & 0.1 \\ x_2 & 0.05 & 0.25 & 0.2 \end{array} $$
Các entropy là $H(X) = 1$, $H(Y) = 1.5813$ và $H(X, Y) = 2.3660$. Vậy $I(X; Y) = 1 + 1.5813 - 2.3660 = 0.2153$ bit.

Dạng @eq:mutu-mean-divergence cho thấy thông tin đến từ đâu. Phân phối của $Y$ là $(0.35, 0.35, 0.3)$. Khi biết $x_1$, phân phối này là $(0.6, 0.2, 0.2)$, với độ phân kỳ $0.1881$. Khi biết $x_2$, phân phối này là $(0.1, 0.5, 0.4)$, với độ phân kỳ $0.2426$. Trung bình là $0.2153$.
:::

::: example ex:mutu-two-bits (Hai bit và tổng của chúng)
Cho $X$ và $Y$ là hai bit cân đối độc lập và $S = X + Y$. Phân phối của $S$ trên $\{0, 1, 2\}$ là $(\frac14, \frac12, \frac14)$, nên $H(S) = 1.5$. Khi đã biết $X$, biến $S$ vẫn còn độ bất định của $Y$, tức là $1$ bit. Vậy $I(X; S) = 1.5 - 1 = 0.5$.

Ta có thể kiểm tra kết quả này từ phía kia. Với $S = 0$ hoặc $S = 2$ ta biết $X$, còn với $S = 1$ ta không biết gì về biến này. Do đó $H(X \mid S) = \frac12$ và $I(X; S) = 1 - \frac12$. Cặp $(X, Y)$ xác định $S$, nên $I(X, Y; S) = H(S) = 1.5$.
:::

::: example ex:mutu-noisy-bit (Một bản sao có nhiễu của một bit)
Cho $X$ là một bit với $\mathbb{P}(X = 1) = a$, và cho $Y$ là đầu ra của kênh đối xứng nhị phân với nhiễu $p$. Khi biết $X$, phân phối của $Y$ có entropy $h(p)$ với cả hai đầu vào. Đầu ra bằng $1$ với xác suất $a * p$. Vậy
$$ I(X; Y) = h(a * p) - h(p) . $$ {#eq:mutu-noisy-bit}
Với $p = 0.1$, giá trị này là $1 - 0.469 = 0.531$ cho một bit cân đối, và là $h(0.18) - h(0.1) = 0.211$ cho $a = 0.1$.
:::

## Thông tin khi biết một biến thứ ba

::: definition def:mutu-conditional (Thông tin tương hỗ có điều kiện) {lean="none: chưa có trong Mathlib"}
Cho $X, Y, Z$ là các biến ngẫu nhiên nhận giá trị trong các tập hữu hạn. Với $z$ thỏa mãn $\mathbb{P}(Z = z) > 0$, gọi $I(X; Y \mid Z = z)$ là thông tin tương hỗ của $X$ và $Y$ dưới phân phối có điều kiện khi biết $Z = z$. **Thông tin tương hỗ có điều kiện** là
$$ I(X; Y \mid Z) = \sum_{z : \mathbb{P}(Z = z) > 0} \mathbb{P}(Z = z) \, I(X; Y \mid Z = z) . $$ {#eq:mutu-conditional}
:::

Đây là một trung bình của các số không âm. Vậy $I(X; Y \mid Z) \ge 0$, và dấu bằng xảy ra khi và chỉ khi $X$ và $Y$ độc lập khi biết mỗi giá trị $z$ có xác suất dương. Áp dụng @prop:mutu-forms với mỗi $z$ và lấy trung bình. Ta được
$$ I(X; Y \mid Z) = H(X \mid Z) - H(X \mid Y, Z) = H(Y \mid Z) - H(Y \mid X, Z) . $$ {#eq:mutu-conditional-forms}

::: theorem thm:mutu-chain-rule (Quy tắc dây chuyền cho thông tin) {lean="none: chưa có trong Mathlib"}
Với các biến ngẫu nhiên $X_1, \ldots, X_n, Y, Z$ chỉ nhận hữu hạn giá trị,
$$ I(X_1, \ldots, X_n; Y) = \sum_{i=1}^n I(X_i; Y \mid X^{i-1}) , $$ {#eq:mutu-chain-rule}
$$ I(X_1, \ldots, X_n; Y \mid Z) = \sum_{i=1}^n I(X_i; Y \mid X^{i-1}, Z) . $$ {#eq:mutu-chain-rule-z}
Với $i = 1$ thì không có điều kiện $X^{i-1}$.
:::

::: proof
Công thức thứ hai với $Z$ là hằng số chính là công thức thứ nhất. Dùng phần 3 của @thm:entr-chain-rule với điều kiện $Z$ và với điều kiện $(Y, Z)$:
$$ H(X^n \mid Z) = \sum_{i=1}^n H(X_i \mid X^{i-1}, Z) , \qquad H(X^n \mid Y, Z) = \sum_{i=1}^n H(X_i \mid X^{i-1}, Y, Z) . $$
Tất cả các số này đều hữu hạn. Theo @eq:mutu-conditional-forms, hiệu của hai vế trái là $I(X^n; Y \mid Z)$. Hiệu của hai số hạng có chỉ số $i$ là $I(X_i; Y \mid X^{i-1}, Z)$.
:::

Thứ tự của các biến là tùy ý. Với ba biến, ta được hai khai triển của cùng một số,
$$ I(X; Y, Z) = I(X; Y) + I(X; Z \mid Y) = I(X; Z) + I(X; Y \mid Z) . $$ {#eq:mutu-two-expansions}
Phần lớn các chứng minh của chương này bắt đầu từ hai khai triển đó. Một hệ quả là nhiều biến hơn không bao giờ cho biết ít hơn: $I(X; Y) \le I(X; Y, Z)$.

Trong @ex:mutu-two-bits, $I(X, Y; S) = I(X; S) + I(Y; S \mid X)$. Số hạng thứ nhất là $0.5$. Khi đã biết $X$, thì $S$ cho biết chính xác $Y$, nên số hạng thứ hai là $1$. Tổng là $1.5$, như trước.

::: pitfall pit:mutu-condition (Một điều kiện có thể làm tăng hoặc làm giảm thông tin)
Theo @thm:entr-conditioning, tính trung bình thì một điều kiện không bao giờ làm tăng entropy. Với thông tin thì không có quy tắc như vậy. Cho $X$ và $Y$ là hai bit cân đối độc lập, và đặt $Z = X + Y$ modulo $2$. Khi đó $I(X; Y) = 0$. Nhưng khi đã biết $Z$, biến $Y$ cho ta $X$, nên $I(X; Y \mid Z) = 1$. Điều kiện này tạo ra thông tin.

Bây giờ cho $X = Y = Z$ là cùng một bit cân đối. Khi đó $I(X; Y) = 1$. Khi đã biết $Z$, không còn gì để biết thêm, nên $I(X; Y \mid Z) = 0$. Ở đây điều kiện làm mất thông tin.
:::

@fig:mutu-xor so sánh hai trường hợp này. Nhiều sách vẽ các entropy thành ba hình tròn chồng lên nhau. Khi đó miền thuộc cả ba hình tròn phải có kích thước $I(X; Y) - I(X; Y \mid Z)$. Với bộ ba thứ nhất, số này là $-1$. Vậy không có hình vẽ nào gồm ba tập điểm mà đúng cho mọi bộ ba.

::: figure fig:mutu-xor {fig=p5-mutu-xor width=1.0 panels=2}
Thông tin giữa $X$ và $Y$ khi không có và khi có điều kiện $Z$, với hai bộ ba bit cân đối. Bên trái: $Z = X + Y$ modulo $2$. Thông tin tăng từ $0$ lên $1$. Bên phải: $X = Y = Z$. Thông tin giảm từ $1$ xuống $0$.
:::

Khi nào một điều kiện chỉ có thể làm tăng thông tin? Nếu $X$ và $Z$ độc lập, thì @eq:mutu-two-expansions cho
$$ I(X; Y) \le I(X; Y, Z) = I(X; Z) + I(X; Y \mid Z) = I(X; Y \mid Z) . $$ {#eq:mutu-independent-condition}

::: check chk:mutu-information
1. Cho $X$ có phân phối đều trên $\{1, 2, 3, 4\}$, và cho $Y$ bằng $1$ nếu $X$ chẵn, bằng $0$ nếu không chẵn. Tìm $I(X; Y)$.
2. Một hàm băm ánh xạ mỗi mật khẩu thành một từ gồm $20$ bit. Cho $X$ là một mật khẩu ngẫu nhiên với $H(X) = 30$, và gọi $Y$ là giá trị băm của nó. Thông tin $I(X; Y)$ có thể lớn đến đâu?
3. Cho $X_1, X_2, X_3$ là các bit cân đối độc lập và $Y = X_1 + X_2 + X_3$ modulo $2$. Tìm ba số hạng của @eq:mutu-chain-rule.
:::
