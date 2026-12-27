---
title: "Lời giải"
source: content/P7-mathematical-statistics/04-optimal-tests/solutions.md
source_hash: "5415e24a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:umpt-opening
1. Đó là hiệu $0.0551 - 0.0251 = 0.0300$.
2. Trong điều kiện như nhau, trung bình thứ hai gấp đôi trung bình thứ nhất, nên $p = \frac{\lambda}{\lambda + 2 \lambda} = \frac13$.
3. Giá trị $0.0251$ từ một đuôi. Phải chọn câu hỏi trước khi xem dữ liệu. Nếu chọn sau khi xem, bạn luôn báo cáo đuôi nhỏ hơn.
:::

::: answer chk:umpt-generalized
1. Số hạng $k_2 \big( c_2 - \int \phi f_2 \, d\mu \big)$ trong @eq:umpt-gnp-identity phải ít nhất bằng $0$. Với $k_2 < 0$, điều này đúng nếu $\int \phi f_2 \, d\mu \ge c_2$. Với $f_1$, bất đẳng thức là $\int \phi f_1 \, d\mu \le c_1$.
2. Đó là kiểm định có $\phi = 1$ tại những nơi $f > 0$ và $\phi = 0$ tại những nơi $f < 0$. Đây là trường hợp $m = 0$ của định lý.
3. Ở đây $q/p_\Pi = e^{x - 1/2}$ là hàm tăng, nên kiểm định bác bỏ khi $x > z_\alpha$ có dạng của định lý với $k = e^{z_\alpha - 1/2}$. Kích thước của kiểm định này dưới $p_\Pi$ là $\alpha$. Với $\theta \le 0$, xác suất bác bỏ là $1 - \Phi(z_\alpha - \theta) \le \alpha$. Vậy $\Pi$ là bất lợi nhất.
:::

::: answer chk:umpt-one-sided
1. Các đoạn của $0, 1, 2$ là $(0, 0.2)$, $(0.2, 0.7)$ và $(0.7, 1)$. Với $a = 0$, cửa sổ là $(0, 0.4)$, nên $\psi_a(0) = 1$, $\psi_a(1) = \frac{0.2}{0.5} = 0.4$ và $\psi_a(2) = 0$. Với $a = 0.3$, cửa sổ là $(0.3, 0.7)$, nên $\psi_a(0) = 0$, $\psi_a(1) = 0.8$ và $\psi_a(2) = 0$.
2. Nếu $\bar X$ có phân phối ứng với $\theta = 0.2$, thì $-\bar X$ có phân phối ứng với $\theta = -0.2$. Khoảng $(-c, c)$ đối xứng, nên hai xác suất bằng nhau.
3. “Không”. Ngay cả với hai loại viên thuốc như nhau, kiểm định chỉ bác bỏ với xác suất $0.329$. Vậy không bác bỏ là kết quả thường gặp, dù hai loại có khác nhau hay không.
:::

::: answer chk:umpt-unbiased
1. Kiểm định này có mức $\alpha$, và lực của nó bằng $\alpha$ ở mọi nơi. Một kiểm định UMP có lực ít nhất bằng lực này tại mỗi điểm của giả thuyết đối.
2. Với $\sigma_0 = 1$, ta có $E \, S \phi = \int s \, \phi(s) f_r(s) \, ds = r \int \phi(s) f_{r + 2}(s) \, ds$ và $E \, S = r$. Vậy điều kiện $E \, S \phi = \alpha E \, S$ nói rằng $\phi$ có kỳ vọng $\alpha$ dưới $\chi^2_{r + 2}$, và khoảng giữa hai ngưỡng có xác suất $1 - \alpha$.
3. Phân phối này đối xứng quanh $16$, nên một kiểm định đối xứng thỏa mãn điều kiện thứ hai. Mỗi phía được $0.025$. Kiểm định bác bỏ khi $X \le 9$ và khi $X \ge 23$, còn tại $10$ và $22$ thì bác bỏ với xác suất $\frac{0.025 - 0.0100}{0.0150}$. Từ các số đã làm tròn, giá trị này là $1.00$, còn từ các số chính xác, giá trị là $0.997$.
:::

::: answer chk:umpt-nuisance
1. Kiểm định bác bỏ khi $u$ nhỏ, và $P(X = 0 \mid t) = 2^{-t}$. Kiểm định bác bỏ mà không rút thăm tại $u = 0$ chỉ khi $2^{-t} \le 0.05$, tức là khi $t \ge 5$. Với $t \le 4$, kiểm định không bao giờ bác bỏ mà không rút thăm.
2. Ở Bước 1, mỗi điểm biên là giới hạn của các điểm thuộc giả thuyết và của các điểm thuộc giả thuyết đối, và trong bài toán (d), độ dốc tại $\theta_0$ tồn tại và bằng $0$. Ở Bước 2, tập các $\zeta$ trên biên là mở, nên $T$ đầy đủ ở đó.
3. “Không”. Xác suất bác bỏ của kiểm định này tại $(0, \sigma)$ là $1 - \Phi(1.645/\sigma)$, và xác suất này phụ thuộc vào $\sigma$.
:::

::: answer chk:umpt-conditional
1. Với $n = 1$, số $s^2$ không xác định. Hơn nữa, $W = U/\sqrt T$ bằng $\pm 1$, nên khi biết $T$, chỉ có thể có hai giá trị của $U$.
2. Ta có $\gamma = \frac{0.05 - 0.0268}{0.0734} = 0.316$. Các xác suất chính xác cho $0.3165$.
3. Đó là $p = \frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{2}{3}$.
:::

