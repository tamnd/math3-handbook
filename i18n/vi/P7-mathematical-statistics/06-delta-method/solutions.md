---
title: "Lời giải"
source: content/P7-mathematical-statistics/06-delta-method/solutions.md
source_hash: "c5a60ffb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dlth-opening
1. Các số đếm kỳ vọng là $7.5$ và $12.5$ trong mỗi hàng. Vậy $G = 2 \big( 10 \ln \frac{10}{7.5} + 10 \ln \frac{10}{12.5} + 5 \ln \frac{5}{7.5} + 15 \ln \frac{15}{12.5} \big) = 2.706$.
2. Không thống kê nào thay đổi. Trong $X^2$ và $G$, chỉ có thứ tự của các số hạng thay đổi. Số $\hat\beta$ đổi dấu, và $W$ chứa bình phương của số này.
3. Thống kê $W$ không xác định, vì $\hat\beta$ chứa lôgarit của số đếm và phương sai của $\hat\beta$ chứa nghịch đảo của số đếm. Trong $G$, số hạng $0 \ln 0$ bằng $0$.
:::

::: answer chk:dlth-delta
1. Các đạo hàm tại $3$ là $6$ và $e^3$. Các phân phối giới hạn là $N(0, 144)$ và $N(0, 4 e^6)$.
2. “Có”. Với mỗi $\varepsilon > 0$, ta có $P(X_n \ne 0) = \frac1n \to 0$, nên thậm chí $X_n = o_P(1)$. Nhưng $E X_n = 1$ với mọi $n$.
3. Ta có $n^{1/4} \lvert T_n \rvert^{1/2} = \lvert \sqrt n \, T_n \rvert^{1/2} \Rightarrow \lvert Z \rvert^{1/2}$ với $Z$ chuẩn tắc, theo @thm:wconv-mapping. Hàm $\lvert t \rvert^{1/2}$ không có đạo hàm tại $0$.
:::

::: answer chk:dlth-quantiles
1. Ở đây $f(q) = 1$ và $p = \frac12$, nên phương sai là $\frac14$.
2. Hầu chắc chắn không có dữ liệu nào nằm trong $(1, 2]$. Vậy trung vị mẫu không vượt quá $1$ nếu $F_n(1) \ge \frac12$, và ít nhất là $2$ trong trường hợp còn lại. Mỗi trường hợp có một xác suất tiến tới $\frac12$.
3. Trong định nghĩa của $Z_n(t)$ và trong giới hạn $t_n \to t$. Khi $f(q) = 0$, sai số $\hat q_n - q$ có cấp lớn hơn $1/\sqrt n$.
:::

::: answer chk:dlth-projections
1. Hình chiếu là $\mu_2 X_1 + \mu_1 X_2 - \mu_1 \mu_2$.
2. Với $x$ cố định, ta có $E \max(x, X_2) = x \cdot x + \int_x^1 u \, du = x^2 + \frac12 (1 - x^2) = \frac12 (1 + x^2)$.
3. Số $\theta$ và hàm $h_1$. Cả hai phụ thuộc vào phân phối chưa biết, nên $\hat U_n$ là một công cụ cho các chứng minh chứ không phải là một ước lượng.
:::

::: answer chk:dlth-rank
1. Ta có $\bar c = \frac nN$ và $C_N^2 = n - N \bar c^2 = n - \frac{n^2}{N} = \frac{mn}{N}$.
2. Ta có $T_n = R_1/(n + 1)$, và $R_1$ có phân phối đều trên $1, \ldots, n$. Phân phối giới hạn là phân phối đều trên $(0, 1)$. Điều kiện @eq:dlth-noether không đúng: giá trị lớn nhất là $1 - \frac1n$.
3. Với bốn cặp $(0, 0)$, $(0, 1)$, $(1, 0)$, $(1, 1)$, cả hai vế là $\frac12, 1, 0, \frac12$. Vậy $\hat\theta$ là một tổng của các hàm của từng quan sát. Thống kê này là hình chiếu của chính nó, và $\rho_{mn} = 0$.
:::

::: answer chk:dlth-wilks
1. Số điều kiện là hai: ba kỳ vọng bằng nhau thỏa mãn hai phương trình.
2. Ở đây $r = k$ và $\hat\theta^0 = \theta_0$. Các thống kê là $2(\ell_n(\hat\theta) - \ell_n(\theta_0))$, $n (\hat\theta - \theta_0)^{\mathsf T} I(\hat\theta) (\hat\theta - \theta_0)$ và $n (P_n s_{\theta_0})^{\mathsf T} I(\theta_0)^{-1} P_n s_{\theta_0}$.
3. Ở bước 2. Điểm thật $\theta_0$ thuộc $\Theta_0$, nên $\hat\theta^0$ có thể là vững, và giá trị log hợp lý tại $\hat\theta^0$ ít nhất là xấp xỉ $\ell_n(\theta_0)$.
:::

