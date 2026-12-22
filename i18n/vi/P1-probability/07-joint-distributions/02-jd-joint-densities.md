---
title: Hàm khối xác suất đồng thời, mật độ đồng thời và phân phối biên
source: content/P1-probability/07-joint-distributions/02-jd-joint-densities.md
source_hash: "1cd018c9"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối ba lần. Gọi $X$ là số mặt ngửa trong hai lần tung đầu và $Y$ là số mặt ngửa trong cả ba lần. Mỗi dãy trong 8 dãy có xác suất $\frac18$. Cặp $(X, Y)$ chỉ nhận sáu giá trị, và ta có thể liệt kê xác suất của mỗi giá trị trong một bảng.

## Hàm khối xác suất đồng thời

::: definition def:jd-joint-pmf (Hàm khối xác suất đồng thời)
Một vectơ ngẫu nhiên $(X, Y)$ là rời rạc nếu nó nhận giá trị trong một tập đếm được $S \subseteq \mathbb{R}^2$. **Hàm khối xác suất đồng thời** của nó là
$$ p_{X,Y}(x, y) = \mathbb{P}(X = x, \ Y = y) , \qquad (x, y) \in \mathbb{R}^2 . $$
:::

::: lean def:jd-joint-pmf
:::

Cặp này rời rạc khi và chỉ khi $X$ và $Y$ rời rạc: nếu $X$ nhận giá trị trong $S_1$ và $Y$ trong $S_2$ thì $(X, Y)$ nhận giá trị trong tập đếm được $S_1 \times S_2$. Hàm khối xác suất đồng thời không âm, bằng 0 ngoài $S$, và các giá trị của nó có tổng bằng 1 theo tính cộng tính đếm được. Với một tập $B$ của mặt phẳng,
$$ \mathbb{P}\big((X, Y) \in B\big) = \sum_{(x, y) \in B \cap S} p_{X,Y}(x, y) . $$

Trong ví dụ đồng xu, $X = Y$ khi lần tung thứ ba ra mặt sấp, và $Y = X + 1$ khi nó ra mặt ngửa. Vậy $p_{X,Y}(x, x) = p_{X,Y}(x, x + 1) = \frac12 \, \mathbb{P}(X = x)$, lần lượt bằng $\frac18$, $\frac28$, $\frac18$ với $x = 0, 1, 2$. @fig:jd-joint-pmf-table vẽ bảng này.

::: figure fig:jd-joint-pmf-table {fig=p1-joint-pmf-table width=0.8}
Hàm khối xác suất đồng thời của $X$, số mặt ngửa trong hai lần đầu của ba lần tung, và $Y$, số mặt ngửa trong cả ba lần, tính theo đơn vị $\frac18$. Tổng mỗi hàng là xác suất của $X$ (lề phải), tổng mỗi cột là xác suất của $Y$ (lề dưới). Các ô trống có xác suất 0.
:::

## Phân phối biên

::: definition def:marginal (Phân phối biên)
Cho $(X, Y)$ là một vectơ ngẫu nhiên. Phân phối của $X$ và phân phối của $Y$ là các **phân phối biên** của $(X, Y)$. Tương tự, các phân phối biên của $(X_1, \ldots, X_n)$ là các phân phối của các tọa độ $X_i$.
:::

::: lean def:marginal
:::

::: proposition prop:jd-marginal-pmf (Hàm khối xác suất biên)
Cho $(X, Y)$ rời rạc với các giá trị trong $S_1 \times S_2$. Khi đó
$$ p_X(x) = \sum_{y \in S_2} p_{X,Y}(x, y) , \qquad p_Y(y) = \sum_{x \in S_1} p_{X,Y}(x, y) . $$
:::

::: proof
Biến cố $\{X = x\}$ là hợp rời của đếm được các biến cố $\{X = x, Y = y\}$, $y \in S_2$, vì $Y$ nhận đúng một giá trị trong $S_2$. Tính cộng tính đếm được cho công thức thứ nhất. Công thức thứ hai chứng minh tương tự khi đổi vai trò của hai biến.
:::

::: lean prop:jd-marginal-pmf
:::

