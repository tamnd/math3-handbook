---
title: Lời giải
source: content/P2-statistics/01-descriptive-statistics/solutions.md
source_hash: "b621ba38"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:desc-samples
1. Chỉ một cách gần đúng. Các học sinh không được chọn ngẫu nhiên: các em cùng tuổi và học cùng một trường. Nếu ta lấy $F$ là phân phối chiều cao của học sinh ở độ tuổi đó trong vùng, mô hình là một phỏng đoán ban đầu chấp nhận được. Các thanh sai số của nó sẽ quá ngắn nếu lớp học khác với cả vùng.
2. Không. Khi rút không hoàn lại, cùng một lá bài không thể xuất hiện hai lần, nên các lần rút phụ thuộc nhau. Mỗi lần rút riêng lẻ vẫn có cùng một phân phối, đều trên 52 lá bài. Khi rút có hoàn lại, 5 giá trị là một mẫu độc lập cùng phân phối từ phân phối này.
3. Đó là trung bình của các biến chỉ thị $\mathbf{1}\{X_i = 0\}$, tức là $F_{200}(0)$. Giá trị của nó là $\frac{109}{200} = 0.545$.
:::

::: answer chk:desc-summaries
1. Tổng là 53, nên trung bình là $\frac{53}{7} \approx 7.571$. Trung vị là giá trị thứ tư, 4. Với $\alpha = 0.2$, $g = \lfloor 1.4 \rfloor = 1$, nên ta bỏ 2 và 30 và được $\frac{3 + 3 + 4 + 5 + 6}{5} = 4.2$.
2. Các bình phương độ lệch so với 7.571 cộng lại được 597.71, nên $s^2 = \frac{597.71}{6} \approx 99.62$. Các khoảng cách tới trung vị 4 là 2, 1, 1, 0, 1, 2, 26, với trung vị 1. Vậy MAD bằng 1.
3. Mỗi giá trị $x_i + b$ dịch đi $b$, và thứ tự không thay đổi. Vậy các giá trị đã sắp xếp, trung vị và mọi phần cắt tỉa dịch đi $b$, và trung bình của chúng cũng vậy. Các độ lệch $x_i - \bar{x}$ và $x_i - m$ không thay đổi, nên $s^2$ và MAD không thay đổi.
:::

::: answer chk:desc-order
1. $\mathbb{P}(X_{(3)} \le \frac12) = (\frac12)^3 = \frac18$. Biến cố $X_{(2)} \le \frac12$ nghĩa là ít nhất hai trong ba giá trị không vượt quá $\frac12$, nên xác suất của nó là $\frac38 + \frac18 = \frac12$.
2. Dữ liệu đã sắp xếp là 1, 2, 3, 4, 5. Theo định nghĩa, $\lceil 5 \cdot 0.2 \rceil = 1$ cho 1, và $\lceil 4.5 \rceil = 5$ cho 5. Theo quy tắc tuyến tính, $h = 4 \cdot 0.2 = 0.8$ cho 1.8, và $h = 3.6$ cho 4.6.
3. Năm số là 2, 3, 4, 6, 30. Khoảng tứ phân vị là 3, nên các rào là $3 - 4.5 = -1.5$ và $6 + 4.5 = 10.5$. Chỉ có 30 nằm ngoài.
:::

::: answer chk:desc-ecdf
1. $F_5(0) = 0$, $F_5(1) = \frac25$, $F_5(3.5) = \frac35$ và $F_5(5) = 1$.
2. $400 F_{400}(2)$ có phân phối nhị thức với các tham số 400 và 0.3. Vậy $F_{400}(2)$ có kỳ vọng 0.3 và độ lệch chuẩn $\sqrt{0.3 \cdot 0.7 / 400} \approx 0.0229$.
3. Các biến chỉ thị $\mathbf{1}\{X_i > x\}$ độc lập cùng phân phối với kỳ vọng $1 - F(x)$, nên luật mạnh số lớn áp dụng được cho chúng. Hoặc: $1 - F_n(x) \to 1 - F(x)$ suy ra từ @thm:desc-ecdf-pointwise.
:::