::: answer chk:dlth-pearson
1. Số bậc tự do là $8 - 1 - 2 = 5$.
2. Ma trận thông tin $A^{\mathsf T} A$ sẽ không khả nghịch, và $\hat\theta$ sẽ không duy nhất. Nếu $\pi$ chỉ phụ thuộc vào $\theta_1 + \theta_2$, thì thực ra chỉ có một tham số, và tham số này làm mất một bậc tự do.
3. Các ô chỉ cho biết rằng $4$ số đếm ít nhất là $3$. Trung bình $0.61$ dùng thông tin rằng các số đếm này là $3, 3, 3$ và $4$.
:::

::: answer chk:dlth-boundary
1. Phân phối sai $\chi^2_1$ cho $0.078$. Phân phối đúng cho một nửa giá trị này, $0.039$.
2. Với $\alpha = \frac\pi2$. Khi đó $\cos \alpha = 0$ và $I_{12} = 0$: hai ước lượng độc lập trong giới hạn.
3. Khi không có ràng buộc này, $\theta_0$ là một điểm trong của $B$, ước lượng của $\theta_1$ có thể âm, và phân phối giới hạn của ước lượng này là chuẩn. Vậy phân phối giới hạn của thống kê là $\chi^2_1$. Kiểm định này cũng bác bỏ khi ước lượng âm và có giá trị tuyệt đối lớn, nên lãng phí một nửa mức ý nghĩa của mình.
:::

::: answer chk:dlth-f-test
1. Với một quan sát trong nhóm $j$, ta có $h_{ii} = 1/n_j$. Giá trị lớn nhất trong chúng tiến tới $0$ khi và chỉ khi cỡ của nhóm nhỏ nhất tiến tới vô cùng.
2. Vết của một phép chiếu là hạng $p$ của nó. Vậy $p/n$ là trung bình của các $h_{ii}$, và tỉ số này tiến tới $0$ nếu giá trị lớn nhất tiến tới $0$.
3. Trong giới hạn của $\operatorname{RSS}/(n - p)$, và trong ma trận hiệp phương sai $\sigma^2 U^{\mathsf T} U = \sigma^2 \mathbf{1}_q$ của $S_n$.
:::

::: answer chk:dlth-bootstrap
1. Với $x = \pm 1$. Số hạng này là một hàm chẵn của $x$. Vậy nó triệt tiêu trong $P(\lvert \cdot \rvert \le x)$, và độ xiên không ảnh hưởng ở cấp này.
2. Trong cận $\varepsilon/\tau$ của số hạng cuối cùng. Khi $\tau = 0$, hàm $\Phi_\tau$ có bước nhảy tại $0$, và sự hội tụ đến hàm này cũng không đều.
3. Khối lượng điểm tại $0$, vì mọi $X_i^*$ đều bằng $\bar X$.
:::

::: answer chk:dlth-computing
1. Thuật toán trả về trung bình và $\frac1n \big( \sum_i (x_i - \bar x)^2 \big)^{1/2}$. Số thứ hai là độ lệch chuẩn với số chia $n$, chia cho $\sqrt n$.
2. Với $t = (\varphi(\bar X) - \varphi(\mu))/\mathrm{se}$, ta có $\varphi(\mu) = \varphi(\bar X) - t \, \mathrm{se}$. Giá trị $t$ lớn nhất cho $\varphi(\mu)$ nhỏ nhất.
3. Mỗi lần chạy @alg:dlth-delta cần $2 \cdot 5 + 1 = 11$ giá trị. Kể cả lần chạy cho chính dữ liệu, tổng số là $11 \cdot 4001 = 44011$.
:::

## Bài tập

::: solution exr:dlth-reciprocal
Các đạo hàm của $1/t$ và $\ln t$ tại $\mu$ là $-1/\mu^2$ và $1/\mu$. Theo định lý giới hạn trung tâm và @thm:dlth-delta, các phân phối giới hạn là $N(0, \sigma^2/\mu^4)$ và $N(0, \sigma^2/\mu^2)$. Khi $\bar X \le 0$, lôgarit không xác định. Xác suất của biến cố này tiến tới $0$, nên ta có thể dùng một giá trị bất kỳ ở đó.

