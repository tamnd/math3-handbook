---
title: "Lời giải"
source: content/P7-mathematical-statistics/12-convolution-theorem/solutions.md
source_hash: "7a9e8578"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cvlm-opening
1. Ngưỡng là $100^{-1/4} = 0.316$. Vậy $T_n = 0$ khi $\bar X = 0.31$, và $T_n = 0.32$ khi $\bar X = 0.32$.
2. “Không”. Bây giờ $\sqrt n \, T_n$ bằng $0$ khi và chỉ khi $\lvert \sqrt n \bar X \rvert < 1$. Tại $\theta = 0$, biến cố này có xác suất $0.683$ với mọi $n$.
3. Chỉ tại $\theta = 5$. Tại đó, sai số của ước lượng này là $0$. Tại mỗi $\theta$ khác, sai số đã nhân với $\sqrt n$ không có phân phối giới hạn.
:::

::: answer chk:cvlm-regular
1. Sai số đã nhân với $\sqrt n$ của $T_n + 1/\sqrt n$ là sai số đó của $T_n$ cộng với $1$. Vậy ước lượng này chính quy, và phân phối giới hạn của nó là phân phối của $S + 1$ với $S \sim L$. Đối với $T_n + 1/n$, số được cộng thêm là $1/\sqrt n \to 0$. Ước lượng này chính quy với phân phối giới hạn $L$.
2. Ở đây $s(x) = x$ và $E_0 [a s] = b \, E X^4 = 3 b$. Vậy $b = \frac13$. Phương sai là $\frac19 E X^6 = \frac{15}{9} = 1.667$, lớn hơn $1$.
3. Sai số so với đích mới là $- \sqrt n \, (\psi(\theta_0 + h/\sqrt n) - \psi(\theta_0)) \to - \dot\psi h = 0$ với mọi $h$. Vậy $L$ là khối lượng $1$ tại $0$.
:::

::: answer chk:cvlm-convolution
1. “Không”. Ở đây $\Sigma = 1$, nên $e^{u^2/2} \varphi_L(u)$ phải là hàm đặc trưng của $M$, và giá trị tuyệt đối của hàm này không vượt quá $1$. Nhưng $\frac{e^{u^2/2}}{1 + u^2} \to \infty$ khi $u \to \infty$.
2. Trong giới hạn, $S = \dot\psi I^{-1} \Delta + R$. Vậy khi biết $\Delta$, phân phối của $S$ là $M$ được dịch chuyển một đoạn $\dot\psi I^{-1} \Delta$. Phân phối này như nhau với mọi giá trị của $\Delta$ chỉ khi $\dot\psi = 0$. Trong trường hợp đó $S = R$, và $S$ độc lập với $\Delta$ đối với mỗi ước lượng chính quy.
3. Ở bước 2. Tại đó, phân phối giới hạn của $S_n$ dưới $\theta_0 + h/\sqrt n$ được thay bằng phân phối có được khi dịch chuyển $L$.
:::

::: answer chk:cvlm-anderson
1. “Không”. Các điểm $(1, 0)$ và $(0, 2)$ có tổn thất $1$. Điểm $(\frac12, 1)$ ở chính giữa có tổn thất $\frac32$. Vậy $\{\ell \le 1\}$ không lồi.
2. Theo @ex:cvlm-interval, xác suất thứ nhất là $0.477$, với mỗi giá trị trong hai giá trị của $W$. Xác suất thứ hai là $0.683$.
3. Bước cuối. Tích của các khối lượng ứng với $\theta$ và $-\theta$ vẫn bị chặn, nhưng hai khối lượng này không bằng nhau.
:::

::: answer chk:cvlm-gaussian-minimax
1. Ở đây $Z \sim N(0, \frac14)$, nên rủi ro minimax là $\frac12 \sqrt{2/\pi} = 0.399$.
2. Đó là tâm, $a = 3$. Hàm tổn thất có hình bát, nên @eq:cvlm-posterior-loss áp dụng được.
3. Trong bổ đề Anderson. Bổ đề này được dùng cho rủi ro Bayes với tiên nghiệm chuẩn và cho $r_\tau \le E \, \ell(Z)$.
:::

::: answer chk:cvlm-local-minimax
1. Sai số đã nhân với $\sqrt n$ tại $h$ tiến tới $- h$, nên giới hạn của rủi ro là $h^2$. Supremum trên mọi tập hữu hạn là $\infty$.
2. “Không”. Ước lượng hằng $\psi(\theta_0)$ có tổn thất $\ell(0)$ tại $h = 0$, và đây là giá trị nhỏ nhất của hàm tổn thất.
3. Với $\dot\psi \ne 0$, ta có $P(Z \ne 0) = 1$, nên cận là $1$: không ước lượng nào trúng đích. Với $\dot\psi = 0$, cận là $0$.
:::

