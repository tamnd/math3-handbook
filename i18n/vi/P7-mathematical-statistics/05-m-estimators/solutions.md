---
title: "Lời giải"
source: content/P7-mathematical-statistics/05-m-estimators/solutions.md
source_hash: "10cfc507"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mzes-opening
1. Tổng giảm $396$, nên trung bình giảm $6$, xuống còn $20.21$. Trung vị vẫn là $27$. Ước lượng thứ ba bỏ giá trị này, nên vẫn là $27.75$.
2. Có $28$ giá trị nhỏ hơn $27$, $6$ giá trị bằng $27$ và $32$ giá trị lớn hơn. Tổng là $32 - 28 = 4$.
3. Ta có $10.75/\sqrt{66} = 1.32$ và $5.08/\sqrt{64} = 0.64$, làm tròn đến hai chữ số thập phân.
:::

::: answer chk:mzes-definition
1. Lấy $\psi_\theta(x) = \big( x - \mu, \, (x - \mu)^2 - v \big)$. Không điểm của trung bình trên dữ liệu là cặp $\big( \bar X, \, \frac1n \sum_i (x_i - \bar X)^2 \big)$.
2. Tại $\theta = 27$, sáu giá trị $27$ có dấu $0$, và tổng các dấu là $32 - 28 = 4$. Với $\theta$ nhỏ hơn $27$ một chút, tổng là $38 - 28 = 10$, còn với $\theta$ lớn hơn $27$ một chút, tổng là $32 - 34 = -2$. Vậy tổng đổi dấu tại $27$ và luôn khác $0$ ở gần $27$.
3. Đích là không điểm duy nhất của $\tau - F(\theta)$, tức là phân vị mức $\tau$ của $P$, bằng $F^{-1}(\tau)$.
:::

::: answer chk:mzes-consistency
1. “Không”. Ta có $M(\theta) \to 0 = M(0)$ khi $\theta \to \infty$, nên cận trên đúng trên miền $\lvert \theta \rvert \ge \varepsilon$ là $M(0)$.
2. Tính compact của $\Theta$ không đúng. Các điều kiện khác đều đúng.
3. Với tiêu chuẩn $m_\theta = -\lvert x - \theta \rvert$, kỳ vọng $P m_\theta = -\frac12 (\lvert \theta \rvert + \lvert 1 - \theta \rvert)$ đạt giá trị lớn nhất trên cả khoảng $\Theta_0 = [0, 1]$. Vậy định lý nói rằng khoảng cách từ trung vị mẫu đến $[0, 1]$ tiến tới $0$. Trung vị không nhất thiết hội tụ về một điểm.
:::

::: answer chk:mzes-normality
1. Ở đây $V = 2$ và $S = 4 \sigma^2$, nên phương sai là $4 \sigma^2 / 4 = \sigma^2$. Thừa số này không làm thay đổi các không điểm, và nó triệt tiêu trong $V^{-1} S V^{-\mathsf T}$.
2. Ở bước $P W = -\frac14 P W^2$. Bước này cần $\int_{\mathcal{X}_0} p_t \, d\mu = 1$. Trong @pit:mzes-support, tích phân này là $1 - \theta^2$.
3. Phương sai của phân phối giới hạn là $2$, nên sai số chuẩn là $\sqrt{2/200} = 0.1$.
:::

::: answer chk:mzes-misspecified
1. Hàm điểm là $x - \theta$, nên $V = 1$ và $S = 4$. Phương sai sandwich là $4$, đúng bằng phương sai của $\sqrt n \, (\bar X - \mu)$.
2. Trong giới hạn, cả hai sai số chuẩn đều đúng, vì khi đó $V = S$.
3. Các nhóm là các quan sát độc lập, nên $n = 3$. Luật số lớn cho $\hat S$ và định lý giới hạn trung tâm cần nhiều nhóm.
:::

::: answer chk:mzes-one-step
1. Ta có $\tilde V_n = 1$ và $P_n \psi_{\tilde\theta_n} = \bar X - \tilde\theta_n$, nên $\hat\theta_n = \bar X$.
2. Đó là số hạng thứ nhất. Sau khi nhân với $\sqrt n$, số hạng này bằng $o_P(1)$ nhân với một thừa số cấp $n^{1/2 - 1/3} = n^{1/6}$, và thừa số này tăng.
3. Trung vị cần $1000 / 0.811$, khoảng $1234$ dữ liệu.
:::

::: answer chk:mzes-least-absolute
1. Mật độ đều bằng $1$ tại trung vị $\frac12$, nên phương sai là $\frac14$. Mật độ kia bằng $\frac12$ tại trung vị $0$, nên phương sai là $1$.
2. Với $0 < \theta_0 < 1$, hàm $\lambda$ bằng $0$ ở gần $s = 0$. Vậy đạo hàm của nó bằng $0$ chứ không âm hẳn. Với $\theta_0 = 0$ hoặc $1$, hàm $\lambda$ có bước nhảy tại $s = 0$ và không có đạo hàm.
3. Cả hai điều kiện về các $z_i$ đều không đúng. Các trung bình $\frac1n \sum_{i \le n} 4^i$ tiến ra $\infty$, và $2^n / \sqrt n$ cũng vậy.
:::

