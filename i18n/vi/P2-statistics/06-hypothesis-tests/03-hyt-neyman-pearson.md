---
title: Bổ đề Neyman-Pearson
source: content/P2-statistics/06-hypothesis-tests/03-hyt-neyman-pearson.md
source_hash: "fafef49d"
translator: agent
reviewed_by: ""
---

Trong mọi kiểm định ở mức $\alpha$, kiểm định nào có lực lớn nhất? Mục này trả lời câu hỏi đó khi cả hai giả thuyết đều đơn: $H_0 : \theta = \theta_0$ đối với $H_1 : \theta = \theta_1$. Viết $f_0$ và $f_1$ cho mật độ hoặc hàm khối xác suất của dữ liệu $X$ dưới hai phân phối, và $E_0$, $E_1$ cho các kỳ vọng.

Với dữ liệu rời rạc, các kiểm định của @def:hyt-test không thể đạt mọi kích thước, như ví dụ nhị thức của @sec:hyt-p-values đã cho thấy. Một lần tung đồng xu lấp khoảng trống đó.

::: definition def:hyt-randomized (Kiểm định ngẫu nhiên hóa)
Một **kiểm định ngẫu nhiên hóa** là một hàm $\phi$ từ không gian mẫu vào $[0, 1]$. Với dữ liệu $x$, nó bác bỏ $H_0$ với xác suất $\phi(x)$, bằng một lần rút độc lập. Hàm lực của nó là $\beta(\theta) = E_\theta \phi(X)$, và kích thước của nó là cận trên đúng của $\beta$ trên $\Theta_0$.
:::

::: lean def:hyt-randomized
:::

Một kiểm định của @def:hyt-test là trường hợp $\phi = \mathbf 1_R$.

## Bổ đề

Ý tưởng là một ngân sách. Một kiểm định tiêu kích thước $\alpha$ của nó vào các điểm của không gian mẫu, và mỗi điểm $x$ tốn $f_0(x)$ và mang lại $f_1(x)$. Cách mua tốt nhất là lấy các điểm có tỉ số $\frac{f_1(x)}{f_0(x)}$ cao nhất trước, cho đến khi hết ngân sách.

::: theorem thm:hyt-neyman-pearson (Neyman-Pearson)
Cho $0 < \alpha < 1$, và đặt $L(x) = \frac{f_1(x)}{f_0(x)}$, với $L(x) = \infty$ tại những nơi $f_0(x) = 0 < f_1(x)$.

1. Có $k \ge 0$ và $\gamma \in [0, 1]$ sao cho kiểm định
$$ \phi^*(x) = \begin{cases} 1 & \text{nếu } L(x) > k , \\ \gamma & \text{nếu } L(x) = k , \\ 0 & \text{nếu } L(x) < k \end{cases} $$
có kích thước $E_0 \phi^*(X) = \alpha$.
2. Cho $\phi^*$ là một kiểm định bất kỳ có kích thước $\alpha$ sao cho, với một $k \ge 0$ nào đó, $\phi^* = 1$ tại những nơi $f_1 > k f_0$ và $\phi^* = 0$ tại những nơi $f_1 < k f_0$. Khi đó $E_1 \phi^*(X) \ge E_1 \phi(X)$ với mọi kiểm định $\phi$ có $E_0 \phi(X) \le \alpha$.
:::

::: proof
Phần 2 trước. Với mỗi $x$, tích $(\phi^*(x) - \phi(x))(f_1(x) - k f_0(x))$ không âm. Tại những nơi $f_1 > k f_0$, $\phi^* = 1 \ge \phi$, và cả hai thừa số đều không âm. Tại những nơi $f_1 < k f_0$, $\phi^* = 0 \le \phi$, và cả hai thừa số đều không dương. Tại những nơi $f_1 = k f_0$, tích bằng 0. Lấy tích phân (hoặc tổng) theo $x$:
$$ E_1 \phi^* - E_1 \phi \ge k\,(E_0 \phi^* - E_0 \phi) = k\,(\alpha - E_0 \phi) \ge 0 . $$

