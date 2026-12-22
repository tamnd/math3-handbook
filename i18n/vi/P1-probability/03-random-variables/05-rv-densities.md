---
title: Mật độ
source: content/P1-probability/03-random-variables/05-rv-densities.md
source_hash: "9a3ca5ae"
translator: agent
reviewed_by: ""
---

Ném một phi tiêu vào một tấm bia tròn bán kính 1, sao cho điểm trúng đều trên hình tròn, và gọi $R$ là khoảng cách từ điểm đó đến tâm. Mỗi trị riêng lẻ của $R$ có xác suất 0, nên hàm khối xác suất không giúp được gì. Nhưng một khoảng ngắn thì có xác suất. Phi tiêu rơi cách tâm không quá $r$ khi nó rơi vào hình tròn bán kính $r$, nên $F_R(r) = \frac{\pi r^2}{\pi} = r^2$ với $0 \le r \le 1$. Vành mỏng giữa hai bán kính $r$ và $r + h$ có xác suất
$$ F_R(r + h) - F_R(r) = 2rh + h^2 \approx 2r \cdot h . $$
Vậy gần $r$, xác suất vào khoảng $2r$ trên một đơn vị độ dài. Hàm $f(r) = 2r$ là một mật độ của xác suất, giống như khối lượng trên một đơn vị độ dài là mật độ của một sợi dây. Khi đó một xác suất là một tích phân của mật độ, cũng như một khối lượng.

## Biến ngẫu nhiên có mật độ

::: definition def:density (Mật độ)
Một **mật độ** của một biến ngẫu nhiên $X$ là một hàm $f : \mathbb{R} \to [0, \infty)$ khả tích Riemann trên mỗi khoảng bị chặn, sao cho
$$ F_X(x) = \int_{-\infty}^{x} f(t) \, dt \qquad \text{với mọi } x \in \mathbb{R} . $$
Ta viết $f_X$ cho một mật độ của $X$, và nói rằng $X$ có mật độ, hay $X$ liên tục. Mật độ còn được gọi là mật độ xác suất.
:::

::: lean def:density
:::

Tích phân ở đây là một [[riemann-integral]] suy rộng trên một nửa đường thẳng (N1, Chương 12). Hàm $f$ cũng có thể không bị chặn gần hữu hạn điểm, miễn là các tích phân suy rộng hội tụ. Cho $x \to \infty$ và dùng phần 3 của @thm:cdf-properties, ta được $\int_{-\infty}^{\infty} f(t) \, dt = 1$.

::: proposition prop:rv-density-facts (Xác suất tính từ mật độ)
Cho $X$ có mật độ $f$. Khi đó:

1. $\mathbb{P}(a < X \le b) = \int_a^b f(t) \, dt$ với mọi $a < b$;
2. $F_X$ liên tục, nên $\mathbb{P}(X = x) = 0$ với mọi $x$, và bốn khoảng có hai đầu mút $a$ và $b$ đều có xác suất $\int_a^b f(t) \, dt$;
3. tại mỗi điểm $x$ mà $f$ liên tục, $F_X$ khả vi và $F_X'(x) = f(x)$.

Ngược lại, cho $F$ là hàm phân phối của $X$. Nếu $F$ liên tục, và khả vi với đạo hàm liên tục trừ tại hữu hạn điểm, thì $f = F'$, với giá trị tùy ý tại các điểm đó, là một mật độ của $X$.
:::

::: proof
1. Theo định nghĩa, $F_X(b) - F_X(a) = \int_{-\infty}^{b} f - \int_{-\infty}^{a} f = \int_a^b f$.

2. Với $h > 0$, phần 1 cho $F_X(x + h) - F_X(x) = \int_x^{x + h} f$, và đại lượng này dần tới 0 khi $h \to 0$, vì tích phân của một hàm khả tích trên một khoảng co lại dần tới 0 (N1, Chương 11). Bên trái cũng vậy. Do đó $F_X$ liên tục, và phần 4 của @thm:cdf-properties cho $\mathbb{P}(X = x) = 0$. Vì thế thêm hay bớt một đầu mút không làm thay đổi xác suất nào.