::: answer chk:mzes-robustness
1. Với các $n$ chẵn. Khi $n$ lẻ, điểm sụp đổ là $\frac{n + 1}{2n} > \frac12$.
2. Ở đây $g = \lfloor 6.6 \rfloor = 6$. Trung bình cắt tỉa chịu được $6$ giá trị sai nhưng không chịu được $7$.
3. Nếu thêm một giá trị nữa trở thành $0$ thì hơn một nửa dữ liệu bằng nhau. Khi đó trung vị và MAD bằng $0$, và ta không thể chia cho ước lượng này của tham số tỉ lệ.
:::

::: answer chk:mzes-huber
1. Khi $\varepsilon \to 0$, ta có $k \to \infty$, và $\psi_k(y) = y$ trên một tập lớn dần thành cả đường thẳng. Tại mỗi điểm, $\psi_k / k \to 0$. Ước lượng trở thành trung bình. Khi $\varepsilon \to 1$, ta có $k \to 0$ và $\psi_k / k \to \operatorname{sgn}$. Ước lượng trở thành trung vị.
2. Vì $F_0 = (1 - \varepsilon) \Phi + \varepsilon G$, và phần $\varepsilon G$ không thể âm.
3. Vì $G([-k, k]) = 0$, chi phí của $\psi_k$ là chi phí lớn nhất, bằng $1.490$. Với trung bình, phương sai là $0.9 + 0.1 \cdot 100^2 = 1000.9$.
:::

::: answer chk:mzes-heavy-tails
1. Các khối $(1, 3)$, $(10, 20)$ và $(5, 7)$ có các trung bình $2$, $15$ và $6$. Trung vị là $6$.
2. Ta cần $e^{-K/8} \le 0.01$, nên $K \ge 8 \ln 100 = 36.8$. Ước số nhỏ nhất như vậy của $1008$ là $42$, với các khối có cỡ $24$. Cận là $2 \sigma \sqrt{42/1008} = 0.408 \sigma$.
3. Trong dữ liệu đã sắp xếp, các giá trị của một khối nằm cạnh nhau. Khi đó trung bình của khối ở giữa gần trung vị của phân phối chứ không gần $\mu$. Chứng minh không dùng được nữa, vì các giá trị trong một khối không còn có phân phối của dữ liệu.
:::

::: answer chk:mzes-computing
1. Mọi trọng số đều là $1$, nên thuật toán trả về trung bình.
2. Khoảng này là $(21.40, 33.36)$. Có $8$ giá trị ở phía dưới: $-44, -2, 16, 16, 19, 20, 21, 21$. Có $8$ giá trị ở phía trên: $34, 36, 36, 36, 36, 37, 39, 40$.
3. Mệnh đề so sánh các giá trị của một hàm $L$ chung, và $L$ phụ thuộc vào ngưỡng. Nếu mỗi vòng dùng một tham số tỉ lệ mới thì mỗi lần $L$ là một hàm khác, và các giá trị của nó có thể tăng.
:::

## Bài tập

::: solution exr:mzes-three-zeros
Trung bình là $\frac{30}{5} = 6$, trung vị là $4$, và trung bình cắt tỉa là $\frac{2 + 4 + 5}{3} = 3.67$.

- Trung bình: mọi $w_i = 1$ và $\psi(u) = u$.
- Trung vị: mọi $w_i = 1$ và $\psi(u) = \operatorname{sgn}(u)$. Tại $\theta = 4$, tổng là $-2 + 0 + 2 = 0$.
- Trung bình cắt tỉa: $\psi(u) = u$, với $w_i = 0$ cho các giá trị $1$ và $18$, và $w_i = 1$ cho các giá trị khác.

Chỉ các trọng số của trung bình cắt tỉa phụ thuộc vào dữ liệu, vì thứ tự của dữ liệu quyết định những giá trị nào bị cắt bỏ. Nếu $18$ trở thành $180$ thì trung bình trở thành $\frac{192}{5} = 38.4$. Trung vị và trung bình cắt tỉa không thay đổi.
:::

::: solution exr:mzes-variance-influence
Một biến có phân phối $(1 - t) P + t \delta_x$ có kỳ vọng $\mu + t (x - \mu)$. Phương sai của biến này là kỳ vọng của bình phương trừ đi bình phương của kỳ vọng. Sau một phép tịnh tiến để có $\mu = 0$, phương sai là
$$ (1 - t) \sigma^2 + t x^2 - t^2 x^2 = (1 - t) \sigma^2 + t (1 - t) x^2 . $$
Trong trường hợp tổng quát, ta thay $x$ bằng $x - \mu$. Đạo hàm tại $t = 0$ là
$$ \operatorname{IF}(x) = (x - \mu)^2 - \sigma^2 . $$
Hàm này không bị chặn, nên độ nhạy với sai số thô là $\infty$.
:::

::: solution exr:mzes-gamma-shape
Nếu nhân dữ liệu với một hằng số $c > 0$ thì $\hat\mu_n$ được nhân với $c$, còn $\hat a_n = \hat\mu_n^2 / \hat v_n$ không thay đổi, trong đó $\hat v_n$ là phương sai của mẫu. Vậy ta có thể lấy $\mu = a$. Các ước lượng $\hat\mu_n$ và $\hat a_n$ là vững theo luật số lớn, và $\psi$ là một đa thức, nên các điều kiện cổ điển đúng.