::: answer chk:cvlm-efficient
1. “Có”. Ta có $\sqrt n \, (T_n - \bar X) = n^{-1/4} \to 0$, nên $T_n$ thỏa mãn @eq:cvlm-efficient.
2. Hàm điểm hiệu quả là $s_1$. Cận là $I_{11}^{-1}$ trong cả hai trường hợp, nên không phải trả giá gì.
3. Đối với $\psi(\theta) = \cos \theta$, và đối với mọi $\psi$ khác có $\psi(0) = 1$ và $\dot\psi(0) = 0$, vì $\sqrt n \, (\cos T_n - 1) \to 0$ theo xác suất. Vì $\dot\psi = 0$, cận là $\Sigma = 0$.
:::

::: answer chk:cvlm-superefficiency
1. Ước lượng này chỉ khác $\bar X$ nếu $\lvert Y \rvert < 3.16$, trong đó $Y \sim N(10, 1)$. Xác suất của biến cố này nhỏ hơn $10^{-10}$.
2. Ước lượng hằng $T_n = \psi(\theta_0)$. Sai số đã nhân với $\sqrt n$ của nó dưới $\theta_0 + h/\sqrt n$ tiến tới $- \dot\psi h = 0$.
3. “Không”. Theo đồng nhất thức Stein, tọa độ thứ nhất có rủi ro
$$ 1 + E_h \, \frac{5 X_1^2 - 2 \lvert X \rvert^2}{\lvert X \rvert^4} . $$
Với $h = (t, 0, 0)$ và $t$ lớn, rủi ro này xấp xỉ $1 + \frac{3}{t^2} > 1$.
:::

::: answer chk:cvlm-computing
1. Ví dụ $\frac12 \bar X$, với $S = \frac12 \Delta$.
2. Các sai số nhỏ đi một nửa.
3. Một giá trị $E S^2$ nhỏ cũng có thể đến từ một ước lượng không chính quy, như ước lượng Hodges tại $0$. Ngoài ra, $E R^2$ cho thấy trực tiếp một ước lượng chính quy cách cận bao xa. Giá trị mô phỏng của số này có sai số nhỏ nếu $R$ nhỏ.
:::

::: answer chk:cvlm-beyond
1. Ta có $E_P g = 0$ và $E_P g^2 = 1$. Vậy $E_P [(x - \mu_P) g] = E_P [(x - q) g] = E_P \lvert x - q \rvert$, và $v_g = (E_P \lvert x - q \rvert)^2$.
2. Phân phối $(1 + tg) \, dP$ phải đối xứng quanh cùng một tâm. Vậy $g$ cũng đối xứng quanh tâm đó.
3. Để lấy giới hạn $c \to \infty$. Hàm $\varphi_L$ phải là cùng một hàm đối với mọi $g_c$.
:::

## Bài tập

::: solution exr:cvlm-median
Trung vị của $X_1, \ldots, X_n$ bằng $\theta$ cộng với trung vị của $X_1 - \theta, \ldots, X_n - \theta$. Các biến này độc lập và có phân phối $N(0, 1)$. Vậy phân phối của $T_n - \theta$ dưới $\theta$ không phụ thuộc vào $\theta$. Nói riêng, dưới $\theta_0 + h/\sqrt n$, biến $\sqrt n \, (T_n - \theta_0 - h/\sqrt n)$ có phân phối của $\sqrt n \, T_n$ dưới $\theta = 0$.

Theo @prop:sdist-quantile-asymptotic với $p = \frac12$ và mật độ $\frac{1}{\sqrt{2\pi}}$ tại trung vị, biến này hội tụ đến $N(0, \frac14 \cdot 2\pi) = N(0, \frac\pi2)$. Đây là cùng một phân phối với mọi $h$ và $\theta_0$.
:::

::: solution exr:cvlm-constant
Sai số đã nhân với $\sqrt n$ là số $- \sqrt n \, (\psi(\theta_0 + h/\sqrt n) - \psi(\theta_0))$. Theo @eq:cvlm-target, số này tiến tới $- \dot\psi h$. Vậy phân phối giới hạn là khối lượng $1$ tại $- \dot\psi h$. Phân phối này như nhau với mọi $h$ khi và chỉ khi $\dot\psi = 0$. Chỉ khi đó $T_n$ mới chính quy, với $L$ là khối lượng $1$ tại $0$.
:::

