---
title: "Lời giải"
source: content/P5-information-theory/04-equipartition/solutions.md
source_hash: "b820cb65"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:aepr-opening
1. Từ gồm toàn chữ số $0$ có xác suất lớn gấp $9^{100}$ lần xác suất của từ kia. Nhưng việc có $100$ chữ số $1$ có xác suất $0.0420$, còn việc có $0$ chữ số $1$ có xác suất $1.7 \cdot 10^{-46}$.
2. Tất cả $2^{1000}$ từ có cùng xác suất. Vậy cần $0.898 \cdot 2^{1000}$ từ, tức là $2^{999.8}$. Không tiết kiệm được gì.
3. Đó là $2^{464.4} \cdot 2^{-469.0}$, tức là số các từ có $100$ chữ số $1$ nhân với xác suất của mỗi từ. Vậy đó là xác suất để có đúng $100$ chữ số $1$, khoảng $0.042$.
:::

::: answer chk:aepr-theorem
1. Điều kiện là $\frac{0.6875}{n \cdot 0.01} \le 0.01$, nên $n \ge 6875$.
2. Với một chữ cái thì $p(X^n) = 1$, và cả hai vế bằng $0$ với mọi $n$. Với phân phối đều trên $6$ chữ cái thì $p(x^n) = 6^{-n}$ với mỗi từ, nên thương là $\log 6 = 2.585$ với mỗi $n$, không có sai số nào.
3. Với mỗi từ ta có $q(x^n) = 2^{-n}$, nên giới hạn là $1$. Và $H(p) = 0.469$ cùng với $D(p \,\Vert\, q) = \log 2 - H(p) = 0.531$ có tổng bằng $1$.
:::

::: answer chk:aepr-typical
1. Mỗi từ có xác suất $\lvert \mathcal{X} \rvert^{-n}$, nên số mũ tính trên mỗi chữ cái của nó là $\log \lvert \mathcal{X} \rvert = H(p)$. Hiệu bằng $0$ với mỗi từ.
2. Có nhiều nhất $2^{2n}$ số được lưu, nên có nhiều nhất $2^{2n}$ từ được khôi phục mà không có lỗi. Vì $2 < 2.1$, số này nhỏ hơn $N_n(\delta)$ với mỗi $\delta < 1$ cố định và mọi $n$ đủ lớn. Vậy xác suất lỗi tiến tới $1$.
3. Với hai biến cố, $\mathbb{P}(A \cap T) \ge \mathbb{P}(A) + \mathbb{P}(T) - 1$. Thay $1 - \delta$ và $1 - \frac V{n \varepsilon^2}$ vào.
:::

::: answer chk:aepr-speed
1. Đó là $\sqrt{687.5} \cdot 2.326 = 61.0$ bit. Vậy cần khoảng $1811$ bit thay vì $1750$ bit.
2. Với $\delta = 0.01$ ta có $Q^{-1}(\delta) > 0$, nên nguồn có phương sai thông tin lớn hơn cần nhiều bit hơn. Với $\delta = 0.99$, số $Q^{-1}(\delta)$ âm, và nguồn này cần ít bit hơn.
3. Chứng minh chia cho $\sqrt{nV}$, và định lý giới hạn trung tâm cần một phương sai dương.
:::

::: answer chk:aepr-types
1. Có $\binom{n + 2}2$ kiểu, theo @thm:stars-and-bars. Lớp này có $\binom42 = 6$ từ.
2. Kiểu $P$ có khối lượng $1$ tại chữ cái $6$, nên $H(P) = 0$, và $D(P \,\Vert\, q) = \log 6$ với con xúc xắc cân đối. Lớp này có một từ, và xác suất của từ đó là $6^{-n} = 2^{-n \log 6}$. Số mũ là $\log 6 = 2.585$.
3. Với $a > \frac12$, thương $\frac a{1 - a}$ lớn hơn $1$, nên $\bigl( \frac a{1-a} \bigr)^k \ge \bigl( \frac a{1-a} \bigr)^{an}$ sai khi $k < an$. Cận $2^n$ luôn đúng. Cận này tốt, vì với $a \ge \frac12$ tổng chứa ít nhất một nửa số từ.
:::