::: answer chk:desc-glivenko
1. $\ln \frac{2}{0.1} = \ln 20 \approx 2.996$. Với $n = 50$, nửa độ rộng là $\sqrt{2.996 / 100} \approx 0.173$, và với $n = 5000$ nó là $0.0173$.
2. Ta cần $\frac{\ln 200}{2n} \le 0.0025$, tức là $n \ge 1060$.
3. $F$ có thể nhảy tại $t_j$. Với $x$ nằm giữa $t_{j-1}$ và $t_j$, chứng minh chặn $F_n(x)$ bởi $F_n(t_j^-)$, và $F_n(t_j)$ có thể lớn hơn cả một bước nhảy. Các giá trị tại các điểm lưới không thể thấy điều này.
:::

::: answer chk:desc-density
1. Chiều cao là $\frac{40}{500 \cdot 0.2} = 0.4$.
2. $\min(2, \frac{2.7}{1.34}) = 2$, nên $h = 0.9 \cdot 2 \cdot 1000^{-1/5} \approx 0.452$.
3. Mỗi cái bướu là một hàm mật độ chuẩn với diện tích 1, nhân với $\frac{1}{10}$. Mười cái bướu với diện tích $\frac{1}{10}$ cộng lại được diện tích 1.
:::

::: answer chk:desc-qq
1. Hệ số chặn ước lượng kỳ vọng, và hệ số góc ước lượng độ lệch chuẩn. Vậy kỳ vọng vào khoảng 3 và độ lệch chuẩn vào khoảng 2.
2. Các bình phương không âm và có một đuôi phải dài. Các điểm bắt đầu nằm ngang ở bên trái và cong lên ở bên phải, thành một đường cong lồi.
3. Các vị trí là 0.125, 0.375, 0.625, 0.875. Các phân vị chuẩn là $-1.150$, $-0.319$, $0.319$, $1.150$.
:::

::: answer chk:desc-bivariate
1. $\bar{x} = \bar{y} = 2.5$. Các tích của các độ lệch đều bằng $0.75$, nên $s_{xy} = \frac{3}{3} = 1$. Cả hai phương sai bằng $\frac53$, nên $r = \frac{1}{5/3} = 0.6$.
2. $s_{xy}$ được nhân với $b$, và $s_y$ với $\lvert b \rvert$. Vậy $r$ đổi dấu và giữ nguyên độ lớn.
3. Khai triển bình phương: $\bigl( (x_i - \bar{x}) - (y_i - \bar{y}) \bigr)^2 = (x_i - \bar{x})^2 + (y_i - \bar{y})^2 - 2 (x_i - \bar{x})(y_i - \bar{y})$. Cộng theo $i$ và chia cho $n - 1$.
:::

## Bài tập

::: solution exr:desc-apples
Các khối lượng đã sắp xếp là 148, 149, 152, 155, 158, 160, 163, 171. Tổng là 1256, nên trung bình là 157 g. Trung vị là $\frac{155 + 158}{2} = 156.5$ g.

Các độ lệch so với 157 là $-9, -8, -5, -2, 1, 3, 6, 14$, và bình phương của chúng cộng lại được 416. Vậy $s^2 = \frac{416}{7} \approx 59.43$ g² và $s \approx 7.71$ g.

Nửa dưới 148, 149, 152, 155 có trung vị $Q_1 = 150.5$ g. Nửa trên 158, 160, 163, 171 có trung vị $Q_3 = 161.5$ g. Khoảng tứ phân vị là 11 g.
:::

::: solution exr:desc-sleep-box
Các hiệu số giờ ngủ có năm số 0.0, 1.0, 1.3, 1.8, 4.6. Khoảng tứ phân vị là 0.8, nên các rào là $1.0 - 1.2 = -0.2$ và $1.8 + 1.2 = 3.0$. Râu dưới kết thúc tại 0.0 và râu trên tại 2.4. Giá trị 4.6 được vẽ thành một điểm riêng.