::: solution exr:cvlm-square
Ở đây $\dot\psi = 2 \theta_0 = 0$ và $I = 1$, nên $\Sigma = 0$. Đặt $\theta = h/\sqrt n$ và $Y = \sqrt n \bar X \sim N(h, 1)$. Khi đó
$$ \sqrt n \, (\bar X^2 - \theta^2) = \frac{Y^2 - h^2}{\sqrt n} \to 0 \quad \text{theo xác suất}. $$
Vậy $\bar X^2$ chính quy tại $0$ với phân phối giới hạn $N(0, 0)$, và ước lượng này đạt cận.

Với thừa số $n$, sai số là $Y^2 - h^2$ với mọi $n$. Phân phối của nó là phân phối của $(U + h)^2 - h^2 = U^2 + 2 h U$ với $U \sim N(0, 1)$. Phân phối này phụ thuộc vào $h$: phương sai của nó là $2 + 4 h^2$.
:::

::: solution exr:cvlm-poisson
Hàm điểm là $s(x) = \frac{x}{\theta_0} - 1$, nên $I = \frac{\theta_0}{\theta_0^2} = \frac{1}{\theta_0}$ và $\Sigma = \theta_0$. Cận là $E \lvert Z \rvert = \sqrt{2 \theta_0/\pi}$ với $Z \sim N(0, \theta_0)$. Với $\theta_0 = 2$, cận là $1.128$.
:::

::: solution exr:cvlm-weights
Ta có $T_n = (1 + \frac1n) \bar X$ và $\sqrt n \, (T_n - \bar X) = \bar X/\sqrt n$. Dưới $\theta_0$, trung bình $\bar X$ tiến tới $\theta_0$ theo xác suất, nên hiệu này tiến tới $0$. Khi đó $T_n$ thỏa mãn @eq:cvlm-efficient, vì $\bar X$ thỏa mãn phương trình này.

Với các trọng số thứ hai, $\sqrt n \, (T_n - \bar X) = \bar X$, và số này tiến tới $\theta_0$ theo xác suất dưới $\theta_0$. Do tính liền kề, điều này cũng đúng dưới mỗi $\theta_0 + h/\sqrt n$. Vậy sai số đã nhân với $\sqrt n$ có phân phối giới hạn $N(\theta_0, \Sigma)$ với mọi $h$. Ước lượng này chính quy, và $M$ là khối lượng $1$ tại $\theta_0$. Nó chỉ hiệu quả tiệm cận nếu $\theta_0 = 0$.
:::

::: solution exr:cvlm-half
Gọi $m_1$ và $m_2$ là các trung bình của hai nửa, và gọi $\theta$ là tham số đúng. Các biến $U_i = \sqrt{n/2} \, (m_i - \theta)$ độc lập và có phân phối $N(0, 1)$. Sai số đã nhân với $\sqrt n$ của $T_n = m_1$ là $\sqrt 2 \, U_1$. Vậy sai số này có phân phối $L = N(0, 2)$ với mọi $\theta$. Vì $\Sigma = 1$, @eq:cvlm-convolution cho $M = N(0, 1)$.

Cho $\theta = \theta_0$. Khi đó
$$ \begin{aligned} \Delta_n &= \sqrt n \, (\bar X - \theta_0) = \frac{U_1 + U_2}{\sqrt 2} , \\ R &= \sqrt 2 \, U_1 - \Delta_n = \frac{U_1 - U_2}{\sqrt 2} = \frac{\sqrt n}{2} (m_1 - m_2) . \end{aligned} $$
Cặp $(R, \Delta_n)$ có phân phối chuẩn với hiệp phương sai $\frac12 (1 - 1) = 0$. Vậy $R$ và $\Delta_n$ độc lập, với mỗi $n$ chẵn.
:::