Với dữ liệu có phân phối mũ, $\sigma = \mu$, nên phân phối thứ hai là $N(0, 1)$ và không chứa đại lượng nào chưa biết. Khoảng $\bar X e^{\pm 1.96/\sqrt n}$ cho $\mu$ không cần ước lượng phương sai.
:::

::: solution exr:dlth-square
Đặt $\varphi(t) = t^2$. Khi $\mu \ne 0$, đạo hàm là $2 \mu$, nên $\sqrt n \, (\bar X^2 - \mu^2) \Rightarrow N(0, 4 \mu^2 \sigma^2)$. Khi $\mu = 0$, đạo hàm bằng $0$ và $H = 2$. Theo @thm:dlth-second-order, $n \bar X^2 \Rightarrow \sigma^2 Z^2$ với $Z$ chuẩn tắc. Vậy $n \bar X^2/\sigma^2 \Rightarrow \chi^2_1$, và tốc độ là $n$ chứ không phải $\sqrt n$.
:::

::: solution exr:dlth-log-odds
Hàm $\ln \frac{p}{1 - p}$ có đạo hàm $\frac{1}{p(1 - p)}$, và $\sqrt{n_1} \, (\hat p_1 - p_1) \Rightarrow N(0, p_1 (1 - p_1))$. Theo @thm:dlth-delta, sai số của $\ln \frac{\hat p_1}{1 - \hat p_1}$, nhân với $\sqrt{n_1}$, có phân phối giới hạn $N(0, 1/(p_1(1 - p_1)))$. Đặt
$$ v_1 = \frac{1}{n_1 p_1 (1 - p_1)} = \frac{1}{n_1 p_1} + \frac{1}{n_1 (1 - p_1)} , $$
và gọi $v_2$ là đại lượng tương tự của nhóm thứ hai. Các số đếm trong hàng thứ nhất, chia cho $n_1 p_1$ và cho $n_1 (1 - p_1)$, hội tụ đến $1$. Vậy tổng các nghịch đảo của các số đếm, chia cho $v_1 + v_2$, hội tụ đến $1$ theo xác suất.

Hai nhóm độc lập, và $\hat\beta - \beta$ là hiệu của hai sai số. Chia cho $\sqrt{v_1 + v_2}$, hiệu này trở thành $a A_n - b B_n$ với $a^2 + b^2 = 1$ và các biến độc lập $A_n, B_n \Rightarrow N(0, 1)$. Các số $a, b$ có thể phụ thuộc vào $n$. Trên một dãy con mà chúng hội tụ, phân phối giới hạn là $N(0, 1)$. Vậy phân phối giới hạn là $N(0, 1)$ đối với cả dãy.

Với bảng đã cho, sai số chuẩn là $\sqrt{0.475} = 0.689$. Khoảng cho $\beta$ là $1.504 \pm 1.96 \cdot 0.689$, tức là $(0.153, 2.855)$. Khoảng cho tỉ số chênh là $(1.17, 17.4)$.
:::

::: solution exr:dlth-median-mean
Sai số của trung bình, nhân với $\sqrt n$, là $G_n (x - \mu)$. Mật độ tại trung vị là $f = \frac{1}{\sigma \sqrt{2 \pi}}$, nên theo @thm:dlth-bahadur, sai số của trung vị ứng với hàm $g(x) = (\frac12 - \mathbf{1}\{x \le \mu\})/f$. Phương sai của $g$ là $\frac{1}{4 f^2} = \frac\pi2 \sigma^2$. Hiệp phương sai là
$$ \frac1f E (X - \mu) \big( \tfrac12 - \mathbf{1}\{X \le \mu\} \big) = \frac{1}{2f} E \lvert X - \mu \rvert = \frac{\sigma \sqrt{2 \pi}}{2} \cdot \sigma \sqrt{\frac2\pi} = \sigma^2 . $$
Vậy phân phối giới hạn của cặp này là chuẩn với kỳ vọng $0$ và ma trận hiệp phương sai $\sigma^2 \begin{pmatrix} \pi/2 & 1 \\ 1 & 1 \end{pmatrix}$. Hiệp phương sai giữa hiệu của cặp này và trung bình là $\sigma^2 - \sigma^2 = 0$. Trong một phân phối giới hạn chuẩn, điều kiện này kéo theo tính độc lập.
:::

::: solution exr:dlth-gini
Hạch là $h(x, y) = \lvert x - y \rvert$ với bậc $2$, và $E h^2 < \infty$. Theo @thm:dlth-u-statistics, $\sqrt n \, (U_n - \theta) \Rightarrow N(0, 4 \zeta_1)$ với $\theta = E \lvert X_1 - X_2 \rvert$ và $\zeta_1 = \operatorname{Var} h_1(X_1)$, trong đó $h_1(x) = E \lvert x - X_2 \rvert$.