::: answer chk:aepr-rate
1. Sau một bước, vị trí trong khối lại có phân phối đều, nên phân phối của các chữ cái tiếp theo vẫn như cũ. Xác suất của một chữ số $1$ là $\frac23$, và $H(X_1) = h(\frac13) = 0.918$. Sau $0$, chữ cái tiếp theo là $1$. Sau $1$, chữ cái tiếp theo là $1$ hoặc $0$ với xác suất bằng nhau. Vậy $H(X_2 \mid X_1) = \frac23$. Từ hai chữ cái đầu tiên ta biết vị trí, nên $H(X_n \mid X^{n-1}) = 0$ với $n \ge 3$, và $\overline H = 0$.
2. Ta biết $0 \le \overline H \le 1.2$. Khối $X^{10}$ có nhiều nhất $1.5 + 9 \cdot 1.2 = 12.3$ bit và ít nhất $H(X_1) + H(X_2 \mid X_1) = 2.7$ bit.
3. Dịch $Y$ đi một vị trí là dịch $X$ đi hai vị trí, và phép dịch chuyển này không thay đổi phân phối. Ngoài ra $H(Y^n) = H(X^{2n})$, nên $\frac1n H(Y^n) = 2 \cdot \frac1{2n} H(X^{2n}) \to 2 \overline H$.
:::

::: answer chk:aepr-markov
1. Mỗi hàng có entropy $h(0.25) = 0.811$, nên tốc độ entropy là $0.811$ với mỗi phân phối dừng.
2. Mọi hàng $P(x, \cdot)$ có $\pi(x) > 0$ phải có entropy $0$. Vậy từ mỗi trạng thái xuất hiện, xích chỉ có một trạng thái tiếp theo. Với một xích tối giản, điều này có nghĩa là xích đi vòng theo một chu trình.
3. Khi đó $Y_1$ cho biết $X_1$, nên cả hai vế là $H(Y_2 \mid Y_1) = H(X_2 \mid X_1)$. Hai cận gặp nhau tại $n = 2$.
:::

::: answer chk:aepr-ergodic
1. Nguồn này không ergodic: tần suất của $1$ là $0$ hoặc $1$ chứ không phải $\frac12$. Nhưng $p(X^n) = \frac12$, nên $\frac1n \log \frac1{p(X^n)} = \frac1n \to 0 = \overline H$. Vậy một nguồn không có tính ergodic vẫn có thể có tính chất phân hoạch đều.
2. Dãy là $0101\ldots$ hoặc $1010\ldots$. Tần suất của $0$ tiến tới $\frac12$, và số này là $\mathbb{P}(X_1 = 0)$. Cứ hai vị trí thì có một vị trí mà từ $01$ bắt đầu ở đó, nên tần suất của nó tiến tới $\frac12$, và $\mathbb{P}(X_1 X_2 = 01) = \frac12$.
3. Cả hai đồng xu có entropy $h(0.1) = 0.469$. Một từ của đồng xu thứ nhất có số mũ lớn hơn nhiều dưới đồng xu thứ hai, nên số hạng lớn hơn là số hạng của đồng xu đã được chọn. Giới hạn là $0.469$ với xác suất một, dù nguồn không ergodic.
:::

## Bài tập

::: solution exr:aepr-four-tosses
Ở đây $H = h(\frac14) = 0.811$. Một từ có $k$ chữ số $1$ có số mũ tính trên mỗi chữ cái là $\frac k4 \cdot 2 + (1 - \frac k4) \log \frac43 = 0.415 + 0.396 k$. Với $k = 0, 1, 2, 3, 4$, số mũ này là $0.415$, $0.811$, $1.208$, $1.604$ và $2$.

Với $\varepsilon = 0.1$, chỉ $k = 1$ được phép. Tập này gồm bốn từ là $1000$, $0100$, $0010$, $0001$, và xác suất của nó là $4 \cdot \frac14 \cdot \frac{27}{64} = 0.422$.

Với $\varepsilon = 0.4$, các giá trị $k = 0, 1, 2$ được phép, vì các khoảng cách là $0.396$, $0$ và $0.396$. Tập này có $1 + 4 + 6 = 11$ từ và có xác suất $\frac{81 + 108 + 54}{256} = 0.949$.

Từ có xác suất lớn nhất là $0000$. Từ này thuộc $T_{0.4}^4$ và không thuộc $T_{0.1}^4$.
:::

::: solution exr:aepr-count-types
1. Số chữ số $1$ có thể là $0, 1, \ldots, n$, và số này xác định kiểu. Vậy có $n + 1$ kiểu.
2. Với $(\frac12, \frac12)$, lớp kiểu có $\binom{10}5 = 252$ từ, và $2^{nH(P)} = 2^{10} = 1024$. Với $(\frac15, \frac45)$, lớp kiểu có $\binom{10}2 = 45$ từ, và $2^{10 h(0.2)} = 2^{7.219} = 149$. Trong cả hai trường hợp, thương lớn hơn nhiều so với cận $\frac1{121}$ của bổ đề.
:::