Phần 1. Dưới $f_0$, biến cố $\{L = \infty\}$ có xác suất 0, nên $L(X)$ là một biến ngẫu nhiên hầu chắc chắn nhận giá trị trong $[0, \infty)$. Đặt $G(c) = P_0(L(X) > c)$. Hàm này không tăng và liên tục phải, với $G(c) \to 0$ khi $c \to \infty$. Đặt $k = \inf\{c \ge 0 : G(c) \le \alpha\}$. Theo tính liên tục phải, $G(k) \le \alpha$. Nếu $k > 0$, thì $G(c) > \alpha$ với $c < k$, nên $P_0(L(X) \ge k) = \lim_{c \uparrow k} G(c) \ge \alpha$. Nếu $k = 0$, thì $P_0(L(X) \ge 0) = 1 \ge \alpha$. Trong cả hai trường hợp, $G(k) \le \alpha \le G(k) + P_0(L(X) = k)$. Đặt $\gamma = \frac{\alpha - G(k)}{P_0(L(X) = k)}$ nếu mẫu số dương, và $\gamma = 0$ trong trường hợp còn lại. Khi đó $E_0 \phi^* = G(k) + \gamma P_0(L(X) = k) = \alpha$.
:::

::: lean thm:hyt-neyman-pearson
:::

Neyman và Pearson chứng minh kết quả này trong bài báo năm 1933 của họ, như cách tìm miền tốt nhất cho một kiểm định của một giả thuyết đơn [@neyman1933]. Bài báo không đặt tên cho nó. Neyman bắt đầu gọi nó là một bổ đề năm 1938, và tên **bổ đề Neyman-Pearson** đã xuất hiện trên ấn phẩm vào năm 1945 [@miller2026n].

Kiểm định $\phi^*$ là một kiểm định tỉ số hợp lý: nó bác bỏ ở những nơi giả thuyết đối giải thích dữ liệu tốt hơn giả thuyết không, với một hệ số lớn hơn $k$. Một kiểm định có kích thước $\alpha$ và có lực lớn nhất trong các kiểm định ở mức $\alpha$ được gọi là một kiểm định tốt nhất ở mức $\alpha$. Bổ đề nói rằng kiểm định tỉ số hợp lý là một kiểm định như vậy. Chứng minh của @prop:hyt-no-two-sided-ump cho thấy nhiều hơn: mọi kiểm định tốt nhất đều trùng với $\phi^*$ bên ngoài tập $\{L = k\}$, sai khác một tập có xác suất 0.

## Ba ví dụ

::: example ex:hyt-np-normal (Trung bình của một phân phối chuẩn)
Cho $X_1, \ldots, X_n$ độc lập với phân phối $\mathcal N(\mu, 1)$, và kiểm định $\mu = 0$ đối với $\mu = \mu_1$, với $\mu_1 > 0$. Tỉ số là
$$ L(x) = \prod_{i=1}^n \frac{e^{-(x_i - \mu_1)^2/2}}{e^{-x_i^2/2}} = \exp\Bigl(n \mu_1 \bar x - \frac{n \mu_1^2}{2}\Bigr) , $$
một hàm tăng của $\bar x$. Vậy $L(x) > k$ khi và chỉ khi $\bar x > c$ với một $c$ nào đó, và kích thước $\alpha$ cố định $c = \frac{z_\alpha}{\sqrt n}$. Kiểm định tốt nhất là kiểm định z của @prop:hyt-power-normal. Giá trị của $\mu_1$ đã biến mất: cùng một kiểm định là tốt nhất đối với mọi $\mu_1 > 0$.
:::

::: example ex:hyt-np-scale (Hai phân phối chuẩn trong mặt phẳng)
Cho $X = (X_1, X_2)$ có các tọa độ độc lập với phân phối $\mathcal N(0, \sigma^2)$, và kiểm định $\sigma = 1$ đối với $\sigma = 2$. Với $r^2 = x_1^2 + x_2^2$,
$$ L(x) = \frac{\frac{1}{8\pi} e^{-r^2/8}}{\frac{1}{2\pi} e^{-r^2/2}} = \frac14 e^{3 r^2 / 8} , $$
tăng theo $r^2$. Các tập mức của $L$ là các đường tròn tâm gốc tọa độ, và kiểm định tốt nhất bác bỏ bên ngoài một hình tròn. Dưới $H_0$, $r^2$ có phân phối $\chi^2(2)$, với $P(r^2 > c) = e^{-c/2}$. Kích thước 0.05 cho $c = \chi^2_{2, 0.05} = 5.991$, một hình tròn bán kính 2.448. Dưới $H_1$, $\frac{r^2}{4}$ có phân phối $\chi^2(2)$, nên lực là $e^{-5.991/8} = 0.473$. @fig:hyt-np-region vẽ miền này.
:::