Với phân phối mũ và $x \ge 0$, ta có
$$ h_1(x) = \int_0^x (x - y) e^{-y} \, dy + \int_x^\infty (y - x) e^{-y} \, dy = (x - 1 + e^{-x}) + e^{-x} . $$
Vậy $\theta = 1 - 1 + 2 \cdot \frac12 = 1$. Từ $E e^{-X} = \frac12$, $E e^{-2X} = \frac13$ và $E X e^{-X} = \frac14$, ta được $\operatorname{Var} e^{-X} = \frac1{12}$ và $\operatorname{Cov}(X, e^{-X}) = \frac14 - \frac12 = -\frac14$. Vậy
$$ \zeta_1 = \operatorname{Var} X + 4 \operatorname{Var} e^{-X} + 4 \operatorname{Cov}(X, e^{-X}) = 1 + \tfrac13 - 1 = \tfrac13 . $$
Phân phối giới hạn là $N(0, \frac43)$.
:::

::: solution exr:dlth-poisson-tests
Hàm điểm là $\frac x\theta - 1$ và thông tin là $\frac1\theta$. Ước lượng là $\bar x = \frac{50}{40} = 1.25$. Với $\theta_0 = 1$, ta có
$$ \begin{aligned} Q^L &= 2 n \big( \bar x \ln \tfrac{\bar x}{\theta_0} - \bar x + \theta_0 \big) = 80 \, (0.2789 - 0.25) = 2.314 , \\ Q^W &= n (\bar x - \theta_0)^2 / \bar x = 2.5/1.25 = 2.000 , \\ Q^S &= n (\bar x - \theta_0)^2 / \theta_0 = 40 \cdot 0.0625 = 2.500 . \end{aligned} $$
Cả ba giá trị đều nhỏ hơn $3.841$. Không kiểm định nào bác bỏ ở mức $5$ phần trăm.

Nếu mọi số đếm đều bằng $0$, thì $\bar x = 0$ và phương sai ước lượng được là $0$. Vậy $Q^W$ bằng vô cùng với mọi $\theta_0 > 0$, mặc dù các giá trị nhỏ của $\theta_0$ phù hợp với dữ liệu.
:::

::: solution exr:dlth-invariance
Hàm log hợp lý theo tham số $\eta$ là $\ell_n(g^{-1}(\eta))$. Hàm này có cùng cận trên đúng, nên thống kê ứng với giá trị $g(t)$ bằng thống kê cũ ứng với giá trị $t$. Vậy $g(t)$ thuộc tập mới khi và chỉ khi $t$ thuộc tập cũ. Một hàm tăng liên tục $g$ biến các đầu mút của một khoảng thành các đầu mút.

Trung bình $1.25$ có sai số chuẩn $\sqrt{1.25/40} = 0.1768$. Khoảng Wald trực tiếp là $(0.904, 1.596)$. Theo phương pháp delta, lôgarit có sai số chuẩn $0.1768/1.25 = 1/\sqrt{50}$. Từ đó ta được $1.25 \, e^{\pm 1.96/\sqrt{50}}$, tức là $(0.947, 1.649)$. Hai khoảng này khác nhau, nên phương pháp Wald phụ thuộc vào cách chọn tham số.
:::

::: solution exr:dlth-symmetry
Với $i < j$, đặt $S_{ij} = N_{ij} + N_{ji}$. Dưới giả thuyết, hàm log hợp lý là $\sum_i N_{ii} \ln \pi_{ii} + \sum_{i < j} S_{ij} \ln \pi_{ij}$ với $\sum_i \pi_{ii} + \sum_{i < j} 2 \pi_{ij} = 1$. Theo các xác suất $\pi_{ii}$ và $2 \pi_{ij}$, đây là hàm hợp lý của một phân phối trên $\frac{a(a + 1)}{2}$ ô. Vậy giá trị lớn nhất đạt được tại $\hat\pi_{ii} = N_{ii}/n$ và $\hat\pi_{ij} = S_{ij}/2n$. Các ô trên đường chéo cho số hạng $0$, và hai ô đối xứng cho cùng một số hạng. Vậy
$$ X_n^2 = \sum_{i < j} 2 \, \frac{(N_{ij} - S_{ij}/2)^2}{S_{ij}/2} = \sum_{i < j} \frac{(N_{ij} - N_{ji})^2}{N_{ij} + N_{ji}} . $$
Có $m = a^2$ ô và $k = \frac{a(a + 1)}{2} - 1$ tham số. Ánh xạ từ các tham số vào $\pi$ là một đơn ánh afin, nên cả hai điều kiện của @thm:dlth-pearson đều đúng. Số bậc tự do là $a^2 - 1 - k = \frac{a(a - 1)}{2}$, mỗi cặp ô đối xứng cho một bậc.
:::