::: solution exr:aepr-triangle
Các cột của ma trận chuyển cũng có tổng bằng $1$, nên phân phối đều là phân phối dừng. Mỗi hàng có entropy $h(a)$, nên $\overline H = h(a)$ theo @thm:aepr-markov-rate. Giá trị này lớn nhất với $a = \frac12$, khi đó nó bằng $1$. Tốc độ bằng $0$ với $a = 0$ và $a = 1$, khi người đi bộ đi vòng theo một chiều.
:::

::: solution exr:aepr-uniform-variance
Với phân phối đều, ta luôn có $\log \frac1{p(X)} = \log k$, nên $V = 0$. Với $(\frac12, \frac14, \frac14)$, lôgarit là $1$ hoặc $2$, mỗi giá trị với xác suất $\frac12$. Vậy $H = 1.5$ và $V = \frac14$. Với $n = 400$, số hạng hiệu chỉnh là $\sqrt{100} \cdot 2.326 = 23.3$ bit bên cạnh $nH = 600$.
:::

::: solution exr:aepr-graph-walk
1. Phân phối dừng là $\pi(v) = \frac{\deg v}{2m}$ theo @ex:markov-graph-walk. Hàng của $v$ là phân phối đều trên $\deg(v)$ đỉnh kề, nên entropy của nó là $\log \deg(v)$. Thay cả hai vào @eq:aepr-markov-rate.

2. Trong một hình sao, tâm có bậc $m$ và mỗi lá có bậc $1$. Vậy tốc độ là $\frac1{2m} m \log m = \frac12 \log m$. Cứ hai bước thì có một bước là lựa chọn tự do một lá, còn bước kia là bắt buộc.

Một đường đi có $m$ cạnh có $m - 1$ đỉnh trong bậc $2$ và hai đầu mút bậc $1$. Tốc độ là $\frac{2(m - 1)}{2m} = 1 - \frac1m$.
:::

::: solution exr:aepr-mean-falls
Đặt $h_k = H(X_k \mid X^{k-1})$, với $h_1 = H(X_1)$. Theo quy tắc dây chuyền, $H(X^n) = h_1 + \cdots + h_n$. Theo @eq:aepr-decrease, mỗi $h_k$ với $k \le n$ ít nhất là $h_{n+1}$, nên $H(X^n) \ge n h_{n+1}$. Do đó
$$ n H(X^{n+1}) = n H(X^n) + n h_{n+1} \le n H(X^n) + H(X^n) = (n + 1) H(X^n) . $$
Chia cho $n(n + 1)$.

Dấu bằng đòi hỏi $h_1 + \cdots + h_n = n h_{n+1}$, và điều này có nghĩa là $h_1 = h_2 = \cdots = h_{n+1}$. Như trong phần 3 của @thm:aepr-rate-exists, điều này đúng khi và chỉ khi $X_1, \ldots, X_{n+1}$ độc lập.
:::

::: solution exr:aepr-hoeffding
1. Đặt $L_i = \log \frac1{p(X_i)}$. Với xác suất một, các số này nằm trong khoảng từ $\log \frac1{p_{\max}}$ đến $\log \frac1{p_{\min}}$, có độ dài $\Delta > 0$. Chúng độc lập và có kỳ vọng $H(p)$. Áp dụng @thm:hoeffding cho trung bình của $L_1, \ldots, L_n$, ta được cận đó đối với $\mathbb{P}(\lvert \frac1n \sum L_i - H(p) \rvert \ge \varepsilon)$. Xác suất nằm ngoài $T_\varepsilon^n$ không lớn hơn số này.

2. Ở đây $\Delta = \log 9 = 3.170$, và số mũ là $2n \cdot 0.0025/10.05 = 0.000498 \, n$. Các cận của Hoeffding là $1.22$, $0.166$ và $0.014$. Các cận của Chebyshev là $0.362$, $0.072$ và $0.036$. Với $n = 1000$, cận của Hoeffding không nói lên điều gì. Cận này trở nên tốt hơn ở một chỗ giữa $n = 5000$ và $n = 10000$, và sau đó nó giảm nhanh hơn nhiều.
:::

