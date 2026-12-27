---
title: "Lời giải"
source: content/P7-mathematical-statistics/03-unbiased-estimation/solutions.md
source_hash: "dcf79b86"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:unbi-opening
1. Tỉ lệ là $\frac{2}{10} = 0.2$. Hai ước lượng kia là $e^{-2} = 0.1353$ và $0.9^{20} = 0.1216$.
2. Như trong @eq:unbi-silent-mean, trung bình của $a^S$ là $e^{-10\lambda(1 - a)}$. Nó bằng $e^{-2\lambda}$ với mọi $\lambda$ khi và chỉ khi $a = 0.8$. Ước lượng $0.8^S$ có ích để ước lượng xác suất hai giây tiếp theo không có hạt nào.
3. Với $x = \frac{\lambda}{10}$, khẳng định là $x < e^x - 1$, và điều này đúng với mọi $x > 0$.
:::

::: answer chk:unbi-umvu
1. Cho $\theta_0 \in \Theta$, và cho $U$ là một ước lượng không chệch của số 0 có phương sai hữu hạn tại $\theta_0$. Khi đó $E_{\theta_0}((\delta_1 + \delta_2) U) = 0 + 0$. Phương sai của $\delta_1 + \delta_2$ hữu hạn, nên @thm:unbi-zero-covariance áp dụng được.
2. Vì $p(2 - p) = 1 - (1 - p)^2$, ta cần $a = 1$ và $b - a = -1$. Vậy $\delta(j) = 1$ với $j \ne 0$ và $\delta(0) = 0$. Đó là hàm chỉ thị của $\{X \ne 0\}$.
3. Ta có $E_\theta X^2 = \theta^2 + 1$, nên $X^2 - 1$ không chệch. Thống kê $X$ là đầy đủ và đủ theo @thm:smod-full-rank-complete, và phương sai của $X^2$ hữu hạn. Vậy $X^2 - 1$ là tốt nhất theo @thm:unbi-convex-loss. Với $\lvert X \rvert < 1$, nó là một ước lượng âm của một bình phương.
:::

::: answer chk:unbi-methods
1. Theo @ex:unbi-bernoulli, đó là $\binom72 / \binom{10}{2} = \frac{21}{45} = 0.4667$. Số này nhỏ hơn $0.7^2 = 0.49$. Về trung bình, bình phương của tỉ lệ quá lớn, với mức dư là $\frac{p(1 - p)}{10}$.
2. Ước lượng là $4 \cdot \frac54 - 1 = 4$. Với $N = n = 4$, phương sai là $0$, vì mẫu chứa mọi số.
3. Trung bình của $a^S$ là $e^{-10\lambda(1 - a)}$, nên $a = 0.7$. Ước lượng $0.7^S$ nhận giá trị trong $(0, 1]$ và giảm theo $S$. Nó có ích, trái với ước lượng từ một số đếm duy nhất.
:::

::: answer chk:unbi-information
1. Hàm điểm của một lần tung $x \in \{0, 1\}$ là $\frac{x}{p} - \frac{1 - x}{1 - p} = \frac{x - p}{p(1 - p)}$. Vậy thông tin trong $n$ lần tung về $p$ là $\frac{n}{p(1 - p)}$. Với $\eta = \ln \frac{p}{1 - p}$, ta có $\frac{dp}{d\eta} = p(1 - p)$. Theo @eq:unbi-reparametrize, thông tin về $\eta$ là $n p(1 - p)$, phương sai của số mặt ngửa.
2. Trên $(0, \theta)$, mật độ là $\frac1\theta$, và đạo hàm của lôgarit của nó là $-\frac1\theta$. Trung bình là $-\frac1\theta$ chứ không phải $0$, nên phần 4 không đúng.
3. Tại $\theta = 0$, hàm điểm là $X$. Kỳ vọng có điều kiện của $X$ khi biết dấu của nó là $\pm \sqrt{2/\pi}$, và đó là hàm điểm của $T$. Vậy $I_T(0) = \frac2\pi = 0.637$. Dấu giữ lại khoảng hai phần ba thông tin.
:::