::: solution exr:dlth-two-variances
Như trong @ex:dlth-correlation, phương sai mẫu là một hàm của hai trung bình, và $\sqrt n \, (S_1^2 - \sigma^2) = G_n \big( (X - \mu)^2 - \sigma^2 \big) + o_P(1)$. Việc chọn số chia $n$ hay $n - 1$ chỉ làm thay đổi số hạng $o_P(1)$. Giới hạn có phương sai $\sigma^4 (\kappa - 1)$. Lôgarit có đạo hàm $1/\sigma^2$, nên $\sqrt n \, (\ln S_1^2 - \ln \sigma^2) \Rightarrow N(0, \kappa - 1)$. Hai mẫu độc lập, nên
$$ \sqrt n \, \ln \frac{S_1^2}{S_2^2} \Rightarrow N(0, 2(\kappa - 1)) . $$
Với dữ liệu chuẩn, $\kappa = 3$ và độ lệch chuẩn là $2$. Vậy trong giới hạn, kiểm định bác bỏ nếu giá trị tuyệt đối lớn hơn $1.96 \cdot 2 = 3.92$. Với $\kappa = 6$, độ lệch chuẩn là $\sqrt{10}$, và kích thước là $2 \Phi(-3.92/\sqrt{10}) = 0.215$. Kích thước này không tốt lên khi $n$ tăng. Kiểm định $F$ cho các kỳ vọng không gặp vấn đề như vậy (@thm:dlth-f-test).
:::

::: solution exr:dlth-quarter
Gọi $p$ là điểm của $S$ gần $Z$ nhất. Vì $S$ chứa $tp$ với mọi $t \ge 0$, các vectơ $Z - p$ và $p$ trực giao. Vậy $\lvert Z \rvert^2 - d(Z, S)^2 = \lvert p \rvert^2$. Trong tọa độ cực, góc của $Z$ có phân phối đều trên $[0, 2\pi)$ và độc lập với $\lvert Z \rvert$. Có ba trường hợp.

1. Trường hợp $Z \in S$, với xác suất $\frac{\alpha}{2\pi}$. Khi đó $p = Z$. Khi biết biến cố này xảy ra, $\lvert p \rvert^2 = \lvert Z \rvert^2$ có phân phối $\chi^2_2$.
2. Góc giữa $Z$ và một cạnh của $S$ nhỏ hơn $\frac\pi2$, và $Z$ nằm ngoài $S$, ở phía của cạnh này. Đây là hai hình quạt, mỗi hình có góc $\frac\pi2$, với tổng xác suất là $\frac12$. Trong một hình quạt như vậy, lấy một tọa độ dọc theo cạnh và một tọa độ vuông góc với cạnh. Cả hai tọa độ đều dương ở đó, và $p$ giữ lại tọa độ thứ nhất. Khi biết các dấu, bình phương của tọa độ này có phân phối $\chi^2_1$.
3. Phần còn lại là một hình quạt có góc $2\pi - \alpha - \pi = \pi - \alpha$. Ở đây $p = 0$.

Từ đó ta được các trọng số @eq:dlth-weights.

Các cạnh của $I^{1/2} \{ h_1, h_2 \ge 0 \}$ có các hướng $I^{1/2} e_1$ và $I^{1/2} e_2$. Tích vô hướng của hai vectơ này là $e_1^{\mathsf T} I e_2 = I_{12}$, và bình phương độ dài của chúng là $I_{11}$ và $I_{22}$. Vậy $\cos \alpha = I_{12} / \sqrt{I_{11} I_{22}}$.

Khi $\alpha = \frac\pi2$, giá trị tới hạn là nghiệm của $\frac12 P(\chi^2_1 > c) + \frac14 e^{-c/2} = 0.05$. Nghiệm là $c = 4.231$. Nghiệm này nằm giữa $2.706$ và giá trị $5.991$ của $\chi^2_2$.
:::