Trong ví dụ đồng xu, $p_X = (\frac14, \frac12, \frac14)$ trên $\{0, 1, 2\}$ và $p_Y = (\frac18, \frac38, \frac38, \frac18)$ trên $\{0, 1, 2, 3\}$. Đây là các phân phối $\operatorname{Bin}(2, \frac12)$ và $\operatorname{Bin}(3, \frac12)$ của Chương 5.

## Mật độ đồng thời

Với một điểm trong một miền của mặt phẳng, như phi tiêu của @sec:jd-random-vectors, một bảng không dùng được: mỗi điểm riêng lẻ có xác suất 0. Như với một biến, ta dùng một mật độ, lần này là một hàm hai biến, và tính xác suất như thể tích dưới đồ thị của nó.

Ta cần tích phân bội hai. Ở đây bạn không cần lý thuyết của chúng. Bạn chỉ cần tính tích phân trên một miền bằng hai tích phân một biến, cái này sau cái kia, còn N2, Chương 10 cho các chứng minh. Một hàm $f$ trên mặt phẳng là liên tục từng khúc nếu nó liên tục ngoại trừ trên hữu hạn đường thẳng và đồ thị của các hàm liên tục. Với một hàm $f \ge 0$ như vậy và một miền $B$ giới hạn bởi các đường cong như vậy, tích phân bội hai $\iint_B f(x, y) \, dx \, dy$ là thể tích dưới đồ thị của $f$ trên $B$. Để tính nó, ta cố định $x$ và lấy tích phân theo $y$, rồi lấy tích phân kết quả theo $x$. Thứ tự kia cho cùng một giá trị. Điều này cũng đúng khi $B$ không bị chặn, và cho phép giá trị $\infty$. Ta chỉ dùng điều này cho $f \ge 0$ hoặc cho các tích phân hội tụ tuyệt đối.

::: definition def:joint-density (Mật độ đồng thời)
Một **mật độ đồng thời** của một vectơ ngẫu nhiên $(X, Y)$ là một hàm liên tục từng khúc $f : \mathbb{R}^2 \to [0, \infty)$ sao cho
$$ \mathbb{P}(a < X \le b, \ c < Y \le d) = \int_a^b \!\! \int_c^d f(x, y) \, dy \, dx $$
với mọi $a < b$ và $c < d$. Ta viết $f_{X,Y}$ cho một mật độ đồng thời của $(X, Y)$. Mật độ đồng thời của $(X_1, \ldots, X_n)$ được định nghĩa tương tự với các hình hộp trong $\mathbb{R}^n$.
:::

::: lean def:joint-density
:::

Từ các hình chữ nhật ta có được các miền khác. Cho $B$ là một miền giới hạn bởi hữu hạn đường thẳng và đồ thị. Khi đó
$$ \mathbb{P}\big((X, Y) \in B\big) = \iint_B f_{X,Y}(x, y) \, dx \, dy . $$
Hai vế đều là các xác suất trùng nhau trên các hình chữ nhật, và N6 chứng minh rằng chúng trùng nhau trên mọi tập Borel. Nói riêng, $F_{X,Y}(x, y) = \int_{-\infty}^x \int_{-\infty}^y f$, tổng thể tích dưới $f$ bằng 1, và tại một điểm mà $f$ liên tục, $\partial^2 F_{X,Y} / \partial x \, \partial y = f$. @fig:jd-joint-density-surface vẽ một mật độ đồng thời dưới dạng một mặt cong.

::: figure fig:jd-joint-density-surface {fig=p1-joint-density-surface width=0.85}
Mật độ đồng thời $f(x, y) = \frac{1}{2\pi} e^{-(x^2 + y^2)/2}$ của hai tọa độ của một phi tiêu, trên hình vuông $[-3, 3]^2$. Thể tích trên hình vuông tô đậm $(0, 1]^2$ là xác suất để phi tiêu cắm vào đó, $\big(\int_0^1 \varphi\big)^2 \approx 0.3413^2 \approx 0.117$, với mật độ chuẩn tắc $\varphi$ của Chương 6.
:::

::: proposition prop:jd-marginal-density (Mật độ biên)
Cho $(X, Y)$ có mật độ đồng thời $f$. Khi đó $X$ và $Y$ có mật độ, và
$$ f_X(x) = \int_{-\infty}^{\infty} f(x, y) \, dy , \qquad f_Y(y) = \int_{-\infty}^{\infty} f(x, y) \, dx $$
là các mật độ của $X$ và $Y$, tại mỗi điểm mà các tích phân là các hàm liên tục từng khúc.
:::