3. Đây là định lý cơ bản của giải tích (N1, Chương 11), áp dụng cho hàm $x \mapsto \int_{a}^{x} f(t) \, dt$ với một $a < x$ bất kỳ.

Với chiều ngược lại, gọi các điểm ngoại lệ là $c_1 < \cdots < c_m$. Trên mỗi khoảng giữa chúng, $F$ có đạo hàm liên tục $f$, nên định lý cơ bản cho $F(y) - F(x) = \int_x^y f$ với $x < y$ trong khoảng đó. Hai vế đều liên tục theo $x$ và $y$, nên công thức cũng đúng trên khoảng đóng, và cộng các mảnh lại ta được công thức với mọi $x < y$. Cho $x \to -\infty$: khi đó $F(x) \to 0$, và do đó $F(y) = \int_{-\infty}^{y} f$.
:::

::: lean prop:rv-density-facts
:::

Phần 1 nói rằng một xác suất là một diện tích dưới đồ thị của mật độ. @fig:rv-density-area minh họa điều này với thời gian chờ của @sec:rv-distribution-functions, có hàm phân phối $1 - e^{-t}$ với đạo hàm $e^{-t}$ khi $t > 0$.

::: figure fig:rv-density-area {fig=p1-density-area width=1.0}
Thời gian chờ $T$ với mật độ $f(t) = e^{-t}$ khi $t \ge 0$. (a) Xác suất $\mathbb{P}(0.5 < T \le 1.5)$ là diện tích được tô $e^{-0.5} - e^{-1.5} \approx 0.383$. (b) Cũng số đó là độ tăng $F(1.5) - F(0.5)$ của hàm phân phối.
:::

::: example ex:rv-density-examples (Các mật độ)
1. Một điểm đều trên $[a, b]$, với $a < b$, có mật độ $f(x) = \frac{1}{b - a}$ trên $[a, b]$ và $f(x) = 0$ ở ngoài. Đây là phân phối đều trên $[a, b]$.
2. Với $\lambda > 0$, hàm $f(t) = \lambda e^{-\lambda t}$ khi $t \ge 0$ và $f(t) = 0$ khi $t < 0$ là một mật độ, với hàm phân phối $1 - e^{-\lambda t}$ khi $t \ge 0$. Đây là phân phối mũ với cường độ $\lambda$. Thời gian chờ $T$ ở trên có $\lambda = 1$.
3. Khoảng cách $R$ từ phi tiêu đến tâm có $F_R(r) = r^2$ trên $[0, 1]$. Hàm $F_R$ này liên tục, có đạo hàm liên tục trừ tại 0 và 1, nên $f_R(r) = 2r$ trên $[0, 1]$ và bằng 0 ở ngoài là một mật độ.
:::

## Mật độ không phải là gì

Mật độ không phải là xác suất. Phân phối đều trên $[0, \frac12]$ có mật độ bằng 2 trên khoảng đó. Mật độ thậm chí có thể không bị chặn: $f(x) = \frac{1}{2\sqrt{x}}$ trên $(0, 1]$ là một mật độ, vì $\int_0^1 \frac{dx}{2\sqrt x} = 1$, và ta sẽ gặp nó ở @sec:rv-transformations. Điều đúng là: khi $f$ liên tục tại $x$, tích $f(x) \cdot h$ xấp xỉ xác suất của một khoảng ngắn độ dài $h$ tại $x$.

Mật độ cũng không duy nhất. Nếu ta thay đổi $f$ tại hữu hạn điểm thì không tích phân nào thay đổi, nên hàm mới cũng là một mật độ của $X$. Vì vậy ta nói “một mật độ” chứ không nói “mật độ”, dù ta thường chọn mật độ đơn giản nhất.