::: solution exr:dlth-kendall
Hạch là $h = \operatorname{sgn}(x - x') \operatorname{sgn}(y - y')$. Với $X_1$ và $Y_1$ độc lập, ta có
$$ h_1(x, y) = E \operatorname{sgn}(x - X_2) \cdot E \operatorname{sgn}(y - Y_2) = (2F(x) - 1)(2G(y) - 1) . $$
Các biến $2F(X_1) - 1$ và $2G(Y_1) - 1$ có phân phối đều trên $(-1, 1)$ và độc lập. Mỗi biến có kỳ vọng $0$ và phương sai $\frac13$. Vậy $\theta = 0$ và $\zeta_1 = \frac19$, và hình chiếu là
$$ \frac2n \sum_{i=1}^n (2F(X_i) - 1)(2G(Y_i) - 1) . $$
Vì $h^2 = 1$ hầu chắc chắn, ta có $\zeta_2 = 1$. Với một cặp $\{i, j\}$, có $2(n - 2)$ cặp có đúng một chỉ số chung với cặp này. Vậy
$$ \operatorname{Var} \hat\tau = \binom n2^{-1} \Big( 2(n - 2) \cdot \frac19 + 1 \Big) = \frac{2(2n + 5)}{9n(n - 1)} . $$
Theo @thm:dlth-u-statistics, $\sqrt n \, \hat\tau \Rightarrow N(0, \frac49)$. Phân phối này không phụ thuộc vào $F$ và $G$.

Khi $Y_1 = X_1$, hạch bằng $1$ hầu chắc chắn. Khi đó $\hat\tau = 1$ và $\zeta_1 = 0$.
:::

::: solution exr:dlth-equations
*Phần 1.* Tất cả $r$ hàng của $\dot\gamma$ tại $\theta_0$ độc lập tuyến tính. Ta thêm các vectơ $a_{r+1}, \ldots, a_k$ sao cho cả $k$ hàng tạo thành một cơ sở của $\mathbb{R}^k$. Đặt
$$ g(\theta) = \big( \gamma(\theta), \, a_{r+1}^{\mathsf T} (\theta - \theta_0), \ldots, a_k^{\mathsf T} (\theta - \theta_0) \big) . $$
Ánh xạ này khả vi liên tục hai lần, và đạo hàm của nó tại $\theta_0$ khả nghịch. Theo @thm:inverse-function, đây là một song ánh từ một lân cận của $\theta_0$ lên một tập mở, với ánh xạ ngược $\kappa$ khả vi liên tục. Đạo hàm $\dot\kappa(\lambda) = \dot g(\kappa(\lambda))^{-1}$ lại khả vi liên tục, nên $\kappa$ khả vi liên tục hai lần. Tập $\gamma = 0$ là tập $g_1 = \cdots = g_r = 0$.

*Phần 2.* Đặt $K = I^{-1/2} \dot\gamma^{\mathsf T}$. Theo @thm:dlth-delta, $\sqrt n \, \gamma(\hat\theta) = \dot\gamma \hat h + o_P(1)$. Như trong bước 4 của chứng minh @thm:dlth-wilks,
$$ Q_n^W = \lvert \Pi_K Z_n \rvert^2 + o_P(1) , $$
trong đó $\Pi_K$ là phép chiếu lên không gian cột của $K$. Không gian cột này là phần bù trực giao của $I^{1/2} \ker \dot\gamma$. Vậy chỉ cần chỉ ra rằng các đạo hàm của $\gamma$ và của $\delta$ tại $\theta_0$ có cùng một không gian null. Cho $s \in \mathbb{R}^{k - r}$. Với $t$ nhỏ, điểm $\kappa(0, ts)$ là một không điểm của $\gamma$, và do đó cũng là một không điểm của $\delta$. Đạo hàm tại $t = 0$ cho $\dot\delta \dot\kappa (0, s) = 0$. Các vectơ $\dot\kappa (0, s)$ lấp đầy không gian null của $\dot\gamma$. Vậy không gian null này là tập con của không gian null của $\dot\delta$, và cả hai có số chiều $k - r$.
:::

::: solution exr:dlth-boot-square
Đặt $V^* = \sqrt n \, (\bar X^* - \bar X)$. Theo hai bước đầu của chứng minh @thm:dlth-bootstrap, áp dụng cho chính trung bình, hàm phân phối của $V^*$ khi biết dữ liệu hội tụ đều đến $\Phi(\cdot/\sigma)$, hầu chắc chắn.

Ta có $n (\bar X^{*2} - \bar X^2) = V^* (V^* + 2 W_n)$. Tích này âm khi và chỉ khi $V^*$ nằm hẳn giữa $0$ và $-2 W_n$. Do tính đối xứng của phân phối chuẩn, xác suất của khoảng này là $\Phi(2 \lvert W_n \rvert/\sigma) - \frac12$, sai khác một sai số tiến tới $0$.