::: answer chk:unbi-cramer-rao
1. Với $\theta_2$ đã biết, cận là $\frac{1}{I_{11}} = \frac12$. Ma trận nghịch đảo là $\begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$, nên với $\theta_2$ chưa biết, cận là $1$. Quả vậy, $I_{11 \cdot 2} = 2 - 1 = 1$.
2. Ở đây $\dot\psi = (1, -1)$, và cận là $1 + 2 + 2 = 5$.
3. Thống kê $cX$ có trung bình $\psi(\theta) = c\theta$, nên nó không phải là một ước lượng không chệch của $\theta$. Cận cho nó là $c \cdot 1 \cdot c = c^2$, và đó chính là phương sai của nó.
:::

::: answer chk:unbi-hcr
1. Ở đây $L = e^{h(X - \theta) - h^2/2}$. Trung bình của $L^2$ là $e^{2h^2 - h^2} = e^{h^2}$, nên $\chi^2 = e^{h^2} - 1$. Cận là $\frac{h^2}{e^{h^2} - 1}$. Nó nhỏ hơn $1$ với mọi $h \ne 0$ và tiến đến $1$ khi $h \to 0$. Vậy cận trên đúng là $1$, chính là cận Cramér-Rao.
2. Với $n = 1$, ta có $\frac{1}{1 - u} - 1 = \frac{u}{1 - u}$, và hàm đang xét là $u(1 - u)$. Cận là $\frac{\theta^2}{4}$, với $u = \frac12$. Ước lượng không chệch tốt nhất $2X$ có phương sai $\frac{\theta^2}{3}$.
3. Bây giờ $h$ là số nguyên. Hàm $\frac{h^2}{e^{h^2} - 1}$ giảm theo $\lvert h \rvert$, nên cận tốt nhất ở $h = \pm 1$. Nó là $\frac{1}{e - 1} = 0.582$.
:::

::: answer chk:unbi-van-trees
1. Khi không có dữ liệu, $T$ tốt nhất là một hằng số, và vế trái nhỏ nhất là phương sai của tiên nghiệm. Vậy $\operatorname{Var} \theta \ge \frac{1}{J(w)}$ với một biến $\theta$ có mật độ $w$.
2. Mật độ này không bằng $0$ tại các đầu mút. Vậy tích phân của đạo hàm trong @eq:unbi-parts để lại các số hạng tại $\pm m$.
3. Với thông tin $n$, cận là $\frac{1}{n + \pi^2/m^2}$. Nó ít nhất là $\frac{0.9}{n}$ khi và chỉ khi $\frac{\pi^2}{m^2} \le \frac n9$, tức là với $m \ge \frac{3\pi}{\sqrt n} = \frac{9.42}{\sqrt n}$.
:::

::: answer chk:unbi-u-statistics
1. Ta có $2 \sum_{i < j} X_i X_j = n^2 \bar X^2 - \sum_i X_i^2 = n(n - 1) \bar X^2 - (n - 1) S^2$. Vậy thống kê U này là $\bar X^2 - \frac{S^2}{n}$. Nó ước lượng $\mu^2$. Ở đây $h_1(x) = \mu x$ và $\zeta_1 = \mu^2 \sigma^2$. Nếu phân phối không phải là một khối lượng điểm, thì số này bằng $0$ khi và chỉ khi $\mu = 0$.
2. Hạch $h(x) = \mathbf{1}\{x \le t\}$ với $r = 1$ cho tỉ lệ các giá trị không vượt quá $t$. Phương sai của nó là $\frac{\zeta_1}{n} = \frac{F(t)(1 - F(t))}{n}$.
3. Các giá trị tuyệt đối $1, 2, 4$ có hạng $1, 2, 3$, và các giá trị dương có hạng $2$ và $3$. Vậy $W^+ = 5$. Các cặp $i \le j$ có tổng dương là $(2, 2)$, $(4, 4)$, $(-1, 2)$, $(-1, 4)$ và $(2, 4)$, cũng là năm cặp.
:::

::: answer chk:unbi-random-effects
1. Trung bình của hai lô là $2$ và $6$, và trung bình của mọi giá trị là $4$. Vậy $M_B = S_B = 2 \cdot (4 + 4) = 16$, $S_W = 2 + 8 = 10$ và $M_W = 5$. Các ước lượng là $\hat\sigma^2 = 5$ và $\hat\sigma_A^2 = \frac{16 - 5}{2} = 5.5$.
2. Phương sai của $\bar X$ là $\frac{\tau^2}{30}$, và $M_B$ ước lượng $\tau^2$. Vậy độ lệch chuẩn khoảng $\sqrt{11271.5/30} = 19.4$. Ba mươi giá trị độc lập có phương sai $M_W$ sẽ cho $\sqrt{2451.25/30} = 9.0$. Các giá trị của cùng một lô không độc lập.
3. Khoảng $\frac12$. Cả hai bình phương trung bình có trung bình $\sigma^2$, và với $k$ lớn, phân phối của $M_B - M_W$ gần chuẩn với trung bình $0$.
:::