Cột thứ nhất, đã sắp xếp, là $-1.6, -1.2, -0.2, -0.1, 0.0, 0.7, 0.8, 2.0, 3.4, 3.7$. Năm số của nó là $-1.6$, $-0.2$, 0.35, 2.0, 3.7. Khoảng tứ phân vị là 2.2, nên các rào là $-3.5$ và 5.3, và không có giá trị nào nằm ngoài. Các râu kết thúc tại $-1.6$ và 3.7.

Hộp của cột rộng gần gấp ba hộp của các hiệu số. Các bệnh nhân khác nhau nhiều, và phép lấy hiệu loại bỏ phần độ phân tán này.
:::

::: solution exr:desc-horse-ecdf
Có 109 số 0, 174 giá trị không vượt quá 1, 196 giá trị không vượt quá 2 và 199 giá trị không vượt quá 3. Vậy $F_{200}(0) = 0.545$, $F_{200}(1.5) = 0.87$ và $F_{200}(3) = 0.995$.

Phân vị bậc $p$ là $x_{(\lceil 200p \rceil)}$. Với $p = 0.5$ nó là $x_{(100)} = 0$, vì có 109 số 0. Với $p = 0.9$ nó là $x_{(180)} = 2$, vì $174 < 180 \le 196$. Với $p = 0.99$ nó là $x_{(198)} = 3$, vì $196 < 198 \le 199$.
:::

::: solution exr:desc-median-pairs
1. Theo bất đẳng thức tam giác, $\lvert a - c \rvert + \lvert c - b \rvert \ge \lvert a - b \rvert = b - a$. Nếu $a \le c \le b$, vế trái là $(c - a) + (b - c) = b - a$. Nếu $c < a$, nó là $(a - c) + (b - c) = b - a + 2(a - c) > b - a$, và trường hợp $c > b$ cũng vậy.
2. Đặt $m = \lfloor \frac{n}{2} \rfloor$. Với mỗi $k \le m$, phần 1 cho $\lvert x_{(k)} - c \rvert + \lvert x_{(n+1-k)} - c \rvert \ge x_{(n+1-k)} - x_{(k)}$. Nếu $n$ lẻ, số hạng ở giữa $\lvert x_{(m+1)} - c \rvert$ không nhỏ hơn 0. Cộng các bất đẳng thức này:
$$ \sum_i \lvert x_i - c \rvert \ge \sum_{k=1}^{m} \bigl( x_{(n+1-k)} - x_{(k)} \bigr) . $$
Vế phải không phụ thuộc vào $c$. Dấu bằng xảy ra khi và chỉ khi $c$ nằm trong mọi khoảng $[x_{(k)}, x_{(n+1-k)}]$ và, với $n$ lẻ, $c = x_{(m+1)}$. Các khoảng này lồng nhau, nên dấu bằng cần $c$ nằm trong khoảng nhỏ nhất. Với $n$ lẻ, giá trị nhỏ nhất chỉ đạt được tại trung vị $x_{(m+1)}$. Với $n$ chẵn, nó đạt được tại mọi điểm của $[x_{(m)}, x_{(m+1)}]$.
:::

::: solution exr:desc-maximum
1. Theo @prop:desc-order-statistic-cdf với $k = n$, $\mathbb{P}(X_{(n)} \le x) = F(x)^n = (1 - e^{-x})^n$ với $x \ge 0$. Với $n = 5$, trung vị là nghiệm của $(1 - e^{-x})^5 = \frac12$, nên $x = -\ln(1 - 2^{-1/5}) \approx 2.04$.
2. $\mathbb{P}(X_{(1)} > x) = \mathbb{P}(\text{mọi } X_i > x) = (e^{-x})^n = e^{-nx}$ với $x \ge 0$. Đây là đuôi của một thời gian chờ với tham số $n$.
3. Cố định $x$. Với $n > e^{-x}$, điểm $x + \ln n$ dương, và
$$ \mathbb{P}(X_{(n)} - \ln n \le x) = \bigl( 1 - e^{-x - \ln n} \bigr)^n = \Bigl( 1 - \frac{e^{-x}}{n} \Bigr)^n \to \exp(-e^{-x}) . $$
Giá trị lớn nhất tăng như $\ln n$, và độ phân tán của nó quanh $\ln n$ không co lại.
:::