::: solution exr:aepr-random-box
Lôgarit biến tích thành tổng: $\ln W_n^{1/n} = \frac1n \sum_{i=1}^n \ln X_i$. Các biến $\ln X_i$ độc lập và có cùng một phân phối. Kỳ vọng của chúng là $\int_0^1 \ln x \, dx = -1$, và $\mathbb{E} (\ln X_i)^4 = \int_0^1 (\ln x)^4 \, dx = 24$ là hữu hạn. Vậy mômen bậc bốn quanh kỳ vọng cũng hữu hạn, và @thm:strong-law-fourth-moment cho $\frac1n \sum \ln X_i \to -1$ với xác suất một. Hàm mũ liên tục, nên $W_n^{1/n} \to e^{-1} = 0.368$.

Do tính độc lập, $\mathbb{E} W_n = 2^{-n}$, nên một hình lập phương có thể tích này có cạnh $\frac12$. Cạnh này lớn hơn. Kỳ vọng của thể tích đến từ một số ít hình hộp hiếm gặp, lớn hơn nhiều so với các hình hộp thường gặp. Điều tương tự xảy ra với kỳ vọng của $p(X^n)$ trong @sec:aepr-theorem.
:::

::: solution exr:aepr-function-rate
1. Nguồn $Y$ là nguồn dừng, vì các từ của nó là hàm của các từ của $X$. Từ $Y^n$ là một hàm của $X^n$, nên $H(Y^n) \le H(X^n)$ theo @prop:entr-functions. Chia cho $n$ và cho $n \to \infty$.

2. Cho $S_1, S_2, \ldots$ là các bit cân đối độc lập, $X_i = (S_i, S_{i+1})$ và $f(s, t) = s$. Khi đó $H(X_1) = 2$ và $H(Y_1) = 1$. Từ $X^n$ chứa cùng thông tin như $S^{n+1}$, nên $H(X^n) = n + 1$, và tốc độ là $1$. Nguồn $Y$ chính là $S$, với tốc độ $1$.
:::

::: solution exr:aepr-golden
Phân phối dừng thỏa mãn $\pi(1) = a \pi(0)$, nên $\pi(0) = \frac1{1 + a}$. Hàng của $0$ có entropy $h(a)$ và hàng của $1$ có entropy $0$. Vậy tốc độ là $\frac{h(a)}{1 + a}$.

Đặt $\varphi = \frac{1 + \sqrt5}2$. Khi đó $\varphi^2 = \varphi + 1$, nên $\frac1\varphi + \frac1{\varphi^2} = 1$, và $(\frac1\varphi, \frac1{\varphi^2})$ là một phân phối. Theo @lem:entr-gibbs cho các phân phối $(1 - a, a)$ và $(\frac1\varphi, \frac1{\varphi^2})$,
$$ h(a) \le (1 - a) \log \varphi + a \log \varphi^2 = (1 + a) \log \varphi . $$
Vậy tốc độ không vượt quá $\log \varphi = 0.694$. Dấu bằng xảy ra khi và chỉ khi $a = \frac1{\varphi^2} = 0.382$.

Số các từ độ dài $n$ không chứa $11$ là một số Fibonacci và tăng như $\varphi^n$. Vậy xích tốt nhất dùng tất cả các từ này gần như đều nhau.
:::

::: solution exr:aepr-exact-type
1. Công thức Stirling nói rằng $\ln n! = n \ln n - n + \frac12 \ln(2 \pi n) + o(1)$. Với $k = an$ và $l = (1 - a)n$, cả hai đều tiến tới $\infty$, ta được
$$ \ln \binom nk = n \ln n - k \ln k - l \ln l + \frac12 \ln \frac{2 \pi n}{2 \pi k \cdot 2 \pi l} + o(1) . $$
Ba số hạng đầu tiên có tổng $-n(a \ln a + (1 - a) \ln(1 - a))$, và phân số là $\frac1{2 \pi n a (1 - a)}$. Chia cho $\ln 2$, ta được khẳng định. Với $n = 1000$ và $a = 0.1$, công thức cho $468.996 - 4.572 = 464.424$. Giá trị chính xác là $464.423$.