::: solution exr:cvlm-log-concave
1. Đặt $f(x) = p(x) \mathbf{1}\{x + \theta \in C\}$, $g(x) = p(x) \mathbf{1}\{x - \theta \in C\}$ và $q(x) = p(x) \mathbf{1}\{x \in C\}$. Nếu $f(x) g(y) \ne 0$, thì $\frac{x + y}{2} \in C$, và điều kiện về $p$ chính là @eq:cvlm-pl-condition với $\lambda = \frac12$. Vậy $P(Z \in C)^2 \ge P(Z + \theta \in C) \, P(Z - \theta \in C)$. Phân phối của $Z$ và tập $C$ đối xứng, nên hai thừa số bằng nhau.
2. Xác suất này là khối lượng của $[-1 - \theta, 1 - \theta]$. Với $\theta = 0$, nó là $1 - e^{-1} = 0.632$. Với $\theta = 1$, nó là $\frac12 (1 - e^{-2}) = 0.432$. Với $\theta = 2$, nó là $\frac12 (e^{-1} - e^{-3}) = 0.159$.
3. Lấy $p = \frac12$ với $2 \le \lvert x \rvert \le 3$ và $p = 0$ ở mọi nơi khác, và lấy $C = [-\frac12, \frac12]$. Khi đó $P(Z \in C) = 0$. Với $\theta = \frac52$, biến cố $Z + \theta \in C$ là $-3 \le Z \le -2$, với xác suất $\frac12$.
:::

::: solution exr:cvlm-losses
1. Có hình bát: các tập là $[-\sqrt c, \sqrt c]$ với $c < 1$ và $\mathbb{R}$ với $c \ge 1$. Hàm này không lồi, vì nó bị chặn và không là hằng.
2. Có hình bát: các tập là $[-c^2, c^2]$. Hàm này không lồi: tại $\frac12$, giá trị của nó là $0.707$, lớn hơn trung bình $\frac12$ của các giá trị tại $0$ và $1$.
3. Không có hình bát. Các điểm $(1, 0)$ và $(0, 1)$ có giá trị $1$, nhưng điểm ở chính giữa có giá trị $2 \sqrt{1/2} = 1.414$.
4. Không có hình bát. Tập $\{\lvert x - 1 \rvert \le c\}$ không đối xứng quanh $0$. Hàm này lồi.
:::

::: solution exr:cvlm-cut-zero
Đặt $Y = \sqrt n \bar X$ và $U = Y - h$, nên $U \sim N(0, 1)$ dưới $h/\sqrt n$.

1. Với $\theta_0 = 0$, sai số đã nhân với $\sqrt n$ là $\max\{Y, 0\} - h = \max\{U, -h\}$. Phân phối của sai số này phụ thuộc vào $h$, ví dụ giá trị nhỏ nhất của nó là $-h$. Vậy $T_n$ không chính quy tại $0$. Với $\theta_0 > 0$, xác suất của $\bar X < 0$ tiến tới $0$ dưới mỗi $\theta_0 + h/\sqrt n$. Vậy tại đó $T_n$ chính quy với phân phối giới hạn $N(0, 1)$.
2. Một nguyên hàm của $x^2 \varphi_0(x)$ là $\Phi(x) - x \varphi_0(x)$. Vậy giá trị cần tìm là
$$ E \max\{U, -h\}^2 = h^2 \Phi(-h) + \Phi(h) - h \varphi_0(h) . $$
Với $h \ge 0$, ta có $\lvert \max\{U, -h\} \rvert \le \lvert U \rvert$, nên giá trị này không vượt quá $1$. Nó tiến tới $1$ khi $h \to \infty$. Supremum trên $h \ge 0$ là $1$. Với $h < 0$, sai số ít nhất bằng $\lvert h \rvert$, nên giá trị này ít nhất bằng $h^2$, và supremum là $\infty$.
3. “Không”. Với $\Theta = [0, \infty)$, điểm $0$ không phải là điểm trong của $\Theta$. Các điểm $h/\sqrt n$ với $h < 0$ không thuộc $\Theta$. Với $\theta_0 > 0$, định lý áp dụng được.
:::

::: solution exr:cvlm-correlation
Dưới $P_{t,g}$, kỳ vọng của một hàm $b$ là $E_P b + t E_P [b g]$. Năm kỳ vọng của $x$, $y$, $x^2$, $y^2$ và $xy$ là $0, 0, 1, 1, \rho$ tại $t = 0$. Hệ số tương quan là hàm $\varphi$ của @ex:dlth-correlation lấy tại các kỳ vọng này. Đạo hàm của hàm đó tại đây là $(0, 0, -\frac\rho2, -\frac\rho2, 1)$. Vậy đạo hàm của hệ số tương quan tại $t = 0$ là $E_P [a g]$ với
$$ a(x, y) = x y - \tfrac\rho2 (x^2 + y^2) , \qquad E_P a = \rho - \rho = 0 . $$
Cận cho đường cong là $(E_P [a g])^2/E_P g^2$. Như trong @thm:cvlm-mean, supremum của số này trên các hàm $g$ bị chặn là $E_P a^2$, và đây là cận khi không có mô hình.