::: figure fig:hyt-np-region {fig=p2-hyt-np-region width=0.6}
@ex:hyt-np-scale trong mặt phẳng $(x_1, x_2)$. Các đường tròn nét đứt là các tập mức của tỉ số hợp lý $L$. Kiểm định tốt nhất có kích thước 0.05 chấp nhận $\sigma = 1$ bên trong hình tròn tô đậm bán kính 2.45 và bác bỏ bên ngoài nó.
:::

::: example ex:hyt-np-binomial (Một tỉ lệ nhị thức)
Cho $X$ có phân phối nhị thức với các tham số 10 và $p$, và kiểm định $p = \frac12$ đối với $p = 0.8$. Tỉ số $L(x) = \frac{0.8^x \, 0.2^{10-x}}{0.5^{10}}$ tăng theo $x$, nên kiểm định tốt nhất bác bỏ với $x$ lớn. Các kích thước $P(X \ge c)$ là 0.0547 với $c = 8$ và 0.0107 với $c = 9$, và không $c$ nào cho 0.05 (@fig:hyt-randomized). Phần 1 của bổ đề lấy $k = L(8)$, bác bỏ khi $X \ge 9$, và bác bỏ với xác suất
$$ \gamma = \frac{0.05 - 0.0107}{P(X = 8)} = \frac{0.0393}{0.04395} = 0.893 $$
khi $X = 8$. Lực là $P_{0.8}(X \ge 9) + \gamma P_{0.8}(X = 8) = 0.3758 + 0.893 \cdot 0.3020 = 0.646$.
:::

::: figure fig:hyt-randomized {fig=p2-hyt-randomized width=1}
Các kích thước $P(X \ge c)$ của các kiểm định cho một số đếm nhị thức với $n = 10$ và $p = \frac12$, với $c = 6, \ldots, 10$. Các đoạn thẳng giữa các chấm là kích thước của các kiểm định ngẫu nhiên hóa bác bỏ khi $X > c$ và bác bỏ với xác suất $\gamma$ khi $X = c$. Đường nét đứt tại 0.05 cắt đoạn giữa $c = 9$ và $c = 8$ tại $\gamma = 0.893$.
:::

::: pitfall pit:hyt-randomization (Kiểm định ngẫu nhiên hóa trong thực tế)
Ít ai bác bỏ một giả thuyết không chỉ vì một con xúc xắc ra mặt thuận lợi, và hai nhà phân tích với cùng dữ liệu có thể đi tới hai kết luận trái ngược. Trong thực tế, hãy báo cáo giá trị p, hoặc dùng kiểm định không ngẫu nhiên hóa có kích thước 0.0107 và nói rõ điều đó. Kiểm định ngẫu nhiên hóa là một công cụ của lý thuyết: nó làm cho kiểm định tốt nhất tồn tại với mọi $\alpha$, và lực của nó là một cận trên cho các kiểm định không ngẫu nhiên hóa.
:::

::: check chk:hyt-neyman-pearson
1. Cho $X$ có mật độ $f_\theta(x) = \theta x^{\theta - 1}$ trên $(0, 1)$. Tìm kiểm định tốt nhất có kích thước 0.05 của $\theta = 1$ đối với $\theta = 2$ từ một quan sát, và lực của nó.
2. Trong @ex:hyt-np-binomial, kích thước và lực của kiểm định không ngẫu nhiên hóa bác bỏ khi $X \ge 9$ là bao nhiêu?
3. Vì sao chứng minh của phần 2 của bổ đề cần $k \ge 0$?
:::