::: answer chk:umpt-invariance
1. Đó là độ dài $M(x) = \lvert x \rvert$, vì hai vectơ có cùng độ dài chỉ khác nhau một phép quay. Một ánh xạ $s$ là $s(r) = r e_1$ với một vectơ đơn vị cố định $e_1$, cho $r \ge 0$.
2. Cho $n \ge 2$. Ở đây $Z_1 = \bar Y \mathbf{1}$ và $Z_2 = 0$, nên $\lvert Z_1 \rvert^2 = n \bar Y^2$ và $\lvert Z_3 \rvert^2 = (n - 1) s^2$. Vậy $F = \frac{n \bar Y^2}{s^2}$, là bình phương của thống kê $t$ với $m_0 = 0$.
3. Các ánh xạ $y \mapsto c y$ thuộc $G$, và chúng đổi $\lvert Z_1 \rvert$ thành $c \lvert Z_1 \rvert$. Với $Z_1 \ne 0$, số này lớn hơn mọi ngưỡng khi $c$ đủ lớn và nhỏ hơn ngưỡng khi $c$ đủ nhỏ.
:::

::: answer chk:umpt-confidence
1. Đó là $P(\lvert \bar X - \gamma' \rvert \le 1.96/\sqrt n)$. Ở gần $m$, giá trị này gần $0.95$, và ở xa $m$, giá trị này gần $0$. Tích phân là độ dài $2 \cdot 1.96/\sqrt n$, và độ dài này không ngẫu nhiên ở đây.
2. Với $\lvert m - m_0 \rvert > 1$, tập này chứa giá trị đúng với xác suất $0$, không phải $1 - \alpha$.
3. Với $\theta_0 > 0$, các kiểm định vẫn như cũ. Với $\theta_0 = 0$, kiểm định không bao giờ bác bỏ.
:::

::: answer chk:umpt-hellinger
1. Khi $P = Q$, chúng là $1$, $0$ và $0$. Với hai phân phối trên hai tập rời nhau, $pq = 0$, nên chúng là $0$, $\sqrt 2$ và $1$.
2. Bây giờ $\rho = 1$, $d_{TV} = 0$ và $D = 0$. Trong phần 2, bất đẳng thức thứ nhất nói rằng $\frac12 \le 1$ và là bất đẳng thức ngặt, còn hai bất đẳng thức kia là đẳng thức, $1 = 1$. Bất đẳng thức $\rho^2 \ge e^{-D}$ cũng là một đẳng thức.
3. Khi đó thừa số $P^n(B_n) - \alpha$ không vượt quá $0$, và cận dưới không nói lên điều gì. Thật ra, kiểm định luôn bác bỏ cho $\beta_n(1) = 0$.
:::

::: answer chk:umpt-computing
1. Do tính đối xứng, cửa sổ là $(0.025, 0.975)$. Cửa sổ này phủ một tỉ lệ bằng $\frac{0.475}{0.5} = 0.95$ của mỗi đoạn. Vậy $\phi(0) = \phi(1) = 0.05$, tức là kiểm định không dùng đến dữ liệu.
2. Tỉ lệ được phủ của đoạn $u$ là $\frac{1 - \alpha}{p_u}$. Vậy $\phi(u) = 1 - \frac{1 - \alpha}{p_u}$, và $\phi = 1$ tại mọi giá trị khác.
3. Đó là đuôi dưới, vì $3$ nhỏ hơn trung bình. Đuôi này là $P(X \le 3) = 0.0321$, và hai lần số này là $0.0642$.
:::

## Bài tập

::: solution exr:umpt-four-points
Tỉ số của xác suất dưới $Q$ và dưới $P$ là $6$, $2$, $1$ và $0.2$ tại bốn điểm. Kiểm định tốt nhất bác bỏ tại những nơi tỉ số lớn (@thm:hyt-neyman-pearson). Kiểm định bác bỏ tại $1$, việc này dùng $0.05$ của kích thước. Điểm $2$ có xác suất $0.15$, nên tại đó kiểm định bác bỏ với xác suất $\frac{0.1 - 0.05}{0.15} = \frac13$. Lực là $0.3 + \frac13 \cdot 0.3 = 0.4$.
:::

::: solution exr:umpt-double-time
Gọi các tần suất hỏng là $\lambda_1$ và $\lambda_2$. Các trung bình là $\lambda_1$ và $2 \lambda_2$, và khi biết tổng bằng $15$, số đếm $X$ có phân phối nhị thức với $p = \frac{\lambda_1}{\lambda_1 + 2 \lambda_2}$. Giả thuyết $\lambda_1 \ge \lambda_2$ là $p \ge \frac13$. Theo @lem:umpt-monotone, xác suất của $X \le 3$ lớn nhất tại $p = \frac13$. Xác suất đó là
$$ \sum_{j = 0}^{3} \binom{15}{j} \Big( \frac13 \Big)^j \Big( \frac23 \Big)^{15 - j} = 0.209 . $$
Vậy dữ liệu không cho thấy rằng máy thứ nhất có tần suất hỏng nhỏ hơn. Số lần hỏng của máy thứ nhất bằng một phần tư của máy thứ hai, nhưng máy thứ hai chạy lâu gấp đôi.
:::

::: solution exr:umpt-uniform-errors
Cả hai mật độ bằng $1$ trên $(h, 1)$, và ở nơi khác ít nhất một mật độ bằng $0$. Theo @prop:umpt-error-sum, tổng nhỏ nhất là $\int \min(p, q) \, dx = 1 - h$. Với $n$ quan sát, các mật độ bằng $1$ trên các hình lập phương $(0, 1)^n$ và $(h, 1 + h)^n$. Phần chung là hình lập phương $(h, 1)^n$, nên tổng nhỏ nhất là $(1 - h)^n$. Một kiểm định tốt nhất bác bỏ $P$ nếu có một giá trị lớn hơn $1$, và không bác bỏ $P$ nếu có một giá trị nhỏ hơn $h$. Trên phần chung, kiểm định có thể quyết định theo cách tùy ý.
:::

::: solution exr:umpt-normal-affinity
Ta có $\frac{x^2 + (x - h)^2}{4} = \frac12 \big( x - \frac h2 \big)^2 + \frac{h^2}{8}$. Vậy
$$ \sqrt{\varphi_0(x) \, \varphi_0(x - h)} = \frac{1}{\sqrt{2 \pi}} \, e^{- (x^2 + (x - h)^2)/4} = e^{-h^2/8} \, \varphi_0 \big( x - \tfrac h2 \big) , $$
và tích phân của mật độ cuối cùng là $1$. Các số $H^2 = 2 - 2 e^{-h^2/8}$ là $0.0615$ với $h = 0.5$, $0.2350$ với $h = 1$ và $0.7869$ với $h = 2$.
:::

::: solution exr:umpt-ignore
Với $\phi = \alpha$, ta có $E_\theta \phi = \alpha$ với mọi $\theta$. Vậy cả hai điều kiện của @def:umpt-unbiased đúng, với dấu bằng.

Với một lần tung, gọi $\phi_0$ và $\phi_1$ là các xác suất bác bỏ khi được mặt sấp và khi được mặt ngửa. Hàm lực là $\beta(p) = (1 - p) \phi_0 + p \, \phi_1$, một hàm afin của $p$. Một kiểm định không chệch có kích thước $\alpha$ có $\beta(\frac12) = \alpha$ và $\beta(p) \ge \alpha$ với mọi $p \in (0, 1)$. Một hàm afin đạt cực tiểu tại một điểm trong là hàm hằng. Vậy $\phi_0 = \phi_1 = \alpha$.
:::

::: solution exr:umpt-exponential-cuts
Đây là mô hình @eq:umpt-one-parameter với $T = X$ và $\theta = -\lambda$. Kiểm định không bác bỏ ở giữa hai ngưỡng $a < b$. Với $\lambda = 1$, ta có $E X = 1$, nên các điều kiện @eq:umpt-two-sided nói rằng
$$ \begin{aligned} \int_a^b e^{-x} \, dx &= e^{-a} - e^{-b} = 1 - \alpha , \\ \int_a^b x \, e^{-x} \, dx &= (a + 1) e^{-a} - (b + 1) e^{-b} = 1 - \alpha . \end{aligned} $$
Hiệu của hai phương trình là $a e^{-a} = b e^{-b}$. Với $\alpha = 0.05$, phương pháp chia đôi cho $a = 0.0424$ và $b = 4.765$. Đuôi trái là $1 - e^{-a} = 0.0415$ và đuôi phải là $e^{-b} = 0.0085$. Vậy kiểm định không chệch dành phần lớn kích thước của nó cho các giá trị nhỏ. (Trong gói chương trình, $2X$ có phân phối $\chi^2_2$ khi $\lambda = 1$, và `VarianceCuts(2, 0.05)` trả về $2a$ và $2b$.)
:::

::: solution exr:umpt-cauchy
Gọi $f_\theta$ là mật độ, và giả sử $\phi$ là UMP. Với $\theta > 0$, gọi $\phi_\theta$ là một kiểm định Neyman-Pearson có kích thước $\alpha$ của $f_0$ đối với $f_\theta$, với hằng số $k \ge 0$. Kiểm định này có lực lớn nhất tại $\theta$, và $\phi$ cũng vậy. Theo @eq:umpt-gnp-identity, với $\phi_\theta$ trong vai trò của $\phi^*$,
$$ 0 \le \int (\phi_\theta - \phi)(f_\theta - k f_0) \, dx = 0 - k \Big( \alpha - \int \phi f_0 \, dx \Big) \le 0 . $$
Vậy $\phi = \phi_\theta$ tại hầu hết mọi điểm có $f_\theta \ne k f_0$. Phương trình $f_\theta(x) = k f_0(x)$ có nhiều nhất hai nghiệm. Vậy hầu khắp nơi, $\phi$ là hàm chỉ thị của tập
$$ R = \{x : 1 + x^2 > k \, (1 + (x - \theta)^2)\} , $$
và điều này đúng với mọi $\theta > 0$, với một $k$ phụ thuộc vào $\theta$. Số $k$ khác $0$, vì kích thước khác $1$.

Nếu $k = 1$ thì $R = \{x > \frac{\theta}{2}\}$. Điều này xảy ra với nhiều nhất một $\theta$, vì kích thước của $R$ là $\alpha$. Với mọi $\theta$ khác, tập $R$ được cho bởi một bất phương trình bậc hai. Phương trình tương ứng có hai nghiệm thực khác nhau $x_1$ và $x_2$, là hai đầu của $R$, vì nếu không có hai nghiệm như vậy thì kích thước của $R$ là $0$ hoặc $1$. Phương trình này là $(1 - k) x^2 + 2 k \theta x + 1 - k - k \theta^2 = 0$, nên
$$ x_1 + x_2 = - \frac{2 k \theta}{1 - k} \ne 0 , \qquad x_1 x_2 = 1 - \frac{k \theta^2}{1 - k} = 1 + \frac{\theta}{2} (x_1 + x_2) . $$
Các nghiệm là các đầu mút của $R$, nên chúng như nhau với hai giá trị $\theta \ne \theta'$ như vậy. Phương trình thứ hai cho cả hai giá trị dẫn tới $x_1 + x_2 = 0$, một mâu thuẫn.
:::

::: solution exr:umpt-mcnemar
Lôgarit của xác suất đồng thời, sai khác một số hạng không phụ thuộc vào các tham số, là
$$ X_{10} \, \theta + (X_{10} + X_{01}) \ln \frac{p_{01}}{p_{00}} + X_{11} \ln \frac{p_{11}}{p_{00}} + n \ln p_{00} , \qquad \theta = \ln \frac{p_{10}}{p_{01}} . $$
Đây là mô hình @eq:umpt-nuisance-model với $U = X_{10}$ và $T = (X_{10} + X_{01}, X_{11})$. Ba tham số có thể là ba số thực bất kỳ, nên $\Omega = \mathbb{R}^3$ là tập mở. Giả thuyết là $\theta = 0$. Theo @thm:umpt-umpu-nuisance, kiểm định UMPU là kiểm định có điều kiện của hàng (d). Khi biết $X_{10} + X_{01} = s$ và $X_{11}$, số đếm $X_{10}$ có phân phối nhị thức với $s$ phép thử và xác suất $\frac{p_{10}}{p_{10} + p_{01}}$, với mọi giá trị của $X_{11}$. Với $\theta = 0$, xác suất này là $\frac12$. Vậy kiểm định chỉ dùng $X_{10}$ và $s$.

Với $5$ và $15$, ta có $s = 20$ và $P(X_{10} \le 5) = 0.0207$. Phân phối này đối xứng, và giá trị p cho hai phía là $0.0414$. Kiểm định UMPU có kích thước $0.05$ bác bỏ khi $X_{10} \le 5$ và khi $X_{10} \ge 15$, còn tại $6$ và $14$ thì bác bỏ với xác suất $0.116$. Vậy ở đây kiểm định bác bỏ giả thuyết, không cần rút thăm.
:::

::: solution exr:umpt-rate-ratio
Gọi $x$ và $y$ là các số đếm trong hai khoảng thời gian bằng nhau, $n = x + y$ và $r = \lambda_1/\lambda_2$. Khi biết $n$, biến $X$ có phân phối nhị thức với $p = \frac{r}{1 + r}$, và $r = \frac{p}{1 - p}$ tăng theo $p$. Một giá trị $p_0$ bị bác bỏ nếu $P_{p_0}(X \ge x) \le 0.025$ hoặc $P_{p_0}(X \le x) \le 0.025$. Mỗi kiểm định trong hai kiểm định này có kích thước không vượt quá $0.025$ khi biết $n$. Vậy tập các giá trị được chấp nhận chứa giá trị đúng với xác suất ít nhất là $0.95$ khi biết $n$, và cả khi không có điều kiện.

Theo @lem:umpt-monotone, hai đuôi đơn điệu ngặt theo $p_0$ với $0 < x < n$. Vậy các giá trị được chấp nhận nằm giữa $p_L$ và $p_U$ thỏa mãn
$$ P_{p_L}(X \ge x) = 0.025 , \qquad P_{p_U}(X \le x) = 0.025 . $$
Với $x = 0$, đầu dưới là $0$, và với $y = 0$, đầu trên cho $r$ là $\infty$. Với $10$ và $22$ lần hỏng, phương pháp chia đôi cho $p_L = 0.1612$ và $p_U = 0.5001$. Khoảng cho $r$ là $(0.192, 1.0003)$. Khoảng này chứa $1$, nhưng chỉ vừa đủ. Điều này khớp với giá trị p $0.0501$ trong phần mở đầu.
:::

::: solution exr:umpt-t-length
Độ dài là $2 \, t_{n - 1, 0.025} \, s/\sqrt n$. Biến $V = (n - 1) s^2/\sigma^2$ có phân phối $\chi^2_{n - 1}$, và lấy tích phân với mật độ của nó, ta được $E \sqrt V = \sqrt 2 \, \Gamma(\frac n2)/\Gamma(\frac{n - 1}{2})$. Vậy độ dài trung bình là
$$ \frac{2 \, t_{n - 1, 0.025}}{\sqrt n} \, \sqrt{\frac{2}{n - 1}} \; \frac{\Gamma(\frac n2)}{\Gamma(\frac{n - 1}{2})} \, \sigma . $$
Với $n = 5$, giá trị này là $2.334 \, \sigma$, và với $n = 20$, giá trị này là $0.924 \, \sigma$. Khi $\sigma$ đã biết, độ dài là $2 \cdot 1.96 \, \sigma/\sqrt n$, tức là $1.753 \, \sigma$ và $0.877 \, \sigma$. Vậy phương sai chưa biết làm khoảng dài thêm một phần ba với năm giá trị, và $5$ phần trăm với hai mươi giá trị.
:::

::: solution exr:umpt-correlation
*Mô hình.* Gọi các trung bình là $m$ và $\nu$, và các phương sai là $\sigma^2$ và $\tau^2$. Số mũ của mật độ đồng thời của một cặp là
$$ - \frac{1}{2 (1 - \varrho^2)} \Big( \frac{(x - m)^2}{\sigma^2} - \frac{2 \varrho (x - m)(y - \nu)}{\sigma \tau} + \frac{(y - \nu)^2}{\tau^2} \Big) . $$
Khai triển rồi cộng trên các cặp. Ta được mô hình @eq:umpt-nuisance-model với
$$ U = \sum_i X_i Y_i , \quad \theta = \frac{\varrho}{\sigma \tau (1 - \varrho^2)} , \quad T = \Big( \sum_i X_i , \sum_i Y_i , \sum_i X_i^2 , \sum_i Y_i^2 \Big) . $$
Các tham số của hai tổng bình phương là $\zeta_3 = - \frac{1}{2 \sigma^2 (1 - \varrho^2)}$ và $\zeta_4 = - \frac{1}{2 \tau^2 (1 - \varrho^2)}$. Nghịch đảo của ma trận hiệp phương sai có các phần tử $-2 \zeta_3$ và $-2 \zeta_4$ trên đường chéo và $-\theta$ ở ngoài đường chéo. Ma trận này có thể là một ma trận xác định dương bất kỳ, nên các điểm xuất hiện chính là các điểm có $\zeta_3 < 0$, $\zeta_4 < 0$ và $\theta^2 < 4 \zeta_3 \zeta_4$. Với mỗi điểm như vậy, $(\zeta_1, \zeta_2)$ là tích của nghịch đảo của ma trận hiệp phương sai với $(m, \nu)$, và tích này có thể là một vectơ bất kỳ. Vậy $\Omega$ là tập mở. Giả thuyết là $\theta = 0$.

*Phân phối của $r$ khi $\varrho = 0$.* Đặt $S_X = \sum_i (X_i - \bar X)^2$ và định nghĩa $S_Y$ tương tự. Khi đó
$$ U = n \bar X \bar Y + r \sqrt{S_X S_Y} , $$
và $\bar X$, $\bar Y$, $S_X$, $S_Y$ là các hàm của $T$. Số $r$ không đổi nếu ta tịnh tiến các $X_i$ hoặc các $Y_i$, hay nhân chúng với các thừa số dương. Vậy với $\varrho = 0$, phân phối của $r$ không phụ thuộc vào $(m, \nu, \sigma, \tau)$. Thống kê $T$ là đủ và đầy đủ khi $\varrho = 0$ theo @thm:smod-full-rank-complete. Theo định lý Basu (@thm:smod-basu), $r$ và $T$ độc lập. Nếu mọi $X_i$ được thay bằng $2m - X_i$, phân phối của chúng giữ nguyên còn $r$ đổi dấu. Vậy phân phối của $r$ đối xứng quanh $0$. Phân phối này không có nguyên tử: $r$ là tích vô hướng của hai vectơ dữ liệu đã trừ trung bình, chia cho các độ dài của chúng. Vectơ thứ nhất cho một điểm có phân phối đều trên mặt cầu đơn vị của một không gian có số chiều $n - 1 \ge 2$, độc lập với vectơ thứ hai. Với một điểm có phân phối đều trên mặt cầu, tọa độ theo một hướng cố định không có nguyên tử.

*Kiểm định.* Giả sử $P(\lvert r \rvert > c) = \alpha$ khi $\varrho = 0$, và $\phi$ bác bỏ khi $\lvert r \rvert > c$. Khi biết $T$, điều này nghĩa là $U$ nằm ngoài một khoảng có các đầu mút phụ thuộc vào $T$. Do tính độc lập, $E_0(\phi \mid T) = \alpha$. Do tính đối xứng, $E_0(r \phi) = 0$ và $E_0 \, r = 0$, nên
$$ E_0(U \phi \mid T) = n \bar X \bar Y \, \alpha + \sqrt{S_X S_Y} \; E_0(r \phi) = n \bar X \bar Y \, \alpha = \alpha \, E_0(U \mid T) . $$
Đó là dạng và các điều kiện của hàng (d). Theo @thm:umpt-umpu-nuisance, kiểm định này là UMPU.
:::

::: solution exr:umpt-two-samples
*Phần 1.* Cho $S_X = \sum_i (x_i - \bar x)^2 > 0$. Lấy
$$ M = \Big( \frac{x_i - x_1}{\sqrt{S_X}} \ (2 \le i \le m) , \ \ \frac{y_j - y_1}{\sqrt{S_X}} \ (2 \le j \le n) \Big) . $$
Các phép tịnh tiến triệt tiêu trong các hiệu, và $c$ triệt tiêu trong các thương. Vậy $M$ bất biến. Cho $(x, y)$ và $(x', y')$ có cùng giá trị của $M$, và đặt $c = \sqrt{S_{X}'/S_X}$, $a = x_1' - c x_1$ và $b = y_1' - c y_1$. Khi đó $x_i' = x_1' + c (x_i - x_1) = c x_i + a$, và tương tự $y_j' = c y_j + b$. Vậy hai điểm thuộc cùng một quỹ đạo.

*Phần 2.* Bỏ thêm tập không đáng kể $S_Y = 0$. Nhóm tác động lên thống kê này bằng $(\bar x, \bar y, S_X, S_Y) \mapsto (c \bar x + a, c \bar y + b, c^2 S_X, c^2 S_Y)$. Tỉ số $S_X/S_Y$ là bất biến. Nếu hai điểm có cùng tỉ số, thì $c^2 = S_X'/S_X = S_Y'/S_Y$ cùng với các độ dời $a$, $b$ khớp với các trung bình cho một ánh xạ giữa hai điểm. Vậy $S_X/S_Y$ là một bất biến cực đại, và thống kê sau cũng vậy:
$$ F = \frac{S_X/(m - 1)}{S_Y/(n - 1)} . $$
Ánh xạ $s(f) = \big( 0, 0, \frac{m - 1}{n - 1} f, 1 \big)$ chọn một điểm trên mỗi quỹ đạo. Theo @prop:umpt-maximal-invariant, các kiểm định bất biến là các hàm của $F$.

Đặt $\Delta = \sigma^2/\tau^2$, $a = \frac{m - 1}{2}$, $b = \frac{n - 1}{2}$ và $\kappa = \frac ab$. Khi đó $F/\Delta$ có phân phối $F_{m - 1, n - 1}$, nên mật độ của $F$ tại $t > 0$ là một hằng số nhân với $\Delta^{-a} \, t^{a - 1} \, (1 + \kappa t/\Delta)^{-(a + b)}$. Với $\Delta < \Delta'$, tỉ số của hai mật độ là một hằng số nhân với
$$ \Big( \frac{1 + \kappa t/\Delta}{1 + \kappa t/\Delta'} \Big)^{a + b} = \Big( \frac{\Delta'}{\Delta} \cdot \frac{\Delta + \kappa t}{\Delta' + \kappa t} \Big)^{a + b} , $$
và biểu thức này tăng theo $t$. Giả thuyết là $\Delta \le 1$. Theo @thm:hyt-karlin-rubin, kiểm định bác bỏ khi $F > F_{m - 1, n - 1, \alpha}$ là UMP trong các kiểm định bất biến.
:::

::: solution exr:umpt-stein-slow
Đặt $D = D(P \Vert Q)$ và $l = \ln \frac pq$. Vì $D < \infty$, hàm $l$ hữu hạn $P$-hầu chắc chắn. Với $0 \le s \le 1$, đặt
$$ \Lambda(s) = \ln \int p^{1 - s} q^s \, d\mu = \ln E_P \, e^{-s l} . $$
Theo bất đẳng thức Hölder (@thm:lsp-holder), $\Lambda \le 0$. Ngoài ra $\Lambda(0) = 0$, và $\Lambda(s) \ge -s D$ theo bất đẳng thức Jensen (@prop:lsp-jensen). Khi $s \downarrow 0$, thương $\frac{1 - e^{-s l}}{s}$ tăng tới $l$, vì hàm $s \mapsto 1 - e^{-s l}$ lõm và bằng $0$ tại $0$. Với $s = 1$, thương này là $1 - e^{-l}$, khả tích dưới $P$. Theo định lý hội tụ đơn điệu, $\frac1s E_P (1 - e^{-s l}) \to D$. Do đó
$$ \frac{\Lambda(s)}{s} \to -D , \qquad s \downarrow 0 . $$

*Nếu kích thước tiến tới $0$ chậm.* Giả sử $\frac1n \ln \alpha_n \to 0$. Cố định $s \in (0, 1)$, và đặt $L = \sum_{i \le n} l(X_i)$. Theo bất đẳng thức Markov cho $e^{-s L}$, mọi $c$ thỏa mãn $P^n(L \le c) \le e^{s c + n \Lambda(s)}$. Chọn $c = \frac1s (\ln \alpha_n - n \Lambda(s))$. Khi đó kiểm định bác bỏ $P$ khi $L \le c$, và khi có một $x_i$ với $p(x_i) = 0$, có kích thước không vượt quá $\alpha_n$. Tại những nơi kiểm định này không bác bỏ, mật độ của $Q^n$ không vượt quá $e^{-c}$ lần mật độ của $P^n$. Vậy $\beta_n(\alpha_n) \le e^{-c}$, và
$$ - \frac1n \ln \beta_n(\alpha_n) \ge \frac cn = \frac{1}{s} \cdot \frac{\ln \alpha_n}{n} - \frac{\Lambda(s)}{s} \to - \frac{\Lambda(s)}{s} . $$
Điều này đúng với mọi $s \in (0, 1)$. Cho $s \downarrow 0$, ta thấy giới hạn dưới của vế trái ít nhất bằng $D$. Mặt khác, $\alpha_n \le \frac12$ với $n$ đủ lớn, nên $\beta_n(\alpha_n) \ge \beta_n(\frac12)$. Theo @thm:umpt-stein, giới hạn trên không vượt quá $D$.

*Nếu kích thước tiến tới $0$ nhanh.* Giả sử $\frac1n \ln \alpha_n$ không tiến tới $0$. Khi đó có $\delta > 0$ và vô hạn số $n$ sao cho $\alpha_n \le e^{-n \delta}$. Ta chỉ xét các $n$ này. Với $0 < s < 1$, gọi $R_s$ là phân phối có mật độ $r_s = p^{1 - s} q^s e^{-\Lambda(s)}$. Với $0 < s < 1$, các phân phối này tạo thành một họ mũ với thống kê $-l$. Vậy theo @thm:smod-cumulants, $\Lambda$ trơn trên $(0, 1)$, $\Lambda'(s)$ là kỳ vọng của $-l$ và $\Lambda''(s)$ là phương sai của $l$ dưới $R_s$. Vì $\ln \frac{r_s}{p} = - s l - \Lambda(s)$ và $\ln \frac{r_s}{q} = (1 - s) l - \Lambda(s)$, ta được
$$ D(R_s \Vert P) = s \Lambda'(s) - \Lambda(s) , \qquad D(R_s \Vert Q) = -(1 - s) \Lambda'(s) - \Lambda(s) . $$

Hàm $\Lambda$ lồi, và độ dốc của nó tại $0$ là $-D$. Vậy $\Lambda'(s) \to -D$ khi $s \downarrow 0$. Do đó $D(R_s \Vert P) \to 0$ và $D(R_s \Vert Q) \to D$. Đạo hàm của $D(R_s \Vert Q)$ là $-(1 - s) \Lambda''(s)$. Đạo hàm này âm, vì $l$ không là hằng $P$-hầu chắc chắn, và $R_s$ và $P$ có cùng các tập không đáng kể. Vậy $D(R_s \Vert Q) < D$ với mọi $s \in (0, 1)$. Cố định một $s$ có $D(R_s \Vert P) < \frac{\delta}{2}$, và chọn $\eta > 0$ sao cho $\eta < \frac{\delta}{2}$ và $D(R_s \Vert Q) + \eta < D$.

Gọi $B_n$ là biến cố mà trên đó mật độ của $R_s^n$ không vượt quá $e^{n (D(R_s \Vert P) + \eta)}$ lần mật độ của $P^n$ và không vượt quá $e^{n (D(R_s \Vert Q) + \eta)}$ lần mật độ của $Q^n$. Theo luật số lớn, $R_s^n(B_n) \to 1$. Cho $\phi$ là một kiểm định có $E_{P^n} \phi \le \alpha_n$. Khi đó
$$ E_{R_s^n} [\phi \, ; \, B_n] \le e^{n (D(R_s \Vert P) + \eta)} \, e^{-n \delta} \to 0 , $$
vì số mũ âm. Vậy $E_{R_s^n} [1 - \phi \, ; \, B_n] \ge \frac12$ với mọi $n$ đủ lớn, và
$$ E_{Q^n} (1 - \phi) \ge e^{-n (D(R_s \Vert Q) + \eta)} \, E_{R_s^n} [1 - \phi \, ; \, B_n] \ge \tfrac12 \, e^{-n (D(R_s \Vert Q) + \eta)} . $$
Dọc theo các $n$ này, giới hạn trên của $- \frac1n \ln \beta_n(\alpha_n)$ không vượt quá $D(R_s \Vert Q) + \eta < D$. Vậy dãy này không tiến tới $D$.

*Điều kiện đối với $l$.* Điều kiện này là cần thiết. Cho $P$ và $Q$ là các phân phối đều trên $(0, 1)$ và $(0, 2)$. Khi đó $l = \ln 2$ là hằng và $D = \ln 2$. Kiểm định không bác bỏ trên một phần của $(0, 1)^n$ có thể tích $1 - \alpha_n$, và bác bỏ ở mọi nơi khác, là tốt nhất, nên $\beta_n(\alpha_n) = (1 - \alpha_n) 2^{-n}$. Ở đây $- \frac1n \ln \beta_n(\alpha_n) \to D$ với mọi dãy $\alpha_n \to 0$, kể cả với $\alpha_n = e^{-n}$.
:::

::: solution exr:umpt-hunt-stein
*Phần 1.* Theo @thm:fub-tonelli, $\phi_N$ đo được, và $0 \le \phi_N \le 1$. Theo @thm:lsp-dense, các hàm bậc thang trù mật trong $L^1(\mathbb{R}^n)$. Vậy các hàm bậc thang có các đỉnh hữu tỉ và các giá trị hữu tỉ cũng trù mật, và chúng tạo thành một tập đếm được $f_1, f_2, \ldots$. Với mỗi $k$, các số $\int \phi_N f_k \, dx$ có giá trị tuyệt đối không vượt quá $\int \lvert f_k \rvert \, dx$. Phép chọn đường chéo cho một dãy con chung mà trên đó các số này hội tụ với mọi $k$. Với $f \in L^1$, ta có $\lvert \int \phi_N f \, dx - \int \phi_N f_k \, dx \rvert \le \int \lvert f - f_k \rvert \, dx$, nên $\int \phi_N f \, dx$ cũng hội tụ trên dãy con đó. Giới hạn $\Lambda(f)$ tuyến tính với $\lvert \Lambda(f) \rvert \le \int \lvert f \rvert \, dx$. Theo @thm:refl-l1-dual, có một hàm đo được bị chặn $\phi'$ sao cho $\Lambda(f) = \int \phi' f \, dx$ với mọi $f \in L^1$. Với $f \ge 0$, ta có $0 \le \Lambda(f) \le \int f \, dx$, nên $0 \le \phi' \le 1$ hầu khắp nơi. Sửa $\phi'$ trên một tập không đáng kể để điều này đúng ở mọi nơi.

*Phần 2.* Với $h \in \mathbb{R}$, các trung bình ứng với $x + h \mathbf{1}$ và với $x$ chỉ khác nhau ở gần hai đầu:
$$ \phi_N(x + h \mathbf{1}) - \phi_N(x) = \frac{1}{2N} \Big( \int_N^{N + h} \phi(x + s \mathbf{1}) \, ds - \int_{-N}^{-N + h} \phi(x + s \mathbf{1}) \, ds \Big) , $$
nên hiệu này có giá trị tuyệt đối không vượt quá $\frac{\lvert h \rvert}{N}$. Với $f \in L^1$, một phép tịnh tiến của biến cho, trên dãy con,
$$ \begin{aligned} \int \phi'(x + h \mathbf{1}) f(x) \, dx &= \int \phi'(x) f(x - h \mathbf{1}) \, dx = \lim \int \phi_N(x + h \mathbf{1}) f(x) \, dx \\ &= \lim \int \phi_N(x) f(x) \, dx = \int \phi' f \, dx . \end{aligned} $$
Vậy với mỗi $h$, ta có $\phi'(x + h \mathbf{1}) = \phi'(x)$ với hầu hết mọi $x$. Tập không đáng kể này có thể phụ thuộc vào $h$.

Dùng các tọa độ $u = x_1$ và $v = (x_2 - x_1, \ldots, x_n - x_1)$. Ánh xạ tuyến tính này có định thức $1$, và phép tịnh tiến đổi $u$ thành $u + h$ và giữ nguyên $v$. Viết $\phi'(x) = g(u, v)$. Theo định lý Tonelli,
$$ \int \int \int \lvert g(u + h, v) - g(u, v) \rvert \, du \, dv \, dh = 0 . $$
Vậy với hầu hết mọi $v$, có một $u$ sao cho $g(u + h, v) = g(u, v)$ với hầu hết mọi $h$. Điều này nói rằng $g(\cdot, v)$ là hằng hầu khắp nơi. Hằng số đó là $\bar g(v) = \int_0^1 g(u, v) \, du$, đo được theo $v$ và thuộc $[0, 1]$. Đặt $\phi''(x) = \bar g(x_2 - x_1, \ldots, x_n - x_1)$. Theo định lý Tonelli, $\phi'' = \phi'$ hầu khắp nơi, và $\phi''(x + h \mathbf{1}) = \phi''(x)$ với mọi $x$ và $h$. Thay $\phi'$ bằng $\phi''$.

*Phần 3.* Cho $\theta \in \Theta_i$. Với mỗi $s$, phân phối của $X + s \mathbf{1}$ dưới $P_\theta$ là một phân phối $P_{\theta'}$ với $\theta' \in \Theta_i$. Vậy $E_\theta \, \phi(X + s \mathbf{1})$ nằm giữa cận dưới đúng và cận trên đúng của $E_{\theta'} \phi$ trên $\theta' \in \Theta_i$. Trung bình theo $s$ cũng vậy, và theo @thm:fub-tonelli, trung bình này là $E_\theta \phi_N$. Mật độ $p_\theta$ thuộc $L^1$, nên $E_\theta \phi' = \lim \int \phi_N p_\theta \, dx$ nằm giữa chính hai số đó. Trên $\Theta_0$, điều này cho $E_\theta \phi' \le \sup_{\Theta_0} E_{\theta'} \phi$. Trên $\Theta_1$, điều này cho $E_\theta \phi' \ge \inf_{\Theta_1} E_{\theta'} \phi$.
:::

::: solution exr:umpt-fisher-size
Hàm `Upper` cho kiểm định có rút thăm với mỗi tổng $t$, và `Whole` bỏ việc rút thăm. Vậy `TablePower(20, 20, p, p, test)`, trong đó `test` trả về `Whole(Upper(law, 0.05))`, là xác suất bác bỏ. Xác suất này là $0.0010$ với $p = 0.05$, $0.0084$ với $p = 0.1$ và $0.0213$ với $p = 0.5$. Trên một lưới có bước $0.01$, giá trị lớn nhất là $0.0266$, tại $p = 0.32$ và $p = 0.68$. Vậy ở đây kiểm định Fisher không rút thăm chỉ dùng khoảng một nửa của kích thước $0.05$.
:::

::: solution exr:umpt-lean
Tổng `key` là dòng đầu tiên của @eq:umpt-gnp-identity, và `zero` nói rằng các điều kiện làm triệt tiêu phần thứ hai.

```lean
example {X ι : Type*} [Fintype X] [Fintype ι] (f₀ : X → ℝ) (f : ι → X → ℝ) (k : ι → ℝ)
    (φ ψ : X → ℝ) (hψ : ∀ x, 0 ≤ ψ x ∧ ψ x ≤ 1)
    (h1 : ∀ x, ∑ i, k i * f i x < f₀ x → φ x = 1)
    (h0 : ∀ x, f₀ x < ∑ i, k i * f i x → φ x = 0)
    (hc : ∀ i, ∑ x, φ x * f i x = ∑ x, ψ x * f i x) :
    ∑ x, ψ x * f₀ x ≤ ∑ x, φ x * f₀ x := by
  have key : 0 ≤ ∑ x, (φ x - ψ x) * (f₀ x - ∑ i, k i * f i x) := by
    refine Finset.sum_nonneg fun x _ => ?_
    rcases lt_trichotomy (∑ i, k i * f i x) (f₀ x) with h | h | h
    · rw [h1 x h]; nlinarith [(hψ x).2]
    · rw [h]; simp
    · rw [h0 x h]; nlinarith [(hψ x).1]
  have zero : ∑ x, (φ x - ψ x) * ∑ i, k i * f i x = 0 := by
    have e : ∀ x, (φ x - ψ x) * ∑ i, k i * f i x
        = ∑ i, k i * (φ x * f i x - ψ x * f i x) := by
      intro x; rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
    simp only [e]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun i _ => ?_
    rw [← Finset.mul_sum, Finset.sum_sub_distrib, hc i, sub_self, mul_zero]
  simp only [mul_sub, sub_mul, Finset.sum_sub_distrib] at key zero
  linarith
```
:::