*Phân phối chuẩn.* Với $E x^2 y^2 = 1 + 2 \rho^2$, $E x^3 y = 3 \rho$ và $E x^4 = 3$
$$ E_P a^2 = 1 + 2 \rho^2 - 6 \rho^2 + \tfrac{\rho^2}{4} (6 + 2 + 4 \rho^2) = (1 - \rho^2)^2 . $$

*Ước lượng.* Theo @eq:dlth-correlation, hệ số tương quan mẫu tuyến tính tiệm cận với hàm $a$ này. Đạo hàm dọc theo mỗi đường cong là $E_P [a g]$, nên @eq:cvlm-condition đúng. Theo @prop:cvlm-linear-regular, ước lượng này chính quy dọc theo mọi đường cong, với $L = N(0, E_P a^2)$.
:::

::: solution exr:cvlm-not-symmetric
1. Cho $Z = A U$ và $p$ như trong chứng minh của @lem:cvlm-anderson. Đặt $f(x) = p(x) \mathbf{1}\{Ax + \theta \in C\}$, $g(x) = p(x) \mathbf{1}\{Ax + \theta' \in C\}$ và $q(x) = p(x) \mathbf{1}\{Ax + (1 - \lambda) \theta + \lambda \theta' \in C\}$. Nếu $f(x) g(y) \ne 0$, thì $C$ chứa
$$ (1 - \lambda)(Ax + \theta) + \lambda (Ay + \theta') = A z + (1 - \lambda) \theta + \lambda \theta' $$
với $z = (1 - \lambda) x + \lambda y$. Vì $\lvert z \rvert^2 \le (1 - \lambda) \lvert x \rvert^2 + \lambda \lvert y \rvert^2$, ta có $p(z) \ge p(x)^{1 - \lambda} p(y)^\lambda$. Vậy @eq:cvlm-pl cho ta khẳng định.
2. Xác suất của $0 \le Z + \theta \le 2$ bằng xác suất của $\lvert Z + \theta - 1 \rvert \le 1$. Theo @eq:cvlm-anderson cho $[-1, 1]$, xác suất này lớn nhất khi $\theta = 1$, và khi đó nó là $0.683$. Nhưng $F(0) = P(0 \le Z \le 2) = 0.477$.
3. Với $0 \le s < t$, đặt $\lambda = \frac12 (1 - \frac st)$. Khi đó $(1 - \lambda) t \theta + \lambda (- t \theta) = s \theta$. Vì $C$ và phân phối của $Z$ đối xứng, $F(- t \theta) = F(t \theta)$. Vậy phần 1 cho ta $F(s \theta) \ge F(t \theta)^{1 - \lambda} F(- t \theta)^\lambda = F(t \theta)$.
:::

::: solution exr:cvlm-uniform
1. Đặt $S_n = n (T_n - \theta_0)$ và $Y_n = n (\theta_0 - \max X_i)$. Dưới $\theta_0$, các phân phối của $S_n$ hội tụ đến $L$ và các phân phối của $Y_n$ hội tụ đến phân phối của $Y$. Vậy các phân phối của các cặp là chặt, và dọc theo một dãy con, $(S_n, Y_n) \Rightarrow (S, Y)$. Hàm $x \mapsto \mathbf{1}\{x > h\}$ liên tục ở ngoài $h$, và $P(Y = h) = 0$. Vậy theo @prop:cgla-uniform, cặp gồm $S_n$ và tỉ số hợp lý của $\theta_0 - \frac hn$ hội tụ đến $(S, V)$ với $V = e^{h/\theta_0} \mathbf{1}\{Y > h\}$.

   Các phân phối dưới $\theta_0 - \frac hn$ liền kề với các phân phối dưới $\theta_0$. Theo @thm:cgla-third-lemma, dưới $\theta_0 - \frac hn$, biến $S_n$ có phân phối giới hạn $B \mapsto E[\mathbf{1}_B(S) V]$. Tính chính quy nói rằng đây là phân phối của $S' - h$ với $S' \sim L$. Lấy kỳ vọng của $e^{iux}$, ta được
$$ e^{h/\theta_0} E \big[ e^{iuS} \mathbf{1}\{Y > h\} \big] = e^{-iuh} \varphi_L(u) . $$
2. Cố định $u$. Vế phải của đẳng thức trong phần 1 là tích phân của hàm
$$ \varphi_L(u) \big( iu + \tfrac{1}{\theta_0} \big) e^{-iux - x/\theta_0} $$
trên $(h, \infty)$. Các khoảng $(h, \infty)$ với $h \ge 0$ sinh ra các tập Borel của $(0, \infty)$. Vậy với mọi tập Borel $B$, số $E [e^{iuS} \mathbf{1}\{Y \in B\}]$ là tích phân trên $B$. Mật độ của $Y$ là $\frac{1}{\theta_0} e^{-x/\theta_0}$. Vậy với mỗi hàm Borel bị chặn $b$
$$ E \big[ e^{iuS} b(Y) \big] = \varphi_L(u) (1 + iu \theta_0) \, E \big[ e^{-iuY} b(Y) \big] . $$
Lấy $b(x) = e^{i(u + v) x}$. Khi đó
$$ E \, e^{iu(S + Y) + ivY} = \varphi_L(u) (1 + iu \theta_0) \, E \, e^{ivY} . $$
Đây là một hàm của $u$ nhân với một hàm của $v$. Với $v = 0$, thừa số thứ nhất là hàm đặc trưng của $S + Y$. Theo @prop:chf-vector-uniqueness, $S + Y$ và $Y$ độc lập. Gọi $M$ là phân phối của $S + Y$. Khi đó phân phối của $S = - Y + (S + Y)$ là tích chập của phân phối của $- Y$ với $M$.
3. Đối với giá trị lớn nhất, $S_n = - Y_n$, nên $S + Y = 0$ và $M$ là khối lượng $1$ tại $0$. Kỳ vọng của bình phương dưới $L$ là $E \, Y^2 = 2 \theta_0^2$. Đối với $\frac{n + 1}{n} \max X_i$, ta có $S_n = - Y_n + \max X_i$, và $\max X_i \to \theta_0$. Vậy $M$ là khối lượng $1$ tại $\theta_0$. Kỳ vọng của bình phương dưới $L$ là $E (\theta_0 - Y)^2 = \theta_0^2$, nhỏ hơn giá trị trước. Ở đây, nhiễu có kỳ vọng khác $0$ làm giảm kỳ vọng của bình phương, vì $- Y$ không có kỳ vọng $0$.
:::

::: solution exr:cvlm-ball
1. Rủi ro của $b X$ tại $h$ là $E (b (X - h) - (1 - b) h)^2 = b^2 + (1 - b)^2 h^2$. Với $\lvert h \rvert \le c$, rủi ro này không vượt quá $b^2 + (1 - b)^2 c^2$. Số này nhỏ nhất khi $b = \frac{c^2}{1 + c^2}$, và khi đó nó bằng $\frac{c^4 + c^2}{(1 + c^2)^2} = \frac{c^2}{1 + c^2}$.
2. Đó là ước lượng $T_n = b \bar X$ với số $b$ này. Dưới $h/\sqrt n$, biến $\sqrt n \bar X$ có phân phối $N(h, 1)$. Vậy $n E_{n,h} (T_n - h/\sqrt n)^2$ là rủi ro của phần 1 với mọi $n$. Định lý lấy supremum trên mọi tập hữu hạn $J \subset \mathbb{R}$. Với $\lvert h \rvert > c$, rủi ro $b^2 + (1 - b)^2 h^2$ tăng không bị chặn.
:::

::: solution exr:cvlm-van-trees
1. Với $\lvert t \rvert$ nhỏ, mô hình $t \mapsto P_{\theta_0 + tv}$ thỏa mãn các điều kiện thông tin với thông tin $v^{\mathsf T} I(\theta_0 + tv) \, v$. Đích $t \mapsto \psi(\theta_0 + tv)$ có đạo hàm $\dot\psi v$ tại $t = 0$. Vậy với $v \ne 0$ và $\lvert t \rvert \le c/\sqrt n$, @cor:unbi-local cho cận
$$ \frac{(\dot\psi v)^2}{v^{\mathsf T} I v + \pi^2/c^2} \to \frac{(\dot\psi v)^2}{v^{\mathsf T} I v} \qquad \text{khi } c \to \infty . $$
2. Cho $B$ là một ma trận đối xứng khả nghịch với $B^2 = I$. Theo bất đẳng thức Cauchy-Schwarz
$$ (\dot\psi v)^2 = (\dot\psi B^{-1} \cdot B v)^2 \le (\dot\psi I^{-1} \dot\psi^{\mathsf T}) \, (v^{\mathsf T} I v) . $$
Với $v = I^{-1} \dot\psi^{\mathsf T}$, dấu bằng xảy ra. Nếu $\dot\psi = 0$, thì cả hai vế bằng $0$ với mọi $v$.
3. Cận là cùng một số $\Sigma = E Z^2$.

   - *Các điều kiện.* Chứng minh này cần các điều kiện thông tin ở gần $\theta_0$ và cần $\psi$ có đạo hàm liên tục. Còn @thm:cvlm-minimax chỉ cần tính chuẩn tiệm cận địa phương tại $\theta_0$ và một đạo hàm tại $\theta_0$.
   - *Các hàm tổn thất.* Chứng minh này dành cho tổn thất bình phương và một đích nhận giá trị thực. Định lý bao gồm mọi hàm tổn thất hình bát và các đích trong $\mathbb{R}^m$.
   - *Các tham số.* Ở đây supremum được lấy trên các điểm $\theta_0 + tv$ với $\lvert t \rvert \le c/\sqrt n$, và $c \to \infty$ sau khi $n \to \infty$. Định lý dùng các tập hữu hạn $J$, và đó là một phát biểu mạnh hơn.
:::

::: solution exr:cvlm-almost-all
Đặt $g_n = g = 0$ ở ngoài $\Theta$. Các mật độ đo được đồng thời, nên $g_n$ là một hàm Borel (@thm:fub-tonelli), và $\lvert g_n \rvert \le 1$. Theo giả thiết, $g_n(\theta) \to g(\theta)$ với mọi $\theta$. Vậy $g$ là một hàm Borel với $\lvert g \rvert \le 1$.

1. Đặt $\delta_n = h/\sqrt n$, và cho $K' \subset \Theta$ là một khoảng compact chứa $K$ trong phần trong của nó. Với $n$ đủ lớn, khoảng $K + \delta_n$ là tập con của $K'$. Khi đó
$$ \begin{aligned} \int_K \lvert g_n(\theta + \delta_n) - g(\theta) \rvert \, d\theta & \le \int_{K'} \lvert g_n(\theta) - g(\theta) \rvert \, d\theta \\ & \quad + \int_K \lvert g(\theta + \delta_n) - g(\theta) \rvert \, d\theta . \end{aligned} $$
Tích phân thứ nhất tiến tới $0$ theo định lý hội tụ trội. Tích phân thứ hai tiến tới $0$ vì các phép tịnh tiến liên tục trong $L^1$: điều này đúng với các hàm liên tục có giá compact, và các hàm này trù mật.
2. Một dãy tiến tới $0$ trong $L^1(K)$ có một dãy con tiến tới $0$ hầu khắp nơi. Đánh số các cặp số hữu tỉ $(u, h)$. Lấy một dãy con cho cặp thứ nhất, từ dãy con đó lấy một dãy con cho cặp thứ hai, và cứ tiếp tục như vậy. Dãy đường chéo dùng được cho mọi cặp. Hợp đếm được của các tập ngoại lệ có độ đo $0$.
3. Cho $\theta_0 \in K$ là một điểm mà tại đó sự hội tụ của phần 2 đúng. Đặt $S_n = \sqrt n \, (T_n - \theta_0)$. Dọc theo dãy con đó, với mọi $u$ và $h$ hữu tỉ,
$$ E_{n,h} \, e^{iu S_n} = e^{iuh} g_n(\theta_0 + \tfrac{h}{\sqrt n}) \to e^{iuh} \varphi_L(u) , \qquad L = L_{\theta_0} . $$
Như trong bước 1 của chứng minh của @thm:cvlm-convolution, có một dãy con nữa với $(S_n, \Delta_n) \Rightarrow (S, \Delta)$ dưới $\theta_0$ và $S \sim L$. Bổ đề thứ ba cho giới hạn $E [e^{iuS} V]$ của cùng các kỳ vọng đó. Vậy @eq:cvlm-identity đúng với $u$ và $h$ hữu tỉ. Cả hai vế liên tục theo $(u, h)$, trong đó vế trái liên tục theo định lý hội tụ trội, vì $E e^{r \lvert \Delta \rvert} < \infty$ với mọi $r$. Vậy đẳng thức đúng với mọi $u$ và $h$ thực.

   Các bước 3 và 4 của chứng minh đó chỉ dùng đẳng thức này. Hai bước này cho $L = N(0, I(\theta_0)^{-1}) * M$ với một phân phối $M$. Tập mở $\Theta \subseteq \mathbb{R}$ là hợp đếm được của các khoảng compact $K$. Vậy khẳng định đúng với hầu hết mọi $\theta \in \Theta$.
:::

::: solution exr:cvlm-cut-third
Với $\mu = \sqrt n \, \theta$, rủi ro là $r(\mu, c)$ của @eq:cvlm-hodges-risk, bây giờ với $c = \sqrt n \cdot n^{-1/3} = n^{1/6}$. Hàm `CutRisk` của Mục 12.9 và việc tìm kiếm theo $\mu$ (`WorstCut` trong chương trình) cho:

| $n$ | $c$ | giá trị tại $\theta = 0$ | giá trị lớn nhất |
| --- | --- | --- | --- |
| $100$ | $2.154$ | $0.2000$ | $2.840$ |
| $10^4$ | $4.642$ | $8.11 \cdot 10^{-5}$ | $12.35$ |
| $10^6$ | $10$ | $0.0000$ | $68.89$ |

Với ngưỡng $n^{-1/4}$ và $n = 10^4$, bảng của Mục 12.1 có cùng số $68.9$. Rủi ro chỉ phụ thuộc vào $n$ qua $c$ và $\mu$, và $(10^6)^{1/6} = 10 = (10^4)^{1/4}$.

Vì $c \to \infty$, ước lượng này cũng siêu hiệu quả tại $0$. Ngưỡng của nó nhỏ hơn, nên với cùng một $n$, nó được lợi ít hơn tại $0$ và trả giá ít hơn ở gần $0$. Theo @prop:cvlm-price, rủi ro lớn nhất của nó vẫn tiến tới $\infty$.
:::

::: solution exr:cvlm-interval-lean
Gọi $A$ là khoảng đã dời và $B = [-c, c]$. Các tập $A \setminus B$ và $B \setminus A$ có cùng độ dài. Trên tập thứ nhất, mật độ không vượt quá giá trị của nó tại $c$. Trên tập thứ hai, mật độ ít nhất bằng giá trị này. Vậy khối lượng của $A \setminus B$ không vượt quá khối lượng của $B \setminus A$. Cộng thêm khối lượng của $A \cap B$.

```lean
import Mathlib

open ProbabilityTheory MeasureTheory Set

example (c t : ℝ) (hc : 0 ≤ c) :
    gaussianReal 0 1 (Icc (t - c) (t + c)) ≤ gaussianReal 0 1 (Icc (-c) c) := by
  set A := Icc (t - c) (t + c)
  set B := Icc (-c) c
  have hA : MeasurableSet A := measurableSet_Icc
  have hB : MeasurableSet B := measurableSet_Icc
  -- the density falls when the distance from 0 grows
  have mono (x y : ℝ) (h : |x| ≤ |y|) :
      gaussianPDF 0 1 y ≤ gaussianPDF 0 1 x := by
    have h2 : x ^ 2 ≤ y ^ 2 := sq_le_sq.mpr h
    apply ENNReal.ofReal_le_ofReal
    refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr ?_) (by positivity)
    simp only [sub_zero, NNReal.coe_one]
    linarith
  -- the parts that differ have the same length
  have len : volume (A \ B) = volume (B \ A) := by
    have h1 := measure_inter_add_sdiff (μ := volume) A hB
    have h2 := measure_inter_add_sdiff (μ := volume) B hA
    have h3 : volume A = volume B := by
      simp only [A, B, Real.volume_Icc]; congr 1; ring
    have h4 : volume (A ∩ B) ≠ ⊤ :=
      measure_ne_top_of_subset inter_subset_right (by simp [B])
    rw [h3, ← h2, inter_comm B A] at h1
    exact (ENNReal.add_right_inj h4).mp h1
  have key : gaussianReal 0 1 (A \ B) ≤ gaussianReal 0 1 (B \ A) := by
    rw [gaussianReal_apply 0 one_ne_zero, gaussianReal_apply 0 one_ne_zero]
    calc ∫⁻ x in A \ B, gaussianPDF 0 1 x
        ≤ ∫⁻ _ in A \ B, gaussianPDF 0 1 c := by
          refine setLIntegral_mono measurable_const fun x hx => mono c x ?_
          rw [abs_of_nonneg hc]
          exact (not_le.mp fun h => hx.2 (abs_le.mp h)).le
      _ = ∫⁻ _ in B \ A, gaussianPDF 0 1 c := by
          rw [setLIntegral_const, setLIntegral_const, len]
      _ ≤ ∫⁻ x in B \ A, gaussianPDF 0 1 x := by
          refine setLIntegral_mono (measurable_gaussianPDF 0 1) fun x hx =>
            mono x c ?_
          rw [abs_of_nonneg hc]
          exact abs_le.mpr hx.1
  rw [← measure_inter_add_sdiff A hB, ← measure_inter_add_sdiff B hA, inter_comm B A]
  gcongr
```
:::