::: proof
Biến cố $\{X \le x\}$ là $\{(X, Y) \in B\}$ với nửa mặt phẳng $B = (-\infty, x] \times \mathbb{R}$. Tính thể tích trên $B$ như một tích phân lặp với tích phân theo $y$ ở bên trong:
$$ F_X(x) = \iint_B f = \int_{-\infty}^{x} \Big( \int_{-\infty}^{\infty} f(u, y) \, dy \Big) du = \int_{-\infty}^{x} f_X(u) \, du . $$
Đây là định nghĩa của mật độ (@def:density). Chứng minh cho $Y$ tương tự, với tích phân theo $x$ ở bên trong.
:::

::: lean prop:jd-marginal-density
:::

::: example ex:jd-x-plus-y (Một mật độ trên hình vuông)
Cho $(X, Y)$ có mật độ đồng thời $f(x, y) = x + y$ trên hình vuông đơn vị $[0, 1]^2$, và bằng 0 bên ngoài. Tổng thể tích là $\int_0^1 \int_0^1 (x + y) \, dy \, dx = \int_0^1 (x + \frac12) \, dx = 1$, nên $f$ là một mật độ. Tích phân bên trong chính là mật độ biên: $f_X(x) = x + \frac12$ trên $[0, 1]$, và do tính đối xứng, $f_Y(y) = y + \frac12$. Xác suất để $X + Y \le 1$ là thể tích trên tam giác nằm dưới đường thẳng $x + y = 1$:
$$ \mathbb{P}(X + Y \le 1) = \int_0^1 \int_0^{1-x} (x + y) \, dy \, dx = \int_0^1 \Big( x(1 - x) + \frac{(1 - x)^2}{2} \Big) dx = \int_0^1 \frac{1 - x^2}{2} \, dx = \frac13 . $$
:::

::: example ex:jd-min-max-density (Ví dụ mẫu: giá trị nhỏ hơn và giá trị lớn hơn)
Trong @ex:jd-min-max-cdf ta đã tìm được $F_{X,Y}(x, y) = 2xy - x^2$ với $0 \le x \le y \le 1$, trong đó $X$ và $Y$ là tọa độ nhỏ hơn và tọa độ lớn hơn của một điểm có phân phối đều trong hình vuông. Ở đó $\partial^2 F / \partial x \, \partial y = 2$. Nơi $x > y$, hàm $F = y^2$ không phụ thuộc vào $x$, nên đạo hàm hỗn hợp bằng 0. Điều này gợi ý mật độ đồng thời
$$ f_{X,Y}(x, y) = 2 \quad \text{với } 0 \le x \le y \le 1 , \qquad 0 \text{ trong trường hợp khác} . $$
Ta kiểm tra định nghĩa trên một góc phần tư: với $0 \le x \le y \le 1$, $\int_0^x \int_u^y 2 \, dv \, du = \int_0^x 2(y - u) \, du = 2xy - x^2$, đúng như yêu cầu, và công thức hình chữ nhật của @thm:jd-joint-cdf-properties cho các hình chữ nhật. Các mật độ biên là
$$ f_X(x) = \int_x^1 2 \, dy = 2(1 - x) , \qquad f_Y(y) = \int_0^y 2 \, dx = 2y , \qquad 0 \le x, y \le 1 . $$
Vậy giá trị nhỏ hơn có xu hướng gần 0 và giá trị lớn hơn có xu hướng gần 1. @fig:jd-marginal-projection vẽ tam giác và hai mật độ biên.
:::

::: figure fig:jd-marginal-projection {fig=p1-marginal-projection width=0.8}
Giá trị nhỏ hơn $X$ và giá trị lớn hơn $Y$ của hai số ngẫu nhiên đều độc lập. Mật độ đồng thời bằng 2 trên tam giác tô bóng, và các chấm là 300 cặp mô phỏng. Bên dưới tam giác là mật độ biên $f_X(x) = 2(1 - x)$, và bên trái, xoay một góc vuông, là mật độ biên $f_Y(y) = 2y$.
:::