2. Số chữ số $1$ cần $\lceil \log(n + 1) \rceil$ bit, và số thứ tự trong danh sách cần $\lceil \log \binom nk \rceil$ bit. Với $k = an$, tổng là $n h(a) + \log n - \frac12 \log n + O(1)$. Vậy phương pháp này tốn hơn $n h(\frac kn)$ khoảng $\frac12 \log n$ bit. Với mọi $k$ ta có $\log \binom nk \le n h(\frac kn)$ theo @lem:aepr-type-class, nên phương pháp này không bao giờ tốn hơn $n h(\frac kn) + \log(n + 1) + 2$ bit. Nó không cần biết xác suất của chữ số $1$. Với $n = 1000$ và $k = 100$, nó cần $10 + 465 = 475$ bit.
:::

::: solution exr:aepr-rate-zero
*Nguồn dừng.* Cố định $M = m$. Dãy có các chữ số $1$ đúng tại các vị trí $i$ có $i \equiv U$ modulo $m$, và $U$ có phân phối đều modulo $m$. Dãy đã dịch chuyển $X_2, X_3, \ldots$ có cùng dạng với $U - 1$ modulo $m$, số này cũng có phân phối đều. Vậy với mỗi $m$, các từ có cùng xác suất ở cả hai vị trí bắt đầu. Xác suất toàn phần là tổng theo $m$ với các trọng số $2^{-m}$, nên cũng như nhau.

*Tốc độ $0$.* Một từ độ dài $n$ được xác định bởi vị trí của chữ số $1$ đầu tiên và chữ số $1$ thứ hai của nó, nếu các chữ số này tồn tại, vì khoảng cách giữa hai chữ số đó là $M$. Vậy có nhiều nhất $1 + n + \binom n2 \le (n + 1)^2$ từ có thể xuất hiện. Theo @thm:entr-bounds, $H(X^n) \le 2 \log(n + 1)$, và $\frac1n H(X^n) \to 0$.

*Luôn còn độ bất định.* Cho $n \ge 1$. Với xác suất dương ta có $M = 2n$ và $U = n$, và khi đó $n - 1$ chữ cái đầu tiên là $0$ và $X_n = 1$. Với xác suất dương ta có $M = 2n$ và $U = n + 1$ (hoặc $M = 2$ và $U = 0$ khi $n = 1$). Khi đó $n$ chữ cái đầu tiên là $0$. Vậy khi biết từ gồm $n - 1$ chữ số $0$, biến $X_n$ nhận cả hai giá trị với xác suất dương, và $H(X_n \mid X^{n-1}) > 0$.
:::

::: solution exr:aepr-graph-rate
1. Mọi giá trị $Q(x, y)$ đều $\ge 0$, và $\sum_y Q(x, y) = \frac{\lambda v(x)}{\lambda v(x)} = 1$. Các giá trị này dương đúng tại các cạnh. Đồ thị có một đường đi từ mỗi đỉnh đến mỗi đỉnh, nên xích tối giản. Gọi $\pi$ là phân phối dừng của xích. Với một cạnh, $\log \frac1{Q(x, y)} = \log \lambda + \log v(x) - \log v(y)$. Vậy tốc độ là
$$ \sum_{x, y} \pi(x) Q(x, y) \log \frac1{Q(x, y)} = \log \lambda + \sum_x \pi(x) \log v(x) - \sum_y \pi(y) \log v(y) = \log \lambda , $$
trong đó tổng cuối cùng dùng $\sum_x \pi(x) Q(x, y) = \pi(y)$.

2. Cho $P$ là ma trận của một xích đi theo các cạnh, và $\pi$ là một phân phối dừng của $P$. Nếu $P(x, y) > 0$, thì $Q(x, y) > 0$. Theo @lem:entr-gibbs cho mỗi hàng, $H(P(x, \cdot)) \le \sum_y P(x, y) \log \frac1{Q(x, y)}$. Nhân với $\pi(x)$ rồi cộng lại. Phép tính như trong phần 1, lần này với $\sum_x \pi(x) P(x, y) = \pi(y)$, cho thấy tốc độ không vượt quá $\log \lambda$.

3. Cho $A w = \mu w$ với $w \ne 0$, trong đó $\mu$ và $w$ được phép là số phức. Gọi $c$ là số lớn nhất trong các số $\frac{\lvert w(x) \rvert}{v(x)}$, và giả sử số này đạt được tại $x$. Khi đó $c > 0$, và
$$ \lvert \mu \rvert \, c \, v(x) = \Bigl\lvert \sum_y A(x, y) w(y) \Bigr\rvert \le \sum_y A(x, y) \, c \, v(y) = c \lambda v(x) . $$
Vậy $\lvert \mu \rvert \le \lambda$. Trong @exr:aepr-golden, các cạnh là $0 \to 0$, $0 \to 1$ và $1 \to 0$. Các phương trình là $v(0) + v(1) = \lambda v(0)$ và $v(0) = \lambda v(1)$, nên $\lambda^2 = \lambda + 1$ và $\lambda = \varphi$. Tốc độ lớn nhất là $\log \varphi$, như ta đã tìm được.
:::