Các đạo hàm của $\psi$ theo $\mu$ và $a$ là các hàng $(-1, 0)$ và $\big( -2a(x - \mu) - 2\mu, \, (x - \mu)^2 \big)$. Khi $\mu = a$, phương sai là $a$, nên
$$ V = \begin{pmatrix} 1 & 0 \\ 2a & -a \end{pmatrix} , \qquad V^{-1} = \begin{pmatrix} 1 & 0 \\ 2 & -\frac1a \end{pmatrix} . $$
Với $u = x - a$, phần tử thứ hai của $V^{-1} \psi$ là
$$ 2u - \tfrac1a (a u^2 - a^2) = 2u - (u^2 - a) . $$
Theo @eq:mzes-linear, phương sai của phân phối giới hạn của $\hat a_n$ là phương sai của biến này. Phương sai đó là
$$ 4 E u^2 - 4 E u^3 + E u^4 - a^2 = 4a - 8a + 3a^2 + 6a - a^2 = 2a(a + 1) . $$
:::

::: solution exr:mzes-runaway
Ta có $P m_\theta = -\frac{\theta}{1 + \theta^2}$. Hàm này bằng $0$ tại $\theta = 0$ và âm ở những nơi khác, nên $0$ là điểm duy nhất đạt giá trị lớn nhất. Giá trị tuyệt đối của hiệu $P_n m_\theta - P m_\theta = \bar X \frac{\theta}{1 + \theta}$ có cận trên đúng $\lvert \bar X \rvert$, và số này tiến tới $0$. Cực đại này không tách biệt, vì $P m_\theta \to 0$ khi $\theta \to \infty$.

*Cho $\bar X > 0$.* Khi $\theta \to \infty$, hàm $P_n m_\theta$ tiến tới $\bar X$, nên cận trên đúng của nó ít nhất là $\bar X$. Ngoài ra $P_n m_\theta \le \bar X \frac{\theta}{1 + \theta}$. Điều kiện về $\hat\theta_n$ cho $\bar X \frac{\hat\theta_n}{1 + \hat\theta_n} \ge \bar X (1 - \frac1n)$. Vậy $\frac{1}{1 + \hat\theta_n} \le \frac1n$, tức là $\hat\theta_n \ge n - 1$.

*Cho $\bar X \le 0$.* Giá trị tại $\theta = 0$ là $0$, nên điều kiện trên cho
$$ - \frac{\hat\theta_n}{1 + \hat\theta_n^2} - \lvert \bar X \rvert \frac{\hat\theta_n}{1 + \hat\theta_n} \ge - \frac1n \lvert \bar X \rvert . $$
Với $\bar X = 0$, điều này có nghĩa là $\hat\theta_n = 0$. Với $\bar X < 0$, ta được $\frac{\hat\theta_n}{1 + \hat\theta_n} \le \frac1n$, nên $\hat\theta_n \le \frac{1}{n - 1} < n - 1$ khi $n \ge 3$.

Vậy với $n \ge 3$, biến cố $\hat\theta_n \ge n - 1$ chính là biến cố $\bar X > 0$. Do tính đối xứng, xác suất của biến cố này là $\frac12 (1 - P(\bar X = 0))$. Theo định lý giới hạn trung tâm, $P(\bar X = 0) \to 0$, nên xác suất cần tìm tiến tới $\frac12$.
:::

::: solution exr:mzes-mean-variance
Lấy $\psi_\theta(x) = \big( x - \mu, \, (x - \mu)^2 - v \big)$ với $\theta = (\mu, v)$. Ma trận $\dot\psi_\theta$ có các hàng $(-1, 0)$ và $(-2(x - \mu), -1)$. Với $\mu$ trong một tập bị chặn, chuẩn của ma trận này nhiều nhất là $c + 2 \lvert x \rvert$ với một hằng số $c$, nên điều kiện 2 đúng. Các điều kiện khác đúng vì mômen cấp bốn hữu hạn. Không điểm là cặp $(\bar X, \hat v_n)$ với $\hat v_n = \frac1n \sum_i (X_i - \bar X)^2$, và cặp này là vững theo luật số lớn.

Kỳ vọng của $\dot\psi$ tại đích là ma trận đơn vị với dấu trừ, nên $V = \mathbf{1}_2$. Với các mômen trung tâm $\mu_3$ và $\mu_4$,
$$ \sqrt n \, \big( \bar X - \mu, \, \hat v_n - \sigma^2 \big) \Rightarrow N(0, S) , \qquad S = \begin{pmatrix} \sigma^2 & \mu_3 \\ \mu_3 & \mu_4 - \sigma^4 \end{pmatrix} . $$
Với thừa số $\frac{1}{n - 1}$ thay cho $\frac1n$, phân phối giới hạn vẫn như vậy, vì hiệu là $O_P(\frac1n)$.

Trong mô hình chuẩn, thông tin về $(\mu, v)$ là ma trận đường chéo với các phần tử $\frac{1}{\sigma^2}$ và $\frac{1}{2 \sigma^4}$. Vậy mô hình này cho các phương sai $\sigma^2$ và $2 \sigma^4$ và hiệp phương sai $0$. Hai phân phối trùng nhau khi và chỉ khi $\mu_3 = 0$ và $\mu_4 = 3 \sigma^4$. Nếu $\mu_4$ lớn hơn thì sai số chuẩn của phương sai theo mô hình chuẩn là quá nhỏ.
:::