::: answer chk:unbi-computing
1. Cho $f(t) = a + bt + ct^2$. Khi đó $\frac{f(t + \varepsilon) - f(t - \varepsilon)}{2\varepsilon} = b + 2ct = f'(t)$. Đây là trường hợp của $N(\theta, 1)$, trong đó lôgarit của mật độ là $-\frac12 (x - \theta)^2$ cộng với một hằng số.
2. Hàm điểm theo $b$ mất số hạng $-\frac ab$, nên trung bình của nó là $\frac{ab}{b^2} = 2$ chứ không phải $0$. Hàm điểm theo $a$ mất số hạng $-\ln b$, số hạng này bằng $0$ với $b = 1$, nên trung bình của nó vẫn là $0$. Chương trình báo khoảng $(0, 2)$ và một $z$ lớn.
3. Ở đây $\bar X^2 = 4$, và các giá trị khi bỏ một trong hai số là $9$ và $1$. Vậy $\hat\psi_J = 2 \cdot 4 - \frac12 (9 + 1) = 3 = X_1 X_2$. Đó là thống kê U với hạch $xy$.
:::

## Bài tập

::: solution exr:unbi-poisson-square
Tổng $S$ là đủ và đầy đủ, có phân phối Poisson với trung bình $n\lambda$. Vậy $E_\lambda S(S - 1) = \sum_{s \ge 2} e^{-n\lambda} \frac{(n\lambda)^s}{(s - 2)!} = n^2 \lambda^2$. Ước lượng không chệch tốt nhất là $\frac{S(S - 1)}{n^2}$. Mọi mômen của $S$ đều hữu hạn.
:::

::: solution exr:unbi-exponential-information
Hàm điểm của một giá trị theo $\beta$ là $-\frac1\beta + \frac{x}{\beta^2}$, với phương sai $\frac{\beta^2}{\beta^4} = \frac{1}{\beta^2}$. Vậy thông tin về $\beta$ là $\frac{n}{\beta^2}$. Với $\beta = \frac1\rho$ và $\frac{d\beta}{d\rho} = -\frac{1}{\rho^2}$, thông tin về cường độ $\rho$ là $n \rho^2 \cdot \frac{1}{\rho^4} = \frac{n}{\rho^2}$.

Trung bình $\bar X$ không chệch cho $\beta$ với phương sai $\frac{\beta^2}{n}$, nên nó đạt cận.

Một ước lượng $T$ của $\rho$ đạt cận tại mỗi $\rho$ thỏa mãn $T = \rho + \frac{\rho^2}{n} ( \frac n\rho - n \bar X ) = 2\rho - \rho^2 \bar X$ hầu chắc chắn, theo @thm:unbi-cramer-rao. (Phương sai của nó là $\frac{\rho^2}{n}$, nên $E_\rho T^2$ bị chặn ở gần mỗi $\rho$.) Với hai cường độ khác nhau, ta được hai hàm khác nhau của $\bar X$, và chúng sẽ phải bằng nhau hầu chắc chắn. Khi đó $\bar X$ sẽ là hằng. Vậy không ước lượng không chệch nào của cường độ đạt cận tại mỗi $\rho$.
:::

::: solution exr:unbi-normal-information
Đặt $Z = \frac{X - \mu}{\sigma}$. Các hàm điểm theo $\mu$ và $\sigma$ là $\frac Z\sigma$ và $\frac{Z^2 - 1}{\sigma}$. Vì $E Z^2 = 1$, $E(Z^3 - Z) = 0$ và $E(Z^2 - 1)^2 = 3 - 2 + 1 = 2$, ma trận là $\operatorname{diag}(\frac{1}{\sigma^2}, \frac{2}{\sigma^2})$.