Không phải biến ngẫu nhiên nào cũng có mật độ. Một biến ngẫu nhiên rời rạc không có mật độ: theo phần 2 của @prop:rv-density-facts, một biến ngẫu nhiên có mật độ thì có $\mathbb{P}(X = x) = 0$ với mọi $x$. Thời gian chờ $W$ ở đèn giao thông cũng không có mật độ, vì $\mathbb{P}(W = 0) = \frac13$. Đáng ngạc nhiên hơn, một hàm phân phối liên tục không nhất thiết đến từ một mật độ. @fig:rv-cantor vẽ một hàm phân phối mà Georg Cantor mô tả năm 1884 [@cantor1884]. Nó liên tục và tăng từ 0 đến 1. Nhưng nó không đổi trên các khoảng có tổng độ dài bằng 1, nên đạo hàm của nó bằng 0 ở ngoài một tập có độ dài 0. Một mật độ sẽ phải trùng với đạo hàm này, và khi đó tích phân của nó bằng 0 chứ không phải 1. @exr:rv-cantor xây dựng một biến ngẫu nhiên có hàm phân phối này và chứng minh rằng nó không có mật độ.

::: figure fig:rv-cantor {fig=p1-cantor-function width=0.8}
Hàm phân phối Cantor. Nó không đổi và bằng $\frac12$ trên $[\frac13, \frac23]$, bằng $\frac14$ và $\frac34$ trên các đoạn một phần ba ở giữa của $[0, \frac13]$ và $[\frac23, 1]$, và cứ tiếp tục như thế. Nó không có bước nhảy nào, nhưng chỉ tăng trên một tập có tổng độ dài bằng 0.
:::

::: example ex:rv-density-constant (Ví dụ mẫu: tìm hằng số)
Cho $f(x) = c x (1 - x)$ với $0 \le x \le 1$ và $f(x) = 0$ ở ngoài. Tìm $c$ để $f$ là một mật độ, rồi tìm $F$ và các xác suất $\mathbb{P}(X > \frac12)$ và $\mathbb{P}(X \le \frac14)$.

Hàm phải có tích phân bằng 1. Vì $\int_0^1 x(1 - x) \, dx = \frac12 - \frac13 = \frac16$, ta cần $c = 6$. Với $0 \le x \le 1$,
$$ F(x) = \int_0^x 6t(1 - t) \, dt = 3x^2 - 2x^3 , $$
với $F = 0$ ở bên trái và $F = 1$ ở bên phải. Khi đó $\mathbb{P}(X > \frac12) = 1 - F(\frac12) = 1 - \frac34 + \frac14 = \frac12$, đúng như tính đối xứng của $f$ qua $\frac12$ cho thấy. Còn $\mathbb{P}(X \le \frac14) = 3 \cdot \frac{1}{16} - 2 \cdot \frac{1}{64} = \frac{5}{32}$.
:::

::: pitfall pit:rv-density-value (Đọc mật độ như một xác suất)
“Mật độ tại 0.3 bằng 1.26” không có nghĩa là “$\mathbb{P}(X = 0.3) = 1.26$”. Xác suất đó bằng 0. Một giá trị của mật độ có đơn vị “xác suất trên một đơn vị của $x$”, và chỉ tích phân của nó trên một khoảng mới là một xác suất. Nếu bạn đổi đơn vị của $x$ từ mét sang xentimét, mọi giá trị của mật độ đều bị chia cho 100, còn mọi xác suất vẫn giữ nguyên.
:::

::: check chk:rv-densities
1. Tìm $c$ để $f(x) = c e^{-2\lvert x \rvert}$ là một mật độ trên $\mathbb{R}$, và tìm $\mathbb{P}(X > 1)$.
2. Cho $F(x) = x^3$ trên $[0, 1]$, với $F = 0$ ở bên trái và $F = 1$ ở bên phải. Tìm một mật độ, và tìm $\mathbb{P}(\frac12 < X < 1)$.
3. Biến ngẫu nhiên $\min(T, 1)$ có mật độ không, trong đó $T$ là thời gian chờ với cường độ 1?
:::