::: solution exr:mzes-uniform
*Phần 1.* Với $x > 0$, đặt $m_\theta(x) = -\ln \theta$ nếu $\theta \ge x$, và $-\infty$ nếu $\theta < x$. Tập $\Theta = [a, b]$ compact. Xét theo $\theta$, hàm này liên tục trên $[x, \infty)$ và bằng $-\infty$ ở bên trái $x$, nên nó nửa liên tục trên. Hàm $m_\theta^r(x)$ không tăng theo $x$, nên nó đo được. Hàm này nhiều nhất là $-\ln a$, nên phần dương của nó có kỳ vọng hữu hạn. Dưới $P_{\theta_0}$, ta có
$$ P m_\theta = \begin{cases} -\ln \theta, & \theta \ge \theta_0 , \\ -\infty, & \theta < \theta_0 , \end{cases} $$
vì biến cố $X > \theta$ có xác suất dương nếu $\theta < \theta_0$. Vậy $\theta_0$ là điểm duy nhất đạt giá trị lớn nhất, và @thm:mzes-wald cho tính vững. Ước lượng là $\hat\theta_n = \max(a, X_{(n)})$ với giá trị lớn nhất $X_{(n)}$.

*Phần 2.* Với $x < \theta$, hàm điểm là $-\frac1\theta$. Kỳ vọng của nó tại $\theta_0$ là $-\frac{1}{\theta_0} \ne 0$, nên điều kiện 1 không đúng. Điều kiện 2 cũng không đúng: với $x < \theta_0$ ở gần $\theta_0$, mật độ xét như một hàm của $\theta$ có bước nhảy tại $\theta = x$, nên hàm điểm không có giá trị tại đó.

Với $t \ge 0$ và $n$ lớn,
$$ P \big( n (\theta_0 - X_{(n)}) > t \big) = \Big( 1 - \frac{t}{n \theta_0} \Big)^n \to e^{-t/\theta_0} . $$
Xác suất của biến cố $X_{(n)} < a$ tiến tới $0$. Vậy $n (\theta_0 - \hat\theta_n)$ hội tụ về phân phối mũ có kỳ vọng $\theta_0$. Tốc độ là $\frac1n$, và phân phối giới hạn không phải là phân phối chuẩn.
:::

::: solution exr:mzes-expectile
Đặt $\rho(u) = \lvert \tau - \mathbf{1}\{u < 0\} \rvert \, u^2$. Đạo hàm $\psi(u) = 2 \lvert \tau - \mathbf{1}\{u < 0\} \rvert \, u$ của hàm này liên tục và tăng ngặt, nên $\rho$ là hàm lồi. Hàm $\theta \mapsto E \, \psi(X - \theta)$ liên tục, giảm ngặt, và đi từ $\infty$ đến $-\infty$. Vậy hàm này có đúng một không điểm $e$. Đây là điểm thấp nhất duy nhất, và nó thỏa mãn
$$ \tau \, E (X - e)^+ = (1 - \tau) \, E (e - X)^+ . $$
Ta dùng phần 2 của @thm:mzes-convex-normal với $\theta_0 = e$. Các kỳ vọng của $\psi^2$ hữu hạn vì $X$ có phương sai hữu hạn. Phân phối không có khối lượng tại $e$, nên tại $0$, hàm $\lambda$ có đạo hàm $-2V$ với
$$ V = \tau P(X > e) + (1 - \tau) P(X < e) > 0 . $$
Hơn nữa, $E \, \psi(X - e)^2 = 4S$ với
$$ S = \tau^2 E \big( (X - e)^+ \big)^2 + (1 - \tau)^2 E \big( (e - X)^+ \big)^2 . $$
Các thừa số $2$ triệt tiêu nhau, và phân phối giới hạn là $\sqrt n \, (\hat e_n - e) \Rightarrow N(0, S/V^2)$. Với $\tau = \frac12$, đây là định lý giới hạn trung tâm cho trung bình.

Với $N(0, 1)$, ta có $E (X - e)^+ = \varphi_0(e) - e \Phi(-e)$ và $E (e - X)^+ = \varphi_0(e) + e \Phi(e)$. Với $\tau = 0.9$, phương pháp chia đôi cho $e = 0.8616$. Dùng $E ((X - e)^+)^2 = (1 + e^2) \Phi(-e) - e \varphi_0(e)$, ta được $V = 0.2556$ và $S = 0.0988$, nên phương sai là $1.512$.
:::

::: solution exr:mzes-mom-breakdown
Điểm sụp đổ là $\lceil \frac K2 \rceil / n$. Gọi $a$ là giá trị tuyệt đối lớn nhất của các trung bình của các khối trước khi thay.

Nếu có ít hơn $\frac K2$ giá trị bị thay thì có ít hơn $\frac K2$ khối thay đổi. Hơn một nửa các trung bình của các khối nằm trong $[-a, a]$, nên trung vị của chúng cũng nằm trong đó.

Bây giờ, trong mỗi khối của $\lceil \frac K2 \rceil$ khối, ta thay một giá trị sao cho trung bình của khối trở thành $t > a$. Khi $K$ lẻ, trung vị là $t$. Khi $K$ chẵn, trung vị là trung bình của $t$ và một số ít nhất là $-a$. Vậy trung vị ít nhất là $\frac12 (t - a)$, và nó tăng theo $t$.

Với $n = 1008$ và $K = 56$, điểm sụp đổ là $\frac{28}{1008} = \frac{1}{36}$, khoảng $2.8$ phần trăm. Ước lượng này được làm ra cho các đuôi nặng, không phải cho một tỉ lệ lớn dữ liệu sai.
:::

::: solution exr:mzes-overdispersion
Với hồi quy Poisson, $A''(\eta) = e^\eta$, và $e^{x^{\mathsf T} \beta_0} = E(y \mid x)$. Vậy với các ma trận của Mục 5.5,
$$ S = E \operatorname{Var}(y \mid x) \, x x^{\mathsf T} = \phi \, E \, e^{x^{\mathsf T} \beta_0} x x^{\mathsf T} = \phi V , $$
và $V^{-1} S V^{-1} = \phi V^{-1}$. Ma trận hiệp phương sai thông thường được tính từ $V^{-1}$.

