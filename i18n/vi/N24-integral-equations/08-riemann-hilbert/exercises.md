---
title: "Bài tập"
source: content/N24-integral-equations/08-riemann-hilbert/exercises.md
source_hash: "63d979c7"
translator: agent
reviewed_by: ""
---

::: exercise exr:rhpr-index-rational {level=1}
Cho $G(t) = \frac{(t - 2)(2t - 1)}{t^3}$.

1. Tìm chỉ số của $G$ trên đường tròn đơn vị.
2. Tìm chỉ số của $G$ trên đường tròn $|t| = 3$.
3. Chỉ số trên đường tròn $|t| = r$ có thể nhảy tại một giá trị $r$ mà $G$ không có không điểm nào trên đường tròn đó không?
:::

::: exercise exr:rhpr-t-squared {level=1}
Cho $\Gamma$ là đường tròn đơn vị.

1. Hãy so sánh các hệ số Fourier để tìm mọi nghiệm của $\Phi^+ = t^2 \, \Phi^-$ bị chặn ở vô cực.
2. Những nghiệm nào trong số đó thỏa mãn $\Phi(\infty) = 0$ và $\Phi(0) = 1$?
:::

::: exercise exr:rhpr-additive {level=1}
Tìm nghiệm của $\Phi^+(t) - \Phi^-(t) = \frac{1}{t - 3}$ có $\Phi(\infty) = 0$

1. trên đường tròn đơn vị;
2. trên đường tròn $|t| = 4$.
:::

::: exercise exr:rhpr-zero {level=2}
Cho $\Gamma$ là đường tròn đơn vị và $G(t) = t - 1$. Hệ số này có một không điểm trên $\Gamma$.

1. Tìm mọi nghiệm của $\Phi^+ = G\Phi^-$ bị chặn ở vô cực. *Gợi ý: Xét hàm bằng $\Phi$ ở phía trong và bằng $(z - 1)\Phi$ ở phía ngoài.*
2. So sánh số chiều với số chiều ứng với các hệ số $t - (1 - \varepsilon)$ và $t - (1 + \varepsilon)$, trong đó $\varepsilon > 0$ nhỏ.
3. Cho $g(t) = \big( 1 - \frac1t \big)^{1/2}$ với căn chính khi $t \ne 1$, và $g(1) = 0$. Hàm này thuộc $C^{1/2}(\Gamma)$. Chỉ ra rằng $\Phi^+ = G\Phi^- + g$ không có nghiệm nào có bậc hữu hạn ở vô cực.
:::

::: exercise exr:rhpr-rational-factor {level=2}
Cho $0 \in D$, và cho $G$ là một hàm hữu tỉ không có không điểm và cũng không có cực điểm trên $\Gamma$. Ta viết
$$ G(t) = c \, \frac{\prod_{j=1}^m (t - a_j)}{\prod_{j=1}^n (t - b_j)} \cdot \frac{\prod_{j=1}^p (t - c_j)}{\prod_{j=1}^q (t - d_j)} $$
với $a_j, b_j \in D$, với $c_j, d_j$ ở ngoài $\Gamma$, và với $c \ne 0$.

1. Tìm $\kappa$ và nghiệm chính tắc $X$.
2. Cho $\Gamma$ là đường tròn đơn vị và $G(t) = \frac{(3t - 1)(t - 2)}{t (2t + 1)}$. Hãy viết ra $X$.
3. Giải $\Phi^+ = G\Phi^- + \frac1t$ với $G$ này, trong đó $\Phi$ bị chặn ở vô cực. Có bao nhiêu nghiệm?
:::

::: exercise exr:rhpr-conditions {level=2}
Cho 0 và $\frac12$ thuộc miền trong $D$ của $\Gamma$, và $G(t) = t^{-3}$.

1. Những điều kiện nào đối với $g$ là cần và đủ để $\Phi^+ = G\Phi^- + g$ có một nghiệm bị chặn ở vô cực?
2. Cho $g(t) = \frac{1}{t - 1/2} + \frac pt + \frac{q}{t^2}$. Các điều kiện đó đúng với những số $p$ và $q$ nào? Tìm nghiệm.
3. Phải thêm điều kiện nào để có một nghiệm với $\Phi(\infty) = 0$? Điều kiện này có đúng trong phần 2 không?
:::