*Kết luận.* Phân phối thật của $\bar X^2 - 0$ không có khối lượng nào ở bên trái $0$, nên $H_n(x) = 0$ với $x < 0$. Vì vậy $\sup_x \lvert \hat H_n(x) - H_n(x) \rvert$ ít nhất là $P^*(\bar X^{*2} < \bar X^2)$. Theo định lý giới hạn trung tâm, xác suất này hội tụ theo phân phối đến $\Phi(2 \lvert Z \rvert) - \frac12$, một biến dương hầu chắc chắn. Biến này lớn hơn $\frac14$ nếu $\lvert Z \rvert > 0.337$, và biến cố đó có xác suất $0.736$. Vậy khoảng cách không tiến tới $0$ theo xác suất.

*Một biến đúng.* Lấy $n (\bar X^* - \bar X)^2 = V^{*2}$. Khi biết dữ liệu, biến này hội tụ đến $\sigma^2 Z^2$, và đây là giới hạn của $n \bar X^2$ theo @exr:dlth-square. Vậy bootstrap phải tôn trọng giả thuyết rằng kỳ vọng bằng $0$: trước hết, nó dịch dữ liệu sao cho trung bình bằng $0$.
:::

::: solution exr:dlth-degenerate
*Phần 1.* Ta có $h_1(x) = \theta + \sum_j \lambda_j g_j(x) P g_j = \theta$, nên $\zeta_1 = 0$. Đặt $S_j = \frac{1}{\sqrt n} \sum_i g_j(X_i)$. Tổng của $g_j(X_i) g_j(X_l)$ trên mọi $i \ne l$ là $n S_j^2 - \sum_i g_j(X_i)^2$. Vậy
$$ n (U_n - \theta) = \frac{n}{n - 1} \sum_{j=1}^m \lambda_j \big( S_j^2 - P_n g_j^2 \big) . $$
Theo @thm:lind-multivariate, $(S_1, \ldots, S_m) \Rightarrow N(0, \mathbf{1}_m)$, và $P_n g_j^2 \to 1$ theo xác suất. Bây giờ @thm:wconv-mapping và quy tắc 3 của @lem:dlth-rules cho khẳng định.

*Phần 2.* Gọi các giá trị là $v_1, \ldots, v_m$ với các xác suất $\pi_a > 0$. Ma trận $M$ với các phần tử $M_{ab} = \sqrt{\pi_a} \, (h(v_a, v_b) - \theta) \sqrt{\pi_b}$ là đối xứng. Đặt $u = (\sqrt{\pi_1}, \ldots, \sqrt{\pi_m})^{\mathsf T}$. Nếu $\zeta_1 = 0$, thì $h_1$ bằng $\theta$ tại mỗi giá trị, và điều kiện này có nghĩa là $M u = 0$. Lấy một cơ sở trực chuẩn gồm các vectơ riêng của $M$ và chứa $u$. Với các vectơ riêng khác $e_j$ ứng với các trị riêng $\lambda_j$, đặt $g_j(v_a) = e_{j,a}/\sqrt{\pi_a}$. Khi đó $P g_j = u^{\mathsf T} e_j = 0$ và $P g_i g_j = e_i^{\mathsf T} e_j$. Từ $M = \sum_j \lambda_j e_j e_j^{\mathsf T}$, ta được $h(v_a, v_b) - \theta = \sum_j \lambda_j g_j(v_a) g_j(v_b)$.

*Phần 3.* Ta có $\sum_j N_j^2/\pi_j = \sum_{i, l} \mathbf{1}\{X_i = X_l\}/\pi_{X_i}$. Vậy
$$ X^2 = \sum_j \frac{N_j^2}{n \pi_j} - n = \frac1n \sum_{i, l} h(X_i, X_l) = (n - 1) U_n + \frac1n \sum_i h(X_i, X_i) . $$
Ở đây $h_1(x) = \pi_x/\pi_x - 1 = 0$, nên $\theta = 0$ và $\zeta_1 = 0$. Ma trận $M$ có các phần tử $\mathbf{1}\{a = b\} - \sqrt{\pi_a \pi_b}$. Vậy $M = \mathbf{1}_m - u u^{\mathsf T}$, với trị riêng $0$ ứng với $u$ và $m - 1$ trị riêng bằng $1$. Theo phần 1, $n U_n \Rightarrow \sum_{j=1}^{m-1} (Z_j^2 - 1)$. Trung bình cuối cùng hội tụ đến $\sum_j \pi_j (\frac{1}{\pi_j} - 1) = m - 1$. Vậy $X^2 \Rightarrow \chi^2_{m-1}$.
:::