Đặt $\mu_x = E(y \mid x)$. Kỳ vọng của $(y - \mu_x)^2 / \mu_x$ là $\phi$, nên với $k = 2$ hệ số, một ước lượng tự nhiên là
$$ \hat\phi = \frac{1}{n - k} \sum_{i = 1}^n \frac{(y_i - \hat\mu_i)^2}{\hat\mu_i} . $$
Với các máy dệt, $\hat\mu_i$ là trung bình của nhóm, và $\hat\phi = \frac{17}{34} \big( \frac{270.5}{36.39} + \frac{69.8}{21.67} \big) = 5.33$. Sai số chuẩn mới là $0.064 \cdot \sqrt{5.33} = 0.148$. Sai số chuẩn sandwich là $0.136$. Hai kết quả khác nhau vì tỉ số của phương sai và trung bình là $7.4$ trong nhóm thứ nhất và $3.2$ trong nhóm thứ hai. Ước lượng sandwich không cần một hằng số $\phi$.
:::

::: solution exr:mzes-two-starts
*Phần 1.* Theo @thm:mzes-one-step, cả hai ước lượng đều thỏa mãn $\sqrt n \, (\hat\theta_n - \theta_0) = V^{-1} G_n \psi_{\theta_0} + o_P(1)$ với cùng một số hạng thứ nhất. Lấy hiệu của hai đẳng thức này, ta thấy rằng $\sqrt n$ lần hiệu của hai ước lượng là $o_P(1)$.

*Phần 2.* Ước lượng ban đầu hội tụ về $\theta_0$, nên $\tilde V_n \to V$ như trong chứng minh của định lý, và @eq:mzes-one-step-error đúng. Ta chặn số hạng thứ nhất $\tilde V_n^{-1} (\tilde V_n - W_n) (\tilde\theta_n - \theta_0)$ của đẳng thức đó. Ma trận $W_n$ là trung bình của $-P_n \dot\psi_\theta$ trên đoạn thẳng từ $\theta_0$ đến $\tilde\theta_n$, và $\tilde V_n = - P_n \dot\psi_{\tilde\theta_n}$. Vậy
$$ \lvert \tilde V_n - W_n \rvert \le P_n L \cdot \lvert \tilde\theta_n - \theta_0 \rvert . $$
Ở đây $P_n L \to P L$ và $\tilde V_n^{-1} \to V^{-1}$, nên cả hai là $O_P(1)$. Do đó số hạng thứ nhất của @eq:mzes-one-step-error nhiều nhất là $O_P(1) \, \lvert \tilde\theta_n - \theta_0 \rvert^2 = o_P(1/\sqrt n)$. Sau khi nhân với $\sqrt n$, số hạng thứ hai cho $V^{-1} G_n \psi_{\theta_0} + o_P(1)$. Vậy @eq:mzes-linear cũng đúng với ước lượng ban đầu này.
:::

::: solution exr:mzes-random-design
Phân phối giới hạn là $\sqrt n \, (\hat\beta_n - \beta_0) \Rightarrow N \big( 0, \frac14 J^{-1} Q J^{-1} \big)$. Ta làm theo @ex:mzes-lad.

Đặt $h = \sqrt n \, (\beta - \beta_0)$ và $c_i = z_i^{\mathsf T} h / \sqrt n$. Khi biết $z_i$, sai số có một mật độ, nên $e_i \ne 0$ hầu chắc chắn. Hàm lồi $A_n(h) = \sum_i (\lvert e_i - c_i \rvert - \lvert e_i \rvert)$ là
$$ A_n(h) = - \sum_i c_i \operatorname{sgn}(e_i) + \sum_i R_i , \qquad R_i = 2 \int_0^{c_i} \big( \mathbf{1}\{e_i \le u\} - \mathbf{1}\{e_i \le 0\} \big) \, du . $$

*Kỳ vọng của các phần dư.* Gọi $F(u \mid z)$ là hàm phân phối của $e$ khi biết $z$. Khi đó
$$ n \, E(R_1 \mid z_1) = 2 n \int_0^{c_1} \big( F(u \mid z_1) - F(0 \mid z_1) \big) \, du . $$
Với $z_1$ cố định, ta có $c_1 \to 0$ và $F(u \mid z_1) - F(0 \mid z_1) = f(0 \mid z_1) \, u + o(u)$, vì mật độ liên tục tại $0$. Vậy vế phải tiến tới $f(0 \mid z_1) (z_1^{\mathsf T} h)^2$. Vì $f \le C$, vế phải không bao giờ vượt quá $C (z_1^{\mathsf T} h)^2$. Biến này có kỳ vọng hữu hạn, vì $Q$ hữu hạn. Theo định lý hội tụ trội, $\sum_i E R_i = n E R_1 \to h^{\mathsf T} J h$.

*Phương sai.* Ta có $0 \le R_1 \le 2 \lvert c_1 \rvert \mathbf{1}\{\lvert e_1 \rvert \le \lvert c_1 \rvert\}$. Phương sai của $\sum_i R_i$ nhiều nhất là
$$ n E R_1^2 \le 4 \, E \Big( (z_1^{\mathsf T} h)^2 \, \mathbf{1} \big\{ \lvert e_1 \rvert \le \lvert z_1^{\mathsf T} h \rvert / \sqrt n \big\} \Big) . $$
Hàm chỉ báo tiến tới $0$ hầu chắc chắn, vì $e_1 \ne 0$. Vậy kỳ vọng này tiến tới $0$ theo định lý hội tụ trội. Do đó $\sum_i R_i \to h^{\mathsf T} J h$ theo xác suất.