::: exercise exr:rhpr-exponential {level=2}
Cho $\Gamma$ là đường tròn đơn vị và $G(t) = e^{t + 1/t}$.

1. Tìm $\kappa$ và $X$.
2. Giải $\Phi^+ = G\Phi^- + e^t$ với $\Phi$ bị chặn ở vô cực.
3. Giải $\Phi^+ = G\Phi^- + \frac1t$ với $\Phi(\infty) = 0$.
:::

::: exercise exr:rhpr-real {level=2}
Cho $G$ là một hàm thực thuộc $C^\alpha(\Gamma)$ không có không điểm.

1. Chỉ ra rằng $\kappa = 0$.
2. Cho $\Gamma$ là đường tròn đơn vị và $G > 0$, và gọi $c_0$ là giá trị trung bình của $\log G$. Chỉ ra rằng $X(z) \, \overline{X(1/\bar z)} = e^{c_0}$ khi $|z| < 1$.
3. Suy ra rằng $G = |f|^2$ trên đường tròn, trong đó $f$ là giá trị biên của một hàm chỉnh hình không có không điểm trong hình tròn.
:::

::: exercise exr:rhpr-segment {level=2}
Cho $\Gamma = [-1, 1]$. Ta tìm các hàm có $\Phi^+ = -\Phi^-$ trên $(-1, 1)$ và $z \Phi(z) \to 1$ khi $z \to \infty$.

1. Tìm mọi hàm như vậy trong bốn lớp của @def:rhpr-class.
2. Tính $\varphi = \Phi^+ - \Phi^-$ và $\int_{-1}^1 \varphi \, dx$.
3. Chỉ ra bằng một ví dụ rằng có thêm nghiệm nếu ta không giả thiết gì tại các đầu mút.
:::

::: exercise exr:rhpr-hilbert-negative {level=2}
Xét bài toán Hilbert với $\lambda(e^{i\theta}) = e^{-i\theta}$ và một hàm thực $c \in C^\alpha(\Gamma)$.

1. Khi nào thì có nghiệm? Hãy viết nghiệm đó bằng các hệ số Fourier của $c$.
2. Tìm $F$ khi $c(e^{i\theta}) = \cos\theta + 2\sin 3\theta$.
3. Tìm các hàm điều hòa $u$ trong hình tròn mà đạo hàm theo pháp tuyến trên đường tròn là hàm $c$ của phần 2.
:::

::: exercise exr:rhpr-minus-one {level=2}
Cho $\kappa = \operatorname{wind} G = -1$.

1. Chỉ ra rằng với mỗi $g \in C^\alpha(\Gamma)$, bài toán $\Phi^+ = G\Phi^- + g$ có đúng một nghiệm bị chặn ở vô cực, và $\Phi(\infty) = -\frac{\mu_0}{2\pi i}$ với mômen $\mu_0$ của @eq:rhpr-moments.
2. Cho $\Gamma$ là đường tròn đơn vị, $G(t) = \frac1t$ và $g(t) = \frac{1}{t - 3} + \frac{1}{3t - 1}$. Tìm nghiệm và kiểm tra $\Phi(\infty)$.
3. Một chương trình phải giải bài toán $\Phi^+ = G\Phi^- + g$ với $\Phi(\infty) = 0$ và $\kappa = -1$. Dữ kiện $g$ có sai số nhỏ. Bạn dự đoán điều gì xảy ra?
:::

::: exercise exr:rhpr-null-space {level=2}
Cho $0 \in D$ và $a + b = 1$ trên $\Gamma$, và cho $p = a - b$ là một đa thức không có không điểm trên $\Gamma$. Gọi $a_1, \ldots, a_m$ là các không điểm của nó trong $D$, mỗi không điểm được lặp lại theo cấp của nó, và $p_i(t) = \prod_{j=1}^m (t - a_j)$.

1. Chỉ ra rằng hạt nhân của $aI + bS$ trong $C^\alpha(\Gamma)$ gồm các hàm $\frac{b \, Q}{p_i}$, trong đó $Q$ là các đa thức bậc không quá $m - 1$.
2. Hãy viết ra $a$, $b$ và hạt nhân khi $p(t) = 4t^2 - 1$ trên đường tròn đơn vị. Thay một hàm của hạt nhân vào phương trình để kiểm tra.
:::

::: exercise exr:rhpr-point {level=3}
Trong @eq:rhpr-canonical, điểm 0 có một vai trò đặc biệt.