::: solution exr:aepr-universal-exponent
Theo @eq:aepr-universal, $-\frac1n \log p^n(A_n^c) \ge E - \frac{\lvert \mathcal{X} \rvert}n \log(n + 1)$. Vậy với mỗi $\eta > 0$, chỉ cần tìm một cận dưới của $p^n(A_n^c)$ có số mũ $E + 2\eta$.

Vì $R < \log \lvert \mathcal{X} \rvert$, nên có các phân phối với $H(P) \ge R$, và mọi độ phân kỳ so với $p$ đều hữu hạn vì $p$ dương. Cho $P^*$ là một phân phối có $H(P^*) \ge R$ và $D(P^* \,\Vert\, p) = E$. Cho $r$ là phân phối đều và $P_t = (1 - t) P^* + t r$ với $0 < t < 1$. Entropy là hàm lõm (@thm:entr-concave), nên $H(P_t) \ge (1 - t) R + t \log \lvert \mathcal{X} \rvert > R$. Hàm $P \mapsto D(P \,\Vert\, p)$ liên tục khi $p$ dương. Vậy ta có thể chọn $t$ sao cho $D(P_t \,\Vert\, p) < E + \eta$.

Với mỗi $n$ có một kiểu $Q_n$ ứng với độ dài $n$ sao cho $\lvert Q_n(a) - P_t(a) \rvert \le \frac1n$ với mọi $a$. Để tìm kiểu này, làm tròn xuống mọi số $n P_t(a)$. Khi đó tổng thiếu một số nguyên nhỏ hơn $\lvert \mathcal{X} \rvert$, và ta cộng $1$ tại bấy nhiêu chữ cái. Do tính liên tục, $H(Q_n) \to H(P_t) > R$ và $D(Q_n \,\Vert\, p) \to D(P_t \,\Vert\, p)$. Vậy với mọi $n$ đủ lớn, lớp $T(Q_n)$ nằm trong $A_n^c$, và $D(Q_n \,\Vert\, p) < E + 2 \eta$. Theo phần 3 của @lem:aepr-type-class
$$ p^n(A_n^c) \ge p^n(T(Q_n)) \ge (n + 1)^{-\lvert \mathcal{X} \rvert} \, 2^{-n(E + 2\eta)} . $$
Vậy với $n$ đủ lớn, số mũ nằm giữa $E - \eta$ và $E + 3 \eta$, với mỗi $\eta > 0$.
:::

::: solution exr:aepr-zero-variance
1. Mỗi từ có thể xuất hiện có xác suất $k^{-n}$, nên một tập có xác suất ít nhất $1 - \delta$ khi và chỉ khi nó có ít nhất $y = (1 - \delta) k^n$ từ trong các từ này. Do đó $N_n(\delta) = \lceil y \rceil$, và $\log y \le \log N_n(\delta) \le \log(y + 1)$. Ở đây $nH(p) = n \log k$, nên $\log y = nH(p) + \log(1 - \delta)$. Vì $k \ge 2$, ta có $y \to \infty$, và $\log(y + 1) - \log y = \log(1 + \frac1y) \to 0$.

2. Giả sử $V(p) > 0$. Theo @thm:aepr-second-order, hiệu chia cho $\sqrt n$ tiến tới $\sqrt V \, Q^{-1}(\delta)$. Giới hạn này khác $0$, vì $Q^{-1}(\delta) = 0$ chỉ khi $\delta = \frac12$. Vậy hiệu không bị chặn. Do đó $V(p) = 0$, và $p$ là phân phối đều trên giá của nó theo @rem:aepr-zero-variance.

3. Với $\delta = \frac12$, định lý chỉ nói rằng hiệu chia cho $\sqrt n$ tiến tới $0$. Định lý không cho biết hiệu có bị chặn hay không. Các con số của @exr:aepr-least-table gợi ý rằng hiệu tăng như $\log n$ với một đồng xu lệch, nhưng ta chưa chứng minh điều này.
:::