*Phân phối giới hạn.* Vậy @eq:mzes-quadratic đúng với $V = 2J$ và $U_n = - \frac{1}{\sqrt n} \sum_i z_i \operatorname{sgn}(e_i)$. Ma trận $J$ nửa xác định dương và khả nghịch, nên nó xác định dương. Các số hạng $z_i \operatorname{sgn}(e_i)$ độc lập và có cùng một phân phối. Kỳ vọng của chúng là $0$, vì trung vị của $e$ khi biết $z$ là $0$. Ma trận hiệp phương sai của chúng là $E z z^{\mathsf T} = Q$. Theo định lý giới hạn trung tâm, $U_n \Rightarrow N(0, Q)$. Phần 1 của @thm:mzes-convex-normal cho $\sqrt n \, (\hat\beta_n - \beta_0) = - \frac12 J^{-1} U_n + o_P(1)$, và đây là khẳng định cần chứng minh.

Nếu $f(0 \mid z) = f(0)$ không phụ thuộc vào $z$ thì $J = f(0) Q$, và phân phối giới hạn là phân phối trong @eq:mzes-lad-law. Trong trường hợp tổng quát, ma trận này lại là một ma trận sandwich.
:::

::: solution exr:mzes-median-bias
*Phần 1.* Cho $F = (1 - \varepsilon) \Phi + \varepsilon G$, và cho $\theta$ là một trung vị của $F$. Khi đó $F((-\infty, \theta)) \le \frac12$. Khối lượng này ít nhất là $(1 - \varepsilon) \Phi(\theta)$. Vậy $\Phi(\theta) \le \frac{1}{2(1 - \varepsilon)}$, tức là $\theta \le b$. Số $b$ hữu hạn, vì $\varepsilon < \frac12$. Áp dụng cùng lập luận đó vào phân phối của $-X$, ta được $\theta \ge -b$.

Cho $G$ có toàn bộ khối lượng tại một điểm $x > b$. Khi đó $F((-\infty, b]) = (1 - \varepsilon) \Phi(b) = \frac12$, nên $b$ là một trung vị của $F$.

*Phần 2.* Cho $H$ có mật độ
$$ h(x) = (1 - \varepsilon) \max \big( \varphi_0(x - b), \, \varphi_0(x + b) \big) . $$
Hàm thứ nhất lớn hơn khi $x > 0$, và hàm thứ hai lớn hơn khi $x < 0$. Vậy tích phân của $h$ là $(1 - \varepsilon) \cdot 2 \Phi(b) = 1$. Hàm $h - (1 - \varepsilon) \varphi_0(x - b)$ không âm và có tích phân $\varepsilon$. Vậy hàm này là $\varepsilon$ lần mật độ của một phân phối $G_1$, và $H = (1 - \varepsilon) N(b, 1) + \varepsilon G_1$. Tương tự, $H = (1 - \varepsilon) N(-b, 1) + \varepsilon G_2$.

Cho $X$ có phân phối $H$. Theo dạng thứ nhất, phân phối của $X - b$ thuộc $\mathcal{Q}$, và theo dạng thứ hai, phân phối của $X + b$ thuộc $\mathcal{Q}$. Các giá trị của $T$ tại hai phân phối này là $T(H) - b$ và $T(H) + b$. Khoảng cách giữa hai giá trị là $2b$, nên ít nhất một giá trị có giá trị tuyệt đối không nhỏ hơn $b$.

Vậy không có $T$ nào như thế có độ chệch lớn nhất nhỏ hơn độ chệch lớn nhất của trung vị.
:::

::: solution exr:mzes-huber-scale
Đặt $c_n = k \hat\sigma_n$ và $c_0 = k \sigma_0$, và gọi $\psi_c(u) = \max(-c, \min(c, u))$ là đạo hàm của tổn thất Huber $\rho_c$ với ngưỡng $c$. Phương trình của bài tập là $\sum_i \psi_{c_n}(X_i - \theta) = 0$, vì $\hat\sigma_n \psi(u / \hat\sigma_n) = \psi_{c_n}(u)$. Với $h = \sqrt n \, (\theta - \theta_0)$, đặt
$$ A_n(h) = \sum_i \Big( \rho_{c_n} \big( Y_i - \tfrac{h}{\sqrt n} \big) - \rho_{c_n}(Y_i) \Big) , $$
và gọi $B_n(h)$ là cùng tổng đó với $c_0$ thay cho $c_n$. Cả hai hàm đều lồi, và $\hat h_n = \sqrt n \, (\hat\theta_n - \theta_0)$ là một điểm thấp nhất của $A_n$, vì đạo hàm của $A_n$ tại điểm này bằng $0$.

*Tham số tỉ lệ đã biết.* Do tính đối xứng, $E \, \psi_{c_0}(Y_1) = 0$. Phân phối của $Y_1$ không có khối lượng tại $\pm c_0$, nên $\lambda(s) = E \, \psi_{c_0}(Y_1 - s)$ có đạo hàm $-p$ tại $0$. Chứng minh phần 2 của @thm:mzes-convex-normal cho thấy rằng với mỗi $h$
$$ B_n(h) = \tfrac12 p h^2 + U_n h + o_P(1) , \qquad U_n = - \frac{1}{\sqrt n} \sum_i \psi_{c_0}(Y_i) . $$