1. Cho $z_0 \in D$. Chỉ ra rằng nếu thay $\log \big( \tau^{-\kappa} G(\tau) \big)$ bằng $\log \big( (\tau - z_0)^{-\kappa} G(\tau) \big)$ và thay $z^{-\kappa}$ bằng $(z - z_0)^{-\kappa}$, thì ta được cùng một hàm $X$.
2. Vì sao $z_0$ phải thuộc $D$?
3. Bây giờ ta cho phép $\Phi$ có hữu hạn cực điểm không nằm trên $\Gamma$. Chỉ ra rằng các nghiệm như vậy của $\Phi^+ = G\Phi^-$ là các hàm $XR$, trong đó $R$ là một hàm hữu tỉ không có cực điểm trên $\Gamma$.
4. Cho $z_1 \in D$ và $\kappa \ge -1$. Có bao nhiêu nghiệm độc lập bị chặn ở vô cực, có nhiều nhất một cực điểm đơn tại $z_1$ và không có cực điểm nào khác?
:::

::: exercise exr:rhpr-transposed {level=3}
Cho $a$, $b$, $\kappa$, $Z$ và $A = aI + bS$ như trong @thm:rhpr-dominant, và $A'\psi = a\psi - S(b\psi)$ với $\psi \in C^\alpha(\Gamma)$.