::: solution exr:desc-ecdf-covariance
1. Viết $A_i = \mathbf{1}\{X_i \le x\}$ và $B_i = \mathbf{1}\{X_i \le y\}$. Với $i \ne j$, các cặp độc lập, nên $\operatorname{Cov}(A_i, B_j) = 0$. Vì $x \le y$, $A_i B_i = A_i$, nên $\operatorname{Cov}(A_i, B_i) = F(x) - F(x) F(y)$. Khi đó
$$ \operatorname{Cov}(F_n(x), F_n(y)) = \frac{1}{n^2} \sum_{i, j} \operatorname{Cov}(A_i, B_j) = \frac{F(x) (1 - F(y))}{n} . $$
2. Các phương sai là $\frac{F(x)(1 - F(x))}{n}$ và $\frac{F(y)(1 - F(y))}{n}$, đều bằng $\frac{0.16}{n}$. Hiệp phương sai là $\frac{0.04}{n}$, nên hệ số tương quan là $\frac{0.04}{0.16} = 0.25$.
3. Khi $y$ gần $x$, $F_n(x)$ và $F_n(y)$ đếm gần như cùng các giá trị. Nếu mẫu có quá nhiều giá trị nhỏ hơn $x$, nó cũng có quá nhiều giá trị nhỏ hơn $y$. Các sai số của $F_n$ đến thành những đợt sóng dài, chứ không phải như nhiễu độc lập tại mỗi điểm.
:::

::: solution exr:desc-variance-of-s2
1. Đặt $A = \sum_i X_i^2$. Khi đó $A^2 = \sum_i X_i^4 + \sum_{i \ne j} X_i^2 X_j^2$. Tổng thứ nhất có kỳ vọng $n \mu_4$. Tổng thứ hai có $n(n-1)$ số hạng, mỗi số hạng có kỳ vọng $\sigma^4$, nhờ tính độc lập.
2. Khai triển $(\sum_i X_i)^4$. Một số hạng có một chỉ số chỉ xuất hiện một lần thì có kỳ vọng 0. Còn lại $n$ số hạng $X_i^4$ và $3n(n-1)$ số hạng $X_i^2 X_j^2$ với $i \ne j$. Vậy
$$ \mathbb{E}[\overline{X}_n^4] = \frac{n \mu_4 + 3n(n-1)\sigma^4}{n^4} . $$
Theo cùng cách đó, $\mathbb{E}[(\sum_i X_i)^2 \sum_j X_j^2] = n \mu_4 + n(n-1) \sigma^4$, nên $\mathbb{E}[\overline{X}_n^2 A] = \frac{\mu_4 + (n-1) \sigma^4}{n}$.
3. Đặt $Q = (n-1) S_n^2 = A - n \overline{X}_n^2$. Khi đó
$$ \mathbb{E}[Q^2] = \mathbb{E}[A^2] - 2n \, \mathbb{E}[\overline{X}_n^2 A] + n^2 \, \mathbb{E}[\overline{X}_n^4] = \frac{(n-1)^2}{n} \mu_4 + \frac{(n-1)(n^2 - 2n + 3)}{n} \sigma^4 . $$
Trừ đi $(\mathbb{E}Q)^2 = (n-1)^2 \sigma^4$ và chia cho $(n-1)^2$:
$$ \operatorname{Var}(S_n^2) = \frac{\mu_4}{n} + \frac{(n^2 - 2n + 3) - n(n-1)}{n(n-1)} \sigma^4 = \frac1n \Bigl( \mu_4 - \frac{n-3}{n-1} \sigma^4 \Bigr) . $$
Với một mẫu chuẩn, $\mu_4 = 3\sigma^4$, và biểu thức trong ngoặc là $\frac{3(n-1) - (n-3)}{n-1} \sigma^4 = \frac{2n}{n-1} \sigma^4$. Vậy $\operatorname{Var}(S_n^2) = \frac{2\sigma^4}{n-1}$.
:::