*Hiệu.* Đặt $g = \psi_{c_n} - \psi_{c_0}$. Đạo hàm của $\rho_c(Y - v/\sqrt n)$ theo $v$ là $-\frac{1}{\sqrt n} \psi_c(Y - v/\sqrt n)$, nên
$$ A_n(h) - B_n(h) = - \int_0^h \frac{1}{\sqrt n} \sum_i g \big( Y_i - \tfrac{v}{\sqrt n} \big) \, dv . $$
Hàm $g$ bằng $0$ tại những nơi $\lvert u \rvert \le \min(c_n, c_0)$. Hàm này bằng $(c_n - c_0) \operatorname{sgn}(u)$ tại những nơi $\lvert u \rvert \ge \max(c_n, c_0)$. Ở mọi nơi, $\lvert g \rvert \le \lvert c_n - c_0 \rvert$. Đặt $j(y) = \operatorname{sgn}(y) \, \mathbf{1}\{\lvert y \rvert > c_0\}$ và $\delta_n = \lvert c_n - c_0 \rvert + \lvert h \rvert / \sqrt n$. Nếu $\big\lvert \lvert y \rvert - c_0 \big\rvert > \delta_n$ và $\lvert v \rvert \le \lvert h \rvert$ thì $y$ và $y - v/\sqrt n$ nằm cùng một phía của cả hai ngưỡng, và $g(y - v/\sqrt n) = (c_n - c_0) \, j(y)$. Với các $y$ khác, hai vế chênh nhau nhiều nhất là $2 \lvert c_n - c_0 \rvert$. Vậy với mọi $\lvert v \rvert \le \lvert h \rvert$
$$ \Big\lvert \frac{1}{\sqrt n} \sum_i g \big( Y_i - \tfrac{v}{\sqrt n} \big) \Big\rvert \le \sqrt n \, \lvert c_n - c_0 \rvert \, \big( \lvert P_n j \rvert + 2 q_n \big) , $$
trong đó $P_n j = \frac1n \sum_i j(Y_i)$, và $q_n$ là tỉ lệ các $Y_i$ có $\big\lvert \lvert Y_i \rvert - c_0 \big\rvert \le \delta_n$.

Theo giả thiết về tham số tỉ lệ, $\sqrt n \, \lvert c_n - c_0 \rvert = O_P(1)$. Hàm $j$ là hàm lẻ, nên $E \, j(Y_1) = 0$ do tính đối xứng, và $P_n j \to 0$. Với mỗi $\delta > 0$, ta có $\delta_n \le \delta$ với xác suất tiến tới $1$. Khi đó $q_n$ nhiều nhất là tỉ lệ các $Y_i$ có $\big\lvert \lvert Y_i \rvert - c_0 \big\rvert \le \delta$, và tỉ lệ này tiến tới xác suất của cùng biến cố đó đối với $Y_1$. Khi $\delta \to 0$, xác suất này tiến tới $P(\lvert Y_1 \rvert = c_0) = 0$. Vậy $q_n \to 0$ theo xác suất, và $A_n(h) - B_n(h) = o_P(1)$ với mỗi $h$.

*Kết luận.* Vậy $A_n$ thỏa mãn @eq:mzes-quadratic với $V = p$ và $U_n$ này. Phần 1 của @thm:mzes-convex-normal cho $\hat h_n = - U_n / p + o_P(1)$. Theo định lý giới hạn trung tâm, $U_n \Rightarrow N(0, E \min(Y_1^2, c_0^2))$, và từ đó suy ra khẳng định.

*Tính đối xứng* được dùng hai lần: cho $E \, \psi_{c_0}(Y_1) = 0$, để $\theta_0$ là đích, và cho $E \, j(Y_1) = 0$. Nếu kỳ vọng thứ hai khác $0$ thì số hạng $\sqrt n \, (c_n - c_0) \, E \, j(Y_1)$ không mất đi, và sai số của tham số tỉ lệ đi vào phân phối giới hạn.
:::

::: solution exr:mzes-mean-tail
*Phần 1.* Cho $0 < q < 1$, và cho $X$ bằng $a$ hoặc $-a$, mỗi giá trị với xác suất $\frac q2$, và bằng $0$ trong trường hợp còn lại, trong đó $a^2 q = \sigma^2$. Kỳ vọng là $0$ và phương sai là $\sigma^2$. Xác suất để đúng một biến trong $X_1, \ldots, X_n$ khác $0$ là $n q (1 - q)^{n - 1}$. Trên biến cố này, $\lvert \bar X \rvert = \frac an = \frac{\sigma}{n \sqrt q}$.

Đặt $q = \frac xn$ với $0 < x \le 1$ và $q < 1$. Khi đó $\lvert \bar X \rvert = \sigma / \sqrt{n x}$ trên biến cố này, và ta khẳng định rằng xác suất của nó là
$$ x \Big( 1 - \frac xn \Big)^{n - 1} \ge x e^{-x} . $$
Thật vậy, $\ln(1 - y) \ge - \frac{y}{1 - y}$ với $0 \le y < 1$. Với $y = \frac xn$, ta được $(n - 1) \ln(1 - y) \ge - \frac{(n - 1) x}{n - x} \ge -x$, vì $x \le 1$.