::: solution exr:aepr-exponential
1. Xác suất đồng thời của $X^n = x^n$ và $Y^{n-1} = y^{n-1}$ là $\pi(x_1) \prod_{i=1}^{n-1} P(x_i, x_{i+1})$ nếu $f(x_i) = y_i$ với mọi $i \le n - 1$, và là $0$ trong trường hợp ngược lại. Với $j \le n - 1$, gọi $\beta_j(x)$ là xác suất của $Y_j^{n-1} = y_j^{n-1}$ khi biết $X_j = x$, và đặt $\beta_n(x) = 1$. Theo tính chất Markov, khi biết $Y^{n-1} = y^{n-1}$ và $X_1, \ldots, X_i$ với $X_i = x$, trạng thái tiếp theo là $x'$ với xác suất
$$ K_i(x, x') = \frac{P(x, x') \, \beta_{i+1}(x')}{\sum_z P(x, z) \, \beta_{i+1}(z)} . $$
Xác suất này chỉ phụ thuộc vào $x$, nên dưới điều kiện này các trạng thái lập thành một xích. Tổng ở mẫu số dương với mỗi $x$, vì $P$ dương và $\beta_{i+1}$ không đồng nhất bằng $0$: từ $y^{n-1}$ có xác suất dương.

2. Tử số ít nhất là $m \beta_{i+1}(x')$, và mẫu số không vượt quá $M \sum_z \beta_{i+1}(z)$. Vậy $K_i(x, x') \ge \theta \nu_i(x')$ với $\nu_i(x') = \frac{\beta_{i+1}(x')}{\sum_z \beta_{i+1}(z)}$, và $\nu_i$ là một phân phối.

3. Mọi thông tin ở đây được lấy dưới điều kiện $Y^{n-1} = y^{n-1}$. Nếu $\theta = 1$, thì $K_i(x, \cdot) = \nu_i$, và $X_{i+1}$ độc lập với $X_1$. Cho $\theta < 1$. Khi đó $K_i(x, \cdot) = \theta \nu_i + (1 - \theta) K'_i(x, \cdot)$, trong đó $K'_i(x, \cdot)$ là một phân phối. Vậy ta có thể tạo ra $X_{i+1}$ trong hai bước. Trước hết $X_i$ đi qua một kênh xóa, kênh này thay nó bằng $e$ với xác suất $\theta$. Kết quả là $Z$. Nếu $Z = e$, ta lấy $X_{i+1}$ theo phân phối $\nu_i$. Trong trường hợp ngược lại, ta lấy nó theo phân phối $K'_i(Z, \cdot)$. Vậy $X_1 \to X_i \to Z \to X_{i+1}$, và theo @thm:mutu-data-processing và @exr:mutu-erasure
$$ I(X_1; X_{i+1}) \le I(X_1; Z) = (1 - \theta) \, I(X_1; X_i) . $$
Ta bắt đầu với $I(X_1; X_1) = H(X_1 \mid Y^{n-1} = y^{n-1})$. Sau $n - 1$ bước, $I(X_1; X_n) \le (1 - \theta)^{n-1} H(X_1 \mid Y^{n-1} = y^{n-1})$.

Chữ cái $Y_n$ là một hàm của $X_n$, nên $I(X_1; Y_n) \le I(X_1; X_n)$ dưới cùng điều kiện đó. Lấy trung bình theo các từ $y^{n-1}$. Khi đó
$$ H(Y_n \mid Y^{n-1}) - H(Y_n \mid Y^{n-1}, X_1) = I(X_1; Y_n \mid Y^{n-1}) \le (1 - \theta)^{n-1} H(X_1 \mid Y^{n-1}) \le (1 - \theta)^{n-1} H(X_1) . $$
Với quan sát có nhiễu trong @sec:aepr-markov, ta có $m = 0.01$ và $M = 0.81$, nên $\theta = 0.012$. Tốc độ thật tốt hơn cận này nhiều. Điều được khẳng định là tốc độ này là tốc độ mũ.
:::

::: solution exr:aepr-least-table
Hàm `LogLeast` trong `examples/P5/typical/` cho các giá trị chính xác. Bảng cho thấy các giá trị này, và trong ngoặc là lượng mà $nH + \sqrt{nV} \, Q^{-1}(\delta)$ lớn hơn giá trị chính xác.

| $n$ | $nH$ | $\delta = 0.01$ | $\delta = 0.1$ | $\delta = 0.5$ |
| --- | --- | --- | --- | --- |
| $100$ | $46.90$ | $62.86$ ($6.17$) | $54.68$ ($4.41$) | $42.95$ ($3.95$) |
| $200$ | $93.80$ | $118.49$ ($6.60$) | $105.49$ ($5.55$) | $89.36$ ($4.44$) |
| $500$ | $234.50$ | $277.01$ ($6.96$) | $256.07$ ($5.68$) | $229.40$ ($5.10$) |
| $1000$ | $469.00$ | $531.54$ ($7.42$) | $501.11$ ($6.42$) | $463.40$ ($5.60$) |
| $2000$ | $937.99$ | $1029.19$ ($7.74$) | $985.51$ ($6.99$) | $931.89$ ($6.10$) |
| $5000$ | $2344.98$ | $2493.00$ ($8.41$) | $2423.51$ ($7.65$) | $2338.22$ ($6.76$) |

Từ $n = 500$ đến $n = 5000$, sai số tăng $1.45$, $1.97$ và $1.66$ bit. Số hạng $\frac12 \log n$ tăng $1.66$. Vậy một dự đoán tốt cho số hạng thứ ba là $-\frac12 \log n$, với một sai số luôn bị chặn. Với $\delta = 0.5$, sai số là $\frac12 \log n + 0.62$ ở mọi hàng, chính xác đến $0.02$. Với các giá trị khác của $\delta$, các lượng này nhảy một chút, vì tập thường kết thúc bên trong một lớp các từ có cùng số chữ số $1$.
:::

::: solution exr:aepr-lean-choose
Đặt $p = \frac kn$, số này nằm hẳn giữa $0$ và $1$. Một số hạng của tổng nhị thức cho $\binom nk p^k (1 - p)^{n - k} \le 1$. Và $e^{n h(p)}$ là nghịch đảo của $p^k (1 - p)^{n - k}$, vì $np = k$ và $n(1 - p) = n - k$. Định lý thứ nhất dưới đây là bước với một số hạng.

```lean
import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic

/-- One term of the binomial sum is at most the whole sum. -/
theorem choose_term_le_one {n k : ℕ} (hkn : k ≤ n) {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hpq : p + q = 1) : p ^ k * q ^ (n - k) * (n.choose k : ℝ) ≤ 1 := by
  have h := add_pow p q n
  rw [hpq, one_pow] at h
  rw [h]
  have hk : k ∈ Finset.range (n + 1) := Finset.mem_range.mpr (by omega)
  refine Finset.single_le_sum (f := fun m => p ^ m * q ^ (n - m) * (n.choose m : ℝ)) ?_ hk
  intro m _
  exact mul_nonneg (mul_nonneg (pow_nonneg hp _) (pow_nonneg hq _)) (Nat.cast_nonneg _)

theorem choose_le_exp_binEntropy {n k : ℕ} (hk : 0 < k) (hkn : k < n) :
    (n.choose k : ℝ) ≤ Real.exp (n * Real.binEntropy (k / n)) := by
  have hn : (0 : ℝ) < n := by exact_mod_cast hk.trans hkn
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  have hkn' : (k : ℝ) < n := by exact_mod_cast hkn
  obtain ⟨p, hp⟩ : ∃ p : ℝ, p = k / n := ⟨_, rfl⟩
  have hp0 : 0 < p := hp ▸ div_pos hk' hn
  have hp1 : 0 < 1 - p := by
    rw [hp, sub_pos, div_lt_one hn]
    exact hkn'
  have hnp : (k : ℝ) = n * p := by
    rw [hp]
    field_simp
  have term := choose_term_le_one hkn.le hp0.le hp1.le (add_sub_cancel p 1)
  have e1 : p ^ k = Real.exp (k * Real.log p) := by
    rw [← Real.log_pow, Real.exp_log (pow_pos hp0 k)]
  have e2 : (1 - p) ^ (n - k) = Real.exp (((n - k : ℕ) : ℝ) * Real.log (1 - p)) := by
    rw [← Real.log_pow, Real.exp_log (pow_pos hp1 _)]
  have weight : p ^ k * (1 - p) ^ (n - k) = Real.exp (-(n * Real.binEntropy p)) := by
    rw [e1, e2, ← Real.exp_add, Nat.cast_sub hkn.le, Real.binEntropy, Real.log_inv,
      Real.log_inv, hnp]
    congr 1
    ring
  rw [← hp]
  rw [weight, Real.exp_neg, inv_mul_le_iff₀ (Real.exp_pos _), mul_one] at term
  exact term
```

Với $k = 0$ và $k = n$, cả hai vế bằng $1$, vì Mathlib có $\ln 0 = 0$.
:::