Với $v = \sigma^2$, ta có $\frac{d\sigma}{dv} = \frac{1}{2\sigma}$. Theo @eq:unbi-reparametrize, ma trận theo $(\mu, \sigma^2)$ là $\operatorname{diag}(\frac{1}{\sigma^2}, \frac{1}{2\sigma^4})$. Vậy cận cho $\sigma^2$ từ $n$ giá trị là $\frac{2\sigma^4}{n}$.

Theo @eq:unbi-variance-of-variance, phương sai của $S^2$ là $\frac{2\sigma^4}{n - 1}$. Nó không đạt cận với bất kỳ $n$ nào. Tuy vậy $S^2$ vẫn là ước lượng không chệch tốt nhất, vì $(\bar X, S^2)$ là đủ và đầy đủ.
:::

::: solution exr:unbi-root
Theo @ex:unbi-bernoulli, trung bình của mọi thống kê là một đa thức $g(p)$. Đạo hàm của một đa thức bị chặn trên $(0, 1)$. Đạo hàm $\frac{1}{2\sqrt p}$ của $\sqrt p$ thì không. Vậy $\sqrt p$ không phải là một hàm như vậy.
:::

::: solution exr:unbi-exponential-of-mean
Trung bình $\bar X$ là đủ và đầy đủ, với phân phối $N(\theta, \frac1n)$. Vì $E_\theta e^{t \bar X} = e^{t\theta + t^2/(2n)}$, ước lượng không chệch tốt nhất là $\delta = e^{\bar X - 1/(2n)}$. Mômen cấp hai của nó là $e^{-1/n} e^{2\theta + 2/n} = e^{2\theta + 1/n}$. Vậy phương sai của nó là $e^{2\theta}(e^{1/n} - 1)$.

Thông tin là $n$, và đạo hàm của $e^\theta$ là $e^\theta$. Vậy cận Cramér-Rao là $\frac1n e^{2\theta}$. Nó nhỏ hơn, vì $e^x - 1 > x$ với $x > 0$.

Lấy $\theta' = \theta + h$ trong @thm:unbi-hcr. Khi đó $L = e^{nh(\bar X - \theta) - nh^2/2}$ và $\chi^2 = e^{nh^2} - 1$. Với $h = \frac1n$, cận là $\frac{e^{2\theta}(e^{1/n} - 1)^2}{e^{1/n} - 1}$. Đó đúng là phương sai của $\delta$. Lý do là $L$ là một bội của $e^{\bar X}$ với $h$ này.
:::