::: solution exr:desc-reaction-times
1. Tổng là 3960, nên trung bình là 396 ms. Các giá trị đã sắp xếp là 198, 205, 208, 212, 219, 222, 225, 231, 240, 2000, nên trung vị là 220.5 ms. Với $\alpha = 0.1$, ta bỏ 198 và 2000 và được 220.25 ms. Với $\alpha = 0.2$, ta bỏ thêm 205 và 240 và được 219.5 ms.
2. $s \approx 563.7$ ms. Các khoảng cách tới 220.5 có trung vị 11.5, nên $1.4826 \cdot \operatorname{MAD} \approx 17.0$ ms.
3. Không có 2000, trung bình là 217.8 ms, trung vị là 219 ms, trung bình cắt tỉa ở $\alpha = 0.1$ là 217.8 ms ($g = 0$), và ở $\alpha = 0.2$ là 217.4 ms. Ngoài ra $s \approx 13.3$ ms và $1.4826 \cdot \operatorname{MAD} \approx 16.3$ ms, vì MAD bằng 11. Trung vị, các trung bình cắt tỉa và MAD dịch đi nhiều nhất 3 ms. Trung bình dịch đi 178 ms, và $s$ giảm còn khoảng một phần bốn mươi.
:::

::: solution exr:desc-kde-moments
1. Với điều kiện $X^* = x_i$, biến $x_i + hZ$ có hàm mật độ $\frac1h K(\frac{x - x_i}{h})$. Mỗi $i$ có xác suất $\frac1n$, nên hàm mật độ của $X^* + hZ$ là trung bình của các hàm này, tức là $\hat{f}_h$.
2. $\mathbb{E}[X^* + hZ] = \bar{x} + 0$. Nhờ tính độc lập, $\operatorname{Var}(X^* + hZ) = \operatorname{Var}(X^*) + h^2$. Phương sai của một giá trị được chọn ngẫu nhiên từ dữ liệu là $\frac1n \sum_i (x_i - \bar{x})^2 = \hat{\sigma}_n^2$.
:::

::: solution exr:desc-welford-run
1. Với hạt giống của `TestLargeMeanRandom`, `TwoPass` và `Welford` khớp với giá trị tham chiếu tới khoảng tám chữ số, gần 0.996. `OnePass` cho một giá trị cỡ hàng chục nghìn, không có chữ số nào đúng.
2. Tổng các bình phương vào khoảng $10^5 \cdot 10^{18} = 10^{23}$. Mỗi phép cộng làm tròn tới một bội của $2^{24} \approx 1.7 \cdot 10^7$, nên nó có thể gây sai số khoảng $8 \cdot 10^6$. Sau $10^5$ phép cộng, các sai số cộng lại được khoảng $10^9$ hoặc hơn. Giá trị đúng của hiệu $\sum_i x_i^2 - n \bar{x}^2$ chỉ vào khoảng $10^5$, nên kết quả là nhiễu có độ lớn $\frac{10^9}{10^5} = 10^4$.
3. Phương sai chỉ phụ thuộc vào các độ lệch $x_i - \bar{x}$, và chúng không thay đổi khi mọi giá trị dịch đi $-x_1$. Các giá trị đã dịch có độ lớn vài đơn vị, nên bình phương và tổng của chúng chính xác tới khoảng 15 chữ số. Sai số biến mất.
:::

::: hint exr:desc-gc-continuous
1. $F(F^{-1}(u)) = u$ khi $F$ liên tục. Vậy $F(t_j^-) = F(t_j)$, và chặn của $F_n(t_j^-) - F(t_j^-)$ suy ra từ chặn tại $t_j$, vì $F_n(t_j^-) \le F_n(t_j)$ và $F_n(t_j^-) \ge F_n(t_{j-1})$.
2. Cố định $\delta > 0$ và đặt $\eta$ là số nhỏ hơn trong hai số $p - F(q - \delta)$ và $F(q + \delta) - p$. Một khi $D_n < \eta$, ta có $F_n(q - \delta) < p$ và $F_n(q + \delta) > p$. Khi đó phân vị mẫu nằm trong $(q - \delta, q + \delta]$.
:::