Một phản ví dụ: cho $X$ có phân phối đều trên $[0, 1]$ và $Y = X$. Mỗi biến $X$ và $Y$ đều có mật độ, nhưng cặp này không có mật độ đồng thời. Toàn bộ xác suất nằm trên đường chéo $\{y = x\}$, nên $\mathbb{P}((X, Y) \in D) = 1$ với đường chéo $D$. Nếu tồn tại một mật độ đồng thời $f$ thì xác suất của một dải hẹp $D_\varepsilon = \{|y - x| \le \varepsilon\}$ trong hình vuông sẽ là $\iint_{D_\varepsilon} f$, và đại lượng này tiến tới 0 khi $\varepsilon \to 0$. Nhưng dải này chứa $D$, nên xác suất của nó bằng 1.

## Kỳ vọng của hàm hai biến

Với một biến, luật của nhà thống kê vô thức (@thm:lotus) tính $\mathbb{E}[g(X)]$ từ phân phối của $X$. Điều tương tự đúng cho một cặp.

::: theorem thm:jd-lotus (Kỳ vọng của một hàm hai biến)
Cho $(X, Y)$ là một vectơ ngẫu nhiên và $g : \mathbb{R}^2 \to \mathbb{R}$ là một hàm sao cho $g(X, Y)$ là một biến ngẫu nhiên.

1. Nếu $(X, Y)$ rời rạc với các giá trị trong $S$ thì $g(X, Y)$ khả tích khi và chỉ khi $\sum_{(x, y) \in S} |g(x, y)| \, p_{X,Y}(x, y) < \infty$, và khi đó $\mathbb{E}[g(X, Y)] = \sum_{(x, y) \in S} g(x, y) \, p_{X,Y}(x, y)$.
2. Nếu $(X, Y)$ có mật độ đồng thời $f$ và $g$ liên tục từng khúc thì $g(X, Y)$ khả tích khi và chỉ khi $\iint |g| f < \infty$, và khi đó
$$ \mathbb{E}[g(X, Y)] = \iint_{\mathbb{R}^2} g(x, y) \, f(x, y) \, dx \, dy . $$
:::

::: proof
Phần 1 có chứng minh giống hệt phần 1 của @thm:lotus: gom các điểm $(x, y)$ của $S$ theo giá trị của $g$. Phần 2 được chứng minh trong N6. Với một hàm $g$ nhận hữu hạn giá trị $v_k$ trên các miền $B_k$, nó suy ra từ $\mathbb{P}(g(X, Y) = v_k) = \iint_{B_k} f$.
:::

::: lean thm:jd-lotus
:::

Chẳng hạn, với mật độ $x + y$ của @ex:jd-x-plus-y, $\mathbb{E}[XY] = \int_0^1 \int_0^1 xy(x + y) \, dy \, dx = 2 \int_0^1 \int_0^1 x^2 y \, dy \, dx = \frac13$.

::: pitfall pit:jd-no-joint-density (Hai mật độ không cho một mật độ đồng thời)
Nếu mỗi biến $X$ và $Y$ có một mật độ thì cặp $(X, Y)$ chưa chắc có mật độ đồng thời, như phản ví dụ $Y = X$ cho thấy. Ngoài ra, tích phân của một mật độ đồng thời trên mặt phẳng phải bằng 1, chứ không phải trên một đường thẳng. Trước khi lấy tích phân, hãy kiểm tra rằng công thức bạn dùng là một mật độ đồng thời của cặp, và tìm miền mà nó khác 0.
:::

::: check chk:jd-joint-densities
1. Trong ví dụ đồng xu, tìm $\mathbb{P}(X = Y)$ và $\mathbb{P}(Y - X = 1)$ từ bảng.
2. Cho $f(x, y) = c\,xy$ trên $[0, 1] \times [0, 2]$ và bằng 0 bên ngoài. Tìm $c$ và các mật độ biên.
3. Với giá trị nhỏ hơn và giá trị lớn hơn của @ex:jd-min-max-density, tìm $\mathbb{P}(Y > 2X)$.
4. Dùng @thm:jd-lotus để tìm $\mathbb{E}[\max(X, Y)]$ với hai con xúc xắc cân đối.
:::