::: solution exr:unbi-groups
Đặt $q = 1 - p$. Theo câu hỏi thứ nhất của @chk:unbi-information, số món bị lỗi có thông tin $\frac{10}{pq}$. Phép thử dương tính với xác suất $g(p) = 1 - q^{10}$. Đó là một lần tung với xác suất $g(p)$, nên theo @eq:unbi-reparametrize thông tin của nó là
$$ \frac{g'(p)^2}{g(p)(1 - g(p))} = \frac{(10 q^9)^2}{(1 - q^{10}) \, q^{10}} = \frac{100 q^8}{1 - q^{10}} . $$
Tỉ lệ là $\frac{10 p q^9}{1 - q^{10}}$. Với $p = 0.01$, nó là $0.955$, và với $p = 0.2$, nó là $0.301$. Nếu lỗi hiếm gặp, một phép thử cho cả nhóm cho gần như nhiều thông tin bằng mười phép thử riêng lẻ.
:::

::: solution exr:unbi-product
Ma trận thông tin cho $(\alpha, \beta)$ là ma trận đơn vị, và $\psi = \alpha\beta$ có $\dot\psi = (\beta, \alpha)$. Vậy cận là $\alpha^2 + \beta^2$.

Tích $XY$ không chệch. Cặp $(X, Y)$ là đủ và đầy đủ theo @thm:smod-full-rank-complete, nên $XY$ là ước lượng không chệch tốt nhất. Phương sai của nó là $(\alpha^2 + 1)(\beta^2 + 1) - \alpha^2 \beta^2 = \alpha^2 + \beta^2 + 1$.
:::

::: solution exr:unbi-equality-family
Đặt $\psi(\theta) = E_\theta T$. Theo @thm:unbi-cramer-rao, $\psi$ khả vi liên tục, và với mỗi $\theta$
$$ T = \psi(\theta) + \frac{\dot\psi(\theta)}{I(\theta)} \, s_\theta \quad P_\theta\text{-hầu chắc chắn}. $$
Nếu $\dot\psi(\theta) = 0$ với một $\theta$, thì $T$ là hằng $P_\theta$-hầu chắc chắn. Các tập không đáng kể là như nhau với mọi tham số, nên trường hợp này bị loại. Do đó $s_\theta = c(\theta)(T - \psi(\theta))$ hầu chắc chắn, với hàm liên tục $c = I/\dot\psi$.

Tập ngoại lệ phụ thuộc vào $\theta$. Lấy hợp $N$ của các tập này với $\theta \in \Theta$ hữu tỉ. Đó là một tập không đáng kể với mọi $P_\theta$, nên $N \cap \mathcal{X}_0$ là một tập $\mu$-không đáng kể. Với $x \in \mathcal{X}_0 \setminus N$, cả hai vế liên tục theo $\theta$ và bằng nhau với $\theta$ hữu tỉ. Vậy chúng bằng nhau với mọi $\theta$. Lấy tích phân từ $\theta_0$ đến $\theta$:
$$ \begin{aligned} \ln p_\theta(x) - \ln p_{\theta_0}(x) &= a(\theta) T(x) - b(\theta) , \\ a(\theta) &= \int_{\theta_0}^\theta c(t) \, dt , \quad b(\theta) = \int_{\theta_0}^\theta c(t) \psi(t) \, dt . \end{aligned} $$
Với $x \notin \mathcal{X}_0$, cả hai mật độ bằng $0$.
:::

::: solution exr:unbi-location
Điều kiện 1 đúng với $\mathcal{X}_0 = \mathbb{R}$, và điều kiện 2 đúng vì $f$ khả vi liên tục. Hàm điểm là $s_\theta(x) = -\frac{f'(x - \theta)}{f(x - \theta)}$. Vậy
$$ I(\theta) = \int \frac{f'(x - \theta)^2}{f(x - \theta)} \, dx = J , $$
và số này hữu hạn và là hằng, do đó liên tục. Đó là điều kiện 3.

Với phân phối logistic, $f = F' = F(1 - F)$ và $f' = f \, (1 - 2F)$. Vậy $J$ là trung bình của $(1 - 2F(X))^2$. Biến $F(X)$ có phân phối đều trên $(0, 1)$, và $J = \int_0^1 (1 - 2u)^2 \, du = \frac13$.
:::

::: solution exr:unbi-gini
Viết $x = \frac12 + t$. Khi đó $h_1(x) = \int_0^1 \lvert x - y \rvert \, dy = \frac{x^2 + (1 - x)^2}{2} = \frac14 + t^2$. Với phân phối đều, $E t^2 = \frac{1}{12}$ và $E t^4 = \frac{1}{80}$. Vậy thống kê này ước lượng $\frac14 + \frac{1}{12} = \frac13$, và $\zeta_1 = \frac{1}{80} - \frac{1}{144} = \frac{1}{180}$.

Ta cũng có $E(X_1 - X_2)^2 = 2 \cdot \frac{1}{12} = \frac16$, nên $\zeta_2 = \frac16 - \frac19 = \frac{1}{18}$. Theo @eq:unbi-u-variance,
$$ \operatorname{Var} U_n = \frac{2}{n(n - 1)} \Big( \frac{2(n - 2)}{180} + \frac{1}{18} \Big) = \frac{n + 3}{45 \, n (n - 1)} . $$
:::

::: solution exr:unbi-same-information
*Phần 1.* Cố định $\theta_0$. Theo phần 3 của @thm:unbi-information-loss, $s_\theta = v_\theta(T)$ $P_\theta$-hầu chắc chắn, với mỗi $\theta$. Tập ngoại lệ là một tập không đáng kể với mọi phân phối của mô hình.

Cho $\theta \in \Theta$. Tập $\Theta$ mở và liên thông, nên có một đường $\gamma \colon [0, 1] \to \Theta$ gồm hữu hạn đoạn thẳng từ $\theta_0$ đến $\theta$. Với $x \in \mathcal{X}_0$, hàm $t \mapsto \ln p_{\gamma(t)}(x)$ liên tục, và nó có đạo hàm liên tục trên mỗi đoạn thẳng. Do đó
$$ \ln p_\theta(x) - \ln p_{\theta_0}(x) = \int_0^1 \dot\gamma(t)^{\mathsf T} s_{\gamma(t)}(x) \, dt = \lim_{N \to \infty} \frac1N \sum_{j=1}^N \dot\gamma(\tfrac jN)^{\mathsf T} s_{\gamma(j/N)}(x) . $$
Tại hữu hạn đỉnh của đường này, lấy $\dot\gamma = 0$. Các điểm $\frac jN$ tạo thành một tập đếm được. Vậy bên ngoài một tập không đáng kể, ta có thể thay mỗi $s_{\gamma(j/N)}(x)$ bằng $v_{\gamma(j/N)}(T(x))$. Khi đó các tổng là các hàm đo được của $T(x)$. Gọi $G_\theta(T(x))$ là giới hạn của chúng ở nơi giới hạn tồn tại, và đặt nó bằng $0$ ở những chỗ khác. Khi đó $p_\theta(x) = e^{G_\theta(T(x))} p_{\theta_0}(x)$ với $\mu$-hầu mọi $x$. Theo @thm:smod-factorization, $T$ là đủ.

*Phần 2.* Cho $X = (Y, Z)$ với $Y$ và $Z$ độc lập trong $\{0, 1\}$. Cho $P_\theta(Y = 1) = \frac{1 + \theta}{4}$. Cho $P_\theta(Z = 1)$ là $\frac14$ với $\theta < 1$ và $\frac34$ với $\theta > 2$. Cả bốn xác suất đều dương và có đạo hàm liên tục trên $\Theta$, nên các điều kiện thông tin được thỏa mãn. Xác suất của $Z$ không đổi ở gần mỗi $\theta$, nên hàm điểm chỉ phụ thuộc vào $Y$. Với $T = Y$, ta được $I_T = I$. Nhưng phân phối của $Z$ khi biết $Y$ không giống nhau trên hai khoảng, nên $T$ không đủ.
:::

::: solution exr:unbi-van-trees-vector
*Ma trận $M$.* Cho $v \ne 0$ và $v^{\mathsf T} M v = 0$. Cả hai phần của $M$ nửa xác định dương, nên $\int (v^{\mathsf T} \nabla u)^2 \, d\theta = 0$. Vì $\nabla u$ liên tục, $u$ không đổi trên mỗi đường thẳng có hướng $v$. Nó bằng $0$ ở xa trên đường thẳng đó, nên $u = 0$. Điều này mâu thuẫn với $\int u^2 \, d\theta = 1$. Vậy $M$ xác định dương.

*Đồng nhất thức.* Giả sử vế trái hữu hạn. Ở nơi $u = 0$, hàm $u \ge 0$ đạt giá trị nhỏ nhất, nên $\nabla u = 0$ ở đó. Đặt $D_\theta(x) = s_\theta(x) + \frac{2 \nabla u(\theta)}{u(\theta)}$, trong đó thương là $0$ nếu $u(\theta) = 0$. Khi đó $\nabla_\theta (p_\theta(x) w(\theta)) = D_\theta(x) \, p_\theta(x) \, w(\theta)$ với $x \in \mathcal{X}_0$. Hàm $(T(x) - \psi(\theta)) \, p_\theta(x) \, w(\theta)$ khả vi liên tục theo $\theta$ và bằng $0$ bên ngoài một tập con compact của $\Theta$. Vậy tích phân của mỗi đạo hàm riêng trên $\mathbb{R}^k$ bằng $0$: lấy tích phân theo tọa độ đó trước. Do đó
$$ \int (T(x) - \psi(\theta)) \, D_\theta(x) \, p_\theta(x) \, w(\theta) \, d\theta = \int \nabla\psi(\theta) \, p_\theta(x) \, w(\theta) \, d\theta . $$

*Bất đẳng thức.* Gọi $Q$ là phân phối của $(\theta, X)$ với mật độ $p_\theta(x) w(\theta)$. Vì $E_\theta s_\theta = 0$, các số hạng hỗn hợp triệt tiêu và
$$ \int D D^{\mathsf T} \, dQ = \int I w \, d\theta + 4 \int \nabla u \, \nabla u^{\mathsf T} \, d\theta = M . $$
Vậy $(T - \psi) D$ khả tích dưới $Q$. Gradient của $\psi$ bị chặn ở nơi $w > 0$. Theo @thm:fub-fubini, tích phân của đồng nhất thức theo $x$ cho $\int (T - \psi) D \, dQ = a$. Với $c = M^{-1} a$, bất đẳng thức Cauchy-Schwarz cho
$$ \begin{aligned} (a^{\mathsf T} M^{-1} a)^2 &= \Big( \int (T - \psi) \, c^{\mathsf T} D \, dQ \Big)^2 \\ &\le \int (T - \psi)^2 \, dQ \cdot c^{\mathsf T} M c = \int (T - \psi)^2 \, dQ \cdot a^{\mathsf T} M^{-1} a . \end{aligned} $$
Với $a \ne 0$, chia cho $a^{\mathsf T} M^{-1} a > 0$. Với $a = 0$, không có gì phải chứng minh.
:::

::: solution exr:unbi-hcr-constant
Đặt $x = nu$. Khi đó $n^2 B_n$ là cận trên đúng theo $0 < x < n$ của $\frac{x^2}{(1 - x/n)^{-n} - 1}$. Đặt $g(x) = \frac{x^2}{e^x - 1}$.

*Cận trên.* Từ $-\ln(1 - t) \ge t$, ta được $(1 - \frac xn)^{-n} \ge e^x$. Vậy $n^2 B_n \le \sup_{x > 0} g(x)$ với mọi $n$.

*Cận dưới.* Với một $x > 0$ cố định và $n > x$, ta có $n^2 B_n \ge \frac{x^2}{(1 - x/n)^{-n} - 1} \to g(x)$. Vậy giới hạn dưới của $n^2 B_n$ ít nhất là $\sup g$. Kết hợp lại, $n^2 B_n \to \sup_{x > 0} g(x)$.

*Giá trị lớn nhất.* Hàm $g$ dương và tiến đến $0$ khi $x \to 0$ và khi $x \to \infty$. Vậy nó có giá trị lớn nhất, và tại đó $g'(x) = 0$. Điều này nghĩa là $2x(e^x - 1) = x^2 e^x$, hay $x = 2(1 - e^{-x})$. Hàm $x - 2(1 - e^{-x})$ bằng $0$ tại $0$, có độ dốc $-1$ tại đó, lồi ngặt và tiến ra vô cùng. Vậy nó có đúng một không điểm dương, $x = 1.5936$, và $g(1.5936) = 0.6476$. Khoảng cách tốt nhất là $u \approx \frac{1.59}{n}$.
:::

::: solution exr:unbi-negative-chance
Các lệnh `NegativeChance(6, 5, ratio)` và `NegativeChance(15, 2, ratio)` cho

| tỉ số $\sigma_A^2/\sigma^2$ | $0$ | $0.1$ | $0.2$ | $0.5$ | $1$ | $2$ |
| --- | --- | --- | --- | --- | --- | --- |
| sáu lô, mỗi lô năm giá trị | $0.561$ | $0.348$ | $0.227$ | $0.084$ | $0.028$ | $0.007$ |
| mười lăm lô, mỗi lô hai giá trị | $0.502$ | $0.369$ | $0.267$ | $0.102$ | $0.023$ | $0.002$ |

Với sáu lô, xác suất nhỏ hơn $0.05$ khi tỉ số lớn hơn khoảng $0.71$, và với mười lăm lô khi tỉ số lớn hơn khoảng $0.73$. Với các tỉ số $0.1$, $0.2$ và $0.5$, sáu lô năm giá trị có xác suất nhỏ hơn, còn với các tỉ số $1$ và $2$ là mười lăm lô hai giá trị.
:::

::: solution exr:unbi-lean
Theo định lý Pythagoras, $\lVert d + u \rVert^2 = \lVert d \rVert^2 + \lVert u \rVert^2$.

```lean
example {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H] (Z : Submodule ℝ H)
    (d : H) (hd : ∀ u ∈ Z, inner ℝ d u = 0) (u : H) (hu : u ∈ Z) :
    ‖d‖ ≤ ‖d + u‖ := by
  have h : ‖d + u‖ ^ 2 = ‖d‖ ^ 2 + ‖u‖ ^ 2 := by
    rw [norm_add_sq_real, hd u hu]
    ring
  have h' : ‖d‖ ^ 2 ≤ ‖d + u‖ ^ 2 := by
    rw [h]
    exact le_add_of_nonneg_right (sq_nonneg ‖u‖)
  exact (sq_le_sq₀ (norm_nonneg d) (norm_nonneg (d + u))).mp h'
```
:::