::: solution exr:dlth-sizes
Tổng của các số đếm có phân phối Poisson với kỳ vọng $0.2 n$. Ta cộng các xác suất của phân phối này trên mọi giá trị của tổng mà với chúng thống kê lớn hơn $3.841$. Khi tổng bằng $0$, ta tính là kiểm định Wald bác bỏ, vì thống kê của kiểm định này bằng vô cùng.

| $n$ | tỉ số hợp lý | Wald | theo hàm điểm |
| --- | --- | --- | --- |
| $20$ | $0.040$ | $0.094$ | $0.069$ |
| $50$ | $0.056$ | $0.074$ | $0.037$ |
| $100$ | $0.043$ | $0.052$ | $0.056$ |
| $200$ | $0.049$ | $0.057$ | $0.047$ |

Kiểm định tỉ số hợp lý gần mức nhất với $n = 20$, $50$ và $200$, còn kiểm định Wald gần mức nhất với $n = 100$. Với $n$ nhỏ, kiểm định Wald bác bỏ quá thường xuyên: một tổng nhỏ cũng làm cho phương sai ước lượng được nhỏ. Các kích thước tăng giảm thất thường vì tổng là rời rạc. Chương trình là `TestPoissonSizes` trong `examples/P7/asymp/asymp_test.go`.
:::

::: solution exr:dlth-lean
Gọi $s$ là hàm hệ số góc của $\varphi$ tại $\theta$, với giá trị $\varphi'(\theta)$ tại chính $\theta$. Trong Mathlib, hàm này là `dslope φ θ`. Hàm này liên tục tại $\theta$, và $\varphi(t) - \varphi(\theta) = (t - \theta) \, s(t)$ với mọi $t$. Vậy $s(T_n) \to \varphi'(\theta)$ theo xác suất, và định lý Slutsky áp dụng cho tích $r_n (T_n - \theta) \cdot s(T_n)$ kết thúc chứng minh.

```lean
open MeasureTheory Filter

example {Ω Ω' : Type*} [MeasurableSpace Ω] [MeasurableSpace Ω']
    {μ : Measure Ω} [IsProbabilityMeasure μ] {ν : Measure Ω'} [IsProbabilityMeasure ν]
    (T : ℕ → Ω → ℝ) (Z : Ω' → ℝ) (r : ℕ → ℝ) (θ : ℝ) (φ : ℝ → ℝ)
    (hφ : Measurable φ) (hd : DifferentiableAt ℝ φ θ) (hm : ∀ n, AEMeasurable (T n) μ)
    (hT : TendstoInMeasure μ T atTop (fun _ => θ))
    (h : TendstoInDistribution (fun n ω => r n * (T n ω - θ)) atTop Z (fun _ => μ) ν) :
    TendstoInDistribution (fun n ω => r n * (φ (T n ω) - φ θ)) atTop
      (fun ω => Z ω * deriv φ θ) (fun _ => μ) ν := by
  have hs : Measurable (dslope φ θ) := by
    have he : dslope φ θ =
        fun b => if b = θ then deriv φ θ else (b - θ)⁻¹ * (φ b - φ θ) := by
      ext b
      split_ifs with hb
      · rw [hb, dslope_same]
      · rw [dslope_of_ne _ hb, slope_def_field, div_eq_inv_mul]
    rw [he]
    exact Measurable.ite (measurableSet_singleton θ) measurable_const (by fun_prop)
  have hc : ContinuousAt (dslope φ θ) θ := continuousAt_dslope_same.mpr hd
  have hY : TendstoInMeasure μ (fun n ω => dslope φ θ (T n ω)) atTop
      (fun _ => deriv φ θ) := by
    rw [tendstoInMeasure_iff_dist] at hT ⊢
    intro ε hε
    obtain ⟨δ, hδ, hb⟩ := Metric.continuousAt_iff.mp hc ε hε
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds (hT δ hδ)
      (fun _ => zero_le) (fun n => measure_mono fun ω hω => ?_)
    by_contra hlt
    have h1 := hb (not_le.mp hlt)
    rw [dslope_same] at h1
    exact absurd hω (not_le.mpr h1)
  have key := h.continuous_comp_prodMk_of_tendstoInMeasure_const
    (g := fun p : ℝ × ℝ => p.1 * p.2) (by fun_prop) hY (fun n => hs.comp_aemeasurable (hm n))
  convert key using 3 with n ω
  rw [← sub_smul_dslope φ θ (T n ω), smul_eq_mul, mul_assoc]
```

Chứng minh này không cần số hạng dư nào. Tốc độ $r_n$ là tùy ý, vì `hT` là một giả thiết. Bước `hs` chỉ ra rằng hàm hệ số góc đo được.
:::