Lấy $x = 2 \delta$. Số này nhiều nhất là $\ln 2 < 1$. Xác suất ít nhất là $2 \delta e^{-2\delta} \ge \delta$, vì $e^{-2\delta} \ge \frac12$ khi $\delta \le \frac12 \ln 2$. Trên biến cố này, $\lvert \bar X \rvert = \sigma / \sqrt{2 n \delta}$. Phân phối này phụ thuộc vào $n$ và $\delta$.

*Phần 2.* Hàm $x e^{-x}$ tăng trên $[0, 1]$ từ $0$ đến $e^{-1} = 0.368$. Vậy với $\delta < e^{-1}$, có đúng một $x(\delta) \in (0, 1)$ thỏa mãn $x e^{-x} = \delta$. Theo khẳng định trên, $\lvert \bar X \rvert = \sigma / \sqrt{n \, x(\delta)}$ với xác suất ít nhất $\delta$. Ta có $x(\delta) = e^{x(\delta)} \delta$ và $x(\delta) \to 0$ khi $\delta \to 0$. Vậy có thể thay thừa số $2$ bằng $e^{x(\delta)} \to 1$, với mọi $n$. Bất đẳng thức Chebyshev có thừa số $1$, nên chỉ có thể cải thiện hằng số của bất đẳng thức này nhiều nhất là thừa số $e^{x(\delta)}$.

*Phần 3.* Giả sử có một hằng số $C$ với tính chất này. Với $\delta$ nhỏ, ta có $\frac{1}{2 \delta} > C^2 \ln \frac1\delta$, vì $\delta \ln \frac1\delta \to 0$. Khi đó $\sigma / \sqrt{2 n \delta} > C \sigma \sqrt{\ln(1/\delta)/n}$. Với $\delta < \frac12 \ln 2$, xác suất trong phần 1 ít nhất là $2 \delta e^{-2 \delta} > \delta$. Vậy với phân phối này, sai số lớn hơn $C \sigma \sqrt{\ln(1/\delta)/n}$ với xác suất lớn hơn $\delta$, và đây là một mâu thuẫn.
:::

::: solution exr:mzes-coverage
Một giá trị của phân phối gamma với tham số hình dạng $2$ và kỳ vọng $1$ bằng một nửa tổng của hai biến mũ độc lập có kỳ vọng $1$. Khoảng dùng sai số chuẩn sandwich là $\bar X \pm 1.96 \sqrt{\hat v / n}$ với $\hat v = \frac1n \sum_i (x_i - \bar x)^2$: ở đây $\hat V = \bar x^{-2}$ và $\hat S = \hat v \, \bar x^{-4}$. Với $40000$ mẫu cho mỗi $n$, các tỉ lệ là:

| $n$ | khoảng thông thường | khoảng sandwich |
| --- | --- | --- |
| $20$ | $0.983$ | $0.912$ |
| $50$ | $0.990$ | $0.934$ |
| $200$ | $0.993$ | $0.945$ |
| giới hạn | $0.994$ | $0.950$ |

Khoảng thông thường quá dài và chứa $\theta_0$ quá thường xuyên. Khoảng sandwich có giới hạn đúng, nhưng với $n$ nhỏ, nó chứa $\theta_0$ quá ít lần, vì $\hat v$ thường quá nhỏ đối với một phân phối lệch. Chương trình là `TestGammaCoverage` trong `examples/P7/mest/mest_test.go`.
:::

::: solution exr:mzes-lean
Như trong bài, một sai số ít nhất là $\varepsilon$ buộc $2 \Delta_n \ge \eta$. Vậy biến cố này là tập con của $\{\Delta_n \ge \frac\eta2\}$, và độ đo của nó tiến tới $0$.

```lean
open MeasureTheory Filter

example {Ω Θ : Type*} [MeasurableSpace Ω] [PseudoMetricSpace Θ] {μ : Measure Ω}
    (M : Θ → ℝ) (Mn : ℕ → Ω → Θ → ℝ) (θ₀ : Θ) (est : ℕ → Ω → Θ) (Δ : ℕ → Ω → ℝ)
    (hΔ : ∀ n ω θ, |Mn n ω θ - M θ| ≤ Δ n ω)
    (hlim : TendstoInMeasure μ Δ atTop (fun _ => 0))
    (hsep : ∀ ε > 0, ∃ η > 0, ∀ θ, ε ≤ dist θ θ₀ → M θ ≤ M θ₀ - η)
    (hest : ∀ n ω, Mn n ω θ₀ ≤ Mn n ω (est n ω)) :
    TendstoInMeasure μ est atTop (fun _ => θ₀) := by
  rw [tendstoInMeasure_iff_dist] at hlim ⊢
  intro ε hε
  obtain ⟨η, hη, h⟩ := hsep ε hε
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds
    (hlim (η / 2) (half_pos hη)) (fun _ => zero_le) (fun n => measure_mono ?_)
  intro ω hω
  have h1 := h _ hω
  have h2 := abs_le.mp (hΔ n ω (est n ω))
  have h3 := abs_le.mp (hΔ n ω θ₀)
  have h4 := hest n ω
  show η / 2 ≤ dist (Δ n ω) 0
  rw [Real.dist_eq, sub_zero]
  linarith [h2.2, h3.1, le_abs_self (Δ n ω)]
```

Chứng minh chỉ dùng $M_n(\theta_0) \le M_n(\hat\theta_n)$, không dùng giả thiết rằng $\hat\theta_n$ là một điểm cao nhất. Độ đo $\mu$ không nhất thiết là một xác suất, và không hàm nào cần phải đo được.
:::