1. Chỉ ra rằng $\int_\Gamma (A\varphi) \, \psi \, d\tau = \int_\Gamma \varphi \, (A'\psi) \, d\tau$.
2. Cho $A'\psi = 0$. Chỉ ra rằng $\Theta = C(b\psi)$ thỏa mãn $\Theta^+ = \frac12(a + b)\psi$ và $\Theta^- = \frac12 (a - b) \psi$. Hàm $\Theta$ là nghiệm của bài toán Riemann-Hilbert nào?
3. Chỉ ra rằng hạt nhân của $A'$ gồm các hàm $\frac QZ$, trong đó $Q$ là các đa thức bậc không quá $-\kappa - 1$, và chỉ gồm 0 nếu $\kappa \ge 0$.
4. Suy ra rằng $A\varphi = f$ có nghiệm khi và chỉ khi $\int_\Gamma f \psi \, d\tau = 0$ với mọi $\psi$ có $A'\psi = 0$.
5. Bằng cách tương tự, chỉ ra rằng $\Phi^+ = G\Phi^- + g$ có một nghiệm với $\Phi(\infty) = 0$ khi và chỉ khi $\int_\Gamma g \, \Theta^+ \, d\tau = 0$ đối với mọi nghiệm $\Theta$ của $\Theta^+ = G^{-1} \Theta^-$ có $\Theta(\infty) = 0$.
:::

::: exercise exr:rhpr-jump {level=3}
Cho $\Gamma$ là đường tròn đơn vị, $0 < \beta < 1$ và $G(e^{i\theta}) = e^{i\beta\theta}$ khi $0 < \theta < 2\pi$. Tại $t = 1$, hệ số nhảy từ $e^{2\pi i\beta}$ đến 1.

1. Chỉ ra rằng hàm $X_0(z) = e^{i\pi\beta} (1 - z)^\beta$ ở phía trong và $X_0(z) = \big( 1 - \frac1z \big)^\beta$ ở phía ngoài, với các lũy thừa chính, thỏa mãn $X_0^+ = GX_0^-$ khi $t \ne 1$. *Gợi ý: Viết $1 - e^{i\theta}$ theo $\sin \frac\theta2$.*
2. Tìm mọi nghiệm của $\Phi^+ = G\Phi^-$ với $t \ne 1$ bị chặn ở vô cực và gần như bị chặn tại 1. Chỉ số của lớp này là bao nhiêu?
3. Làm tương tự cho các nghiệm có $|\Phi(z)| \le M|z - 1|^{-\delta}$ gần 1 với một $\delta < 1$ nào đó.
4. Điều gì xảy ra khi $\beta \to 1$ và khi $\beta \to 0$? So sánh với $G = t$ và $G = 1$.
:::

::: exercise exr:rhpr-determinant {level=3}
Cho $\Gamma$ là đường tròn đơn vị.

1. Cho $G$ có dạng @eq:rhpr-birkhoff. Chỉ ra rằng $\kappa_1 + \dots + \kappa_N = \operatorname{wind} \det G$. *Gợi ý: Với $0 \le r \le 1$, xét $\det X^+(rt)$.*
2. Cho $p \in C^\alpha(\Gamma)$ và $G(t) = \begin{pmatrix} t & 0 \\ p(t) & \frac1t \end{pmatrix}$. Tìm các chỉ số riêng. Chúng chỉ phụ thuộc vào một hệ số Fourier của $p$.
:::

::: exercise exr:rhpr-near-identity {level=4}
Cho $\Gamma$ là đường tròn đơn vị, và cho $G$ là một ma trận $N \times N$ có các phần tử thuộc $C^\alpha(\Gamma)$, $0 < \alpha < 1$.

1. Cho $G = I + \Delta$ với $|\Delta(t)| \le \delta < 1$ với mọi $t$, theo chuẩn toán tử. Chỉ ra rằng $G$ khả nghịch và mọi chỉ số riêng của $G$ bằng 0. *Gợi ý: @prop:rhpr-partial-indices nói gì khi $m = -1$ nếu một trong các chỉ số riêng là số dương? Sau đó dùng tính chất $\Phi^+$ và $\Phi^-$ trực giao trong $L^2$.*
2. Chỉ ra rằng nghiệm của @thm:rhpr-small-norm ứng với $G$ này liên tục Hölder đến tận đường tròn từ cả hai phía.
3. Cho $c > 0$ sao cho $\operatorname{Re} \langle G(t)v, v \rangle \ge c|v|^2$ với mọi $v \in \mathbb{C}^N$ và mọi $t$. Chỉ ra rằng mọi chỉ số riêng của $G$ bằng 0, kể cả khi $G$ không gần $I$.
:::

::: exercise exr:rhpr-fft {level=2 compute=true}
Hãy viết một chương trình cho @alg:rhpr-canonical, hoặc dùng gói `examples/N24/rhp`.

1. Cho $G(t) = \frac{t}{5/4 - \cos\theta}$ với $t = e^{i\theta}$. Tìm $X$ ở dạng đóng. *Gợi ý: Phân tích $\frac54 - \cos\theta$ thành $\big( 1 - \frac t2 \big) \big( 1 - \frac{1}{2t} \big)$.*
2. Tính $X^+$ và $X^-$ với $n = 8, 16, 32, 64$ điểm, và cho biết các sai số lớn nhất trên đường tròn.
3. Làm tương tự với 1.01 thay cho $\frac54$, và cho biết sai số tương đối của $X^+$ với $n = 16, \ldots, 256$. Giải thích sự khác nhau bằng các hệ số Fourier của $\log(t^{-1}G)$.
:::

::: exercise exr:rhpr-lean {level=2 lean=true}
Chứng minh bằng Lean:

1. Một hàm nguyên $f$ có $|f(z)| \le C(1 + |z|)^n$ với mọi $z$ là một đa thức bậc không quá $n$.
2. Nếu $f$ và $g$ là hàm nguyên và $f(t) = t^n g(\frac1t)$ khi $|t| = 1$, thì $f$ là một đa thức bậc không quá $n$.
3. Nếu $f$ và $g$ là hàm nguyên và $t^n f(t) = g(\frac1t)$ khi $|t| = 1$ với $n \ge 1$, thì $f = 0$.

Sau đó giải thích trên giấy vì sao phần 2 và phần 3 là số đếm của @thm:rhpr-homogeneous đối với đường tròn đơn vị, $G(t) = t^\kappa$ và các nghiệm bị chặn ở vô cực.
:::

## Cùng trao đổi

1. Một người bạn nói: “Một bài toán tuyến tính có một nghiệm, hoặc không có nghiệm, hoặc có vô hạn nghiệm. Vậy đếm thêm nữa là vô nghĩa.” Chỉ số bổ sung điều gì cho câu nói này? Hãy dùng một bài toán có $\kappa = 3$ và một bài toán có $\kappa = -3$.
2. Ta đã chọn ba lớp ở vô cực và bốn lớp tại các đầu mút của một cung. Việc chọn lớp là một phần của toán học hay là một phần của bài toán vật lý? Đối với cánh máy bay, điều gì quyết định lựa chọn này?
3. Một máy tính cho các chỉ số riêng 0 và 0 đối với một ma trận có các phần tử là số đo. Bạn tin câu trả lời này đến mức nào? Và nếu máy tính cho chỉ số của một hàm duy nhất thì sao?