::: hint exr:desc-kde-consistent
1. Viết $\mathbb{E}[\hat{f}_h(x)] = \int K(u) f(x - hu) \, du$. Hàm dưới dấu tích phân không vượt quá $K(u) \sup f$ và tiến tới $K(u) f(x)$.
2. $\hat{f}_h(x)$ là trung bình của $n$ số hạng độc lập cùng phân phối $\frac1h K(\frac{x - X_i}{h})$. Phương sai của một số hạng không vượt quá mômen bậc hai của nó, $\frac{1}{h} \int K(u)^2 f(x - hu) \, du$.
3. Dùng bất đẳng thức Chebyshev cho $\hat{f}_{h_n}(x) - \mathbb{E}[\hat{f}_{h_n}(x)]$ và phần 1 cho phần còn lại.
:::

::: hint exr:desc-breakdown
Với các cách đo vị trí: trung bình $\frac1n$, trung vị $\frac{\lceil n/2 \rceil}{n}$, trung bình cắt tỉa $\frac{g + 1}{n}$. Với độ phân tán, hãy đếm cần dịch chuyển bao nhiêu giá trị để làm $s$, $Q_3$ hoặc trung vị của các khoảng cách lớn tùy ý. Độ lệch chuẩn sụp đổ chỉ với một giá trị. Khoảng tứ phân vị sụp đổ ở khoảng $\frac14$, và MAD ở khoảng $\frac12$. Để làm một độ phân tán bằng 0, hãy đặt hơn một nửa số giá trị bằng cùng một số.
:::

::: hint exr:desc-dkw-hundred
1. $\sqrt{\ln 40 / 200} \approx 0.136$.
2. $\operatorname{Var}(F_n(x)) \le \frac{1}{4n}$, và chặn Chebyshev $\frac{1}{4n\varepsilon^2} = 0.05$ cho $\varepsilon \approx 0.224$. Dải DKW hẹp hơn và phủ mọi $x$ cùng một lúc.
3. $\sqrt{\ln 40 / 20} \approx 0.43$. Một dải có tổng độ rộng 0.86 nói được rất ít về $F$.
:::

::: hint exr:desc-glivenko-free
1. Với $u$ trong $[u_{j-1}, u_j]$, $G_n(u_{j-1}) - u_j \le G_n(u) - u \le G_n(u_j) - u_{j-1}$.
2. Dùng @thm:desc-ecdf-pointwise tại $k + 1$ điểm lưới, rồi cho $k \to \infty$ qua các số nguyên.
3. $F(X_i)$ có phân phối đều theo phần thứ hai của @thm:inverse-transform. $X_i \le x$ kéo theo $F(X_i) \le F(x)$. Chiều ngược lại chỉ có thể sai khi $X_i$ nằm trong một khoảng mà trên đó $F$ không đổi, và một khoảng như vậy có xác suất 0.
:::

::: hint exr:desc-cantelli-any
1. Đây là @thm:inverse-transform: $F^{-1}(u) \le x$ khi và chỉ khi $u \le F(x)$.
2. Đếm các chỉ số với $U_i \le F(x)$. Các giá trị $F(x)$ nằm trong $[0, 1]$, nên cận trên đúng theo $x$ không vượt quá cận trên đúng theo mọi $u$.
3. Phân phối của dãy $(F_n)$ là như nhau với mọi dãy độc lập cùng phân phối từ $F$. Biến cố $D_n \to 0$ chỉ phụ thuộc vào dãy $(X_i)$, nên xác suất của nó chỉ phụ thuộc vào phân phối đồng thời của dãy.
:::

::: hint exr:desc-dkw-consequences
1. $\sum_n 2 e^{-2n\varepsilon^2}$ là một chuỗi hình học. Bổ đề thứ nhất cho biết $D_n > \varepsilon$ chỉ xảy ra hữu hạn lần, hầu chắc chắn. Lấy $\varepsilon = \frac1m$ với $m = 1, 2, \ldots$.
2. $\mathbb{E}[D_n] = \int_0^\infty \mathbb{P}(D_n > t) \, dt \le \int_0^\infty 2 e^{-2nt^2} \, dt$, và $\int_0^\infty e^{-at^2} \, dt = \frac12 \sqrt{\frac{\pi}{a}}$.
3. Đặt $\varepsilon = \frac{t}{\sqrt n}$ vào chặn.
:::
